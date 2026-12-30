"""Try out who can see what, on made-up tables in an environment of their own.

    python .scripts/dataverse/access_test.py setup        make the tables, roles, offices, teams and people
    python .scripts/dataverse/access_test.py cases        tests 1 to 4, 6 and 18: handing over a case
    python .scripts/dataverse/access_test.py handover     what lets a new owner open the parts already in a case
    python .scripts/dataverse/access_test.py requester    test 5: what the person who asked can see
    python .scripts/dataverse/access_test.py appeals      tests 7 to 10: a record several modules share
    python .scripts/dataverse/access_test.py lists        tests 15 to 17 and 19
    python .scripts/dataverse/access_test.py offices      tests 11 to 14; it turns on ownership across offices, so run it last
    python .scripts/dataverse/access_test.py cleanup      delete the records the tests made

docs/proposals/access-test.md has the plan and the results. The environment is ACCESSTEST in .config/environments.json.
Never point it at an environment that holds a real solution: it adds business units and changes an organization setting.

Two test people take part. Both are application users, from client_id and second_client_id in .config/test-identity.json. The
administrator acts as them with the CallerObjectId header, so the second one needs no secret. Run one group at a time, because
they share the two people.
"""
import base64
import http.client
import io
import json
import sys
import threading
import time
import urllib.error
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import schema as s
from dv import Dataverse, error_text
from test_user import IDENTITY, TestUser

ENV, SOLUTION, T = "ACCESSTEST", "appbase_accesstest", "appbase_at"
STAFF, SUPERVISOR, REQUESTER, LISTS, DIRECTORY = ("Access Test - " + n for n in ("Staff", "Supervisor", "Requester", "List Manager", "Directory"))
# Four kinds of part under a case, by what its relationship passes on when the case is shared or gets a new owner.
PARTS = {"today": ("Cascade", "NoCascade"), "lastowner": ("Cascade", "UserOwned"), "all": ("Cascade", "Cascade"), "plain": ("NoCascade", "NoCascade")}
TABLES = {"case": "Case", "othercase": "Other Case", "request": "Request", "appeal": "Appeal", "both": "Both",
          **{"part" + k: "Part " + k.title() for k in PARTS}, "subtoday": "Sub Today", "sublastowner": "Sub Lastowner",
          "list": "List", "teamlist": "Team List"}
results = []


def say(*a):
    print(*a, flush=True)


def tried(fn, *a, **k):
    """(200, result), or (status, Dataverse's message)."""
    try:
        return 200, fn(*a, **k)
    except urllib.error.HTTPError as e:
        return e.code, error_text(e)


class Kept(Dataverse):
    """Keeps one connection open for each thread, because opening one for every call is slow and drops more often."""
    threads = threading.local()

    def call(self, method, path, body=None, headers=None, in_solution=True):
        h = {"Authorization": "Bearer " + self.token(), "Content-Type": "application/json", "Accept": "application/json",
             "OData-Version": "4.0", "OData-MaxVersion": "4.0", **(headers or {})}
        if self.solution and in_solution and method != "GET":
            h["MSCRM.SolutionUniqueName"] = self.solution
        url = "/api/data/v9.2/" + urllib.parse.quote(path, safe="/?&=$(),.'@:%")
        data = None if body is None else json.dumps(body).encode()
        for attempt in range(8):
            try:
                if not getattr(self.threads, "c", None):
                    self.threads.c = http.client.HTTPSConnection(self.url.split("/")[2], timeout=300)
                    self.threads.c.connect()
                self.threads.c.request(method, url, data, h)
                r = self.threads.c.getresponse()
                raw = r.read()
                break
            except (OSError, http.client.HTTPException) as e:
                self.threads.c = None
                if attempt == 7:
                    raise
        if r.status >= 400:
            raise urllib.error.HTTPError(url, r.status, r.reason, r.headers, io.BytesIO(raw))
        return json.loads(raw) if raw else {}


class World:
    def __init__(self):
        self.a = Kept(ENV, solution=SOLUTION)
        self.a.token()
        self.root = self.a.get("businessunits?$select=businessunitid&$filter=_parentbusinessunitid_value eq null")["value"][0]["businessunitid"]
        self.me = self.a.get("WhoAmI")["UserId"]

    def raw(self, method, path, body=None, headers=None):
        return self.a.call(method, path, body, headers, in_solution=False)

    def one(self, sets, key, flt):
        v = self.a.get(f"{sets}?$select={key}&$filter={flt}")["value"]
        return v[0][key] if v else None

    def office(self, name):
        return self.one("businessunits", "businessunitid", f"name eq '{name}'")

    def team(self, name):
        return ("team", self.one("teams", "teamid", f"name eq '{name}'"))


class Person:
    """Someone the administrator acts as."""

    def __init__(self, w, client_id, name):
        self.w, self.name = w, name
        find = f"systemusers?$select=systemuserid,azureactivedirectoryobjectid&$filter=applicationid eq {client_id}"
        if not w.a.get(find)["value"]:
            w.raw("POST", "systemusers", {"applicationid": client_id, "businessunitid@odata.bind": f"/businessunits({w.root})"})
        u = w.a.get(find)["value"][0]
        self.id, self.oid = u["systemuserid"], u["azureactivedirectoryobjectid"]
        self.principal = ("systemuser", self.id)

    def call(self, method, path, body=None, headers=None):
        return tried(self.w.raw, method, path, body, {"CallerObjectId": self.oid, **(headers or {})})

    def office(self, bu):
        now = self.w.a.get(f"systemusers({self.id})?$select=_businessunitid_value")["_businessunitid_value"]
        if now != bu:
            self.w.raw("PATCH", f"systemusers({self.id})", {"businessunitid@odata.bind": f"/businessunits({bu})"})

    def roles(self, names, bu=None):
        """Exactly these roles, from the person's own office unless bu names another."""
        bu = bu or self.w.a.get(f"systemusers({self.id})?$select=_businessunitid_value")["_businessunitid_value"]
        want = {self.w.one("roles", "roleid", f"name eq '{n}' and _businessunitid_value eq {bu}") for n in names}
        have = {r["roleid"] for r in self.w.a.get(f"systemusers({self.id})/systemuserroles_association?$select=roleid")["value"]}
        for r in have - want:
            self.w.raw("DELETE", f"systemusers({self.id})/systemuserroles_association({r})/$ref")
        for r in want - have:
            self.w.raw("POST", f"systemusers({self.id})/systemuserroles_association/$ref", {"@odata.id": f"{self.w.a.url}api/data/v9.2/roles({r})"})

    def sees(self, kind, rid):
        """yes or no, asked for the record itself and in a list. Anything else is an error or the two disagreeing."""
        t = T + kind if kind != "contact" else "contact"
        name = "appbase_name" if kind != "contact" else "lastname"
        sets = self.w.sets[kind]
        got, _ = self.call("GET", f"{sets}({rid})?$select={name}")
        code, r = self.call("GET", f"{sets}?$select={name}&$filter={t}id eq {rid}")
        listed = (len(r["value"]) == 1) if code == 200 else code
        if got == 200 and listed is True:
            return "yes"
        if got in (403, 404) and listed in (False, 403):
            return "no"
        return f"record {got}, list {listed}"

    def changes(self, kind, rid):
        code, m = self.call("PATCH", f"{self.w.sets[kind]}({rid})", {"appbase_name": f"TEMP changed by {self.name}"}, {"If-Match": "*"})
        return "yes" if code == 200 else "no" if code in (403, 404) else f"{code} {m[:80]}"


def settle(get, want, seconds=90):
    """get(), until it gives want. A "no" counts after three in a row, because Dataverse serves old permissions for a while."""
    end, streak = time.time() + seconds, 0
    while True:
        got = get()
        streak = streak + 1 if got == want else 0
        if streak == (3 if want == "no" else 1) or time.time() > end:
            return got
        time.sleep(2 if streak else 6)


def checks(title, items):
    """items are (label, function, what we expect). They run together, because each can take a while to settle."""
    say("\n" + title)
    with ThreadPoolExecutor(8) as p:
        got = list(p.map(lambda i: settle(i[1], i[2]), items))
    for (label, _, want), g in zip(items, got):
        results.append(g == want)
        say(f"  {'as expected' if g == want else 'DIFFERENT  '}  {label}: {g}" + ("" if g == want else f" (expected {want})"))


def load():
    w = World()
    w.sets = {k: w.a.get(f"EntityDefinitions(LogicalName='{T + k}')?$select=EntitySetName")["EntitySetName"] for k in TABLES}
    w.sets["contact"] = "contacts"
    cfg = json.loads(IDENTITY.read_text())
    return w, Person(w, cfg["client_id"], "Ana"), Person(w, cfg["second_client_id"], "Ben")


def bind(principal):
    return f"/{principal[0]}s({principal[1]})"


def make(w, kind, owner=None, by=None, **links):
    """A record, made by a person or the administrator. Its owner is whoever made it unless owner says otherwise."""
    body = {("appbase_name" if kind != "contact" else "lastname"): f"TEMP {kind}"}
    if owner:
        body["ownerid@odata.bind"] = bind(owner)
    for k, rid in links.items():
        body[f"appbase_At{k.title()}@odata.bind"] = f"/{w.sets[k]}({rid})"
    h = {"Prefer": "return=representation", **({"CallerObjectId": by.oid} if by else {})}
    end = time.time() + 90
    while True:
        code, r = tried(w.raw, "POST", w.sets[kind], body, h)
        if code == 200:
            return r[(T + kind if kind != "contact" else "contact") + "id"]
        if code != 403 or time.time() > end:
            raise SystemExit(f"Couldn't make a {kind}: {code} {r}")
        time.sleep(6)


def give(w, kind, rid, owner):
    w.raw("PATCH", f"{w.sets[kind]}({rid})", {"ownerid@odata.bind": bind(owner)})


def owner(w, kind, rid):
    return w.a.get(f"{w.sets[kind]}({rid})?$select=_ownerid_value")["_ownerid_value"]


def ref(kind, rid):
    t = T + kind
    return {"@odata.type": f"Microsoft.Dynamics.CRM.{t}", f"{t}id": rid}


def who(principal):
    return {"@odata.type": f"Microsoft.Dynamics.CRM.{principal[0]}", ("systemuserid" if principal[0] == "systemuser" else "teamid"): principal[1]}


def share(w, kind, rid, principal, rights="ReadAccess"):
    return w.raw("POST", "GrantAccess", {"Target": ref(kind, rid), "PrincipalAccess": {"Principal": who(principal), "AccessMask": rights}})


def unshare(w, kind, rid, principal):
    return w.raw("POST", "RevokeAccess", {"Target": ref(kind, rid), "Revokee": who(principal)})


def on_record_team(w, person, kind, rid, join=True):
    tid = w.one("teamtemplates", "teamtemplateid", f"teamtemplatename eq 'Access Test {kind}'")
    return w.raw("POST", f"systemusers({person.id})/Microsoft.Dynamics.CRM.{'AddUserToRecordTeam' if join else 'RemoveUserFromRecordTeam'}", {
        "Record": ref(kind, rid), "TeamTemplate": {"@odata.type": "Microsoft.Dynamics.CRM.teamtemplate", "teamtemplateid": tid}})


def member(w, team, person, join=True):
    if join:
        w.raw("POST", f"teams({team[1]})/teammembership_association/$ref", {"@odata.id": f"{w.a.url}api/data/v9.2/systemusers({person.id})"})
    else:
        w.raw("DELETE", f"teams({team[1]})/teammembership_association({person.id})/$ref")


def cascade(w, relationship, share_too, assign):
    """Set what a relationship passes on. Returns (200, ...) or Dataverse's refusal."""
    md = w.a.get(f"RelationshipDefinitions(SchemaName='{relationship}')/Microsoft.Dynamics.CRM.OneToManyRelationshipMetadata")
    cc = md["CascadeConfiguration"]
    cc["Share"] = cc["Unshare"] = cc["Reparent"] = share_too
    cc["Assign"] = assign
    md = {k: v for k, v in md.items() if not k.startswith("@odata")}
    md["@odata.type"] = "Microsoft.Dynamics.CRM.OneToManyRelationshipMetadata"
    return tried(w.a.call, "PUT", f"RelationshipDefinitions({md['MetadataId']})", md)


# Setup

def setup():
    w = World()
    a = w.a
    publisher = w.one("publishers", "publisherid", "uniquename eq 'accesstest'")
    if not publisher:
        w.raw("POST", "publishers", {"uniquename": "accesstest", "friendlyname": "Access Test", "customizationprefix": "appbase", "customizationoptionvalueprefix": 14713})
        publisher = w.one("publishers", "publisherid", "uniquename eq 'accesstest'")
    for name in (SOLUTION, SOLUTION + "b"):
        if not w.one("solutions", "solutionid", f"uniquename eq '{name}'"):
            w.raw("POST", "solutions", {"uniquename": name, "friendlyname": name, "version": "1.0.0.0", "publisherid@odata.bind": f"/publishers({publisher})"})
    for k, title in TABLES.items():
        s.table(a, "appbase_At" + k.title(), "AT " + title, "AT " + title + "s", access_teams=k in ("case", "appeal"), audit=False, organization_owned=k == "list")
    links = [("part" + k, "case") for k in PARTS] + [("subtoday", "parttoday"), ("sublastowner", "partlastowner"), ("appeal", "case"), ("appeal", "othercase"),
             ("both", "case"), ("both", "othercase"), ("case", "request")]
    for child, parent in links:
        s.lookup(a, "appbase_At" + child.title(), "appbase_At" + parent.title(), "AT " + TABLES[parent], T + parent)
    for child, parent, k in [("part" + k, "case", k) for k in PARTS] + [("subtoday", "parttoday", "today"), ("sublastowner", "partlastowner", "lastowner")]:
        code, m = cascade(w, f"{T}{child}_At{parent.title()}", *PARTS[k])
        say(f"  {child}: {PARTS[k]} {code if code == 200 else m}")
    for k in ("case", "appeal"):
        s.access_team_template(a, T + k, "Access Test " + k, s.READ | s.WRITE | s.APPEND | s.APPEND_TO, "")
    a.publish_all()

    owned = [k for k in TABLES if k not in ("list", "teamlist")]
    name = lambda k: "appbase_At" + k.title()
    everyday = ("Create", "Read", "Write", "Append", "AppendTo")
    lists = {name(k): {r: s.ORGANIZATION for r in ("Read", "AppendTo")} for k in ("list", "teamlist")}
    grants = {
        STAFF: {**{name(k): {r: s.USER for r in everyday} for k in owned}, **lists},
        SUPERVISOR: {**{name(k): {r: s.BUSINESS_UNIT for r in s.RIGHTS} for k in owned}, **lists},
        REQUESTER: {**{name(k): {r: s.USER for r in everyday} for k in ("case", "request")}, **lists},
        LISTS: {name(k): {r: s.ORGANIZATION for r in s.RIGHTS if k != "list" or r not in ("Assign", "Share")} for k in ("list", "teamlist")},
        DIRECTORY: {"Contact": {"Read": s.BUSINESS_UNIT}},
    }
    for role, g in grants.items():
        s.set_privileges(a, s.role(a, role), g)

    for o in ("Office A", "Office B"):
        if not w.office(o):
            w.raw("POST", "businessunits", {"name": o, "parentbusinessunitid@odata.bind": f"/businessunits({w.root})"})
    for t, o, role in (("Team A", "Office A", STAFF), ("Team B", "Office B", STAFF), ("Queue Team", "Office A", STAFF), ("No Role Team", "Office A", None), ("Reference Data", "Office A", LISTS)):
        if not w.team(t)[1]:
            w.raw("POST", "teams", {"name": t, "teamtype": 0, "businessunitid@odata.bind": f"/businessunits({w.office(o)})", "administratorid@odata.bind": f"/systemusers({w.me})"})
        if role:
            rid = w.one("roles", "roleid", f"name eq '{role}' and _businessunitid_value eq {w.office(o)}")
            if not any(r["roleid"] == rid for r in a.get(f"teams({w.team(t)[1]})/teamroles_association?$select=roleid")["value"]):
                w.raw("POST", f"teams({w.team(t)[1]})/teamroles_association/$ref", {"@odata.id": f"{a.url}api/data/v9.2/roles({rid})"})
    w, ana, ben = load()
    for p in (ana, ben):
        p.office(w.office("Office A"))
        p.roles(["Basic User", STAFF])
        say(f"{p.name}: {p.id}")
    say("ready")


def fresh(w, ana, ben, office="Office A"):
    for p in (ana, ben):
        p.office(w.office(office))
        p.roles(["Basic User", STAFF])
    probe = make(w, "case", by=ana), make(w, "case", by=ben)
    settle(lambda: ana.sees("case", probe[0]), "yes"), settle(lambda: ben.sees("case", probe[1]), "yes")


# Tests

def cases():
    w, ana, ben = load()
    fresh(w, ana, ben)

    say("\n1. The same person, signed in and through the administrator")
    direct = TestUser(ENV)
    theirs, mine = make(w, "case"), make(w, "case", by=ana)
    asks = [("GET", f"{w.sets['case']}({mine})?$select=appbase_name", None), ("GET", f"{w.sets['case']}({theirs})?$select=appbase_name", None),
            ("PATCH", f"{w.sets['case']}({mine})", {"appbase_name": "TEMP"}), ("PATCH", f"{w.sets['case']}({theirs})", {"appbase_name": "TEMP"}),
            ("GET", w.sets["case"] + "?$select=appbase_name", None), ("GET", w.sets["list"] + "?$select=appbase_name", None),
            ("POST", w.sets["list"], {"appbase_name": "TEMP"}), ("DELETE", f"{w.sets['case']}({mine})", None), ("GET", "accounts?$select=name&$top=1", None),
            ("POST", w.sets["parttoday"], {"appbase_name": "TEMP", "appbase_AtCase@odata.bind": f"/{w.sets['case']}({theirs})"})]
    norm = lambda r: (200 if r[0] < 300 else r[0], len(r[1]["value"]) if isinstance(r[1], dict) and "value" in r[1] else None)
    for method, path, body in asks:
        same = lambda: "same" if norm(direct.call(method, path, body)) == norm(ana.call(method, path, body)) else "not the same"
        got = settle(same, "same", 60)
        results.append(got == "same")
        say(f"  {got}: {method} {path.split('(')[0].split('?')[0]} gave {norm(ana.call(method, path, body))}")

    # Tests 2, 3 and 18: Ana's case, with parts by Ana, a colleague and one that's closed, goes to Ben.
    case = make(w, "case", by=ana)
    rows = {}
    for k in PARTS:
        rows[k, "hers"] = make(w, "part" + k, by=ana, case=case)
        rows[k, "a colleague's"] = make(w, "part" + k, case=case)
        rows[k, "closed"] = make(w, "part" + k, by=ana, case=case)
        w.raw("PATCH", f"{w.sets['part' + k]}({rows[k, 'closed']})", {"statecode": 1, "statuscode": 2})
    subs = {k: make(w, "sub" + k, by=ana, **{"part" + k: rows[k, "hers"]}) for k in ("today", "lastowner")}
    subs2 = {k: make(w, "sub" + k, **{"part" + k: rows[k, "a colleague's"]}) for k in ("today", "lastowner")}
    checks("Before: Ana owns the case", [(f"Ana opens the colleague's part, {k}", lambda k=k: ana.sees("part" + k, rows[k, "a colleague's"]), "no" if k == "plain" else "yes") for k in PARTS])
    give(w, "case", case, ben.principal)
    for k in PARTS:
        rows[k, "added after"] = make(w, "part" + k, case=case)
    checks("2, 3 and 18. Ben is given the case", [("Ben opens the case", lambda: ben.sees("case", case), "yes")] +
           [(f"Ben opens the part, {k}: {n}", lambda k=k, r=r: ben.sees("part" + k, r), "no" if k == "plain" else "yes") for (k, n), r in rows.items()] +
           [(f"Ben opens the part of Ana's part, {k}", lambda k=k: ben.sees("sub" + k, subs[k]), "yes") for k in subs] +
           [(f"Ben opens the part of the colleague's part, {k}", lambda k=k: ben.sees("sub" + k, subs2[k]), "yes") for k in subs])
    names = {ana.id: "Ana", ben.id: "Ben", w.me: "colleague"}
    say("\n  Who owns each part now")
    for (k, n), r in rows.items():
        say(f"    {k}, {n}: {names.get(owner(w, 'part' + k, r))}")
    for k in subs:
        say(f"    part of Ana's part, {k}: {names.get(owner(w, 'sub' + k, subs[k]))}")
    checks("4. Ana, after the case moved on", [("Ana opens the case", lambda: ana.sees("case", case), "no")] +
           [(f"Ana opens the part, {k}: {n}", lambda k=k, r=r: ana.sees("part" + k, r), "yes" if (k in ("today", "plain") and n in ("hers", "closed")) else "no") for (k, n), r in rows.items()])

    # Test 4: a team's case is picked up, then handed on.
    queue = w.team("Queue Team")
    case = make(w, "case", owner=queue)
    q = {k: make(w, "part" + k, owner=queue, case=case) for k in PARTS}
    checks("4. A queue's case, before anyone picks it up", [("Ana opens it", lambda: ana.sees("case", case), "no")])
    give(w, "case", case, ana.principal)
    checks("4. Ana picks it up", [("Ana opens the case", lambda: ana.sees("case", case), "yes")] + [(f"Ana opens the queue's part, {k}", lambda k=k: ana.sees("part" + k, q[k]), "no" if k == "plain" else "yes") for k in PARTS])
    say("  Who owns each part: " + ", ".join(f"{k} {'Ana' if owner(w, 'part' + k, q[k]) == ana.id else 'the queue'}" for k in PARTS))
    mine = {k: make(w, "part" + k, by=ana, case=case) for k in PARTS}
    give(w, "case", case, ben.principal)
    checks("4. Ana hands it to Ben", [("Ana opens the case", lambda: ana.sees("case", case), "no"), ("Ben opens the case", lambda: ben.sees("case", case), "yes")] +
           [(f"Ben opens the queue's part, {k}", lambda k=k: ben.sees("part" + k, q[k]), "no" if k == "plain" else "yes") for k in PARTS] +
           [(f"Ana opens the queue's part, {k}", lambda k=k: ana.sees("part" + k, q[k]), "no") for k in PARTS] +
           [(f"Ana opens her own part, {k}", lambda k=k: ana.sees("part" + k, mine[k]), "yes" if k in ("today", "plain") else "no") for k in PARTS])

    # Test 6: an approver, by sharing.
    case = make(w, "case", by=ana)
    part = make(w, "parttoday", by=ana, case=case)
    share(w, "case", case, ben.principal, "ReadAccess,WriteAccess")
    checks("6. The case is shared with Ben, to approve", [("Ben opens it", lambda: ben.sees("case", case), "yes"), ("Ben changes it", lambda: ben.changes("case", case), "yes"),
           ("Ben opens its part", lambda: ben.sees("parttoday", part), "yes")])
    unshare(w, "case", case, ben.principal)
    checks("6. Sharing ends", [("Ben opens it", lambda: ben.sees("case", case), "no"), ("Ben opens its part", lambda: ben.sees("parttoday", part), "no"),
           ("Ana still owns it", lambda: "yes" if owner(w, "case", case) == ana.id else "no", "yes")])


def handover():
    """What lets a new owner open the parts that were already there, without giving them every part."""
    w, ana, ben = load()
    fresh(w, ana, ben)
    queue = w.team("Queue Team")

    def start(by=ana, team=False):
        c = make(w, "case", by=by) if not team else make(w, "case", owner=queue)
        parts = {(k, n): make(w, "part" + k, by=ana if n == "Ana's" and not team else None, case=c) for k in ("today", "lastowner") for n in ("Ana's", "a colleague's")}
        subs = {k: make(w, "sub" + k, **{"part" + k: parts[k, "a colleague's"]}) for k in ("today", "lastowner")}
        return c, parts, subs

    def opens(person, parts, subs, want):
        return [(f"{person.name} opens the part, {k}: {n}", lambda k=k, r=r: person.sees("part" + k, r), want) for (k, n), r in parts.items()] + \
               [(f"{person.name} opens the part of a colleague's part, {k}", lambda k=k, r=r: person.sees("sub" + k, r), want) for k, r in subs.items()]

    case, parts, subs = start()
    give(w, "case", case, ben.principal)
    share(w, "case", case, ben.principal, "ReadAccess,WriteAccess,AppendAccess,AppendToAccess")
    checks("Given to Ben, then shared with Ben", opens(ben, parts, subs, "yes"))
    give(w, "case", case, ana.principal)
    checks("Given back to Ana", [("Ben opens the case", lambda: ben.sees("case", case), "no")] + opens(ana, parts, subs, "yes"))
    unshare(w, "case", case, ben.principal)
    checks("Sharing with Ben ends", [("Ben opens the case", lambda: ben.sees("case", case), "no")] + opens(ben, {k: v for k, v in parts.items() if k[0] == "today"}, {"today": subs["today"]}, "no"))

    case, parts, subs = start()
    give(w, "case", case, ben.principal)
    on_record_team(w, ben, "case", case)
    checks("Given to Ben, who then joins the case's team", [("Ben opens the case", lambda: ben.sees("case", case), "yes")] + opens(ben, parts, subs, "yes"))
    later = make(w, "parttoday", by=ben, case=case)
    checks("On the team too", [("Ben opens a part added later", lambda: ben.sees("parttoday", later), "yes")])
    give(w, "case", case, ana.principal)
    on_record_team(w, ana, "case", case)
    on_record_team(w, ben, "case", case, False)
    checks("Given back to Ana, who joins the team as Ben leaves", [("Ana opens the case", lambda: ana.sees("case", case), "yes"), ("Ben opens the case", lambda: ben.sees("case", case), "no")] +
           opens(ana, parts, subs, "yes") + opens(ben, {k: v for k, v in parts.items() if k[0] == "today"}, {"today": subs["today"]}, "no"))

    case, parts, subs = start()
    on_record_team(w, ben, "case", case)
    give(w, "case", case, ben.principal)
    checks("Ben joins the team, then is given the case", [("Ben opens the case", lambda: ben.sees("case", case), "yes")] + opens(ben, parts, subs, "yes"))

    case, parts, subs = start(team=True)
    checks("A queue owns the case, and colleagues made its parts", [("Ana opens the case", lambda: ana.sees("case", case), "no")])
    give(w, "case", case, ana.principal)
    checks("Ana picks it up", [("Ana opens the case", lambda: ana.sees("case", case), "yes")] + opens(ana, parts, subs, "yes"))


def requester():
    w, ana, ben = load()
    fresh(w, ana, ben)
    for role, covers in ((STAFF, "yes"), (REQUESTER, "no")):
        ana.roles(["Basic User", STAFF])
        case = make(w, "case", by=ana)
        give(w, "case", case, ben.principal)
        request = make(w, "request", by=ana)
        apart = make(w, "case", by=ben)
        w.raw("PATCH", f"{w.sets['case']}({apart})", {"appbase_AtRequest@odata.bind": f"/{w.sets['request']}({request})"})
        notes = {k: make(w, "part" + k, by=ben, case=case) for k in PARTS}
        ana.roles(["Basic User", role])
        title = "works with these cases too" if covers == "yes" else "only asks"
        checks(f"5. Ana asked and {title}. Before sharing back", [("Ana opens the request", lambda: ana.sees("case", case), "no")])
        share(w, "case", case, ana.principal, "ReadAccess")
        later = {k: make(w, "part" + k, by=ben, case=case) for k in PARTS}
        checks(f"5. Ana asked and {title}. Shared back, to read", [("Ana opens the request", lambda: ana.sees("case", case), "yes"), ("Ana changes it", lambda: ana.changes("case", case), "no")] +
               [(f"Ana opens a staff note, {k}", lambda k=k: ana.sees("part" + k, notes[k]), "no" if k == "plain" else covers) for k in PARTS] +
               [(f"Ana opens a staff note added later, {k}", lambda k=k: ana.sees("part" + k, later[k]), "no" if k == "plain" else covers) for k in PARTS] +
               [("With two records, Ana opens her request", lambda: ana.sees("request", request), "yes"), ("With two records, Ana opens the case", lambda: ana.sees("case", apart), "no")])


def both_parents(w, ana):
    """After the import, does sharing really pass down from both kinds of case?"""
    c, o = make(w, "case"), make(w, "othercase")
    code, m = tried(w.raw, "POST", w.sets["both"], {"appbase_name": "TEMP both", "appbase_AtCase@odata.bind": f"/{w.sets['case']}({c})",
                                                   "appbase_AtOthercase@odata.bind": f"/{w.sets['othercase']}({o})"})
    say("\n7. A record that names both:", code, "" if code == 200 else m)
    under = {"the first": make(w, "both", case=c), "the second": make(w, "both", othercase=o)}
    share(w, "othercase", o, ana.principal)
    checks("7. The second kind of case is shared with Ana", [(f"Ana opens a record under {n}", lambda x=x: ana.sees("both", x), "no" if n == "the first" else "yes") for n, x in under.items()])
    share(w, "case", c, ana.principal)
    checks("7. The first is shared too", [(f"Ana opens a record under {n}", lambda x=x: ana.sees("both", x), "yes") for n, x in under.items()])


def appeals():
    w, ana, ben = load()
    fresh(w, ana, ben)

    say("\n7. Two parents that both pass sharing down")
    one, two = f"{T}both_AtCase", f"{T}both_AtOthercase"
    b = Kept(ENV, solution=SOLUTION + "b")
    cascade(w, one, "NoCascade", "NoCascade"), cascade(w, two, "NoCascade", "NoCascade")
    say("  first alone:", cascade(w, two, "Cascade", "NoCascade")[0])
    table = w.a.get(f"EntityDefinitions(LogicalName='{T}both')?$select=MetadataId")["MetadataId"]
    column = w.a.get(f"EntityDefinitions(LogicalName='{T}both')/Attributes(LogicalName='{T}othercase')?$select=MetadataId")["MetadataId"]
    for cid, ctype, extra in ((table, 1, {"DoNotIncludeSubcomponents": True}), (column, 2, {})):
        tried(b.call, "POST", "AddSolutionComponent", {"ComponentId": cid, "ComponentType": ctype, "SolutionUniqueName": b.solution, "AddRequiredComponents": False, **extra}, None, False)
    w.a.publish_all()
    zipped = w.raw("POST", "ExportSolution", {"SolutionName": b.solution, "Managed": False})["ExportSolutionFile"]
    say("  exported the second module:", len(base64.b64decode(zipped)), "bytes")
    say("  second alone:", cascade(w, two, "NoCascade", "NoCascade")[0], cascade(w, one, "Cascade", "NoCascade")[0])
    code, m = cascade(w, two, "Cascade", "NoCascade")
    results.append(code != 200)
    say("  both, set by script:", code, "" if code == 200 else m)
    say("  the second module, imported on top:")
    code, m = tried(w.raw, "POST", "ImportSolution", {"OverwriteUnmanagedCustomizations": True, "PublishWorkflows": False, "CustomizationFile": zipped, "ImportJobId": "11111111-1111-4111-8111-%012d" % int(time.time())})
    say("   ", code, "" if code == 200 else m[:600])
    for r in (one, two):
        cc = w.a.get(f"RelationshipDefinitions(SchemaName='{r}')/Microsoft.Dynamics.CRM.OneToManyRelationshipMetadata")["CascadeConfiguration"]
        say(f"    {r}: share {cc['Share']}, reparent {cc['Reparent']}")

    both_parents(w, ana)

    pair = lambda: (lambda c: (c, make(w, "appeal", case=c), make(w, "parttoday", case=c)))(make(w, "case"))
    (cx, ax, px), (cy, ay, py) = pair(), pair()
    team = on_record_team(w, ana, "case", cx)["AccessTeamId"]
    on_record_team(w, ben, "case", cy)
    code, m = tried(share, w, "appeal", ax, ("team", team))
    say("\n8. Sharing the appeal with the case's automatic team:", code, "" if code == 200 else m)
    checks("8. The automatic team", [("Ana opens her case", lambda: ana.sees("case", cx), "yes"), ("Ana opens its part", lambda: ana.sees("parttoday", px), "yes"),
           ("Ana opens its appeal", lambda: ana.sees("appeal", ax), "no"), ("Ben opens Ana's appeal", lambda: ben.sees("appeal", ax), "no")])
    if code == 200:
        unshare(w, "appeal", ax, ("team", team))
    on_record_team(w, ana, "appeal", ax)
    checks("8. The appeal's own automatic team", [("Ana opens the appeal", lambda: ana.sees("appeal", ax), "yes"), ("Ben opens it", lambda: ben.sees("appeal", ax), "no")])
    on_record_team(w, ana, "appeal", ax, False)
    checks("8. Ana leaves it", [("Ana opens the appeal", lambda: ana.sees("appeal", ax), "no")])

    (cx, ax, px), (cy, ay, py) = pair(), pair()
    made = []
    for n, (c, ap) in enumerate(((cx, ax), (cy, ay))):
        r = w.raw("POST", "teams", {"name": f"TEMP case team {n} {int(time.time())}", "teamtype": 1, "businessunitid@odata.bind": f"/businessunits({w.office('Office A')})",
                  "administratorid@odata.bind": f"/systemusers({w.me})"}, {"Prefer": "return=representation"})
        made.append(("team", r["teamid"]))
        for kind, rid in (("case", c), ("appeal", ap)):
            share(w, kind, rid, made[n], "ReadAccess,WriteAccess,AppendAccess,AppendToAccess")
    member(w, made[0], ana), member(w, made[1], ben)
    later = make(w, "parttoday", case=cx)
    all_x = {"case": ("case", cx), "appeal": ("appeal", ax), "part": ("parttoday", px), "part added later": ("parttoday", later)}
    checks("9. A team we make for each case", [(f"Ana opens her {n}", lambda v=v: ana.sees(*v), "yes") for n, v in all_x.items()] + [(f"Ben opens Ana's {n}", lambda v=v: ben.sees(*v), "no") for n, v in all_x.items()] +
           [("Ben opens his appeal", lambda: ben.sees("appeal", ay), "yes"), ("Ana opens Ben's", lambda: ana.sees("appeal", ay), "no")])
    member(w, made[0], ana, False), member(w, made[0], ben)
    checks("9. Ben replaces Ana on her case's team", [(f"Ana opens the {n}", lambda v=v: ana.sees(*v), "no") for n, v in all_x.items()] + [(f"Ben opens the {n}", lambda v=v: ben.sees(*v), "yes") for n, v in all_x.items()])
    member(w, made[0], ben, False)
    say("  With nobody left, the team is", "still there" if w.one("teams", "teamid", f"teamid eq {made[0][1]}") else "gone")
    member(w, made[0], ana)
    checks("9. Ana rejoins the empty team", [(f"Ana opens the {n}", lambda v=v: ana.sees(*v), "yes") for n, v in all_x.items()])

    office = w.team("Team A")
    tried(member, w, office, ana)
    first, second = make(w, "appeal", owner=office, case=cx), make(w, "appeal", owner=office, case=cy)
    checks("10. An office's team owns the appeals", [("Ana, on the team, opens one", lambda: ana.sees("appeal", first), "yes"), ("Ana opens the other case's", lambda: ana.sees("appeal", second), "yes"), ("Ben, not on it, opens one", lambda: ben.sees("appeal", first), "no")])
    member(w, office, ana, False)


def lists():
    w, ana, ben = load()
    fresh(w, ana, ben)
    org, team = make(w, "list"), make(w, "teamlist", owner=w.team("Reference Data"))
    ben.roles(["Basic User", LISTS])
    checks("15. A list the agency owns, and one a team owns", [x for k, r in (("list", org), ("teamlist", team)) for x in (
        (f"{k}: staff read it", lambda k=k, r=r: ana.sees(k, r), "yes"), (f"{k}: staff change it", lambda k=k, r=r: ana.changes(k, r), "no"),
        (f"{k}: the list manager reads it", lambda k=k, r=r: ben.sees(k, r), "yes"), (f"{k}: the list manager changes it", lambda k=k, r=r: ben.changes(k, r), "yes"))])

    case = make(w, "case")
    code, m = tried(give, w, "case", case, w.team("No Role Team"))
    say("\n16. Giving a record to a team with no role:", code, m if code != 200 else "")
    results.append(code != 200)
    code, m = tried(give, w, "case", case, w.team("Queue Team"))
    say("16. To a team with one:", code, m if code != 200 else "")
    results.append(code == 200)

    named, unnamed = make(w, "case", owner=ana.principal), make(w, "case")
    checks("17. Records a script makes", [("Ana opens the one that names her", lambda: ana.sees("case", named), "yes"), ("Ana opens the one that names nobody", lambda: ana.sees("case", unnamed), "no")])
    org = w.a.get("organizations?$select=sharetopreviousowneronassign,orgdborgsettings")["value"][0]
    say("\n19. Share with the last owner:", org["sharetopreviousowneronassign"])
    results.append(org["sharetopreviousowneronassign"] is False)


def environment_setting(w, tag, on):
    org = w.a.get("organizations?$select=organizationid,orgdborgsettings")["value"][0]
    x = org["orgdborgsettings"] or "<OrgSettings></OrgSettings>"
    old = x.split(f"<{tag}>")[1].split("<")[0] if f"<{tag}>" in x else "not set"
    new = f"<{tag}>{str(on).lower()}</{tag}>"
    x = x.replace(f"<{tag}>{old}</{tag}>", new) if old != "not set" else x.replace("</OrgSettings>", new + "</OrgSettings>")
    w.raw("PATCH", f"organizations({org['organizationid']})", {"orgdborgsettings": x})
    say(f"\n{tag}: was {old}, now {str(on).lower()}")


def offices():
    w, ana, ben = load()
    fresh(w, ana, ben)
    A, B = w.office("Office A"), w.office("Office B")
    ta, tb = w.team("Team A"), w.team("Team B")
    ana.roles(["Basic User", SUPERVISOR])
    ben.office(B)
    ben.roles(["Basic User", STAFF])
    ina, inb = make(w, "case", owner=ta), make(w, "case", owner=tb)
    checks("11. Ana supervises Office A", [("Ana opens Office A's case", lambda: ana.sees("case", ina), "yes"), ("Ana opens Office B's", lambda: ana.sees("case", inb), "no")])

    share(w, "case", inb, ana.principal)
    checks("12. Office B's record is shared with Ana", [("Ana opens it", lambda: ana.sees("case", inb), "yes")])
    give(w, "case", inb, ben.principal)
    checks("12. It gets a new owner in Office B", [("Ana still opens it", lambda: ana.sees("case", inb), "yes")])

    names = {A: "Office A", B: "Office B", w.root: "the main office"}
    unit = lambda r: names[w.a.get(f"{w.sets['case']}({r})?$select=_owningbusinessunit_value")["_owningbusinessunit_value"]]
    for across, moves in ((False, True), (True, True), (True, False)):
        environment_setting(w, "EnableOwnershipAcrossBusinessUnits", across)
        environment_setting(w, "AlwaysMoveRecordToOwnerBusinessUnit", moves)
        time.sleep(60)
        r = make(w, "case", owner=ta)
        before = unit(r)
        give(w, "case", r, ben.principal)
        say(f"  {before}'s record goes to Ben in Office B. It now belongs to {unit(r)}.")
        checks("13. Who opens it", [("Ben, its owner", lambda: ben.sees("case", r), "yes"), ("Office A's supervisor", lambda: ana.sees("case", r), "no" if moves else "yes")])
    environment_setting(w, "AlwaysMoveRecordToOwnerBusinessUnit", True)

    directory_b = w.one("roles", "roleid", f"name eq '{DIRECTORY}' and _businessunitid_value eq {B}")
    tried(w.raw, "POST", f"teams({tb[1]})/teamroles_association/$ref", {"@odata.id": f"{w.a.url}api/data/v9.2/roles({directory_b})"})
    staff, public = make(w, "contact"), make(w, "contact", owner=tb)
    say(f"\n14. The staff contact belongs to the main office, the public one to Office B")
    for p in (ana, ben):
        p.roles(["Basic User", STAFF])
        rid = w.one("roles", "roleid", f"name eq '{DIRECTORY}' and _businessunitid_value eq {w.root}")
        code, m = tried(w.raw, "POST", f"systemusers({p.id})/systemuserroles_association/$ref", {"@odata.id": f"{w.a.url}api/data/v9.2/roles({rid})"})
        say(f"  {p.name} gets the main office's directory role: {code} {m if code != 200 else ''}")
    w.raw("POST", f"systemusers({ben.id})/systemuserroles_association/$ref", {"@odata.id": f"{w.a.url}api/data/v9.2/roles({directory_b})"})
    checks("14. Splitting contacts", [("Ana, in Office A, opens the staff contact", lambda: ana.sees("contact", staff), "yes"), ("Ana opens the public one", lambda: ana.sees("contact", public), "no"),
           ("Ben, in Office B, opens the staff contact", lambda: ben.sees("contact", staff), "yes"), ("Ben opens the public one", lambda: ben.sees("contact", public), "yes")])


def cleanup():
    w = World()
    sets = {k: w.a.get(f"EntityDefinitions(LogicalName='{T + k}')?$select=EntitySetName")["EntitySetName"] for k in TABLES}
    gone = 0
    for k in sorted(TABLES, key=lambda k: not k.startswith(("sub", "part", "appeal"))):
        for r in w.a.all(f"{sets[k]}?$select={T}{k}id&$filter=startswith(appbase_name,'TEMP')"):
            w.a.delete(f"{sets[k]}({r[f'{T}{k}id']})")
            gone += 1
    for r in w.a.all("contacts?$select=contactid&$filter=startswith(lastname,'TEMP')"):
        w.a.delete(f"contacts({r['contactid']})")
    for r in w.a.all("teams?$select=teamid&$filter=startswith(name,'TEMP')"):
        w.a.delete(f"teams({r['teamid']})")
    say(f"deleted {gone} records; one parent for AT Both again: {cascade(w, f'{T}both_AtOthercase', 'NoCascade', 'NoCascade')[0]}")


if __name__ == "__main__":
    group = {f.__name__: f for f in (setup, cases, handover, requester, appeals, lists, offices, cleanup)}
    if len(sys.argv) != 2 or sys.argv[1] not in group:
        raise SystemExit(__doc__)
    start = time.time()
    group[sys.argv[1]]()
    if results:
        say(f"\n{sum(results)} of {len(results)} as expected, in {time.time() - start:.0f} seconds")
