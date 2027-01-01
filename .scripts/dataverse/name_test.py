"""Try the ways of filling in a table's name column, on made-up tables.

    python .scripts/dataverse/name_test.py setup      make the tables, the rules and the role
    python .scripts/dataverse/name_test.py rules      make the rules again, after changing one
    python .scripts/dataverse/name_test.py numbers    can the name column number itself?
    python .scripts/dataverse/name_test.py parts      can a rule build a name from a parent and other columns?
    python .scripts/dataverse/name_test.py limited    can a case's name change when access to it is limited?
    python .scripts/dataverse/name_test.py speed      how much longer does a save take with a rule?
    python .scripts/dataverse/name_test.py cleanup    delete the records the tests made

docs/proposals/name-columns-test.md has the results. It runs in the environment that access_test.py made, with the same two
people, and uses the rules in legal_test.py, so run both of their setups first. The test groups can run at the same time.
"""
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import access_test as t
import legal_test as l
import schema as s
from access_test import say, tried
from legal_test import expect, new, read

LEGAL = l.ROLE
t.SOLUTION, t.T = "appbase_nametest", "appbase_nt"
t.TABLES = {"request": "Request", "item": "Item", "step": "Step", "visit": "Visit", "case": "Case", "party": "Party", "plain": "Plain"}
ROLE = "Name Test - Staff"
name = lambda k: "appbase_Nt" + k.title()
SHOWN = "@OData.Community.Display.V1.FormattedValue"
TEXT = '<InArgument x:TypeArguments="s:Type"{}><mxswa:ReferenceLiteral x:TypeArguments="s:Type" Value="x:String" /></InArgument>'


def related(column, table):
    return f"related_appbase_{column}#{table}"


def join(table, *parts):
    """Set the record's name to some parts in a row. A part is some text, (column,) on the record, or (lookup, its table, column)."""
    temp, variables, steps, held = "CreatedEntities(&quot;primaryEntity#Temp&quot;)", ["UpdateStep3_1"], [], []

    def evaluate(operator, parameters, result):
        return l.activity("EvaluateExpression", f'<InArgument x:TypeArguments="x:String" x:Key="ExpressionOperator">{operator}</InArgument>'
                          f'<InArgument x:TypeArguments="s:Object[]" x:Key="Parameters">[New Object() {{ {parameters} }}]</InArgument>{TEXT.format(" x:Key=" + chr(34) + "TargetType" + chr(34))}'
                          f'<OutArgument x:TypeArguments="x:Object" x:Key="Result">[{result}]</OutArgument>')

    for p in parts:
        v = f"UpdateStep3_{len(variables) + 1}"
        variables.append(v)
        held.append(v)
        if isinstance(p, str):
            steps.append(evaluate("CreateCrmType", f"Microsoft.Xrm.Sdk.Workflow.WorkflowPropertyType.String, &quot;{p}&quot;, &quot;String&quot;", v))
        else:
            entity, owner, column = ("primaryEntity", table, p[0]) if len(p) == 1 else (related(p[0], p[1]), p[1], p[2])
            steps.append(f'<mxswa:GetEntityProperty Attribute="{column}" Entity="[InputEntities(&quot;{entity}&quot;)]" EntityName="{owner}" Value="[{v}]">'
                         f"<mxswa:GetEntityProperty.TargetType>{TEXT.format('')}</mxswa:GetEntityProperty.TargetType></mxswa:GetEntityProperty>")
    steps.append(evaluate("Add", ", ".join(held), variables[0]))
    return ('<Sequence DisplayName="UpdateStep3"><Sequence.Variables>' + "".join(f'<Variable x:TypeArguments="x:Object" Name="{v}" />' for v in variables) + "</Sequence.Variables>"
            f'<Assign x:TypeArguments="mxs:Entity" To="[{temp}]" Value="[New Microsoft.Xrm.Sdk.Entity(&quot;{table}&quot;)]" /><Assign x:TypeArguments="s:Guid" To="[{temp}.Id]" Value="[InputEntities(&quot;primaryEntity&quot;).Id]" />'
            + "".join(steps) + f'<mxswa:SetEntityProperty Attribute="appbase_name" Entity="[{temp}]" EntityName="{table}" Value="[{variables[0]}]"><mxswa:SetEntityProperty.TargetType>{TEXT.format("")}</mxswa:SetEntityProperty.TargetType></mxswa:SetEntityProperty>'
            f'<mxswa:UpdateEntity DisplayName="UpdateStep3" Entity="[{temp}]" EntityName="{table}" /></Sequence>')


def rules(w=None):
    w = w or t.load()[0]
    item, step, visit, case, party = ("appbase_nt" + k for k in ("item", "step", "visit", "case", "party"))
    always = lambda table: [("NotNull", "createdon", table)]
    l.rule(w, "Name Test - Name an item", item, "appbase_request,appbase_linenumber", always(item), join(item, ("request", "appbase_ntrequest", "appbase_name"), " line ", ("appbase_linenumber",)))
    l.rule(w, "Name Test - Name a step", step, "appbase_item,appbase_discipline", always(step), join(step, ("item", item, "appbase_name"), ", ", ("appbase_discipline",)))
    l.rule(w, "Name Test - Name a visit", visit, "appbase_kind,appbase_visitdate", always(visit), join(visit, ("appbase_kind",), ", ", ("appbase_visitdate",)))
    l.RELATED = related("case", case)
    watch = "appbase_name,appbase_caption,appbase_limiteddate"
    l.rule(w, "Name Test - Show the case number", case, watch, [("NotNull", "appbase_limiteddate", case), ("NotEqual", "appbase_name", case, "appbase_casenumber")], l.copy(case, "appbase_casenumber", "appbase_name"))
    l.rule(w, "Name Test - Show the case caption", case, watch, [("Null", "appbase_limiteddate", case), ("NotEqual", "appbase_name", case, "appbase_caption")], l.copy(case, "appbase_caption", "appbase_name"))
    watch = "appbase_case,appbase_person,appbase_role"
    l.rule(w, "Name Test - Show the party name", party, watch, [("NotNull", "createdon", party), ("Null", "appbase_limiteddate", case)], join(party, ("person", "contact", "fullname"), ", ", ("appbase_role",)))
    l.rule(w, "Name Test - Show the party number", party, watch, [("NotNull", "createdon", party), ("NotNull", "appbase_limiteddate", case)], join(party, ("appbase_role",), " ", ("appbase_partynumber",)))
    for r in w.a.all("workflows?$select=workflowid&$filter=startswith(name,'Name Test -') and type eq 1"):  # a rule isn't in a solution until it's added
        s.add_to_solution(w.a, r["workflowid"], 29)


def number_the_name(w, table, pattern, label):
    """Turn a text name column into one that numbers itself, and give it a new label."""
    path = f"EntityDefinitions(LogicalName='{table}')/Attributes(LogicalName='appbase_name')"
    md = w.a.get(path + "/Microsoft.Dynamics.CRM.StringAttributeMetadata")
    md = {k: v for k, v in md.items() if not k.startswith("@odata.context")}
    md.update({"@odata.type": "Microsoft.Dynamics.CRM.StringAttributeMetadata", "AutoNumberFormat": pattern, "DisplayName": s.label(label), "RequiredLevel": s.required_level(False)})
    code, m = tried(w.a.call, "PUT", path, md, {"MSCRM.MergeLabels": "true"})
    say(f"  {table} numbers itself:", "done" if code == 200 else f"{code} {m}")


def setup():
    w = t.World()
    a = w.a
    publisher = w.one("publishers", "publisherid", "uniquename eq 'accesstest'")
    if not w.one("solutions", "solutionid", f"uniquename eq '{t.SOLUTION}'"):
        w.raw("POST", "solutions", {"uniquename": t.SOLUTION, "friendlyname": t.SOLUTION, "version": "1.0.0.0", "publisherid@odata.bind": f"/publishers({publisher})"})
    for k, title in t.TABLES.items():
        s.table(a, name(k), "NT " + title, "NT " + title + "s", audit=False)
    for child, column, target in (("item", "Request", "appbase_ntrequest"), ("plain", "Request", "appbase_ntrequest"), ("step", "Item", "appbase_ntitem"),
                                  ("party", "Case", "appbase_ntcase"), ("party", "Person", "contact")):
        s.lookup(a, name(child), "appbase_" + column, "NT " + column, target)
    for k in ("item", "plain"):
        s.column(a, name(k), s.whole("appbase_LineNumber", "Line Number"))
    s.column(a, name("step"), s.text("appbase_Discipline", "Discipline"))
    s.column(a, name("visit"), s.date("appbase_VisitDate", "Visit Date"))
    s.column(a, name("visit"), {"@odata.type": "Microsoft.Dynamics.CRM.PicklistAttributeMetadata", "SchemaName": "appbase_Kind", "DisplayName": s.label("Kind"),
                                "OptionSet": {"@odata.type": "Microsoft.Dynamics.CRM.OptionSetMetadata", "IsGlobal": False, "OptionSetType": "Picklist",
                                              "Options": [{"Value": 1, "Label": s.label("First visit")}, {"Value": 2, "Label": s.label("Follow up")}]}})
    s.column(a, name("case"), s.text("appbase_Caption", "Caption"))
    s.column(a, name("case"), s.date("appbase_LimitedDate", "Limited Date"))
    s.column(a, name("case"), {**s.text("appbase_CaseNumber", "Case Number", 100), "AutoNumberFormat": "TEMP CN-{SEQNUM:5}"})
    s.column(a, name("party"), s.text("appbase_Role", "Role"))
    s.column(a, name("party"), {**s.text("appbase_PartyNumber", "Party Number", 100), "AutoNumberFormat": "{SEQNUM:4}"})
    a.publish_all()
    w, ana, ben = t.load()
    say("a request named before the change:", new(w, "request", name="TEMP typed before"))
    number_the_name(w, "appbase_ntrequest", "TEMP RQ-{SEQNUM:5}", "Request Number")
    rid = s.role(a, ROLE)
    s.set_privileges(a, rid, {name(k): {r: s.USER for r in ("Create", "Read", "Write", "Append", "AppendTo", "Share")} for k in t.TABLES})
    a.publish_all()
    for p in (ana, ben):
        p.office(w.office("Office A"))
        p.roles(["Basic User", t.STAFF, LEGAL, ROLE])
    rules(w)
    say("ready")


# Tests

def shown(w, person, kind, rid, *columns):
    r = read(w, person, kind, rid, "appbase_name", *columns)
    return r["appbase_name"] if isinstance(r, dict) else r


def create(w, table, by, name=None, links=None, **columns):
    """A record with no name unless one is given, and the name that came back with it."""
    body = {"appbase_" + k: v for k, v in columns.items()}
    if name:
        body["appbase_name"] = name
    for c, (k, rid) in (links or {}).items():
        body[f"appbase_{c}@odata.bind"] = f"/{w.sets[k]}({rid})"
    code, r = by.call("POST", w.sets[table], body, {"Prefer": "return=representation"})
    if code != 200:
        raise SystemExit(f"Couldn't make a {table}: {code} {r}")
    return r[f"{t.T}{table}id"], r["appbase_name"]


def change(w, person, kind, rid, **columns):
    return person.call("PATCH", f"{w.sets[kind]}({rid})", {"appbase_" + k: v for k, v in columns.items()}, {"If-Match": "*"})


def numbers():
    w, ana, ben = t.load()
    say("\nA name column that numbers itself")
    first, n = create(w, "request", ana)
    expect("A new request gets a number for a name", re.fullmatch(r"TEMP RQ-\d{5,}", n), n)
    before = w.a.get(f"{w.sets['request']}?$select=appbase_name&$filter=appbase_name eq 'TEMP typed before'")["value"]
    if before:  # setup makes it once, and cleanup deletes it
        expect("A request made before the change keeps its typed name", True, before[0]["appbase_name"])
    _, kept = create(w, "request", ana, name="TEMP 2019-0044")
    expect("An old number that's given is kept", kept == "TEMP 2019-0044", kept)
    with ThreadPoolExecutor(8) as p:
        many = [x[1] for x in p.map(lambda _: create(w, "request", ana), range(40))]
    expect("Forty made at once all differ", len(set(many)) == 40, len(set(many)))
    md = w.a.get("EntityDefinitions(LogicalName='appbase_ntrequest')/Attributes(LogicalName='appbase_name')/Microsoft.Dynamics.CRM.StringAttributeMetadata?$select=DisplayName,AutoNumberFormat")
    got = md["DisplayName"]["UserLocalizedLabel"]["Label"]
    expect("The label changed on a table that was already saved", got == "Request Number", got)
    mine, _ = create(w, "plain", ana, name="TEMP plain", links={"Request": ("request", first)})
    r = read(w, ana, "plain", mine, "_appbase_request_value")
    expect("A lookup shows the number", r["_appbase_request_value" + SHOWN] == n, r["_appbase_request_value" + SHOWN])
    code, m = change(w, ana, "request", first, name="TEMP typed over")
    expect("Someone can still type over it", code == 200 and shown(w, ana, "request", first) == "TEMP typed over", code)


def parts():
    w, ana, ben = t.load()
    say("\nA name built from a parent's number")
    request, n = create(w, "request", ana)
    item, got = create(w, "item", ana, links={"Request": ("request", request)}, linenumber=3)
    say(f"    the name that came back with the new item: {got}")
    expect("An item has its request's number and its line", shown(w, ana, "item", item) == f"{n} line 3", shown(w, ana, "item", item))
    big, _ = create(w, "item", ana, links={"Request": ("request", request)}, linenumber=1042)
    expect("A line over a thousand gets a comma", shown(w, ana, "item", big) == f"{n} line 1,042", shown(w, ana, "item", big))
    step, _ = create(w, "step", ana, links={"Item": ("item", item)}, discipline="Fire")
    expect("A step two levels down uses its parent's name", shown(w, ana, "step", step) == f"{n} line 3, Fire", shown(w, ana, "step", step))
    change(w, ana, "item", item, linenumber=4)
    expect("The name follows a change to the line", shown(w, ana, "item", item) == f"{n} line 4", shown(w, ana, "item", item))
    expect("The step keeps the old name", shown(w, ana, "step", step) == f"{n} line 3, Fire", shown(w, ana, "step", step))
    change(w, ana, "step", step, discipline="Fire")
    expect("Saving the step again brings it up to date", shown(w, ana, "step", step) == f"{n} line 4, Fire", shown(w, ana, "step", step))
    change(w, ana, "item", item, name="TEMP typed over")
    expect("Someone can type over a built name", shown(w, ana, "item", item) == "TEMP typed over", shown(w, ana, "item", item))
    loose, _ = create(w, "item", ana, linenumber=5)
    expect("An item with no request still saves", True, repr(shown(w, ana, "item", loose)))
    say("\nA name built from a choice and a date")
    visit, _ = create(w, "visit", ana, kind=2, visitdate="2027-03-09")
    got = shown(w, ana, "visit", visit)
    expect("It shows the choice's words", str(got).startswith("Follow up, "), got)
    expect("It shows the right day, with no time", "9" in str(got) and ":" not in str(got), got)
    empty, _ = create(w, "visit", ana, kind=1)
    expect("A visit with no date still saves", True, repr(shown(w, ana, "visit", empty)))


def limited():
    w, ana, ben = t.load()
    say("\nA case that's limited")
    person = w.raw("POST", "contacts", {"firstname": "Jordan", "lastname": "TEMP Lee", "ownerid@odata.bind": t.bind(ana.principal)}, {"Prefer": "return=representation"})["contactid"]
    case, _ = create(w, "case", ana, caption="TEMP Lee v. Ortiz")
    expect("A new case shows its caption", shown(w, ana, "case", case) == "TEMP Lee v. Ortiz", shown(w, ana, "case", case))
    number = read(w, ana, "case", case, "appbase_casenumber")["appbase_casenumber"]
    party, _ = create(w, "party", ana, links={"Case": ("case", case), "Person": ("contact", person)}, role="Petitioner")
    expect("A party shows the name and the role", shown(w, ana, "party", party) == "Jordan TEMP Lee, Petitioner", shown(w, ana, "party", party))
    change(w, ana, "case", case, limiteddate="2027-01-01")
    expect("A limited case shows its number", shown(w, ana, "case", case) == number, shown(w, ana, "case", case))
    change(w, ana, "case", case, name="TEMP Lee v. Ortiz")
    expect("Typing the caption back doesn't stick", shown(w, ana, "case", case) == number, shown(w, ana, "case", case))
    expect("The party still shows the name until it's saved", "Jordan" in str(shown(w, ana, "party", party)), shown(w, ana, "party", party))
    change(w, ana, "party", party, role="Petitioner")
    got = shown(w, ana, "party", party)
    expect("Saving the party takes the name off", re.fullmatch(r"Petitioner \d+", str(got)), got)
    late, _ = create(w, "party", ana, links={"Case": ("case", case), "Person": ("contact", person)}, role="Witness")
    expect("A party added later never shows the name", re.fullmatch(r"Witness \d+", str(shown(w, ana, "party", late))), shown(w, ana, "party", late))
    change(w, ana, "case", case, limiteddate=None)
    expect("The caption comes back when the limit ends", shown(w, ana, "case", case) == "TEMP Lee v. Ortiz", shown(w, ana, "case", case))


def speed():
    w, ana, ben = t.load()
    request, _ = create(w, "request", ana)
    took = {"plain": [], "item": []}
    for i in range(40):  # take turns, so a slow moment hits both
        for k in took:
            start = time.time()
            create(w, k, ana, name="TEMP", links={"Request": ("request", request)}, linenumber=i)
            took[k].append(time.time() - start)
    middle = {k: sorted(v)[len(v) // 2] * 1000 for k, v in took.items()}
    say(f"\nThe middle of 40 saves: {middle['plain']:.0f} ms without a rule, {middle['item']:.0f} ms with one")


def cleanup():
    w = t.World()
    w.sets = {k: w.a.get(f"EntityDefinitions(LogicalName='{t.T + k}')?$select=EntitySetName")["EntitySetName"] for k in t.TABLES}
    gone = 0
    for k in ("step", "item", "plain", "visit", "party", "case", "request"):  # only these tests use the tables, so every row goes
        rows = w.a.all(f"{w.sets[k]}?$select={t.T}{k}id")
        with ThreadPoolExecutor(8) as p:
            list(p.map(lambda r: w.a.delete(f"{w.sets[k]}({r[f'{t.T}{k}id']})"), rows))
        gone += len(rows)
    for r in w.a.all("contacts?$select=contactid&$filter=lastname eq 'TEMP Lee' and firstname eq 'Jordan'"):
        w.a.delete(f"contacts({r['contactid']})")
        gone += 1
    say(f"deleted {gone} records")


if __name__ == "__main__":
    group = {f.__name__: f for f in (setup, rules, numbers, parts, limited, speed, cleanup)}
    if len(sys.argv) != 2 or sys.argv[1] not in group:
        raise SystemExit(__doc__)
    start = time.time()
    group[sys.argv[1]]()
    if t.results:
        say(f"\n{sum(t.results)} of {len(t.results)} as expected, in {time.time() - start:.0f} seconds")
