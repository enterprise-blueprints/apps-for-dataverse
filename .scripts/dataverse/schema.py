"""Create and change tables, columns and choices in a dev environment, following docs/design-conventions.md.

    from dv import Dataverse
    import schema as s
    apps = Dataverse("DOMAINS", solution="appbase_investigations")
    s.table(apps, "appbase_InvestigationJudicialAction", "Investigation Judicial Action", "Investigation Judicial Actions")
    s.lookup(apps, "appbase_InvestigationJudicialAction", "appbase_ProsecutiveReferral", "Prosecutive Referral",
             "appbase_investigationprosecutivereferral", required=True)
    s.column(apps, "appbase_InvestigationJudicialAction", s.date("appbase_ActionDate", "Action Date"))
    s.remove_shells(apps)

Every function checks first and skips what already exists, so a script can be rerun after a failure.
Afterwards, publish and run `pac solution sync` from the module folder. See docs/building.md.
"""
import time
import urllib.error

from dv import error_text

YES, NO = 147130008, 147130009  # appbase_yesno


def label(text):
    return {"@odata.type": "Microsoft.Dynamics.CRM.Label",
            "LocalizedLabels": [{"@odata.type": "Microsoft.Dynamics.CRM.LocalizedLabel", "Label": text, "LanguageCode": 1033}]}


def required_level(required):
    return {"Value": "ApplicationRequired" if required else "None", "CanBeChanged": True,
            "ManagedPropertyLogicalName": "canmodifyrequirementlevelsettings"}


def managed(value, name):
    return {"Value": value, "CanBeChanged": True, "ManagedPropertyLogicalName": name}


# Tables

def wait_for_table(dv, schema_name):
    """Wait until a new table is found five times in a row. Its servers learn about it at different times, so one of them
    can still answer 404 after another has found it."""
    path = f"EntityDefinitions(LogicalName='{schema_name.lower()}')/Attributes(LogicalName='appbase_name')?$select=LogicalName"
    found, end = 0, time.time() + 180
    while found < 5:
        if time.time() > end:
            raise SystemExit(f"{schema_name} still isn't found everywhere after three minutes. Run the script again.")
        found = found + 1 if dv.exists(path) else 0
        time.sleep(2)


def table(dv, schema_name, display, plural, access_teams=False, audit=True, activities=False, description="",
          organization_owned=False, notes=False):
    """A user-owned table with the conventional primary column, appbase_Name (text, 850). activities=True lets
    activities, such as Core's Action Items, be set regarding its records; it can't be turned off later.
    organization_owned=True is for reference tables that everyone reads, such as types; it can't be changed later. notes=True lets
    people write notes on its timeline."""
    ln = schema_name.lower()
    if dv.exists(f"EntityDefinitions(LogicalName='{ln}')?$select=LogicalName"):
        print(f"exists: table {schema_name}")
        return
    dv.post("EntityDefinitions", {
        "@odata.type": "Microsoft.Dynamics.CRM.EntityMetadata", "SchemaName": schema_name,
        "DisplayName": label(display), "DisplayCollectionName": label(plural), "Description": label(description),
        "OwnershipType": "OrganizationOwned" if organization_owned else "UserOwned", "HasActivities": activities, "HasNotes": notes, "IsActivity": False,
        "AutoCreateAccessTeams": access_teams, "ChangeTrackingEnabled": True, "IsQuickCreateEnabled": True,
        "IsAuditEnabled": managed(audit, "canmodifyauditsettings"),
        "IsDuplicateDetectionEnabled": managed(True, "canmodifyduplicatedetectionsettings"),
        "IsMailMergeEnabled": managed(True, "canmodifymailmergesettings"),
        "Attributes": [{"@odata.type": "Microsoft.Dynamics.CRM.StringAttributeMetadata", "SchemaName": "appbase_Name",
                        "IsPrimaryName": True, "RequiredLevel": required_level(True), "MaxLength": 850,
                        "FormatName": {"Value": "Text"}, "DisplayName": label("Name"), "Description": label("")}]})
    print(f"created: table {schema_name}")
    wait_for_table(dv, schema_name)


def rename_table(dv, table_name, display, plural):
    """Change a table's display names. Its system views keep their old names; rename those in the view files."""
    md = dv.get(f"EntityDefinitions(LogicalName='{table_name.lower()}')")
    md["DisplayName"], md["DisplayCollectionName"] = label(display), label(plural)
    md = {k: v for k, v in md.items() if not k.startswith("@odata.context")}
    dv.call("PUT", f"EntityDefinitions({md['MetadataId']})", md, {"MSCRM.MergeLabels": "true"})
    print(f"renamed: {table_name} to {display}")


def change_column(dv, table_name, column_name, **changes):
    """Change a column's settings, such as AutoNumberFormat or IsSecured, and wait until five reads in a row show them.
    A change writes the whole column back, and for a while some servers still have the old one. Without the wait, the next
    change can start from that old copy and undo this one, with no error."""
    path = f"EntityDefinitions(LogicalName='{table_name.lower()}')/Attributes(LogicalName='{column_name.lower()}')"

    def shows(md):
        for name, value in changes.items():
            now = md.get(name)
            if isinstance(value, dict) and "LocalizedLabels" in value:
                now, value = ((now or {}).get("UserLocalizedLabel") or {}).get("Label"), value["LocalizedLabels"][0]["Label"]
            elif isinstance(value, dict):
                now, value = (now or {}).get("Value"), value["Value"]
            if now != value:
                return False
        return True

    for wait in (5, 10, 20, 30, 0):  # some servers answer 404 for a new column for a while, even after others know it
        try:
            kind = dv.get(path)["@odata.type"].lstrip("#")
            md = {k: v for k, v in dv.get(f"{path}/{kind}").items() if not k.startswith("@odata")}
            dv.call("PUT", path, {**md, "@odata.type": kind, **changes}, {"MSCRM.MergeLabels": "true"})
            break
        except urllib.error.HTTPError as e:
            message = error_text(e)  # a 400 says the same thing as a 404 here: "not found in the MetadataCache"
            if not wait or (e.code != 404 and "MetadataCache" not in message):
                raise SystemExit(f"{table_name}.{column_name} didn't change ({e.code}): {message}")
            time.sleep(wait)
    seen, end = 0, time.time() + 180
    while seen < 5:
        if time.time() > end:
            raise SystemExit(f"{table_name}.{column_name} still shows its old settings after three minutes. Run the script again.")
        seen = seen + 1 if shows(dv.get(f"{path}/{kind}")) else 0
        time.sleep(1)


def number_the_name(dv, table_name, pattern, display):
    """Make the table's name column number itself, such as AP-{SEQNUM:5}, and label it for what it is, such as Appeal Number.
    Rows that are there keep the names they have, and a value that's sent is kept."""
    path = f"EntityDefinitions(LogicalName='{table_name.lower()}')/Attributes(LogicalName='appbase_name')"
    md = dv.get(f"{path}/Microsoft.Dynamics.CRM.StringAttributeMetadata")
    if md.get("AutoNumberFormat") == pattern and md["DisplayName"]["UserLocalizedLabel"]["Label"] == display:
        print(f"  already numbers itself: {table_name}")
        return
    change_column(dv, table_name, "appbase_name", AutoNumberFormat=pattern, DisplayName=label(display), RequiredLevel=required_level(False))
    print(f"  numbers itself: {table_name}, {display} {pattern}")


def rule_fills_the_name(dv, table_name):
    """Make the table's name column optional, because a rule in rules.py fills it in."""
    change_column(dv, table_name, "appbase_name", RequiredLevel=required_level(False))
    print(f"  a rule names it: {table_name}")


# Columns: build a body with one of these, then pass it to column()

def text(schema_name, display, max_length=200, required=False, fmt="Text"):
    """Single line of text. fmt is Text, Email, Url or Phone."""
    return {"@odata.type": "Microsoft.Dynamics.CRM.StringAttributeMetadata", "SchemaName": schema_name,
            "DisplayName": label(display), "MaxLength": max_length, "FormatName": {"Value": fmt},
            "RequiredLevel": required_level(required)}


def memo(schema_name, display, required=False, rich=False):
    """Long text: plain, 4,000 characters, unless it's narrative people format (rich=True)."""
    body = {"@odata.type": "Microsoft.Dynamics.CRM.MemoAttributeMetadata", "SchemaName": schema_name,
            "DisplayName": label(display), "MaxLength": 4000, "Format": "Text", "RequiredLevel": required_level(required)}
    if rich:
        body["FormatName"] = {"Value": "RichText"}
        body["MaxLength"] = 1048576
    return body


def date(schema_name, display, required=False):
    """Date only, stored with no time, so everyone sees the same date. Name it ...Date."""
    return {"@odata.type": "Microsoft.Dynamics.CRM.DateTimeAttributeMetadata", "SchemaName": schema_name,
            "DisplayName": label(display), "Format": "DateOnly", "DateTimeBehavior": {"Value": "DateOnly"},
            "RequiredLevel": required_level(required)}


def datetime(schema_name, display, required=False):
    """Date and time, for when the exact time could matter. Name it ...DateTime."""
    body = date(schema_name, display, required)
    body.update({"Format": "DateAndTime", "DateTimeBehavior": {"Value": "UserLocal"}})
    return body


def choice(dv, schema_name, display, choice_name, required=False):
    """A column on a global choice. Look in Core for one that fits before making a module-specific one."""
    mid = dv.get(f"GlobalOptionSetDefinitions(Name='{choice_name}')?$select=MetadataId")["MetadataId"]
    # Binding by name fails; it has to be the MetadataId.
    return {"@odata.type": "Microsoft.Dynamics.CRM.PicklistAttributeMetadata", "SchemaName": schema_name,
            "DisplayName": label(display), "GlobalOptionSet@odata.bind": f"/GlobalOptionSetDefinitions({mid})",
            "RequiredLevel": required_level(required)}


def multichoice(dv, schema_name, display, choice_name, required=False):
    """A column that holds any number of a global choice's values, such as the remedies an order grants."""
    body = choice(dv, schema_name, display, choice_name, required)
    body["@odata.type"] = "Microsoft.Dynamics.CRM.MultiSelectPicklistAttributeMetadata"
    return body


def money(schema_name, display, required=False):
    """Currency, in the record's currency with the currency's precision. The first one on a table adds
    Currency and Exchange Rate columns."""
    return {"@odata.type": "Microsoft.Dynamics.CRM.MoneyAttributeMetadata", "SchemaName": schema_name,
            "DisplayName": label(display), "PrecisionSource": 2, "MinValue": 0, "MaxValue": 922337203685477,
            "RequiredLevel": required_level(required)}


def whole(schema_name, display, required=False, duration=False):
    """A whole number of zero or more, such as a count. duration=True shows it as minutes, hours or days."""
    return {"@odata.type": "Microsoft.Dynamics.CRM.IntegerAttributeMetadata", "SchemaName": schema_name,
            "DisplayName": label(display), "Format": "Duration" if duration else "None", "MinValue": 0, "MaxValue": 2147483647,
            "RequiredLevel": required_level(required)}


def decimal(schema_name, display, required=False, precision=2, max_value=1000000):
    """A decimal number of zero or more, such as a full-time equivalent."""
    return {"@odata.type": "Microsoft.Dynamics.CRM.DecimalAttributeMetadata", "SchemaName": schema_name,
            "DisplayName": label(display), "Precision": precision, "MinValue": 0, "MaxValue": max_value,
            "RequiredLevel": required_level(required)}


def yesno(dv, schema_name, display, required=False):
    """Yes or no uses Core's appbase_yesno, not a true/false column."""
    return choice(dv, schema_name, display, "appbase_yesno", required)


def described(body, description):
    """Give a column body a description, which the app's tooltips and the docs site show."""
    body["Description"] = label(description)
    return body


def secured(body):
    """Make a column secured: only people with a field security profile that grants it can read or change it."""
    body["IsSecured"] = True
    return body


def secure_column(dv, table_name, column_name):
    """Secure a column that already exists. Works on a lookup too."""
    change_column(dv, table_name, column_name, IsSecured=True)
    print(f"  secured: {table_name.lower()}.{column_name.lower()}")


def security_profile(dv, name, description, columns, locked=()):
    """A field security profile in the solution that lets its members read, set and change the secured columns, given as
    (table, column) pairs. They can read the locked ones and not change them. A locked column that numbers itself has to
    be one they can create, or they can't add rows at all. An administrator adds the users or teams. System administrators read every secured column."""
    found = dv.get(f"fieldsecurityprofiles?$select=fieldsecurityprofileid&$filter=name eq '{name}'")["value"]
    if not found:
        dv.post("fieldsecurityprofiles", {"name": name, "description": description})
        found = dv.get(f"fieldsecurityprofiles?$select=fieldsecurityprofileid&$filter=name eq '{name}'")["value"]
        print(f"created: field security profile {name}")
    pid = found[0]["fieldsecurityprofileid"]
    have = {(p["entityname"], p["attributelogicalname"]) for p in dv.get(
        f"fieldpermissions?$select=entityname,attributelogicalname&$filter=_fieldsecurityprofileid_value eq {pid}")["value"]}
    for table_name, column_name in [*columns, *locked]:
        pair = (table_name.lower(), column_name.lower())
        if pair not in have:
            for wait in (10, 20, 30, 0):  # a column that was just secured is refused as "NOT secured" for a while
                try:
                    dv.post("fieldpermissions", {"entityname": pair[0], "attributelogicalname": pair[1], "canread": 4, "cancreate": 4,
                                                 "canupdate": 0 if (table_name, column_name) in locked else 4, "fieldsecurityprofileid@odata.bind": f"/fieldsecurityprofiles({pid})"})
                    break
                except urllib.error.HTTPError as e:
                    message = error_text(e)
                    if not wait or "NOT secured" not in message:
                        raise SystemExit(f"{pair}: {message}")
                    time.sleep(wait)
            print(f"  allows: {pair[0]}.{pair[1]}")
    add_to_solution(dv, pid, 70)
    return pid


def column(dv, table_name, body):
    tl, ln = table_name.lower(), body["SchemaName"].lower()
    if dv.exists(f"EntityDefinitions(LogicalName='{tl}')/Attributes(LogicalName='{ln}')?$select=LogicalName"):
        print(f"  exists: {ln}")
        return
    body.setdefault("Description", label(""))
    body.setdefault("RequiredLevel", required_level(False))
    dv.post(f"EntityDefinitions(LogicalName='{tl}')/Attributes", body)
    print(f"  created: {ln}")


PARENTAL = {"Assign": "Cascade", "Delete": "Cascade", "Merge": "Cascade", "Reparent": "Cascade", "Share": "Cascade",
            "Unshare": "Cascade", "RollupView": "NoCascade", "Archive": "Cascade"}
REFERENTIAL = {"Assign": "NoCascade", "Delete": "RemoveLink", "Merge": "NoCascade", "Reparent": "NoCascade",
               "Share": "NoCascade", "Unshare": "NoCascade", "RollupView": "NoCascade", "Archive": "RemoveLink"}


def lookup(dv, table_name, schema_name, display, target, required=False, parental=False, description="", secure=False):
    """A lookup and its relationship, named <table>_<Column> without the prefix, such as
    appbase_investigationjudicialaction_ProsecutiveReferral. Deleting the parent clears the lookup.

    parental=True makes the parent own the record: assigning, sharing or deleting the parent does the same to
    it, so it's visible to exactly the people who can see the parent. A table can have one parental lookup.

    secure=True hides the lookup from everyone without a field security profile. Use it when a shared table points
    at a sensitive case, because a lookup shows the case's name to people who can't open the case."""
    tl, ln = table_name.lower(), schema_name.lower()
    if dv.exists(f"EntityDefinitions(LogicalName='{tl}')/Attributes(LogicalName='{ln}')?$select=LogicalName"):
        print(f"  exists: {ln}")
        if secure:
            secure_column(dv, table_name, schema_name)
        return
    name = f"{tl if tl.startswith('appbase_') else 'appbase_' + tl}_{schema_name.replace('appbase_', '')}"  # a relationship on Microsoft's own table needs our prefix
    dv.post("RelationshipDefinitions", {
        "@odata.type": "Microsoft.Dynamics.CRM.OneToManyRelationshipMetadata", "SchemaName": name,
        "ReferencedEntity": target, "ReferencingEntity": tl,
        "CascadeConfiguration": PARENTAL if parental else REFERENTIAL,
        "Lookup": {"@odata.type": "Microsoft.Dynamics.CRM.LookupAttributeMetadata", "SchemaName": schema_name,
                   "DisplayName": label(display), "Description": label(description), "RequiredLevel": required_level(required)}})
    print(f"  created: lookup {ln} to {target}, relationship {name}")
    if secure:  # Dataverse ignores IsSecured on a lookup that's created with its relationship
        secure_column(dv, table_name, schema_name)


def column_uses(dv, table_name, column_name):
    """What Dataverse says still uses a column, as (kind, ID) pairs."""
    kinds = {10: "relationship", 26: "view", 29: "rule or flow", 59: "chart", 60: "form"}
    path = f"EntityDefinitions(LogicalName='{table_name.lower()}')/Attributes(LogicalName='{column_name.lower()}')?$select=MetadataId"
    found = dv.get(f"RetrieveDependenciesForDelete(ObjectId={dv.get(path)['MetadataId']},ComponentType=2)")["value"]
    return [(kinds.get(d["dependentcomponenttype"], f"component type {d['dependentcomponenttype']}"), d["dependentcomponentobjectid"]) for d in found]


def delete_column(dv, table_name, column_name):
    """Delete a column and its data. Take it off every form and view and import that first, or the delete fails.
    Prints what still uses it. Deleting a lookup also deletes its relationship."""
    tl, ln = table_name.lower(), column_name.lower()
    if not dv.exists(f"EntityDefinitions(LogicalName='{tl}')/Attributes(LogicalName='{ln}')?$select=LogicalName"):
        print(f"  already gone: {ln}")
        return
    for kind, used_by in column_uses(dv, table_name, column_name):
        print(f"  {ln} is still used by a {kind}: {used_by}")
    dv.delete(f"EntityDefinitions(LogicalName='{tl}')/Attributes(LogicalName='{ln}')")
    print(f"  deleted: {ln}")


# Choices

def new_choice(dv, name, display, labels, first_value):
    """A global choice. Values continue the module's 147130xxx series; check src/OptionSets for the highest one."""
    if dv.exists(f"GlobalOptionSetDefinitions(Name='{name}')?$select=Name"):
        print(f"exists: choice {name}")
        return
    dv.post("GlobalOptionSetDefinitions", {
        "@odata.type": "Microsoft.Dynamics.CRM.OptionSetMetadata", "Name": name, "DisplayName": label(display),
        "Description": label(""), "OptionSetType": "Picklist", "IsGlobal": True,
        "Options": [{"Value": first_value + i, "Label": label(t)} for i, t in enumerate(labels)]})
    print(f"created: choice {name}, values {first_value} to {first_value + len(labels) - 1}")


def _option_action(dv, action, body):
    if dv.solution:
        body["SolutionUniqueName"] = dv.solution
    dv.call("POST", action, body, in_solution=False)


def add_option(dv, choice_name, value, text):
    options = dv.get(f"GlobalOptionSetDefinitions(Name='{choice_name}')")["Options"]
    if any(o["Value"] == value for o in options):
        print(f"  exists: {choice_name} {value}")
        return
    _option_action(dv, "InsertOptionValue", {"OptionSetName": choice_name, "Value": value, "Label": label(text)})
    print(f"  added: {choice_name} {value} {text}")


def relabel_option(dv, choice_name, value, text):
    _option_action(dv, "UpdateOptionValue", {"OptionSetName": choice_name, "Value": value, "Label": label(text), "MergeLabels": True})
    print(f"  relabeled: {choice_name} {value} {text}")


def delete_option(dv, choice_name, value):
    """Remap records that hold the value first: Dataverse keeps the number on them, with no label."""
    _option_action(dv, "DeleteOptionValue", {"OptionSetName": choice_name, "Value": value})
    print(f"  deleted: {choice_name} {value}")


def order_options(dv, choice_name, values):
    _option_action(dv, "OrderOption", {"OptionSetName": choice_name, "Values": values})
    print(f"  ordered: {choice_name}")


def remap_choice(dv, entity_set, column_name, mapping):
    """Change records' choice values, such as before deleting a value. mapping is {old: new}."""
    for old, new in mapping.items():
        rows = dv.all(f"{entity_set}?$select={column_name}&$filter={column_name} eq {old}")
        for row in rows:
            key = next(k for k in row if k.endswith("id") and not k.startswith("@") and not k.startswith("_"))
            dv.patch(f"{entity_set}({row[key]})", {column_name: new})
        print(f"  remapped: {column_name} {old} to {new} on {len(rows)} records")


# Access: access teams, cascading sharing and security roles

def enable_access_teams(dv, table_name):
    """Let records of the table have access teams, so people can be given access one record at a time."""
    md = dv.get(f"EntityDefinitions(LogicalName='{table_name.lower()}')")
    if md.get("AutoCreateAccessTeams"):
        print(f"  access teams already on: {table_name}")
        return
    md["AutoCreateAccessTeams"] = True
    md = {k: v for k, v in md.items() if not k.startswith("@odata")}
    dv.call("PUT", f"EntityDefinitions({md['MetadataId']})", md, {"MSCRM.MergeLabels": "true"})
    print(f"  access teams on: {table_name}")


READ, WRITE, APPEND, APPEND_TO = 1, 2, 4, 16  # access rights for team templates


def access_team_template(dv, table_name, name, rights, description):
    """An access team template, such as READ | WRITE | APPEND_TO. Turn on access teams for the table first.
    Returns the template's ID, which a form's access team grid needs."""
    found = dv.get(f"teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq '{name}'")["value"]
    if found:
        print(f"  exists: team template {name}")
        return found[0]["teamtemplateid"]
    otc = dv.get(f"EntityDefinitions(LogicalName='{table_name.lower()}')?$select=ObjectTypeCode")["ObjectTypeCode"]
    dv.post("teamtemplates", {"teamtemplatename": name, "objecttypecode": otc, "defaultaccessrightsmask": rights,
                              "description": description})
    print(f"  created: team template {name}")
    return dv.get(f"teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq '{name}'")["value"][0]["teamtemplateid"]


def cascade_sharing(dv, relationship, owner=False):
    """Give the people who can reach a parent record, including through its access team, the related records too.
    Share and Unshare cascade to the related records that exist when the parent is shared. Reparent cascades to a
    record when it's linked to the parent later, so records added to a shared case are shared too. Assigning and
    deleting the parent still leave them alone. Dataverse records the result as inherited access, which the Share
    dialog doesn't list.

    owner=True also passes the last owner's related records on when the parent gets a new owner. Other people keep theirs."""
    md = dv.get(f"RelationshipDefinitions(SchemaName='{relationship}')/Microsoft.Dynamics.CRM.OneToManyRelationshipMetadata")
    cc = md["CascadeConfiguration"]
    assign = "UserOwned" if owner else cc["Assign"]
    if cc["Share"] == cc["Unshare"] == cc["Reparent"] == "Cascade" and cc["Assign"] == assign:
        print(f"  already cascades sharing: {relationship}")
        return
    cc["Share"] = cc["Unshare"] = cc["Reparent"] = "Cascade"
    cc["Assign"] = assign
    md = {k: v for k, v in md.items() if not k.startswith("@odata")}
    md["@odata.type"] = "Microsoft.Dynamics.CRM.OneToManyRelationshipMetadata"
    dv.call("PUT", f"RelationshipDefinitions({md['MetadataId']})", md)
    print(f"  cascades sharing: {relationship}")


# Privilege depths: a role reaches the user's own records, their business unit's, their business unit's and those
# below it, or the whole organization's.
USER, BUSINESS_UNIT, PARENT_CHILD, ORGANIZATION = "Basic", "Local", "Deep", "Global"
RIGHTS = ("Create", "Read", "Write", "Delete", "Append", "AppendTo", "Assign", "Share")


def role(dv, name, description=""):
    """A security role in the root business unit, in the solution. Returns its ID. Name it '<Module> - <Job>'."""
    root = dv.get("businessunits?$select=businessunitid&$filter=_parentbusinessunitid_value eq null")["value"][0]["businessunitid"]
    found = dv.get(f"roles?$select=roleid&$filter=name eq '{name}' and _businessunitid_value eq {root}")["value"]
    if found:
        print(f"exists: role {name}")
        return found[0]["roleid"]
    dv.post("roles", {"name": name, "description": description, "businessunitid@odata.bind": f"/businessunits({root})"})
    rid = dv.get(f"roles?$select=roleid&$filter=name eq '{name}' and _businessunitid_value eq {root}")["value"][0]["roleid"]
    print(f"created: role {name}")
    return rid


def set_privileges(dv, role_id, grants):
    """Add privileges to a role, or change their depth. grants is {table schema name: {right: depth}}, such as
    {"appbase_Investigation": {"Read": BUSINESS_UNIT, "Write": USER}}. It never removes a privilege, so take one
    away in the role editor or with RemovePrivilegeRole. Rerunning it gives the same result."""
    wanted = {f"prv{right}{table}".lower(): depth for table, rights in grants.items() for right, depth in rights.items()}
    names = list(wanted)
    found = {}
    for i in range(0, len(names), 40):
        chunk = names[i:i + 40]
        flt = " or ".join(f"name eq '{n}'" for n in chunk)
        for p in dv.get(f"privileges?$select=privilegeid,name&$filter={flt}")["value"]:
            found[p["name"].lower()] = p["privilegeid"]
    missing = sorted(set(names) - set(found))
    if missing:
        raise SystemExit(f"No such privileges: {', '.join(missing)}")
    dv.call("POST", f"roles({role_id})/Microsoft.Dynamics.CRM.AddPrivilegesRole",
            {"Privileges": [{"PrivilegeId": found[n], "Depth": d} for n, d in wanted.items()]},
            in_solution=False)
    print(f"  privileges: {len(wanted)} on {len(grants)} tables")


def add_to_solution(dv, component_id, component_type):
    """Add a component to the solution, such as a role (20), when creating it didn't. A team template (511) created
    with the solution header is already in it."""
    dv.call("POST", "AddSolutionComponent", {"ComponentId": component_id, "ComponentType": component_type,
            "SolutionUniqueName": dv.solution, "AddRequiredComponents": False}, in_solution=False)
    print(f"  in solution: component {component_id} (type {component_type})")


# Solution hygiene

def remove_shells(dv):
    """Remove tables that came into the solution only as shells (root component behavior 1).

    Creating a lookup to Account, Contact, SystemUser or a Core table with the solution header adds the target
    table to the solution as a shell. The module would then claim those tables. Run this after adding lookups,
    then sync again.

    It keeps a table that holds one of the solution's own columns, such as a module's lookup on Core's Document.
    That lookup ships only while its table is in the solution. It keeps a table whose views or forms are in the
    solution too, such as Account in Core.
    """
    sol = dv.get(f"solutions?$select=solutionid&$filter=uniquename eq '{dv.solution}'")["value"][0]["solutionid"]
    shells = dv.all(f"solutioncomponents?$select=objectid&$filter=_solutionid_value eq {sol} "
                    f"and componenttype eq 1 and rootcomponentbehavior eq 1")
    parts = {c["objectid"] for c in dv.all(f"solutioncomponents?$select=objectid&$filter=_solutionid_value eq {sol} "
                                           f"and (componenttype eq 2 or componenttype eq 26 or componenttype eq 60)")}
    for shell in shells:
        name = dv.get(f"EntityDefinitions({shell['objectid']})?$select=LogicalName")["LogicalName"]
        own = [a["LogicalName"] for a in dv.get(f"EntityDefinitions({shell['objectid']})/Attributes?$select=LogicalName,MetadataId")["value"]
               if a["MetadataId"] in parts]
        own += [v["name"] for v in dv.get(f"savedqueries?$select=savedqueryid,name&$filter=returnedtypecode eq '{name}'")["value"] if v["savedqueryid"] in parts]
        own += [v["name"] for v in dv.get(f"systemforms?$select=formid,name&$filter=objecttypecode eq '{name}'")["value"] if v["formid"] in parts]
        if own:
            print(f"kept {name}, which holds {', '.join(own)}")
            continue
        # RemoveSolutionComponent wants the table's MetadataId, not the solution component's ID.
        dv.call("POST", "RemoveSolutionComponent", {
            "SolutionComponent": {"@odata.type": "Microsoft.Dynamics.CRM.solutioncomponent", "solutioncomponentid": shell["objectid"]},
            "ComponentType": 1, "SolutionUniqueName": dv.solution}, in_solution=False)
        print(f"removed shell: {name}")
    if not shells:
        print("no shell tables in the solution")


def add_lookup_to_solution(dv, table_name, column_name):
    """Put a lookup on another solution's table, its relationship and just enough of that table back in the solution."""
    tl, ln = table_name.lower(), column_name.lower()
    table_id = dv.get(f"EntityDefinitions(LogicalName='{tl}')?$select=MetadataId")["MetadataId"]
    column_id = dv.get(f"EntityDefinitions(LogicalName='{tl}')/Attributes(LogicalName='{ln}')?$select=MetadataId")["MetadataId"]
    rel = dv.get(f"EntityDefinitions(LogicalName='{tl}')/ManyToOneRelationships?$select=MetadataId&$filter=ReferencingAttribute eq '{ln}'")["value"][0]["MetadataId"]
    for component_id, kind in ((table_id, 1), (column_id, 2), (rel, 10)):
        dv.call("POST", "AddSolutionComponent", {"ComponentId": component_id, "ComponentType": kind, "SolutionUniqueName": dv.solution,
                "AddRequiredComponents": False, "DoNotIncludeSubcomponents": kind == 1}, in_solution=False)
    print(f"  in solution: {tl}.{ln}")


def run(steps):
    """Run a list of zero-argument functions, stopping at the first failure with Dataverse's message."""
    for step in steps:
        try:
            step()
        except urllib.error.HTTPError as e:
            raise SystemExit(f"FAILED ({e.code}): {error_text(e)}")
