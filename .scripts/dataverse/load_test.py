"""Try loading personnel and payroll data, on made-up tables.

    python .scripts/dataverse/load_test.py setup      make the tables, their keys and the role
    python .scripts/dataverse/load_test.py keys       what does a key accept, and can a hidden column be in one?
    python .scripts/dataverse/load_test.py twice      does loading the same balances twice add anything?
    python .scripts/dataverse/load_test.py loader     what does an account need to load balances, and who owns the rows?
    python .scripts/dataverse/load_test.py file       fill the table that stands in for payroll's file
    python .scripts/dataverse/load_test.py compare    put back what the comparing dataflow starts from
    python .scripts/dataverse/load_test.py expected 50   make the file look too short
    python .scripts/dataverse/load_test.py query      print the queries to paste into a dataflow
    python .scripts/dataverse/load_test.py look       what did the dataflow do?
    python .scripts/dataverse/load_test.py cleanup    delete the records the tests made

docs/proposals/data-load-test.md has the results. It runs in the environment that access_test.py made. loader uses one of its two
test people, so don't run it while another test does; it puts them back with access_test.py's role. Everyone in it is made up.
"""
import json
import sys
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import access_test as t
import schema as s
from access_test import say, settle, tried
from legal_test import expect

t.SOLUTION, t.T = "appbase_loadtest", "appbase_ld"
t.TABLES = {"employment": "Employment", "leavetype": "Leave Type", "balance": "Balance", "incoming": "Incoming", "difference": "Difference", "period": "Period", "run": "Run"}
SCHEMA = {k: "appbase_Ld" + k.title() for k in t.TABLES}
ROLE = "Load Test - Loader"
KEYS = {"employment": ["appbase_employeenumber"], "leavetype": ["appbase_leavecode"], "difference": ["appbase_rowkey"], "incoming": ["appbase_linenumber"], "period": ["appbase_periodcode"], "run": ["appbase_runkey"],
        "balance": ["appbase_employment", "appbase_leavetype", "appbase_balancedate"]}
DAY = "2031-05-03"


def setup():
    w = t.World()
    a = w.a
    publisher = w.one("publishers", "publisherid", "uniquename eq 'accesstest'")
    if not w.one("solutions", "solutionid", f"uniquename eq '{t.SOLUTION}'"):
        w.raw("POST", "solutions", {"uniquename": t.SOLUTION, "friendlyname": t.SOLUTION, "version": "1.0.0.0", "publisherid@odata.bind": f"/publishers({publisher})"})
    for k, title in t.TABLES.items():
        s.table(a, SCHEMA[k], "LD " + title, "LD " + title + "s", audit=False)
    columns = {"employment": [s.text("appbase_EmployeeNumber", "Employee Number", 50), s.text("appbase_WorkEmail", "Work Email"), s.text("appbase_Office", "Office"),
                              s.date("appbase_LastDay", "Last Day"), s.text("appbase_HiddenNumber", "Hidden Number", 50)],
               "leavetype": [s.text("appbase_LeaveCode", "Leave Code", 50)],
               "balance": [s.date("appbase_BalanceDate", "Balance Date"), s.decimal("appbase_HoursLeft", "Hours Left"), s.text("appbase_PeriodCode", "Period Code", 50)],
               "incoming": [s.text("appbase_LineNumber", "Line Number", 50), s.text("appbase_EmployeeNumber", "Employee Number", 50), s.text("appbase_LeaveCode", "Leave Code", 50),
                            s.date("appbase_BalanceDate", "Balance Date"), s.text("appbase_HoursLeft", "Hours Left"), s.text("appbase_Office", "Office")],
               "difference": [s.text("appbase_RowKey", "Row Key"), s.text("appbase_Ours", "Ours"), s.text("appbase_Theirs", "Theirs"), s.secured(s.text("appbase_PrivateValue", "Private Value"))],
               "period": [s.text("appbase_PeriodCode", "Period Code", 50)],
               "run": [s.text("appbase_RunKey", "Run Key"), s.whole("appbase_RowCount", "Row Count")]}
    for k, cs in columns.items():
        for c in cs:
            s.column(a, SCHEMA[k], c)
    for table, c, target in (("balance", "Employment", "employment"), ("balance", "LeaveType", "leavetype"), ("balance", "Period", "period"), ("difference", "Employment", "employment")):
        s.lookup(a, SCHEMA[table], "appbase_" + c, c, t.T + target)
    for k, cols in KEYS.items():
        make_key(w, k, "appbase_Ld" + k.title() + "Key", cols)
    make_key(w, "balance", "appbase_LdPeriodKey", ["appbase_employment", "appbase_leavetype", "appbase_periodcode"])  # a dataflow can't use a key with a date in it
    make_key(w, "balance", "appbase_LdThreeKey", ["appbase_employment", "appbase_leavetype", "appbase_period"])  # the approved design's key
    a.publish_all()
    everyday = {r: s.ORGANIZATION for r in ("Create", "Read", "Write", "Append", "AppendTo")}
    s.set_privileges(a, s.role(a, ROLE), {SCHEMA["balance"]: everyday, SCHEMA["employment"]: {r: s.ORGANIZATION for r in ("Read", "AppendTo")},
                                          SCHEMA["leavetype"]: {r: s.ORGANIZATION for r in ("Read", "AppendTo")}})
    say("keys:", settle(lambda: str({x for v in states(w).values() for x in v}), str({"Active"}), 300))


def make_key(w, kind, name, cols):
    path = f"EntityDefinitions(LogicalName='{t.T + kind}')/Keys"
    if name.lower() in {k["SchemaName"].lower() for k in w.a.get(path + "?$select=SchemaName")["value"]}:
        return 200, "exists"
    return tried(w.a.post, path, {"SchemaName": name, "DisplayName": s.label(name), "KeyAttributes": cols})


def states(w):
    return {k: [x["EntityKeyIndexStatus"] for x in w.a.get(f"EntityDefinitions(LogicalName='{t.T + k}')/Keys?$select=EntityKeyIndexStatus")["value"]] for k in KEYS}


def load():
    w = t.World()
    w.sets = {k: w.a.get(f"EntityDefinitions(LogicalName='{t.T + k}')?$select=EntitySetName")["EntitySetName"] for k in t.TABLES}
    return w


def person(w, number, **more):
    return tried(w.raw, "POST", w.sets["employment"], {"appbase_name": f"TEMP {number}", "appbase_employeenumber": number, **more}, {"Prefer": "return=representation"})


def count(w, kind, flt="startswith(appbase_name,'TEMP')"):
    return len(w.a.all(f"{w.sets[kind]}?$select={t.T + kind}id&$filter={flt}"))


def keys():
    w = load()
    expect("a new number is accepted", person(w, "104233")[0] == 200)
    code, m = person(w, "104233")
    expect("the same number again is refused, so someone who returns with it can't have a second record", code == 412, f"{code} {m if code != 200 else ''}")
    for number, other, why in (("0042", "42", "a leading zero makes it another number"), ("TX-7", "TX-8", "a dash works")):
        expect(why, person(w, number)[0] == 200 and person(w, other)[0] == 200)
    for number, why in (("tx-7", "small letters are the same as capitals"), ("TX-7 ", "a space at the end makes no difference")):
        code, m = person(w, number)
        expect(why, code == 412, code)
    expect("two people can both have no number", all(tried(w.raw, "POST", w.sets["employment"], {"appbase_name": "TEMP no number"})[0] == 200 for _ in range(2)))
    for mark in "/<>*%&:\\?+#'":
        made, _ = person(w, f"Z{mark}1")
        escaped = urllib.parse.quote(mark.replace("'", "''"), safe="")  # a web address needs these written as codes, such as %26
        code, m = tried(w.raw, "GET", f"{w.sets['employment']}(appbase_employeenumber='Z{escaped}1')?$select=appbase_name")
        say(f"    Z{mark}1: saved {made}, found by its key {code} {m[:90] if code != 200 else ''}")
    s.secure_column(w.a, SCHEMA["employment"], "appbase_HiddenNumber")
    code, m = make_key(w, "employment", "appbase_LdHiddenKey", ["appbase_hiddennumber"])
    expect("a key on a hidden column is refused", code not in (200, 201, 204), f"{code} {m}")
    path = f"EntityDefinitions(LogicalName='{t.T}employment')/Attributes(LogicalName='appbase_employeenumber')"
    md = {k: v for k, v in w.a.get(path + "/Microsoft.Dynamics.CRM.StringAttributeMetadata").items() if not k.startswith("@odata")}
    code, m = tried(w.a.call, "PUT", path, {**md, "@odata.type": "Microsoft.Dynamics.CRM.StringAttributeMetadata", "IsSecured": True}, {"MSCRM.MergeLabels": "true"})
    expect("hiding a column that's already in a key is refused", code >= 400, f"{code} {m}")


def code_row(w, code):
    flt = f"appbase_leavecode eq '{code}'"
    got = w.one(w.sets["leavetype"], t.T + "leavetypeid", flt)
    return got or w.raw("POST", w.sets["leavetype"], {"appbase_name": f"TEMP {code}", "appbase_leavecode": code}, {"Prefer": "return=representation"})[t.T + "leavetypeid"]


def balance(w, number, code, hours, by=None, day=DAY):
    """One row of payroll's file, saved on its key. The person is found by employee number, the way a dataflow does it."""
    who = w.one(w.sets["employment"], t.T + "employmentid", f"appbase_employeenumber eq '{number}'")
    path = f"{w.sets['balance']}(_appbase_employment_value={who},_appbase_leavetype_value={code_row(w, code)},appbase_balancedate={day})"
    return tried(w.raw, "PATCH", path, {"appbase_name": f"TEMP {number} {code}", "appbase_hoursleft": hours}, {"CallerObjectId": by.oid} if by else None)


def twice():
    w = load()
    for n in ("200001", "200002", "200003"):
        person(w, n)
    rows = [(n, c, h) for n, h in (("200001", 40), ("200002", 12.5), ("200003", 0)) for c in ("ANNUAL", "SICK")]
    got = [balance(w, *r) for r in rows]
    expect("six balances load", [g[0] for g in got] == [200] * 6, [g for g in got if g[0] != 200])
    flt = "startswith(appbase_name,'TEMP 20000')"
    read = lambda: {r["appbase_name"]: (r["modifiedon"], r["versionnumber"]) for r in w.a.all(f"{w.sets['balance']}?$select=appbase_name,modifiedon,versionnumber&$filter={flt}")}
    first = read()
    expect("there are six rows", len(first) == 6, len(first))
    time.sleep(2)
    [balance(w, *r) for r in rows]
    second = read()
    expect("loading the same file again adds nothing", len(second) == 6, len(second))
    say(f"    rows marked as changed though nothing did: {sum(first[k][0] != second[k][0] for k in first)} of 6")
    balance(w, "200001", "ANNUAL", 36)
    hours = w.a.get(f"{w.sets['balance']}?$select=appbase_hoursleft&$filter=appbase_name eq 'TEMP 200001 ANNUAL'")["value"]
    expect("a new amount replaces the old one", [h["appbase_hoursleft"] for h in hours] == [36.0], hours)
    body = {"appbase_name": "TEMP 20000 nobody", "appbase_hoursleft": 5, "appbase_Employment@odata.bind": f"/{w.sets['employment']}(appbase_employeenumber='999999')"}
    code, m = tried(w.raw, "POST", w.sets["balance"], body)
    expect("a number nobody has is refused, and nothing is saved", code == 404 and len(read()) == 6, f"{code} {m}")
    who = w.one(w.sets["employment"], t.T + "employmentid", "appbase_employeenumber eq '200002'")
    w.raw("PATCH", f"{w.sets['employment']}({who})", {"statecode": 1, "statuscode": 2})
    code, m = tried(w.raw, "POST", w.sets["balance"], {**body, "appbase_Employment@odata.bind": f"/{w.sets['employment']}(appbase_employeenumber='200002')"})
    expect("someone whose record is inactive is still found", code == 200, f"{code} {m if code != 200 else ''}")


def loader():
    w = load()
    ana = t.Person(w, json.loads(t.IDENTITY.read_text())["client_id"], "Ana")
    try:
        ana.office(w.office("Office A"))
        ana.roles(["Basic User", ROLE])
        person(w, "300001")
        code_row(w, "ANNUAL")
        go = lambda h: balance(w, "300001", "ANNUAL", h, ana)
        expect("the load's own account can add a balance", settle(lambda: str(go(8)[0]), "200") == "200", go(8)[1])
        expect("and change it", go(9)[0] == 200)
        owner = w.a.get(f"{w.sets['balance']}?$select=_ownerid_value&$filter=appbase_name eq 'TEMP 300001 ANNUAL'")["value"][0]["_ownerid_value"]
        expect("the account owns the rows it makes", owner == ana.id)
        code, m = ana.call("POST", w.sets["employment"], {"appbase_name": "TEMP no"})
        expect("it can't add a person", code == 403, code)
        code, m = ana.call("GET", f"{w.sets['incoming']}?$top=1")
        expect("it can't read a table its role leaves out", code == 403, code)
    finally:
        ana.office(w.office("Office A"))
        ana.roles(["Basic User", t.STAFF])


# Payroll's made-up file: line, employee number, leave code, hours left, office. Each line tries one thing.
FILE = [("1", "500001", "ANNUAL", "40", "Finance"), ("2", "500001", "SICK", "12.5", "Finance"), ("3", "500002", "ANNUAL", "8", "Legal"),
        ("4", "999999", "ANNUAL", "16", "Nobody has this number"), ("5", "500003", "MOON", "4", "Nobody has this code"),
        ("6", "0500004", "ANNUAL", "24", "Leading zero"), ("7", "500003", "SICK", "0", "Legal")]


def file():
    w = load()
    have = {r["appbase_employeenumber"] for r in w.a.all(f"{w.sets['employment']}?$select=appbase_employeenumber")}
    lines = [(f"{w.sets['incoming']}(appbase_linenumber='{line}')", {"appbase_name": f"TEMP line {line}", "appbase_employeenumber": number, "appbase_leavecode": code,
              "appbase_hoursleft": hours, "appbase_balancedate": DAY, "appbase_office": office}) for line, number, code, hours, office in FILE]
    with ThreadPoolExecutor(6) as p:
        jobs = [p.submit(person, w, n, appbase_office="Finance") for n in ("500001", "500002", "500003", "0500004") if n not in have]
        jobs += [p.submit(code_row, w, c) for c in ("ANNUAL", "SICK")] + [p.submit(w.raw, "PATCH", path, body) for path, body in lines]
        [j.result() for j in jobs]
    say(f"{count(w, 'incoming')} lines in the file, {count(w, 'employment')} people, {count(w, 'balance')} balances")


PERIOD = "2031-09"


def balances():
    """Payroll's file, typed into the query, so it needs no connection."""
    rows = ", ".join(f'{{"{n} {c}", "{n}", "{c}", {h}, #date({", ".join(str(int(x)) for x in DAY.split("-"))}), "{PERIOD}"}}' for _, n, c, h, _ in FILE)
    return f"#table(type table [Balance Name = text, Number = text, Code = text, Hours = number, Day = date, PeriodCode = text], {{{rows}}})"


# The people file. Two offices differ from ours, one number is nobody's, and the other two rows match.
PEOPLE = [("500001", "Finance"), ("500002", "Legal"), ("500003", "Legal"), ("0500004", "Finance"), ("999999", "Parks")]


def queries():
    """Compare first: three queries for one dataflow. Each reads our tables, so it needs a Dataverse connection."""
    people = ", ".join(f'{{"{n}", "{o}"}}' for n, o in PEOPLE)
    lines = ", ".join(f'{{"{n}", "{c}", {h}}}' for _, n, c, h, _ in FILE)
    top = f"""let
  Source = CommonDataService.Database("{t.Dataverse(t.ENV).url.split("/")[2]}"),
  Ours = (table) => Source{{[Schema = "dbo", Item = table]}}[Data],
  People = Table.SelectColumns(Ours("appbase_ldemployment"), {{"appbase_ldemploymentid", "appbase_employeenumber", "appbase_office"}}),
  File = #table(type table [Number = text, Office = text], {{{people}}}),
  Expected = List.Max(Table.SelectRows(Ours("appbase_ldrun"), each [appbase_runkey] = "EXPECTED")[appbase_rowcount]),
  Good = Table.RowCount(File) >= Expected * 0.9 and Table.RowCount(File) <= Expected * 1.1,
"""
    return {"Run": top + """  Result = #table(type table [Run Key = text, Row Count = Int64.Type], {{"PEOPLE-20310503-0600", Table.RowCount(File)}})
in
  Result""",
            "Differences": top + """  Joined = Table.NestedJoin(File, {"Number"}, People, {"appbase_employeenumber"}, "P", JoinKind.LeftOuter),
  Opened = Table.ExpandTableColumn(Joined, "P", {"appbase_employeenumber", "appbase_office"}, {"Our Number", "Ours"}),
  Different = Table.SelectRows(Opened, each Good and [Ours] <> [Office]),
  Keyed = Table.AddColumn(Different, "Row Key", each "PEOPLE-" & [Number] & "-OFFICE", type text),
  Private = Table.AddColumn(Keyed, "Hidden", each [Office], type text),
  Result = Table.RenameColumns(Table.SelectColumns(Private, {"Row Key", "Our Number", "Ours", "Office", "Hidden"}), {{"Office", "Theirs"}})
in
  Result""",
            "Balances": top + f"""  Lines = #table(type table [Number = text, Code = text, Hours = number], {{{lines}}}),
  Kinds = Table.SelectColumns(Ours("appbase_ldleavetype"), {{"appbase_ldleavetypeid", "appbase_leavecode"}}),
  Held = Table.SelectRows(Ours("appbase_ldbalance"), each [appbase_periodname] = "TEMP {PERIOD}"),
  WithPerson = Table.Join(Lines, "Number", People, "appbase_employeenumber", JoinKind.Inner),
  WithKind = Table.Join(WithPerson, "Code", Kinds, "appbase_leavecode", JoinKind.Inner),
  WithOurs = Table.NestedJoin(WithKind, {{"appbase_ldemploymentid", "appbase_ldleavetypeid"}}, Held, {{"appbase_employment", "appbase_leavetype"}}, "H", JoinKind.LeftOuter),
  Opened = Table.ExpandTableColumn(WithOurs, "H", {{"appbase_hoursleft"}}, {{"Held Hours"}}),
  Changed = Table.SelectRows(Opened, each Good and [Held Hours] <> [Hours]),
  Named = Table.AddColumn(Table.AddColumn(Changed, "Balance Name", each [Number] & " " & [Code], type text), "Period", each "{PERIOD}", type text),
  Result = Table.SelectColumns(Named, {{"Balance Name", "Number", "Code", "Period", "Hours"}})
in
  Result"""}


def compare():
    """Put back what the comparison starts from. Everyone's office is Finance, and the file should have five rows."""
    w = load()
    have = {r["appbase_employeenumber"] for r in w.a.all(f"{w.sets['employment']}?$select=appbase_employeenumber")}
    for n, _ in PEOPLE[:4]:
        if n not in have:
            person(w, n)
        w.raw("PATCH", f"{w.sets['employment']}(appbase_employeenumber='{n}')", {"appbase_office": "Finance"})
    for c in ("ANNUAL", "SICK"):
        code_row(w, c)
    w.raw("PATCH", f"{w.sets['period']}(appbase_periodcode='{PERIOD}')", {"appbase_name": f"TEMP {PERIOD}"})
    expected(5)


def expected(rows=None):
    """How many rows the file should have. 50 makes this file look far too short."""
    w = load()
    rows = rows or int(sys.argv[2])
    w.raw("PATCH", f"{w.sets['run']}(appbase_runkey='EXPECTED')", {"appbase_name": "TEMP expected", "appbase_rowcount": rows})
    say(f"the file should have {rows} rows")


def query():
    """The queries to paste into a dataflow."""
    for name, text in {"Balances typed in": balances(), **queries()}.items():
        say(f"--- {name}\n{text}\n")


def look():
    w = load()
    say("balances that no script made:")
    for r in w.a.all(f"{w.sets['balance']}?$select=appbase_name,appbase_hoursleft,appbase_balancedate,createdon,modifiedon,_ownerid_value,_createdby_value,_appbase_employment_value,_appbase_leavetype_value"):
        if not (r["appbase_name"] or "").startswith("TEMP"):
            who = "the administrator" if r["_ownerid_value"] == w.me else "someone else"
            say(f"  {r['appbase_name']}: {r['appbase_hoursleft']} hours on {r['appbase_balancedate']}, person {'yes' if r['_appbase_employment_value'] else 'BLANK'}, "
                f"leave type {'yes' if r['_appbase_leavetype_value'] else 'BLANK'}, owned by {who}, made {r['createdon']}, changed {r['modifiedon']}")
    say("differences:")
    for r in w.a.all(f"{w.sets['difference']}?$select=appbase_rowkey,appbase_ours,appbase_theirs,appbase_privatevalue,_appbase_employment_value,createdon,modifiedon"):
        say(f"  {r['appbase_rowkey']}: ours {r['appbase_ours']}, theirs {r['appbase_theirs']}, hidden {r['appbase_privatevalue']}, person {'yes' if r['_appbase_employment_value'] else 'BLANK'}, made {r['createdon']}, changed {r['modifiedon']}")
    say("loads:", [(r["appbase_runkey"], r["appbase_rowcount"], r["modifiedon"]) for r in w.a.all(f"{w.sets['run']}?$select=appbase_runkey,appbase_rowcount,modifiedon")])
    for table in ("msdyn_dataflowrefreshhistory", "msdyn_entityrefreshhistory"):
        sets = w.a.get(f"EntityDefinitions(LogicalName='{table}')?$select=EntitySetName")["EntitySetName"]
        say(table + ":")
        for r in w.a.get(f"{sets}?$orderby=createdon desc&$top=5")["value"]:
            say("  ", {k: v for k, v in r.items() if v is not None and k.startswith("msdyn_") and not k.endswith("id")})


def cleanup():
    w = load()
    gone = 0
    for kind in ("balance", "difference", "incoming", "run", "employment", "leavetype", "period"):  # every row in these tables is made up
        for r in w.a.all(f"{w.sets[kind]}?$select={t.T + kind}id"):
            gone += tried(w.a.delete, f"{w.sets[kind]}({r[t.T + kind + 'id']})")[0] == 200
    say(f"deleted {gone} records")


if __name__ == "__main__":
    group = {f.__name__: f for f in (setup, keys, twice, loader, file, compare, expected, query, look, cleanup)}
    if len(sys.argv) != 2 + (sys.argv[1:2] == ["expected"]) or sys.argv[1] not in group:
        raise SystemExit(__doc__)
    began = time.time()
    group[sys.argv[1]]()
    if t.results:
        say(f"\n{sum(t.results)} of {len(t.results)} as expected")
    say(f"took {time.time() - began:.0f} seconds")
