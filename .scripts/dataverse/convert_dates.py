"""Change date-only columns from User Local to Dataverse's Date Only behavior, and convert the dates already stored.

    python .scripts/dataverse/convert_dates.py list core
    python .scripts/dataverse/convert_dates.py change core CORE
    python .scripts/dataverse/convert_dates.py save core DOMAINS
    python .scripts/dataverse/convert_dates.py convert core DOMAINS --before <file>
    python .scripts/dataverse/convert_dates.py flows core DOMAINS

The columns come from the module's source, because a solution's tables in Dataverse also show the columns other
solutions add to them. `list` changes nothing. `change` is for the environment where the solution is unmanaged:
it saves the dates to a file, changes the columns, publishes, converts the stored dates and compares them with
the file. Sync afterwards. Where the solution is managed, `save` the dates, install the upgrade, then `convert`.
Last, `flows` turns the flows that are on off and on again, because a running flow keeps the old column type and
fails. A Date Only column can't change back. See docs/proposals/date-only-columns.md.

The conversion keeps the UTC date, which is right for dates typed anywhere in the 50 states and for dates
written without a time. Saved dates go to C:/tmp or the --folder given, never into the repository, because they
are the environment's records.
"""
import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).parent))
from dv import ROOT, Dataverse, error_text  # noqa: E402

DATE = "Microsoft.Dynamics.CRM.DateTimeAttributeMetadata"
UTC = 92  # Dataverse's time zone code for UTC
ARRAYS = "http://schemas.microsoft.com/2003/10/Serialization/Arrays"
GENERIC = "http://schemas.datacontract.org/2004/07/System.Collections.Generic"
XSD = "http://www.w3.org/2001/XMLSchema"


USER_LOCAL, DATE_ONLY = "1", "2"  # the behaviors as the source files write them; 3 is Time Zone Independent


def columns(module, *behaviors):
    """The date-only columns with these behaviors in a module's source: {table: [columns]}."""
    out = {}
    for f in sorted((ROOT / module / "src" / "Entities").glob("*/Entity.xml")):
        for a in re.findall(r"<attribute PhysicalName=.*?</attribute>", f.read_text(encoding="utf-8-sig"), re.S):
            tag = dict(re.findall(r"<(Type|LogicalName|IsCustomField|Format|Behavior)>(.*?)</", a))
            if (tag.get("Type"), tag.get("IsCustomField"), tag.get("Format")) == ("datetime", "1", "date") \
                    and tag.get("Behavior") in behaviors:
                out.setdefault(f.parent.name.lower(), []).append(tag["LogicalName"])
    return {t: sorted(names) for t, names in out.items()}


def solution_name(module):
    return re.search(r"<UniqueName>(.*?)<", (ROOT / module / "src/Other/Solution.xml").read_text(encoding="utf-8-sig"))[1]


def snapshot(dv, cols):
    """Every date in these columns: {table: {record id: {column: value}}}."""
    out = {}
    for table, names in cols.items():
        d = dv.get(f"EntityDefinitions(LogicalName='{table}')?$select=EntitySetName,PrimaryIdAttribute")
        rows = dv.all(f"{d['EntitySetName']}?$select={d['PrimaryIdAttribute']},{','.join(names)}")
        out[table] = {r[d["PrimaryIdAttribute"]]: {n: r[n] for n in names if r.get(n)} for r in rows}
    return out


def save(dates, folder, name):
    path = Path(folder) / f"{name}-{time.strftime('%Y%m%d-%H%M%S')}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(dates, indent=1), encoding="utf-8")
    print(f"  saved {count(dates)} dates to {path}")
    return path


def count(dates):
    return sum(len(v) for rows in dates.values() for v in rows.values())


def change(dv, cols):
    """Set the columns to Date Only and publish. dv needs its solution set."""
    for table, names in cols.items():
        now = {c["LogicalName"]: c["DateTimeBehavior"]["Value"] for c in dv.get(
            f"EntityDefinitions(LogicalName='{table}')/Attributes/{DATE}?$select=LogicalName,DateTimeBehavior")["value"]}
        for n in names:
            if now[n] == "DateOnly":  # changed by an earlier run that stopped partway
                continue
            path = f"EntityDefinitions(LogicalName='{table}')/Attributes(LogicalName='{n}')"
            body = dv.get(f"{path}/{DATE}")
            body.pop("@odata.context", None)
            body["@odata.type"] = "#" + DATE
            body["DateTimeBehavior"] = {"Value": "DateOnly"}
            dv.call("PUT", path, body, {"MSCRM.MergeLabels": "true"})
        print(f"  changed {table}: {', '.join(names)}", flush=True)
    dv.publish_all()


def _value(key, kind, value):
    return (f'<b:KeyValuePairOfstringanyType><g:key>{key}</g:key><g:value i:type="x:{kind}" xmlns:x="{XSD}">{value}'
            "</g:value></b:KeyValuePairOfstringanyType>")


def convert(dv, cols, zone=UTC, auto=False):
    """Convert the stored dates with the date in this time zone. Returns the finished job.

    The Web API doesn't have this message, so it goes through the organization service's SOAP endpoint.
    """
    pair = "z:KeyValuePairOfstringArrayOfanyTypety7Ep6D1"
    attributes = "".join(
        f'<{pair}><g:key>{escape(t)}</g:key><g:value xmlns:c="{ARRAYS}">'
        + "".join(f'<c:anyType i:type="x:string" xmlns:x="{XSD}">{escape(n)}</c:anyType>' for n in names)
        + f"</g:value></{pair}>" for t, names in cols.items())
    envelope = (
        '<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/"><s:Header>'
        '<SdkClientVersion xmlns="http://schemas.microsoft.com/xrm/2011/Contracts">9.2</SdkClientVersion></s:Header><s:Body>'
        '<Execute xmlns="http://schemas.microsoft.com/xrm/2011/Contracts/Services">'
        '<request i:type="b:ConvertDateAndTimeBehaviorRequest" xmlns:b="http://schemas.microsoft.com/xrm/2011/Contracts" '
        f'xmlns:i="http://www.w3.org/2001/XMLSchema-instance"><b:Parameters xmlns:g="{GENERIC}">'
        + _value("AutoConvert", "boolean", str(auto).lower())
        + '<b:KeyValuePairOfstringanyType><g:key>Attributes</g:key><g:value i:type="z:EntityAttributeCollection" '
          f'xmlns:z="http://schemas.microsoft.com/xrm/7.1/Contracts">{attributes}</g:value></b:KeyValuePairOfstringanyType>'
        + _value("ConversionRule", "string", "SpecificTimeZone") + _value("TimeZoneCode", "int", zone)
        + '</b:Parameters><b:RequestId i:nil="true"/><b:RequestName>ConvertDateAndTimeBehavior</b:RequestName>'
          "</request></Execute></s:Body></s:Envelope>")
    request = urllib.request.Request(dv.url + "XRMServices/2011/Organization.svc/web", data=envelope.encode(), headers={
        "Authorization": "Bearer " + dv.token(), "Content-Type": "text/xml; charset=utf-8",
        "SOAPAction": "http://schemas.microsoft.com/xrm/2011/Contracts/Services/IOrganizationService/Execute"})
    try:
        for attempt in range(4):  # running it twice is safe: it skips dates that are already converted
            try:
                reply = urllib.request.urlopen(request, timeout=300).read().decode()
                break
            except (urllib.error.URLError, TimeoutError) as e:
                if isinstance(e, urllib.error.HTTPError) or attempt == 3:
                    raise
                time.sleep(10)
    except urllib.error.HTTPError as e:
        text = e.read().decode(errors="replace")
        raise SystemExit("The conversion was refused: " + (re.findall(r"<faultstring[^>]*>(.*?)</faultstring>", text, re.S) or [text[:800]])[0])
    job = re.search(r"JobId</\w+:key><\w+:value[^>]*>([0-9a-f-]{36})", reply)
    if not job:
        raise SystemExit("No job came back: " + reply[:800])
    while True:
        state = dv.get(f"asyncoperations({job[1]})?$select=statecode,statuscode,message,friendlymessage")
        if state["statecode"] == 3:
            message = state.get("message") or ""
            if state["statuscode"] != 30:
                raise SystemExit(f"The conversion job {job[1]} ended with status {state['statuscode']}: {message}")
            done, left = (sum(map(int, re.findall(rf"Rows {w}:\s+(\d+)", message))) for w in ("converted using rule", "not converted"))
            print(f"  converted {done} dates that had a time; {left} not converted")
            return state
        time.sleep(3)


def check(dv, before, cols, tries=12):
    """Compare the dates now with the ones saved before. For a minute or so after a change or an import, some of
    Dataverse's servers still use the old column definitions and return dates as empty, so try again before
    calling it a mismatch."""
    for n in range(tries):
        wrong = compare(before, snapshot(dv, cols), quiet=n < tries - 1)
        if not wrong:
            return []
        time.sleep(10)
    return wrong


def compare(before, after, quiet=False):
    """Compare each date with the one saved before. A mismatch is a changed, missing or unexpected date."""
    wrong = []
    for table, rows in before.items():
        now = after.get(table, {})
        for i, values in rows.items():
            for n, v in values.items():
                if now.get(i, {}).get(n) != v[:10]:
                    wrong.append((table, i, n, v, now.get(i, {}).get(n)))
    if wrong and quiet:
        return wrong
    print(f"  {count(before) - len(wrong)} of {count(before)} dates match")
    for w in wrong[:20]:
        print("   ", *w)
    return wrong


def restart_flows(dv):
    """Turn each of our flows that's on off and on again, so its connector reads the new column types."""
    for f in dv.all("workflows?$select=name,clientdata&$filter=category eq 5 and type eq 1 and statecode eq 1"):
        if "appbase_" not in (f.get("clientdata") or ""):
            continue
        path = f"workflows({f['workflowid']})"
        dv.patch(path, {"statecode": 0, "statuscode": 1})
        dv.patch(path, {"statecode": 1, "statuscode": 2})
        print(f"  restarted {f['name']}", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("action", choices=["list", "save", "change", "convert", "flows"])
    p.add_argument("module", help="the module's folder, such as core or workforce/eeo")
    p.add_argument("environment", nargs="?", help="not needed for list")
    p.add_argument("--folder", default="C:/tmp/date-columns", help="where the saved dates go")
    p.add_argument("--before", help="the file `save` wrote, for `convert`")
    a = p.parse_args()
    old, every = columns(a.module, USER_LOCAL), columns(a.module, USER_LOCAL, DATE_ONLY)
    print(f"{a.module}: {sum(map(len, old.values()))} of {sum(map(len, every.values()))} columns are User Local in the source")
    if a.action == "list":
        for t, names in old.items():
            print(f"  {t}: {', '.join(names)}")
        return
    dv = Dataverse(a.environment, solution=solution_name(a.module))
    if a.action == "flows":
        restart_flows(dv)
        return
    if a.action == "convert":
        before = json.loads(Path(a.before).read_text(encoding="utf-8")) if a.before else None
        convert(dv, every)
        sys.exit(1 if before and check(dv, before, every) else 0)
    cols = old if a.action == "change" else every
    if not cols:
        return
    before = snapshot(dv, cols)
    save(before, a.folder, f"{re.sub(r'[^A-Za-z0-9]+', '-', a.environment).strip('-')}-{a.module.replace('/', '-')}")
    if a.action == "change":
        change(dv, cols)
        convert(dv, cols)
        sys.exit(1 if check(dv, before, cols) else 0)


if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as e:
        raise SystemExit(error_text(e))
