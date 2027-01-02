"""Try whether another office can see a partner relationship and not its emails, calls, meetings and notes, on a made-up table.

    python .scripts/dataverse/partner_test.py setup       make the table and the role
    python .scripts/dataverse/partner_test.py offices     what does someone in another office see, and someone in the same one?
    python .scripts/dataverse/partner_test.py handover    does the next owner see what the last one wrote?
    python .scripts/dataverse/partner_test.py cleanup     delete the records the tests made

docs/proposals/partner-access-test.md has the results. It runs in the environment that access_test.py made, with its two offices and
its two test people. Run one group at a time, and not while another test uses those people. Each group puts them back in Office A
with access_test.py's role.
"""
import json
import sys
import time

import access_test as t
import schema as s
from access_test import say, settle, tried
from legal_test import expect

t.SOLUTION, t.T = "appbase_partnertest", "appbase_pt"
t.TABLES = {"relationship": "Relationship"}
TABLE, ROLE = "appbase_ptrelationship", "Partner Test - Staff"
KINDS = {"phonecall": "phonecalls", "email": "emails", "appointment": "appointments", "task": "tasks"}
WAYS = [*KINDS, "note"]


def setup():
    w = t.World()
    a = w.a
    publisher = w.one("publishers", "publisherid", "uniquename eq 'accesstest'")
    if not w.one("solutions", "solutionid", f"uniquename eq '{t.SOLUTION}'"):
        w.raw("POST", "solutions", {"uniquename": t.SOLUTION, "friendlyname": t.SOLUTION, "version": "1.0.0.0", "publisherid@odata.bind": f"/publishers({publisher})"})
    s.table(a, "appbase_PtRelationship", "PT Relationship", "PT Relationships", audit=False, activities=True, notes=True)
    a.publish_all()
    everyday = ("Create", "Write", "Append", "AppendTo")
    s.set_privileges(a, s.role(a, ROLE), {"appbase_PtRelationship": {**{r: s.USER for r in everyday}, "Read": s.ORGANIZATION},
                                          "Activity": {**{r: s.USER for r in everyday}, "Read": s.BUSINESS_UNIT},
                                          "Note": {"Read": s.BUSINESS_UNIT}})  # without this, people read only the notes they own
    depths = {1: "own", 2: "office", 4: "offices below", 8: "everyone's"}
    for name in ("Basic User", ROLE):
        rid = w.one("roles", "roleid", f"name eq '{name}' and _businessunitid_value eq {w.root}")
        got = w.a.get(f"RetrieveRolePrivilegesRole(RoleId={rid})")["RolePrivileges"]
        say(f"  {name}: " + ", ".join(f"{p['PrivilegeName'][3:]} {p['Depth']}" for p in got if p["PrivilegeName"] in ("prvReadActivity", "prvReadNote", "prvReadappbase_PtRelationship")))
    for kind in KINDS:
        say(f"  {kind}: {regarding(w, kind)}")
    for r in w.a.get(f"EntityDefinitions(LogicalName='{TABLE}')/OneToManyRelationships?$select=ReferencingEntity,CascadeConfiguration")["value"]:
        if r["ReferencingEntity"] in WAYS + ["annotation", "activitypointer"]:
            c = r["CascadeConfiguration"]
            say(f"  passes on to {r['ReferencingEntity']}: assign {c['Assign']}, share {c['Share']}, reparent {c['Reparent']}")


def regarding(w, kind):
    table = "annotation" if kind == "note" else kind
    found = w.a.get(f"EntityDefinitions(LogicalName='{table}')/ManyToOneRelationships?$select=ReferencingEntityNavigationPropertyName&$filter=ReferencedEntity eq '{TABLE}'")["value"]
    return [f["ReferencingEntityNavigationPropertyName"] for f in found if "regarding" in f["ReferencingEntityNavigationPropertyName"] or kind == "note"][0]


def load():
    w = t.World()
    w.sets = {"relationship": w.a.get(f"EntityDefinitions(LogicalName='{TABLE}')?$select=EntitySetName")["EntitySetName"], "contact": "contacts"}
    cfg = json.loads(t.IDENTITY.read_text())
    return w, t.Person(w, cfg["client_id"], "Ana"), t.Person(w, cfg["second_client_id"], "Ben")


def seat(w, person, office):
    """Put someone in an office with the test role, and wait until it works."""
    person.office(w.office(office))
    person.roles(["Basic User", ROLE])
    settle(lambda: "yes" if person.call("GET", f"{w.sets['relationship']}?$top=1")[0] == 200 and person.call("GET", "phonecalls?$top=1")[0] == 200 else "no", "yes")


def back(w, *people):
    for p in people:
        p.office(w.office("Office A"))
        p.roles(["Basic User", t.STAFF])


def write(w, person, rid):
    """One of each kind about the relationship, written by this person."""
    made = {}
    for kind in WAYS:
        sets, title = ("annotations", "subject") if kind == "note" else (KINDS[kind], "subject")
        body = {title: f"TEMP {kind}", f"{regarding(w, kind)}@odata.bind": f"/{w.sets['relationship']}({rid})"}
        if kind == "appointment":
            body.update(scheduledstart="2031-05-05T15:00:00Z", scheduledend="2031-05-05T16:00:00Z")
        code, r = person.call("POST", sets, body, {"Prefer": "return=representation"})
        if code != 200:
            raise SystemExit(f"{person.name} couldn't write a {kind}: {code} {r}")
        made[kind] = f"{sets}({r['annotationid' if kind == 'note' else 'activityid']})"
    return made


def opens(person, path):
    code, m = person.call("GET", path + "?$select=subject")
    return "yes" if code == 200 else "no" if code in (403, 404) else f"{code} {m[:80]}"


def timeline(person, rid):
    """How many of a relationship's activities and notes someone can list."""
    a = person.call("GET", f"activitypointers?$select=subject&$filter=_regardingobjectid_value eq {rid}")
    n = person.call("GET", f"annotations?$select=subject&$filter=_objectid_value eq {rid}")
    return tuple(len(x[1]["value"]) if x[0] == 200 else x[0] for x in (a, n))


def ask(title, person, rid, made, want):
    t.checks(title, [(f"the {k}", lambda p=p: opens(person, p), want[k]) for k, p in made.items()])
    say(f"    a list shows {timeline(person, rid)} activities and notes")


def offices():
    w, ana, ben = load()
    try:
        seat(w, ana, "Office A"), seat(w, ben, "Office B")
        rid = t.make(w, "relationship", by=ana)
        made = write(w, ana, rid)
        t.checks("Ana's relationship, and Ben in another office", [("he can open it", lambda: ben.sees("relationship", rid), "yes"), ("he can change it", lambda: ben.changes("relationship", rid), "no")])
        ask("What Ana wrote about it, and Ben in another office", ben, rid, made, dict.fromkeys(WAYS, "no"))
        code, r = ben.call("POST", "tasks", {"subject": "TEMP ben's task", f"{regarding(w, 'task')}@odata.bind": f"/{w.sets['relationship']}({rid})"})
        say(f"    Ben adding a task to it: {code} {'' if code == 200 else str(r)[:140]}")
        seat(w, ben, "Office A")
        ask("The same, after Ben moves to Ana's office", ben, rid, made, dict.fromkeys(WAYS, "yes"))
    finally:
        back(w, ana, ben)


def handover():
    w, ana, ben = load()
    try:
        seat(w, ana, "Office A"), seat(w, ben, "Office B")
        rid = t.make(w, "relationship", by=ana)
        made = write(w, ana, rid)
        t.give(w, "relationship", rid, ben.principal)
        ask("Ben in another office, after he becomes the owner", ben, rid, made, dict.fromkeys(WAYS, "yes"))
        ask("Ana, after she hands it over", ana, rid, made, dict.fromkeys(WAYS, "no"))
    finally:
        back(w, ana, ben)


def cleanup():
    w, _, _ = load()
    gone = 0
    for sets, key, flt in [(x, "activityid", "startswith(subject,'TEMP')") for x in KINDS.values()] + [
            ("annotations", "annotationid", "startswith(subject,'TEMP')"), (w.sets["relationship"], TABLE + "id", "startswith(appbase_name,'TEMP')")]:
        for r in w.a.all(f"{sets}?$select={key}&$filter={flt}"):
            gone += tried(w.a.delete, f"{sets}({r[key]})")[0] == 200
    say(f"deleted {gone} records")


if __name__ == "__main__":
    group = {f.__name__: f for f in (setup, offices, handover, cleanup)}
    if len(sys.argv) != 2 or sys.argv[1] not in group:
        raise SystemExit(__doc__)
    began = time.time()
    group[sys.argv[1]]()
    if t.results:
        say(f"\n{sum(t.results)} of {len(t.results)} as expected")
    say(f"took {time.time() - began:.0f} seconds")
