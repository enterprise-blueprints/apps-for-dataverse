"""Change date-only columns from User Local to Dataverse's Date Only behavior, and convert the dates already stored.

    python .scripts/dataverse/convert_dates.py list FOUNDATION appbase_workforcefoundation
    python .scripts/dataverse/convert_dates.py change FOUNDATION appbase_workforcefoundation
    python .scripts/dataverse/convert_dates.py save DOMAINS appbase_workforcefoundation
    python .scripts/dataverse/convert_dates.py convert DOMAINS appbase_workforcefoundation --before <file>

`list` changes nothing. `change` is for the environment where the solution is unmanaged: it saves the dates to
a file, changes the columns, publishes, converts the stored dates and compares them with the file. Where the
solution is managed, `save` the dates, install the upgrade, then `convert`. A Date Only column can't change
back. Afterwards, turn the flows that are on off and on again, because they keep the old column type and fail.
See docs/proposals/date-only-columns.md.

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
from dv import Dataverse, error_text  # noqa: E402

DATE = "Microsoft.Dynamics.CRM.DateTimeAttributeMetadata"
UTC = 92  # Dataverse's time zone code for UTC
ARRAYS = "http://schemas.microsoft.com/2003/10/Serialization/Arrays"
GENERIC = "http://schemas.datacontract.org/2004/07/System.Collections.Generic"
XSD = "http://www.w3.org/2001/XMLSchema"


def columns(dv, solution, behavior="UserLocal", prefix="appbase_"):
    """The solution's date-only columns with this behavior: {table: [columns]}."""
    parts = dv.all("solutioncomponents?$select=objectid,componenttype&$filter=solutionid/uniquename eq "
                   f"'{solution}' and (componenttype eq 1 or componenttype eq 2)")
    tables = {p["objectid"] for p in parts if p["componenttype"] == 1}
    loose = {p["objectid"] for p in parts if p["componenttype"] == 2}
    out = {}
    for t in dv.get("EntityDefinitions?$select=LogicalName,MetadataId")["value"]:
        if t["MetadataId"] not in tables or not (t["LogicalName"].startswith(prefix) or loose):
            continue
        found = dv.get(f"EntityDefinitions(LogicalName='{t['LogicalName']}')/Attributes/{DATE}"
                       "?$select=LogicalName,Format,DateTimeBehavior,MetadataId&$filter=IsCustomAttribute eq true")["value"]
        names = sorted(c["LogicalName"] for c in found if c["Format"] == "DateOnly"
                       and c["DateTimeBehavior"]["Value"] == behavior and c["LogicalName"].startswith(prefix)
                       and (t["LogicalName"].startswith(prefix) or c["MetadataId"] in loose))
        if names:
            out[t["LogicalName"]] = names
    return out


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
        for n in names:
            path = f"EntityDefinitions(LogicalName='{table}')/Attributes(LogicalName='{n}')"
            body = dv.get(f"{path}/{DATE}")
            body.pop("@odata.context", None)
            body["@odata.type"] = "#" + DATE
            body["DateTimeBehavior"] = {"Value": "DateOnly"}
            dv.call("PUT", path, body, {"MSCRM.MergeLabels": "true"})
            print(f"  changed {table}.{n}", flush=True)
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
        reply = urllib.request.urlopen(request, timeout=300).read().decode()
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


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("action", choices=["list", "save", "change", "convert"])
    p.add_argument("environment")
    p.add_argument("solution")
    p.add_argument("--folder", default="C:/tmp/date-columns", help="where the saved dates go")
    p.add_argument("--before", help="the file `save` wrote, for `convert`")
    a = p.parse_args()
    dv = Dataverse(a.environment, solution=a.solution)
    name = f"{a.environment if '/' not in a.environment else 'env'}-{a.solution}"
    if a.action == "convert":
        before = json.loads(Path(a.before).read_text(encoding="utf-8")) if a.before else None
        cols = {t: sorted({n for v in rows.values() for n in v}) for t, rows in before.items()} if before \
            else columns(dv, a.solution, "DateOnly")
        cols = {t: n for t, n in cols.items() if n}
        convert(dv, cols)
        if before:
            sys.exit(1 if check(dv, before, cols) else 0)
        return
    cols = columns(dv, a.solution)
    print(f"{sum(map(len, cols.values()))} columns on {len(cols)} tables are still User Local")
    if a.action == "list":
        for t, names in cols.items():
            print(f"  {t}: {', '.join(names)}")
        return
    if not cols:
        return
    before = snapshot(dv, cols)
    save(before, a.folder, name)
    if a.action == "change":
        change(dv, cols)
        convert(dv, cols)
        sys.exit(1 if check(dv, before, cols) else 0)


if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as e:
        raise SystemExit(error_text(e))
