"""Try the parts of the Legal Matters design that depend on how Dataverse behaves, on made-up tables.

    python .scripts/dataverse/legal_test.py setup       make the tables, the rule and the roles
    python .scripts/dataverse/legal_test.py conflict    does a conflict check find what an attorney can't see, and keep it from them?
    python .scripts/dataverse/legal_test.py names       what does a lookup to a matter give away?
    python .scripts/dataverse/legal_test.py payment     can a payment be stopped until the release is signed?
    python .scripts/dataverse/legal_test.py drafts      can a review be matched to the latest draft?
    python .scripts/dataverse/legal_test.py notes       who reads a note on a matter's timeline?
    python .scripts/dataverse/legal_test.py cleanup     delete the records the tests made

docs/proposals/legal-matters-test.md has the results. It runs in the environment that access_test.py made, with the same two
people, so run that one's setup first. The test groups don't change anything they share, so they can run at the same time.
"""
import sys
import time

import access_test as t
import schema as s
from access_test import checks, say, settle, share, tried

t.SOLUTION, t.T = "appbase_legaltest", "appbase_lt"
t.TABLES = {"matter": "Matter", "party": "Party", "check": "Check", "checkunder": "Check Under", "settlement": "Settlement",
            "payment": "Payment", "draft": "Draft", "review": "Review", "hours": "Hours"}
ROLE, PROFILE, NUMBER = "Legal Test - Staff", "Legal Test - Payment Status", "Legal Test - Matter Number"
name = lambda k: "appbase_Lt" + k.title()


def new(w, kind, by=None, owner=None, links=None, **columns):
    """A record. links are {column: (kind, id)}; columns are named without the prefix."""
    body = {"appbase_" + k: v for k, v in columns.items()}
    body.setdefault("appbase_name", f"TEMP {kind}")
    if owner:
        body["ownerid@odata.bind"] = t.bind(owner)
    for c, (k, rid) in (links or {}).items():
        body[f"appbase_{c}@odata.bind"] = f"/{w.sets[k]}({rid})"
    h = {"Prefer": "return=representation"}
    code, r = by.call("POST", w.sets[kind], body, h) if by else tried(w.raw, "POST", w.sets[kind], body, h)
    if code != 200:
        raise SystemExit(f"Couldn't make a {kind}: {code} {r}")
    return r[f"{t.T}{kind}id"]


def read(w, person, kind, rid, *columns):
    """The columns a person gets back, with the display names of lookups. Or the status and message."""
    code, r = person.call("GET", f"{w.sets[kind]}({rid})?$select={','.join(columns)}", None, {"Prefer": 'odata.include-annotations="*"'})
    return r if code == 200 else (code, r)


def fetch(w, person, kind, xml):
    path = f"{w.sets[kind]}?fetchXml={xml}"
    code, r = person.call("GET", path) if person else tried(w.raw, "GET", path)
    return r["value"] if code == 200 else (code, r)


def expect(label, good, got=""):
    t.results.append(bool(good))
    say(f"  {'as expected' if good else 'DIFFERENT  '}  {label}{': ' + str(got)[:300] if got != '' else ''}")


# Setup

SDK = "Version=9.0.0.0, Culture=neutral, PublicKeyToken=31bf3856ad364e35"
MATTER, PAYMENT, SETTLEMENT, DRAFT = "appbase_ltmatter", "appbase_ltpayment", "appbase_ltsettlement", "appbase_ltdraft"
RELATED = "related_appbase_settlement#appbase_ltsettlement"


def activity(kind, arguments="", properties="", name=None, key=""):
    return (f'<mxswa:ActivityReference {key}AssemblyQualifiedName="Microsoft.Crm.Workflow.Activities.{kind}, Microsoft.Crm.Workflow, {SDK}" DisplayName="{name or kind}">'
            + (f"<mxswa:ActivityReference.Arguments>{arguments}</mxswa:ActivityReference.Arguments>" if arguments else "")
            + (f"<mxswa:ActivityReference.Properties>{properties}</mxswa:ActivityReference.Properties>" if properties else "") + "</mxswa:ActivityReference>")


def rule_xaml(conditions, then):
    """A classic real-time workflow: if every condition is true, do one thing. Conditions are (operator, column, table) or
    (operator, column, table, column to compare with on the same record). A table other than the first condition's is the
    payment's settlement."""
    null_type = '<InArgument x:TypeArguments="s:Type"><mxswa:ReferenceLiteral x:TypeArguments="s:Type"><x:Null /></mxswa:ReferenceLiteral></InArgument>'
    primary = conditions[0][2]
    variables, steps, n, last = ['<Variable x:TypeArguments="x:Boolean" Default="False" Name="ConditionBranchStep2_condition" />'], [], 0, None

    def get(column, table):
        nonlocal n
        n += 1
        variables.append(f'<Variable x:TypeArguments="x:Object" Name="ConditionBranchStep2_{n}" />')
        entity = "primaryEntity" if table == primary else RELATED
        steps.append(f'<mxswa:GetEntityProperty Attribute="{column}" Entity="[InputEntities(&quot;{entity}&quot;)]" EntityName="{table}" Value="[ConditionBranchStep2_{n}]">'
                     f"<mxswa:GetEntityProperty.TargetType>{null_type}</mxswa:GetEntityProperty.TargetType></mxswa:GetEntityProperty>")
        return f"ConditionBranchStep2_{n}"

    def flag():
        nonlocal n
        n += 1
        variables.append(f'<Variable x:TypeArguments="x:Boolean" Default="False" Name="ConditionBranchStep2_{n}" />')
        return f"ConditionBranchStep2_{n}"

    for operator, column, table, *other in conditions:
        operand = get(column, table)
        parameters = f'<InArgument x:TypeArguments="s:Object[]" x:Key="Parameters">[New Object() {{ {get(other[0], table)} }}]</InArgument>' if other else '<x:Null x:Key="Parameters" />'
        result = flag()
        steps.append(activity("EvaluateCondition", f'<InArgument x:TypeArguments="mxsq:ConditionOperator" x:Key="ConditionOperator">{operator}</InArgument>{parameters}'
                              f'<InArgument x:TypeArguments="x:Object" x:Key="Operand">[{operand}]</InArgument><OutArgument x:TypeArguments="x:Boolean" x:Key="Result">[{result}]</OutArgument>'))
        if last:
            both = flag()
            steps.append(activity("EvaluateLogicalCondition", f'<InArgument x:TypeArguments="mxsq:LogicalOperator" x:Key="LogicalOperator">And</InArgument><InArgument x:TypeArguments="x:Boolean" x:Key="LeftOperand">[{last}]</InArgument>'
                                  f'<InArgument x:TypeArguments="x:Boolean" x:Key="RightOperand">[{result}]</InArgument><OutArgument x:TypeArguments="x:Boolean" x:Key="Result">[{both}]</OutArgument>'))
            result = both
        last = result
    listed = lambda v, a: f'<sco:Collection x:TypeArguments="Variable" x:Key="Variables">{v}</sco:Collection><sco:Collection x:TypeArguments="Activity" x:Key="Activities">{a}</sco:Collection>'
    steps.append(activity("ConditionBranch", f'<InArgument x:TypeArguments="x:Boolean" x:Key="Condition">[{last}]</InArgument>',
                          activity("Composite", "", listed("", then), "ConditionBranchStep2", 'x:Key="Then" ') + '<x:Null x:Key="Else" />', "ConditionBranchStep2"))
    body = activity("ConditionSequence", '<InArgument x:TypeArguments="x:Boolean" x:Key="Wait">False</InArgument>',
                    listed("".join(variables), "".join(steps)) + '<x:Boolean x:Key="ContainsElseBranch">False</x:Boolean>', "ConditionStep1")
    name = "XrmWorkflow00000000000000000000000000000000"
    clr = lambda prefix, space, assembly, version=SDK: f'xmlns:{prefix}="clr-namespace:{space};assembly={assembly}, {version}"'
    net = lambda key: f"Version=4.0.0.0, Culture=neutral, PublicKeyToken={key}"
    spaces = " ".join([clr("mva", "Microsoft.VisualBasic.Activities", "System.Activities", net("31bf3856ad364e35")), clr("mxs", "Microsoft.Xrm.Sdk", "Microsoft.Xrm.Sdk"),
                       clr("mxsq", "Microsoft.Xrm.Sdk.Query", "Microsoft.Xrm.Sdk"), clr("mxswa", "Microsoft.Xrm.Sdk.Workflow.Activities", "Microsoft.Xrm.Sdk.Workflow"),
                       clr("s", "System", "mscorlib", net("b77a5c561934e089")), clr("scg", "System.Collections.Generic", "mscorlib", net("b77a5c561934e089")),
                       clr("sco", "System.Collections.ObjectModel", "mscorlib", net("b77a5c561934e089"))])
    both = ("InputEntities", "CreatedEntities")
    return (f'<Activity x:Class="{name}" xmlns="http://schemas.microsoft.com/netfx/2009/xaml/activities" {spaces} xmlns:this="clr-namespace:" xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"><x:Members>'
            + "".join(f'<x:Property Name="{e}" Type="InArgument(scg:IDictionary(x:String, mxs:Entity))" />' for e in both) + "</x:Members>"
            + "".join(f'<this:{name}.{e}><InArgument x:TypeArguments="scg:IDictionary(x:String, mxs:Entity)" /></this:{name}.{e}>' for e in both)
            + f"<mva:VisualBasic.Settings>Assembly references and imported namespaces for internal implementation</mva:VisualBasic.Settings><mxswa:Workflow>{body}</mxswa:Workflow></Activity>")


def stop(message):
    return ('<TerminateWorkflow DisplayName="StopWorkflowStep3" Exception="[New Microsoft.Xrm.Sdk.InvalidPluginExecutionException(Microsoft.Xrm.Sdk.OperationStatus.Canceled)]" '
            f'Reason="{message}" />')


def copy(table, source, target):
    """Set one column of the record to another."""
    temp, null_type = "CreatedEntities(&quot;primaryEntity#Temp&quot;)", '<InArgument x:TypeArguments="s:Type"><mxswa:ReferenceLiteral x:TypeArguments="s:Type"><x:Null /></mxswa:ReferenceLiteral></InArgument>'
    return (f'<Sequence DisplayName="UpdateStep3"><Sequence.Variables><Variable x:TypeArguments="x:Object" Name="UpdateStep3_1" /></Sequence.Variables>'
            f'<Assign x:TypeArguments="mxs:Entity" To="[{temp}]" Value="[New Microsoft.Xrm.Sdk.Entity(&quot;{table}&quot;)]" /><Assign x:TypeArguments="s:Guid" To="[{temp}.Id]" Value="[InputEntities(&quot;primaryEntity&quot;).Id]" />'
            f'<mxswa:GetEntityProperty Attribute="{source}" Entity="[InputEntities(&quot;primaryEntity&quot;)]" EntityName="{table}" Value="[UpdateStep3_1]"><mxswa:GetEntityProperty.TargetType>{null_type}</mxswa:GetEntityProperty.TargetType></mxswa:GetEntityProperty>'
            f'<mxswa:SetEntityProperty Attribute="{target}" Entity="[{temp}]" EntityName="{table}" Value="[UpdateStep3_1]"><mxswa:SetEntityProperty.TargetType>{null_type}</mxswa:SetEntityProperty.TargetType></mxswa:SetEntityProperty>'
            f'<mxswa:UpdateEntity DisplayName="UpdateStep3" Entity="[{temp}]" EntityName="{table}" /></Sequence>')


def rule(w, name, table, columns, conditions, then, on_create=True):
    """Make a rule and turn it on. It runs as its owner, so it can read a settlement that the person saving a payment can't."""
    for r in w.a.get(f"workflows?$select=workflowid&$filter=startswith(name,'{name}') and type eq 1")["value"]:
        tried(w.raw, "PATCH", f"workflows({r['workflowid']})", {"statecode": 0, "statuscode": 1})
        w.raw("DELETE", f"workflows({r['workflowid']})")
    code, r = tried(w.raw, "POST", "workflows", {"name": name, "category": 0, "type": 1, "mode": 1, "primaryentity": table, "scope": 4, "runas": 0, "ondemand": False, "subprocess": False,
                    "triggeroncreate": on_create, "triggeronupdateattributelist": columns, "createstage": 40, "updatestage": 40, "languagecode": 1033, "xaml": rule_xaml(conditions, then)}, {"Prefer": "return=representation"})
    if code == 200:
        code, r = tried(w.raw, "PATCH", f"workflows({r['workflowid']})", {"statecode": 1, "statuscode": 2})
    say(f"  {name}:", "on" if code == 200 else f"{code} {r}")


def rules(w):
    rule(w, "Legal Test - Stop a payment without a release", PAYMENT, "appbase_readydate,appbase_settlement",
         [("NotNull", "appbase_readydate", PAYMENT), ("NotNull", "appbase_settlement", PAYMENT), ("Null", "appbase_releasedate", SETTLEMENT), ("Null", "appbase_courtorderdate", SETTLEMENT)],
         stop("The release has to be signed before a payment is ready."))
    rule(w, "Legal Test - Keep a signed release", SETTLEMENT, "appbase_releasedate", [("Null", "appbase_releasedate", SETTLEMENT)], stop("A release date can be corrected, and not emptied."), on_create=False)
    rule(w, "Legal Test - Keep the settlement", PAYMENT, "appbase_settlement", [("Null", "appbase_settlement", PAYMENT)], stop("A payment stays with its settlement."), on_create=False)
    rule(w, "Legal Test - Lock a final draft", DRAFT, "appbase_file,appbase_version", [("NotNull", "appbase_finaldate", DRAFT)], stop("The final draft is locked."), on_create=False)
    rule(w, "Legal Test - Keep the number as the name", MATTER, "appbase_name", [("NotEqual", "appbase_name", MATTER, "appbase_matternumber")], copy(MATTER, "appbase_matternumber", "appbase_name"))


def formula(a, table, body, text):
    """A Power Fx formula column. It's worked out each time someone reads it."""
    code, m = tried(s.column, a, table, {**body, "SourceType": 3, "FormulaDefinition": text})
    say(f"  formula {body['SchemaName']}:", "made" if code == 200 else f"{code} {m}")


def setup():
    w = t.World()
    a = w.a
    publisher = w.one("publishers", "publisherid", "uniquename eq 'accesstest'")
    if not w.one("solutions", "solutionid", f"uniquename eq '{t.SOLUTION}'"):
        w.raw("POST", "solutions", {"uniquename": t.SOLUTION, "friendlyname": t.SOLUTION, "version": "1.0.0.0", "publisherid@odata.bind": f"/publishers({publisher})"})
    for k, title in t.TABLES.items():
        s.table(a, name(k), "LT " + title, "LT " + title + "s", activities=k == "matter", notes=k == "matter", audit=False)
    for child, column, parent in (("party", "Matter", "matter"), ("check", "Matter", "matter"), ("checkunder", "Matter", "matter"), ("settlement", "Matter", "matter"),
                                  ("payment", "Settlement", "settlement"), ("draft", "Matter", "matter"), ("review", "Draft", "draft"),
                                  ("hours", "Matter", "matter"), ("hours", "HiddenMatter", "matter")):
        s.lookup(a, name(child), "appbase_" + column, "LT " + column, t.T + parent, secure=column == "HiddenMatter")
    for k in ("party", "checkunder", "settlement", "draft"):
        s.cascade_sharing(a, f"{t.T}{k}_Matter")
    s.column(a, name("matter"), s.text("appbase_Title", "Title"))
    s.column(a, name("matter"), s.secured({**s.text("appbase_MatterNumber", "Matter Number", 100), "AutoNumberFormat": "TEMP LM-{SEQNUM:5}"}))
    s.column(a, name("settlement"), s.date("appbase_CourtOrderDate", "Court Order Date"))
    s.column(a, name("draft"), s.date("appbase_FinalDate", "Final Date"))
    for c in ("PartyName", "OtherNames"):
        s.column(a, name("party"), s.text("appbase_" + c, c))
    s.column(a, name("settlement"), s.date("appbase_ReleaseDate", "Release Date"))
    s.column(a, name("payment"), s.date("appbase_ReadyDate", "Ready Date"))
    s.column(a, name("payment"), s.secured(s.date("appbase_ClearedDate", "Cleared Date")))
    for k, c in (("draft", "Version"), ("review", "ReviewedVersion"), ("review", "ReviewedFile"), ("review", "Answer")):
        s.column(a, name(k), s.text("appbase_" + c, c))
    s.column(a, name("draft"), {"@odata.type": "Microsoft.Dynamics.CRM.FileAttributeMetadata", "SchemaName": "appbase_File", "DisplayName": s.label("File"), "MaxSizeInKB": 1024})
    yes = {"@odata.type": "Microsoft.Dynamics.CRM.StringAttributeMetadata", "MaxLength": 100, "FormatName": {"Value": "Text"}}
    formula(a, name("review"), {**yes, "SchemaName": "appbase_Standing", "DisplayName": s.label("Standing")},
            'If(ReviewedVersion = \'LT Draft\'.Version, "Current", "An older draft")')
    formula(a, name("hours"), {**yes, "SchemaName": "appbase_CopiedTitle", "DisplayName": s.label("Copied Title")}, "'LT Matter'.Title")
    formula(a, name("payment"), {**yes, "SchemaName": "appbase_CopiedCleared", "DisplayName": s.label("Copied Cleared")}, 'If(IsBlank(\'Cleared Date\'), "Not cleared", "Cleared")')
    a.publish_all()

    rid = s.role(a, ROLE)
    s.set_privileges(a, rid, {name(k): {r: s.USER for r in ("Create", "Read", "Write", "Append", "AppendTo", "Share")} for k in t.TABLES})
    s.security_profile(a, PROFILE, "Can fill in a payment's Cleared Date", [(name("payment"), "appbase_ClearedDate")])
    # An automatic number that's secured stops anyone from creating a row unless their profile lets them set it.
    numbers = s.security_profile(a, NUMBER, "Can set a matter's number when it's created, and never change it", [(name("matter"), "appbase_MatterNumber")])
    for p in a.get(f"fieldpermissions?$select=fieldpermissionid,canupdate&$filter=_fieldsecurityprofileid_value eq {numbers}")["value"]:
        if p["canupdate"]:
            w.raw("PATCH", f"fieldpermissions({p['fieldpermissionid']})", {"canupdate": 0})
    a.publish_all()
    w, ana, ben = t.load()
    for p in (ana, ben):
        p.office(w.office("Office A"))
        p.roles(["Basic User", t.STAFF, ROLE])
        tried(w.raw, "POST", f"fieldsecurityprofiles({numbers})/systemuserprofiles_association/$ref", {"@odata.id": f"{w.a.url}api/data/v9.2/systemusers({p.id})"})
    rules(w)
    say("ready")


# Tests

def conflict():
    w, ana, ben = t.load()
    tag = f"Z{int(time.time())}"
    theirs = new(w, "matter", by=ben, title="Delgado sues the transit office")
    party = new(w, "party", by=ben, links={"Matter": ("matter", theirs)}, partyname=f"José Delgado {tag}", othernames=f"Joey Delgado {tag}; Delgado Freight {tag}")
    hers = new(w, "matter", by=ana, title="Advice on a lease")
    checks("Ana's own way of searching", [("Ana opens Ben's matter", lambda: ana.sees("matter", theirs), "no"), ("Ana opens the person in it", lambda: ana.sees("party", party), "no"),
                                          ("Ben opens the person in it", lambda: ben.sees("party", party), "yes")])
    where = f"<filter><condition attribute='appbase_partyname' operator='like' value='%{tag}%'/></filter>"
    listed = fetch(w, ana, "party", f"<fetch><entity name='appbase_ltparty'><attribute name='appbase_partyname'/>{where}</entity></fetch>")
    expect("A search by name finds nothing for Ana, with no error", listed == [], listed)
    count = fetch(w, ana, "party", f"<fetch aggregate='true'><entity name='appbase_ltparty'><attribute name='appbase_ltpartyid' alias='n' aggregate='count'/>{where}</entity></fetch>")
    expect("A count gives Ana zero", count == [] or count[0]["n"] == 0, count)
    linked = fetch(w, ana, "matter", f"<fetch><entity name='appbase_ltmatter'><attribute name='appbase_name'/><link-entity name='appbase_ltparty' from='appbase_matter' to='appbase_ltmatterid'>{where}</link-entity></entity></fetch>")
    expect("A search through the matter gives Ana nothing", linked == [], linked)

    say("\nWhat the administrator's search finds, standing in for a flow")
    for label, column, text, want in (("the same spelling", "partyname", "José Delgado", True), ("small letters", "partyname", "josé delgado", True), ("no accent", "partyname", "Jose Delgado", True),
                                      ("last name first", "partyname", "Delgado, José", False), ("one letter wrong", "partyname", "José Delgardo", False),
                                      ("a former name, in Party Name", "partyname", "Joey Delgado", False), ("a former name, in Other Names", "othernames", "Joey Delgado", True)):
        hit = w.raw("GET", f"{w.sets['party']}?$select=appbase_partyname&$filter=contains(appbase_{column},'{text}') and contains(appbase_partyname,'{tag}')")["value"]
        expect(f"{label}, {text}", bool(hit) == want, "found" if hit else "not found")
    words = [x for x in "Delgado, José".replace(",", " ").split()]
    flt = " and ".join(f"contains(appbase_partyname,'{x}')" for x in words + [tag])
    expect("last name first, searched one word at a time", w.raw("GET", f"{w.sets['party']}?$select=appbase_partyname&$filter={flt}")["value"], "found")

    chief = w.team("Queue Team")
    # The chief's team needs the role before it can own a check.
    office = w.a.get(f"teams({chief[1]})?$select=_businessunitid_value")["_businessunitid_value"]
    rid = w.one("roles", "roleid", f"name eq '{ROLE}' and _businessunitid_value eq {office}")
    tried(w.raw, "POST", f"teams({chief[1]})/teamroles_association/$ref", {"@odata.id": f"{w.a.url}api/data/v9.2/roles({rid})"})
    end = time.time() + 90
    while True:
        try:
            plain = new(w, "check", owner=chief, links={"Matter": ("matter", hers)}, name="TEMP matched Ben's matter")
            break
        except SystemExit:
            if time.time() > end:
                raise
            time.sleep(6)
    under = new(w, "checkunder", owner=chief, links={"Matter": ("matter", hers)}, name="TEMP matched Ben's matter")
    checks("The result, on Ana's own matter, owned by the chief lawyer's team", [
        ("Ana opens a check that doesn't follow the matter's sharing", lambda: ana.sees("check", plain), "no"),
        ("Ana opens a check that does", lambda: ana.sees("checkunder", under), "yes")])


def names():
    w, ana, ben = t.load()
    called = lambda rid: w.a.get(f"{w.sets['matter']}({rid})?$select=appbase_name")["appbase_name"]
    matter = new(w, "matter", by=ana, name=None, title="Whistleblower complaint")
    expect("A matter saved without a name gets its number", "LM-" in str(called(matter)), called(matter))
    matter = new(w, "matter", by=ana, name="TEMP Jones the whistleblower", title="Whistleblower complaint")
    number = called(matter)
    expect("So does one saved with a name", "LM-" in number and "Jones" not in number, number)
    hours = new(w, "hours", by=ana, links={"Matter": ("matter", matter)})
    w.raw("PATCH", f"{w.sets['hours']}({hours})", {"appbase_HiddenMatter@odata.bind": f"/{w.sets['matter']}({matter})"})
    share(w, "hours", hours, ben.principal)
    checks("Ben can read the hours, and not the matter", [("Ben opens the hours", lambda: ben.sees("hours", hours), "yes"), ("Ben opens the matter", lambda: ben.sees("matter", matter), "no")])
    got = read(w, ben, "hours", hours, "_appbase_matter_value", "_appbase_hiddenmatter_value", "appbase_copiedtitle")
    F = "@OData.Community.Display.V1.FormattedValue"
    if isinstance(got, tuple):
        got = {**read(w, ben, "hours", hours, "_appbase_matter_value", "_appbase_hiddenmatter_value"), "appbase_copiedtitle": got}
    expect("The plain lookup shows Ben the number", got.get("_appbase_matter_value" + F) == number, got.get("_appbase_matter_value" + F))
    expect("The hidden lookup shows Ben nothing", got.get("_appbase_hiddenmatter_value") is None, got.get("_appbase_hiddenmatter_value"))
    say("  a formula column that copies the title shows Ben:", got.get("appbase_copiedtitle"), "| and Ana:", read(w, ana, "hours", hours, "appbase_copiedtitle"))
    for column in ("appbase_matter", "appbase_hiddenmatter"):
        x = fetch(w, ben, "hours", f"<fetch><entity name='appbase_lthours'><attribute name='appbase_name'/><link-entity name='appbase_ltmatter' from='appbase_ltmatterid' to='{column}' alias='m' link-type='outer'>"
                  f"<attribute name='appbase_title'/></link-entity><filter><condition attribute='appbase_lthoursid' operator='eq' value='{hours}'/></filter></entity></fetch>")
        expect(f"Joining through {column} doesn't give Ben the title", "Whistleblower" not in str(x), x)
    guess = fetch(w, ben, "hours", f"<fetch><entity name='appbase_lthours'><attribute name='appbase_name'/><link-entity name='appbase_ltmatter' from='appbase_ltmatterid' to='appbase_matter'>"
                  f"<filter><condition attribute='appbase_title' operator='like' value='Whistleblower%'/></filter></link-entity><filter><condition attribute='appbase_lthoursid' operator='eq' value='{hours}'/></filter></entity></fetch>")
    expect("Ben can't guess the title by filtering on it", guess == [], guess)

    code, m = ana.call("PATCH", f"{w.sets['matter']}({matter})", {"appbase_name": "TEMP Typed over by Ana"}, {"If-Match": "*"})
    expect("Ana types over the number, and it comes back", called(matter) == number, f"{code}, {called(matter)}")
    code, m = ana.call("PATCH", f"{w.sets['matter']}({matter})", {"appbase_matternumber": "TEMP Jones"}, {"If-Match": "*"})
    expect("Ana can't change the number itself", code == 403, f"{code} {m}")
    md = w.a.get(f"EntityDefinitions(LogicalName='{t.T}matter')/Attributes(LogicalName='appbase_name')?$select=CanBeSecuredForUpdate,CanBeSecuredForCreate,CanBeSecuredForRead")
    say("  the name column can be secured:", {k: v for k, v in md.items() if k.startswith("Can")})

    code, r = ana.call("POST", "tasks", {"subject": "TEMP task", "regardingobjectid_appbase_ltmatter@odata.bind": f"/{w.sets['matter']}({matter})"}, {"Prefer": "return=representation"})
    if code != 200:
        return expect("Ana makes a task about the matter", False, r)
    task = r["activityid"]
    w.raw("POST", "GrantAccess", {"Target": {"@odata.type": "Microsoft.Dynamics.CRM.task", "activityid": task}, "PrincipalAccess": {"Principal": t.who(ben.principal), "AccessMask": "ReadAccess"}})
    def regarding():
        code, r = ben.call("GET", f"tasks({task})?$select=subject,_regardingobjectid_value", None, {"Prefer": 'odata.include-annotations="*"'})
        return r.get("_regardingobjectid_value" + F) if code == 200 else code
    settle(lambda: "yes" if isinstance(regarding(), str) else "no", "yes", 60)
    say("  a task about the matter, shared with Ben, shows him:", regarding())
    md = w.a.get("EntityDefinitions(LogicalName='activitypointer')/Attributes(LogicalName='regardingobjectid')?$select=CanBeSecuredForRead")
    say("  a task's Regarding column can be hidden:", md["CanBeSecuredForRead"])


def payment():
    w, ana, ben = t.load()
    matter = new(w, "matter", by=ben)
    held, signed = (new(w, "settlement", by=ben, links={"Matter": ("matter", matter)}, **c) for c in ({}, {"releasedate": "2026-12-30"}))
    checks("Ana pays bills. The settlements are Ben's.", [("Ana opens the settlement", lambda: ana.sees("settlement", held), "no")])

    def pay(settlement, **c):
        """Made by the administrator and given to Ana, because she can't point a payment at a settlement she can't open."""
        return tried(new, w, "payment", owner=ana.principal, links={"Settlement": ("settlement", settlement)}, **c)

    say("\nThe rule on the server")
    code, waiting = pay(held)
    expect("A payment can be drafted before the release", code == 200, code)
    ready = lambda p, rid: p.call("PATCH", f"{w.sets['payment']}({rid})", {"appbase_readydate": "2026-12-31"}, {"If-Match": "*"})
    code, m = ready(ana, waiting)
    expect("Ana can't mark it ready", code == 400, f"{code} {m}")
    code, m = tried(w.raw, "PATCH", f"{w.sets['payment']}({waiting})", {"appbase_readydate": "2026-12-31"})
    expect("The administrator can't either", code == 400, f"{code} {m}")
    try:
        new(w, "payment", links={"Settlement": ("settlement", held)}, readydate="2026-12-31")
        expect("One can't be made that's ready from the start", False)
    except SystemExit as e:
        expect("One can't be made that's ready from the start", True, e)
    saved = w.a.get(f"{w.sets['payment']}({waiting})?$select=appbase_readydate")["appbase_readydate"]
    expect("Nothing was saved", saved is None, saved)
    code, fine = pay(signed)
    code, m = ready(ana, fine)
    expect("With a signed release, Ana can mark it ready", code == 200, m if code != 200 else "")
    code, m = tried(w.raw, "PATCH", f"{w.sets['payment']}({fine})", {"appbase_Settlement@odata.bind": f"/{w.sets['settlement']}({held})"})
    expect("A ready payment can't be moved to an unsigned settlement", code == 400, f"{code} {m}")
    code, m = tried(w.raw, "PATCH", f"{w.sets['settlement']}({signed})", {"appbase_releasedate": None})
    expect("Nobody can empty the release date", code == 400, f"{code} {m}")
    code, m = tried(w.raw, "PATCH", f"{w.sets['settlement']}({held})", {"appbase_releasedate": "2026-12-31"})
    code, m = ready(ana, waiting)
    expect("Once the release is signed, the first payment goes through", code == 200, m if code != 200 else "")
    ordered = new(w, "settlement", by=ben, links={"Matter": ("matter", matter)}, courtorderdate="2026-12-30")
    code, m = ready(ana, pay(ordered)[1])
    expect("One that a court ordered goes through without a release", code == 200, m if code != 200 else "")
    code, m = ready(ana, tried(new, w, "payment", owner=ana.principal)[1])
    expect("One with no settlement, such as a grant's, goes through", code == 200, m if code != 200 else "")
    sneaky = pay(new(w, "settlement", by=ben, links={"Matter": ("matter", matter)}))[1]
    code, m = ana.call("DELETE", f"{w.sets['payment']}({sneaky})/appbase_Settlement/$ref")
    expect("Ana can't unlink an unsigned settlement to get around the rule", code == 400, f"{code} {m}")

    say("\nThe other way: only a flow can clear a payment")
    code, m = ana.call("PATCH", f"{w.sets['payment']}({waiting})", {"appbase_cleareddate": "2026-12-31"}, {"If-Match": "*"})
    expect("Ana can't fill in Cleared Date", code == 403, f"{code} {m}")
    code, m = tried(w.raw, "PATCH", f"{w.sets['payment']}({waiting})", {"appbase_cleareddate": "2026-12-31"})
    expect("The flow's account can", code == 200, m if code != 200 else "")
    got = read(w, ana, "payment", waiting, "appbase_cleareddate", "appbase_copiedcleared")
    expect("Ana doesn't see it", got.get("appbase_cleareddate") is None)
    say("  a formula column that reads the hidden one shows Ana:", got.get("appbase_copiedcleared"))


def upload(w, rid, content):
    """Put a file in the draft's file column. Returns the ID that the column holds afterward."""
    import urllib.request
    q = urllib.request.Request(f"{w.a.url}api/data/v9.2/{w.sets['draft']}({rid})/appbase_file", method="PATCH", data=content,
                               headers={"Authorization": "Bearer " + w.a.token(), "Content-Type": "application/octet-stream", "x-ms-file-name": "draft.txt"})
    urllib.request.urlopen(q, timeout=60).read()
    r = w.a.get(f"{w.sets['draft']}({rid})?$select=appbase_file,versionnumber,modifiedon")
    return r["appbase_file"], r["versionnumber"]


def drafts():
    w, ana, ben = t.load()
    matter = new(w, "matter", by=ana)
    draft = new(w, "draft", by=ana, links={"Matter": ("matter", matter)}, version="1")
    first, row = upload(w, draft, b"the first draft")
    review = new(w, "review", by=ana, links={"Draft": ("draft", draft)}, reviewedversion="1", reviewedfile=first, answer="Agree")
    share(w, "review", review, ben.principal)
    settle(lambda: ben.sees("review", review), "yes")
    standing = lambda p: (lambda r: r.get("appbase_standing") if isinstance(r, dict) else r)(read(w, p, "review", review, "appbase_standing"))
    say("\nA formula column that compares the two versions")
    expect("Ana sees that the review is current", standing(ana) == "Current", standing(ana))
    say("  Ben can open the review and not the draft. He sees:", standing(ben))

    say("\nThe draft's file is replaced, and nobody changes the version")
    second, row2 = upload(w, draft, b"the second draft")
    expect("The file has a new ID", first != second, f"{first[:8]} then {second[:8]}")
    expect("The formula still says current, which is wrong", standing(ana) == "Current", standing(ana))
    upload_again, _ = upload(w, draft, b"the second draft")
    say("  the same file uploaded again:", "a new ID too" if upload_again != second else "the same ID")

    compare = ("<fetch><entity name='appbase_ltreview'><attribute name='appbase_name'/><filter><condition attribute='appbase_ltreviewid' operator='eq' value='{r}'/></filter>"
               "<link-entity name='appbase_ltdraft' from='appbase_ltdraftid' to='appbase_draft' alias='d'/>"
               "<filter><condition attribute='{c}' operator='{op}' valueof='d.{v}'/></filter></entity></fetch>")
    old = lambda c, v, op="ne": fetch(w, ana, "review", compare.format(r=review, c=c, v=v, op=op))
    say("\nThe draft's version changes too")
    w.raw("PATCH", f"{w.sets['draft']}({draft})", {"appbase_version": "2"})
    expect("The formula says it's an older draft", standing(ana) == "An older draft", standing(ana))
    x = old("appbase_reviewedversion", "appbase_version")
    expect("A view that compares the two columns lists the review", isinstance(x, list) and len(x) == 1, x)
    x = fetch(w, ana, "review", f"<fetch><entity name='appbase_ltreview'><attribute name='appbase_name'/><filter><condition attribute='appbase_standing' operator='eq' value='An older draft'/><condition attribute='appbase_ltreviewid' operator='eq' value='{review}'/></filter></entity></fetch>")
    say("  a view that filters on the formula:", x)
    say("  a view that compares the file's ID:", old("appbase_reviewedfile", "appbase_file"))

    say("\nThe draft is final")
    w.raw("PATCH", f"{w.sets['draft']}({draft})", {"appbase_finaldate": "2026-12-31"})
    code, m = tried(upload, w, draft, b"a late change")
    expect("Nobody can replace the file", code == 400, f"{code} {m}")
    code, m = ana.call("PATCH", f"{w.sets['draft']}({draft})", {"appbase_version": "3"}, {"If-Match": "*"})
    expect("Nobody can change the version", code == 400, f"{code} {m}")


def notes():
    w, ana, ben = t.load()
    matter = new(w, "matter", by=ana)
    code, r = ana.call("POST", "annotations", {"subject": "TEMP note", "notetext": "What I think of the witness", "objectid_appbase_ltmatter@odata.bind": f"/{w.sets['matter']}({matter})"}, {"Prefer": "return=representation"})
    if code != 200:
        return expect("Ana writes a note", False, r)
    note = r["annotationid"]
    opens = lambda p: "yes" if p.call("GET", f"annotations({note})?$select=notetext")[0] == 200 else "no"
    checks("Ana's note on her matter", [("Ben opens it", lambda: opens(ben), "no")])
    share(w, "matter", matter, ben.principal)
    checks("Ben joins the matter", [("Ben opens the matter", lambda: ben.sees("matter", matter), "yes"), ("Ben opens the note", lambda: opens(ben), "yes")])


def cleanup():
    w = t.World()
    w.sets = {k: w.a.get(f"EntityDefinitions(LogicalName='{t.T + k}')?$select=EntitySetName")["EntitySetName"] for k in t.TABLES}
    gone = 0
    for r in w.a.all("tasks?$select=activityid&$filter=subject eq 'TEMP task'"):
        w.a.delete(f"tasks({r['activityid']})")
    for k in ("review", "payment", "hours", "check", "checkunder", "draft", "settlement", "party", "matter"):
        for r in w.a.all(f"{w.sets[k]}?$select={t.T}{k}id&$filter=startswith(appbase_name,'TEMP')"):
            w.a.delete(f"{w.sets[k]}({r[f'{t.T}{k}id']})")
            gone += 1
    say(f"deleted {gone} records")


if __name__ == "__main__":
    group = {f.__name__: f for f in (setup, conflict, names, payment, drafts, notes, cleanup)}
    if len(sys.argv) != 2 or sys.argv[1] not in group:
        raise SystemExit(__doc__)
    start = time.time()
    group[sys.argv[1]]()
    if t.results:
        say(f"\n{sum(t.results)} of {len(t.results)} as expected, in {time.time() - start:.0f} seconds")
