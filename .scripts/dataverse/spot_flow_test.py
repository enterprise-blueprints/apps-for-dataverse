"""Try whether a cloud flow can hand out the numbered spots in a class, on the made-up tables from place_test.py.

    python .scripts/dataverse/spot_flow_test.py rehearse 20    the flow's steps, done by this script for 20 people at once
    python .scripts/dataverse/spot_flow_test.py line 20        the same, one person at a time, always whoever has waited longest
    python .scripts/dataverse/spot_flow_test.py draft          save the flow, turned off, to check that Dataverse accepts it
    python .scripts/dataverse/spot_flow_test.py start many     turn the flow on, working on many people at once
    python .scripts/dataverse/spot_flow_test.py start one      turn the flow on, always answering whoever has waited longest
    python .scripts/dataverse/spot_flow_test.py rush 20        20 people sign up at once, and the flow answers
    python .scripts/dataverse/spot_flow_test.py stop           turn the flow off
    python .scripts/dataverse/spot_flow_test.py cleanup        turn it off, and delete it and the records the tests made

docs/proposals/place-booking-test.md has the results. Run place_test.py setup first. start needs a Dataverse connection in the test
environment, and only a person can make one: in the maker portal, pick the environment, then Connections, New connection,
Microsoft Dataverse. Run stop when you're done, because the flow answers every new row in the table.
"""
import json
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import place_test as p
from access_test import say, tried
from legal_test import expect

FLOW, REFERENCE, API = "Spot Test - Give Out Spots", "appbase_SpotTest", "shared_commondataserviceforapps"
NUMBER, MARK = "appbase_spotnumber", "appbase_timesbooked"  # the class's size sits in the place's spare number column
WAITING, GOT, FULL = "TEMP waiting", "TEMP got one", "TEMP full"


def definition(one_at_a_time):
    def dv(operation, after=None, **parameters):
        return {"type": "OpenApiConnection", "runAfter": after or {}, "inputs": {
            "host": {"apiId": f"/providers/Microsoft.PowerApps/apis/{API}", "connectionName": API, "operationId": operation},
            "authentication": "@parameters('$authentication')", "parameters": parameters}}

    who = f"@first(outputs('Next_in_line')?['body/value'])?['{p.SPOT}id']" if one_at_a_time else f"@triggerOutputs()?['body/{p.SPOT}id']"
    room = "triggerOutputs()?['body/_appbase_place_value']"
    done = lambda after: {"type": "SetVariable", "runAfter": after, "inputs": {"name": "Answered", "value": True}}
    spots, places = p.SPOT + "s", p.PLACE + "s"
    trigger = {"type": "OpenApiConnectionWebhook", "inputs": {
        "host": {"apiId": f"/providers/Microsoft.PowerApps/apis/{API}", "connectionName": API, "operationId": "SubscribeWebhookTrigger"},
        "authentication": "@parameters('$authentication')",
        "parameters": {"subscriptionRequest/message": 1, "subscriptionRequest/entityname": p.SPOT, "subscriptionRequest/scope": 4}}}
    if one_at_a_time:
        trigger["runtimeConfiguration"] = {"concurrency": {"runs": 1, "maximumWaitingRuns": 100}}
    loop = {
        "Spots_taken": dv("ListRecords", entityName=spots, **{"$select": NUMBER, "$filter": f"_appbase_place_value eq @{{{room}}} and {NUMBER} ne null"}),
        "Their_numbers": {"type": "Select", "runAfter": {"Spots_taken": ["Succeeded"]}, "inputs": {"from": "@outputs('Spots_taken')?['body/value']", "select": f"@item()?['{NUMBER}']"}},
        "Spots_open": {"type": "Query", "runAfter": {"Their_numbers": ["Succeeded"]}, "inputs": {
            "from": f"@range(1, int(outputs('Get_the_class')?['body/{MARK}']))", "where": "@not(contains(body('Their_numbers'), item()))"}},
        "Is_it_full": {"type": "If", "runAfter": {"Spots_open": ["Succeeded"]}, "expression": {"and": [{"equals": ["@length(body('Spots_open'))", 0]}]},
                       "actions": {"Say_it_is_full": dv("UpdateOnlyRecord", entityName=spots, recordId=who, **{"item/appbase_name": FULL}),
                                   "Answered_full": done({"Say_it_is_full": ["Succeeded"]})},
                       "else": {"actions": {
                           "Take_the_first_one": dv("UpdateOnlyRecord", entityName=spots, recordId=who, **{f"item/{NUMBER}": "@first(body('Spots_open'))", "item/appbase_name": GOT}),
                           "Answered_got_one": done({"Take_the_first_one": ["Succeeded"]}),
                           "Someone_was_faster": {"type": "IncrementVariable", "runAfter": {"Take_the_first_one": ["Failed"]}, "inputs": {"name": "Tries", "value": 1}}}}}}
    start = lambda name, kind, value, after: {"type": "InitializeVariable", "runAfter": after, "inputs": {"variables": [{"name": name, "type": kind, "value": value}]}}
    before = {"Get_the_class": ["Succeeded"]}
    first = {}
    if one_at_a_time:  # answer whoever has waited longest, who may not be the person whose row started this run
        first = {"Next_in_line": dv("ListRecords", before, entityName=spots, **{"$select": p.SPOT + "id", "$filter": f"_appbase_place_value eq @{{{room}}} and appbase_name eq '{WAITING}'", "$orderby": "createdon asc", "$top": 1})}
        before = {"Next_in_line": ["Succeeded"]}
    return {"$schema": "https://schema.management.azure.com/providers/Microsoft.Logic/schemas/2016-06-01/workflowdefinition.json#", "contentVersion": "1.0.0.0",
            "parameters": {"$authentication": {"defaultValue": {}, "type": "SecureObject"}, "$connections": {"defaultValue": {}, "type": "Object"}},
            "triggers": {"When_someone_signs_up": trigger},
            "actions": {"Answered": start("Answered", "boolean", False, {}), "Tries": start("Tries", "integer", 1, {"Answered": ["Succeeded"]}),
                        "Get_the_class": dv("GetItem", {"Tries": ["Succeeded"]}, entityName=places, recordId=f"@{room}", **{"$select": MARK}), **first,
                        "Until_there_is_an_answer": {"type": "Until", "runAfter": before, "expression": "@equals(variables('Answered'), true)",
                                                     "limit": {"count": 60, "timeout": "PT30M"}, "actions": loop}}}


def connection(w):
    """The Dataverse connection someone made in the test environment."""
    env = w.a.get("RetrieveCurrentOrganization(AccessType=Microsoft.Dynamics.CRM.EndpointAccessType'Default')")["Detail"]["EnvironmentId"]
    az = shutil.which("az") or shutil.which("az.cmd")
    token = json.loads(subprocess.run([az, "account", "get-access-token", "--resource", "https://service.powerapps.com/"], capture_output=True, text=True, check=True).stdout)["accessToken"]
    url = "https://api.powerapps.com/providers/Microsoft.PowerApps/connections?api-version=2016-11-01&$filter=" + urllib.parse.quote(f"environment eq '{env}'")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"Authorization": "Bearer " + token}), timeout=60) as r:
        found = [c["name"] for c in json.load(r)["value"] if c["properties"]["apiId"].endswith("/" + API) and any(s.get("status") == "Connected" for s in c["properties"].get("statuses", []))]
    return found[0] if found else None


def flow(w):
    return w.one("workflows", "workflowid", f"name eq '{FLOW}' and category eq 5")


def save(w, one_at_a_time, connected=None):
    ref = w.one("connectionreferences", "connectionreferenceid", f"connectionreferencelogicalname eq '{REFERENCE.lower()}'")
    body = {"connectionreferencedisplayname": "Spot Test", "connectorid": f"/providers/Microsoft.PowerApps/apis/{API}", **({"connectionid": connected} if connected else {})}
    if ref:
        w.a.patch(f"connectionreferences({ref})", body)
    else:
        w.raw("POST", "connectionreferences", {"connectionreferencelogicalname": REFERENCE.lower(), **body})
    data = json.dumps({"properties": {"connectionReferences": {API: {"api": {"name": API}, "connection": {"connectionReferenceLogicalName": REFERENCE.lower()}, "runtimeSource": "embedded"}},
                                      "definition": definition(one_at_a_time)}, "schemaVersion": "1.0.0.0"})
    found = flow(w)
    if found:
        w.a.patch(f"workflows({found})", {"statecode": 0, "statuscode": 1})
        w.a.patch(f"workflows({found})", {"clientdata": data})
    else:
        w.raw("POST", "workflows", {"category": 5, "name": FLOW, "type": 1, "primaryentity": "none", "clientdata": data})
    return flow(w)


def draft():
    w = p.load()
    say(f"saved, turned off: {bool(save(w, False))}")


def start(how):
    w = p.load()
    found = connection(w)
    if not found:
        raise SystemExit("There's no Dataverse connection in the test environment yet. The top of this file says how to make one.")
    w.a.patch(f"workflows({save(w, how == 'one', found)})", {"statecode": 1, "statuscode": 2})
    say(f"the flow is on, working on {'one person' if how == 'one' else 'many people'} at a time")


def stop():
    w = p.load()
    if flow(w):
        w.a.patch(f"workflows({flow(w)})", {"statecode": 0, "statuscode": 1})
    say("the flow is off")


def sign_ups(w, people):
    """A class with a place for one in four, and everyone's row, saved at the same moment."""
    size = max(people // 4, 1)
    room = p.place(w, "Class")
    w.raw("PATCH", f"{w.sets['place']}({room})", {MARK: size}, {"If-Match": "*"})
    gate = Barrier(people)

    def join(n):
        gate.wait()
        return w.raw("POST", w.sets["spot"], {"appbase_name": WAITING, "appbase_Place@odata.bind": f"/{w.sets['place']}({room})"}, {"Prefer": "return=representation"})[p.SPOT + "id"]

    return size, room, join


def answers(w, room):
    return w.a.all(f"{w.sets['spot']}?$select=appbase_name,{NUMBER},createdon,modifiedon&$filter=_appbase_place_value eq {room}&$orderby=createdon")


def judge(rows, size):
    got = [r[NUMBER] for r in rows if r[NUMBER]]
    expect(f"The {size} spots each go to one person", sorted(got) == list(range(1, size + 1)), sorted(got))
    expect("Everyone else hears it's full", sum(r["appbase_name"] == FULL for r in rows) == len(rows) - size, f"{sum(r['appbase_name'] == FULL for r in rows)}, and {sum(r['appbase_name'] == WAITING for r in rows)} with no answer")
    last = sorted(r["createdon"] for r in rows)[size - 1]  # times are to the second, so a tie counts as in order
    say(f"    spots that went to someone who saved later than a person who missed out: {sum(bool(r[NUMBER]) and r['createdon'] > last for r in rows)} of {size}")


def line(people):
    rehearse(people, True)


def rehearse(people, in_line=False):
    w = p.load()
    people = int(people)
    size, room, join = sign_ups(w, people)
    say(f"\n{people} people at once, {size} spots, with the flow's steps done by a script")

    def steps(n):
        return answer(join(n))

    def answer(mine):
        began = time.time()
        for tries in range(1, 61):
            taken = {r[NUMBER] for r in w.raw("GET", f"{w.sets['spot']}?$select={NUMBER}&$filter=_appbase_place_value eq {room} and {NUMBER} ne null")["value"]}
            free = [k for k in range(1, size + 1) if k not in taken]
            code, m = tried(w.raw, "PATCH", f"{w.sets['spot']}({mine})", {NUMBER: free[0], "appbase_name": GOT} if free else {"appbase_name": FULL}, {"If-Match": "*"})
            if code == 200:
                return tries, time.time() - began, None
            if code not in (409, 412):
                return tries, time.time() - began, f"{code} {m}"[:200]
        return tries, time.time() - began, "gave up"

    began = time.time()
    with ThreadPoolExecutor(people) as pool:
        if in_line:
            list(pool.map(join, range(people)))
            waiting = f"{w.sets['spot']}?$select={p.SPOT}id&$filter=_appbase_place_value eq {room} and appbase_name eq '{WAITING}'&$orderby=createdon asc&$top=1"
            got = [answer(w.raw("GET", waiting)["value"][0][p.SPOT + "id"]) for _ in range(people)]
        else:
            got = list(pool.map(steps, range(people)))
    expect("No step failed for another reason", not any(g[2] for g in got), [g[2] for g in got if g[2]][:2])
    judge(answers(w, room), size)
    say(f"    the last answer came within {time.time() - began:.1f} seconds, and the most tries were {max(g[0] for g in got)}")


def rush(people):
    w = p.load()
    people = int(people)
    size, room, join = sign_ups(w, people)
    say(f"\n{people} people at once, {size} spots, and the flow answers")
    began = time.time()
    with ThreadPoolExecutor(people) as pool:
        list(pool.map(join, range(people)))
    seen = 0
    while time.time() - began < 540:
        rows = answers(w, room)
        answered = sum(r["appbase_name"] != WAITING for r in rows)
        if answered != seen:
            say(f"    {time.time() - began:.0f} seconds: {answered} answered")
            seen = answered
        if answered == people:
            break
        time.sleep(2)
    judge(answers(w, room), size)
    say(f"    the last answer came within {time.time() - began:.0f} seconds")


def cleanup():
    w = p.load()
    if flow(w):
        stop()
        w.a.delete(f"workflows({flow(w)})")
    ref = w.one("connectionreferences", "connectionreferenceid", f"connectionreferencelogicalname eq '{REFERENCE.lower()}'")
    if ref:
        w.a.delete(f"connectionreferences({ref})")
    p.cleanup()


if __name__ == "__main__":
    group = {f.__name__: f for f in (rehearse, line, draft, start, rush, stop, cleanup)}
    if len(sys.argv) < 2 or sys.argv[1] not in group or len(sys.argv) != 2 + (sys.argv[1] in ("rehearse", "line", "start", "rush")):
        raise SystemExit(__doc__)
    began = time.time()
    group[sys.argv[1]](*sys.argv[2:])
    if p.t.results:
        say(f"\n{sum(p.t.results)} of {len(p.t.results)} as expected")
    say(f"took {time.time() - began:.0f} seconds")
