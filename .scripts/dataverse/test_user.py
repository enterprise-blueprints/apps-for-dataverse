"""Act as a test user, to check what a security role lets someone do.

    from test_user import TestUser
    user = TestUser("DOMAINS")
    user.set_roles(["Basic User", "Investigations - Special Agent"])
    user.call("GET", "appbase_investigations?$select=appbase_name")   # -> (200, {...}) or (403, "message")

An administrator sees everything, so a role can only be tested as someone else. The test user is an
application user: an app registration added to the environment, which needs no license. Its client ID and
secret are in .config/test-identity.json (see .config/test-identity-template.json), which git ignores.
TestUser adds it to the environment the first time. Roles and sharing are set as you, through Dataverse.

See "Testing roles" in docs/building.md.
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

from dv import ROOT, Dataverse

IDENTITY = ROOT / ".config" / "test-identity.json"


class TestUser:
    def __init__(self, env):
        if not IDENTITY.exists():
            raise SystemExit(f"No {IDENTITY.relative_to(ROOT)}. Copy .config/test-identity-template.json to it and fill it in.")
        self.cfg = json.loads(IDENTITY.read_text())
        self.admin = Dataverse(env)
        self.url = self.admin.url
        self._token, self._expires = None, 0
        self.root_bu = self.admin.get("businessunits?$select=businessunitid&$filter=_parentbusinessunitid_value eq null")["value"][0]["businessunitid"]
        found = self.admin.get(f"systemusers?$select=systemuserid&$filter=applicationid eq {self.cfg['client_id']}")["value"]
        if not found:
            self.admin.call("POST", "systemusers", {"applicationid": self.cfg["client_id"],
                            "businessunitid@odata.bind": f"/businessunits({self.root_bu})"}, in_solution=False)
            found = self.admin.get(f"systemusers?$select=systemuserid&$filter=applicationid eq {self.cfg['client_id']}")["value"]
            print("added the test user to", self.url)
        self.id = TestUser.last = found[0]["systemuserid"]

    def token(self):
        if self._expires < time.time() + 60:
            body = urllib.parse.urlencode({"grant_type": "client_credentials", "client_id": self.cfg["client_id"],
                                           "client_secret": self.cfg["client_secret"], "scope": self.url + ".default"}).encode()
            r = json.load(urllib.request.urlopen(f"https://login.microsoftonline.com/{self.cfg['tenant']}/oauth2/v2.0/token", body))
            self._token, self._expires = r["access_token"], time.time() + r["expires_in"]
        return self._token

    def call(self, method, path, body=None, headers=None):
        """Call the Web API as the test user. Returns (status, parsed JSON) or (status, Dataverse's error message)."""
        h = {"Authorization": "Bearer " + self.token(), "Content-Type": "application/json", "Accept": "application/json",
             "OData-Version": "4.0", "OData-MaxVersion": "4.0", **(headers or {})}
        url = self.url + "api/data/v9.2/" + urllib.parse.quote(path, safe="/?&=$(),.'@:%")
        data = None if body is None else json.dumps(body).encode()
        for attempt in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, method=method, data=data, headers=h), timeout=120) as r:
                    raw = r.read()
                    return r.status, (json.loads(raw) if raw else {})
            except urllib.error.HTTPError as e:
                try:
                    return e.code, json.loads(e.read())["error"]["message"]
                except Exception:
                    return e.code, str(e)
            except (urllib.error.URLError, TimeoutError) as e:
                if attempt == 3:
                    raise
                print(f"  retrying after: {e}", flush=True)
                time.sleep(10)

    def count(self, entity_set):
        """How many records the test user can read, "denied" for a 403, or the status and message of any other error."""
        status, r = self.call("GET", f"{entity_set}?$select=createdon")
        if status == 200:
            return len(r["value"])
        return "denied" if status == 403 else f"error {status}: {str(r)[:200]}"

    def set_profiles(self, names):
        """Give the user exactly these field security profiles, which show secured columns."""
        now = {p["name"]: p["fieldsecurityprofileid"] for p in self.admin.get(
            f"systemusers({self.id})/systemuserprofiles_association?$select=name,fieldsecurityprofileid")["value"]}
        for name in set(names) - set(now):
            pid = self.admin.get(f"fieldsecurityprofiles?$select=fieldsecurityprofileid&$filter=name eq '{name}'")["value"][0]["fieldsecurityprofileid"]
            self.admin.call("POST", f"fieldsecurityprofiles({pid})/systemuserprofiles_association/$ref",
                            {"@odata.id": f"{self.url}api/data/v9.2/systemusers({self.id})"}, in_solution=False)
        for name in set(now) - set(names):
            self.admin.call("DELETE", f"fieldsecurityprofiles({now[name]})/systemuserprofiles_association({self.id})/$ref", in_solution=False)

    def set_roles(self, names, readable=()):
        """Give the test user exactly these roles, by name, from the root business unit. readable names entity sets the new
        roles let the user read: it waits until none is denied any more, for up to two minutes, because Dataverse keeps
        serving a user's old privileges for a while."""
        have = self.admin.get(f"systemusers({self.id})/systemuserroles_association?$select=roleid,name")["value"]
        for r in have:
            if r["name"] not in names:
                self.admin.call("DELETE", f"systemusers({self.id})/systemuserroles_association({r['roleid']})/$ref", in_solution=False)
        for n in set(names) - {r["name"] for r in have}:
            rid = self.admin.get(f"roles?$select=roleid&$filter=name eq '{n}' and _businessunitid_value eq {self.root_bu}")["value"][0]["roleid"]
            self.admin.call("POST", f"systemusers({self.id})/systemuserroles_association/$ref",
                            {"@odata.id": f"{self.url}api/data/v9.2/roles({rid})"}, in_solution=False)
        time.sleep(15)  # privileges are cached for a few seconds, sometimes longer than 5
        end = time.time() + 120
        while readable and time.time() < end and any(self.count(s) == "denied" for s in readable):
            time.sleep(10)

    def record_team(self, table, record_id, template_id, join=True):
        """Add the test user to a record's access team, or take them off it."""
        action = "AddUserToRecordTeam" if join else "RemoveUserFromRecordTeam"
        self.admin.call("POST", f"systemusers({self.id})/Microsoft.Dynamics.CRM.{action}", {
            "Record": {"@odata.type": f"Microsoft.Dynamics.CRM.{table}", f"{table}id": record_id},
            "TeamTemplate": {"@odata.type": "Microsoft.Dynamics.CRM.teamtemplate", "teamtemplateid": template_id}}, in_solution=False)
        time.sleep(3)

    def share(self, table, record_id, rights="ReadAccess,WriteAccess", grant=True):
        """Share a record with the test user, or stop sharing it."""
        target = {"@odata.type": f"Microsoft.Dynamics.CRM.{table}", f"{table}id": record_id}
        user = {"@odata.type": "Microsoft.Dynamics.CRM.systemuser", "systemuserid": self.id}
        if grant:
            self.admin.call("POST", "GrantAccess", {"Target": target, "PrincipalAccess": {"Principal": user, "AccessMask": rights}}, in_solution=False)
        else:
            self.admin.call("POST", "RevokeAccess", {"Target": target, "Revokee": user}, in_solution=False)
        time.sleep(3)
