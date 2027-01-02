"""Try finding clashes between bookings of a place, and handing out the last spot, on made-up tables.

    python .scripts/dataverse/place_test.py setup       make the tables
    python .scripts/dataverse/place_test.py clash       does one search find a clash in the same, a bigger and a smaller place?
    python .scripts/dataverse/place_test.py together    what happens when two people book at the same moment?
    python .scripts/dataverse/place_test.py spots       can two people get the last spot in a class?
    python .scripts/dataverse/place_test.py clocks      does a 6 p.m. class stay at 6 when the clocks change?
    python .scripts/dataverse/place_test.py busy        how long does the search take with 5,000 bookings?
    python .scripts/dataverse/place_test.py cleanup     delete the records the tests made

docs/proposals/place-booking-test.md has the results. It runs in the environment that access_test.py made, as the administrator
only, so it doesn't change the two test people. Run busy by itself, because it fills the tables.
"""
import json
import sys
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier

import access_test as t
import schema as s
from access_test import say, tried
from legal_test import expect

t.SOLUTION, t.T = "appbase_placetest", "appbase_pb"
t.TABLES = {"place": "Place", "booking": "Booking", "spot": "Spot"}
PLACE, BOOKING, SPOT = ("appbase_pb" + k for k in t.TABLES)
ASKED, HELD, CANCELED = 1, 2, 3
DAY = datetime(2031, 5, 5)


def setup():
    w = t.World()
    a = w.a
    publisher = w.one("publishers", "publisherid", "uniquename eq 'accesstest'")
    if not w.one("solutions", "solutionid", f"uniquename eq '{t.SOLUTION}'"):
        w.raw("POST", "solutions", {"uniquename": t.SOLUTION, "friendlyname": t.SOLUTION, "version": "1.0.0.0", "publisherid@odata.bind": f"/publishers({publisher})"})
    for k, title in t.TABLES.items():
        s.table(a, "appbase_Pb" + k.title(), "PB " + title, "PB " + title + "s", audit=False)
    s.lookup(a, "appbase_PbPlace", "appbase_Parent", "PB Parent", PLACE)
    path = "RelationshipDefinitions(SchemaName='appbase_pbplace_Parent')/Microsoft.Dynamics.CRM.OneToManyRelationshipMetadata"
    for _ in range(12):  # a new relationship takes a moment to reach every server
        code, md = tried(a.get, path)
        if code == 200:
            break
        time.sleep(5)
    md = {k: v for k, v in md.items() if not k.startswith("@odata")}
    if not md["IsHierarchical"]:  # Core's Location has this on its parent too; it's what "above" and "under" need
        md.update({"@odata.type": "Microsoft.Dynamics.CRM.OneToManyRelationshipMetadata", "IsHierarchical": True})
        a.call("PUT", f"RelationshipDefinitions({md['MetadataId']})", md)
    for child in ("Booking", "Spot"):
        s.lookup(a, "appbase_Pb" + child, "appbase_Place", "PB Place", PLACE)
    for c, title in (("StartDateTime", "Start Date Time"), ("EndDateTime", "End Date Time")):
        s.column(a, "appbase_PbBooking", s.datetime("appbase_" + c, title))
    for table, c in (("Booking", "CanShare"), ("Booking", "Status"), ("Spot", "SpotNumber"), ("Place", "TimesBooked")):
        s.column(a, "appbase_Pb" + table, s.whole("appbase_" + c, c))
    if not a.get(f"EntityDefinitions(LogicalName='{SPOT}')/Keys?$select=SchemaName")["value"]:
        a.post(f"EntityDefinitions(LogicalName='{SPOT}')/Keys", {"SchemaName": "appbase_OneSpotEach", "DisplayName": s.label("One Spot Each"), "KeyAttributes": ["appbase_place", "appbase_spotnumber"]})
    a.publish_all()
    for _ in range(60):
        state = a.get(f"EntityDefinitions(LogicalName='{SPOT}')/Keys?$select=EntityKeyIndexStatus")["value"][0]["EntityKeyIndexStatus"]
        if state in ("Active", "Failed"):
            break
        time.sleep(5)
    say("the key that stops a repeated spot:", state)


def load():
    w = t.World()
    w.sets = {k: w.a.get(f"EntityDefinitions(LogicalName='{t.T + k}')?$select=EntitySetName")["EntitySetName"] for k in t.TABLES}
    return w


def stamp(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")


def place(w, name, parent=None):
    body = {"appbase_name": "TEMP " + name, **({"appbase_Parent@odata.bind": f"/{w.sets['place']}({parent})"} if parent else {})}
    return w.raw("POST", w.sets["place"], body, {"Prefer": "return=representation"})[PLACE + "id"]


def row(w, where, start, end, share=0, status=HELD):
    return {"appbase_name": "TEMP booking", "appbase_Place@odata.bind": f"/{w.sets['place']}({where})", "appbase_startdatetime": stamp(start),
            "appbase_enddatetime": stamp(end), "appbase_canshare": share, "appbase_status": status}


def book(w, where, start, end, share=0, status=HELD):
    return w.raw("POST", w.sets["booking"], row(w, where, start, end, share, status), {"Prefer": "return=representation"})[BOOKING + "id"]


def clashes(w, where, start, end, share=0, mine=None):
    """Every booking that clashes, found with one search: the same place, anything it's in, and anything inside it."""
    xml = (f"<fetch><entity name='{BOOKING}'><attribute name='{BOOKING}id'/><filter><condition attribute='appbase_startdatetime' operator='lt' value='{stamp(end)}'/>"
           f"<condition attribute='appbase_enddatetime' operator='gt' value='{stamp(start)}'/><condition attribute='appbase_status' operator='ne' value='{CANCELED}'/>"
           + ("<condition attribute='appbase_canshare' operator='eq' value='0'/>" if share else "")
           + (f"<condition attribute='{BOOKING}id' operator='ne' value='{mine}'/>" if mine else "")
           + f"</filter><link-entity name='{PLACE}' from='{PLACE}id' to='appbase_place'><filter type='or'><condition attribute='{PLACE}id' operator='eq-or-above' value='{where}'/>"
             f"<condition attribute='{PLACE}id' operator='eq-or-under' value='{where}'/></filter></link-entity></entity></fetch>")
    return {r[BOOKING + "id"] for r in w.raw("GET", f"{w.sets['booking']}?fetchXml={xml.replace('<', '%3C').replace('>', '%3E')}")["value"]}


def at(hour, day=0):
    return DAY + timedelta(days=day, hours=hour)


def clash():
    w = load()
    say("\nFinding a clash")
    park = place(w, "Park")
    field, lawn = place(w, "Field", park), place(w, "Lawn", park)
    north, south = place(w, "North half", field), place(w, "South half", field)
    first = book(w, field, at(10), at(12))

    def check(label, want, where, start, end, **k):
        got = clashes(w, where, start, end, **k)
        expect(label, (first in got) == want, "found" if first in got else "nothing found")

    check("The same place, with times that overlap", True, field, at(11), at(13))
    check("A time inside the other one", True, field, at(10.5), at(11))
    check("One that starts as the other ends", False, field, at(12), at(13))
    check("The same hours on another day", False, field, at(10, 1), at(12, 1))
    check("Half of a place that's booked whole", True, north, at(11), at(13))
    check("The whole park, two levels up from nothing smaller", True, park, at(11), at(13))
    check("Another place in the same park", False, lawn, at(11), at(13))
    check("Itself, after it's saved", False, field, at(10), at(12), mine=first)
    half = book(w, north, at(14), at(16))
    expect("The park sees a booking two levels down", half in clashes(w, park, at(15), at(17)))
    expect("One half doesn't clash with the other", half not in clashes(w, south, at(14), at(16)))
    picnic = book(w, lawn, at(10), at(12), share=1)
    expect("Two that can both share don't clash", picnic not in clashes(w, lawn, at(10), at(12), share=1))
    expect("One that can't share clashes with one that can", picnic in clashes(w, lawn, at(10), at(12), share=0))
    w.raw("PATCH", f"{w.sets['booking']}({first})", {"appbase_status": CANCELED}, {"If-Match": "*"})
    check("A canceled booking", False, field, at(11), at(13))


def save_with_lock(w, where, start, end):
    """Save a booking and mark its place in one step that fails if anyone else marked the place since it was read."""
    for attempt in range(1, 15):
        now = w.raw("GET", f"{w.sets['place']}({where})?$select=appbase_timesbooked")
        if clashes(w, where, start, end):
            return "taken", attempt
        b, c = (f"b_{uuid.uuid4().hex}" for _ in range(2))
        part = lambda i, method, path, body, extra="": (f"--{c}\r\nContent-Type: application/http\r\nContent-Transfer-Encoding: binary\r\nContent-ID: {i}\r\n\r\n"
                                                        f"{method} /api/data/v9.2/{path} HTTP/1.1\r\nContent-Type: application/json\r\n{extra}\r\n{json.dumps(body)}\r\n")
        data = (f"--{b}\r\nContent-Type: multipart/mixed;boundary={c}\r\n\r\n"
                + part(1, "PATCH", f"{w.sets['place']}({where})", {"appbase_timesbooked": (now["appbase_timesbooked"] or 0) + 1}, f"If-Match: {now['@odata.etag']}\r\n")
                + part(2, "POST", w.sets["booking"], row(w, where, start, end)) + f"--{c}--\r\n--{b}--\r\n")
        w.a.threads.c.request("POST", "/api/data/v9.2/$batch", data.encode(), {"Authorization": "Bearer " + w.a.token(), "Content-Type": f"multipart/mixed;boundary={b}",
                                                                             "OData-Version": "4.0", "OData-MaxVersion": "4.0", "Accept": "application/json"})
        r = w.a.threads.c.getresponse()
        answer = ("" if r.status == 200 else f"HTTP/1.1 {r.status} ") + r.read().decode()
        if "HTTP/1.1 4" not in answer and "HTTP/1.1 5" not in answer:
            return "saved", attempt
        if "HTTP/1.1 412" not in answer:  # 412 means someone else marked the place first, so look again
            return "error " + answer[:300], attempt
    return "gave up", attempt


def race(rounds, people, go):
    """go(round, person) for everyone in a round at the same moment, one round after another."""
    with ThreadPoolExecutor(people) as p:
        for i in range(rounds):
            gate = Barrier(people)
            yield list(p.map(lambda n: (gate.wait(), go(i, n))[1], range(people)))


def together():
    w = load()
    rounds = 20
    say(f"\nTwo people, the same place and the same moment, {rounds} times")
    hall = place(w, "Hall")

    def look_first(i, n):
        if clashes(w, hall, at(9, i), at(10, i)):
            return "taken"
        book(w, hall, at(9, i), at(10, i))
        return "saved"

    def save_first(i, n):
        mine = book(w, hall, at(12, i), at(13, i))
        return bool(clashes(w, hall, at(12, i), at(13, i), mine=mine))

    got = list(race(rounds, 2, look_first))
    say(f"    looking first, then saving: both got the place {sum(g.count('saved') == 2 for g in got)} times of {rounds}")
    got = list(race(rounds, 2, save_first))
    expect("Saving first, then looking: someone always finds the clash", all(any(g) for g in got), f"both people {sum(all(g) for g in got)} times, one {sum(any(g) and not all(g) for g in got)}, nobody {sum(not any(g) for g in got)}")
    got = list(race(rounds, 2, lambda i, n: save_with_lock(w, hall, at(15, i), at(16, i))))
    words = [[x[0] for x in g] for g in got]
    say(f"    the most tries anyone needed: {max(x[1] for g in got for x in g)}")
    expect("Saving with the place's own mark: exactly one gets it", all(sorted(x) == ["saved", "taken"] for x in words), f"{sum(sorted(x) == ['saved', 'taken'] for x in words)} of {rounds}, {[x for x in words if sorted(x) != ['saved', 'taken']][:3]}")


def spots():
    w = load()
    size, people = 5, 20
    say(f"\n{people} people at once, and {size} spots")
    room = place(w, "Class")
    made = {}

    def sign_up(i, n):
        start = time.time()
        for attempt in range(1, 40):
            taken = {r["appbase_spotnumber"] for r in w.raw("GET", f"{w.sets['spot']}?$select=appbase_spotnumber&$filter=_appbase_place_value eq {room} and appbase_spotnumber ne null")["value"]}
            free = [k for k in range(1, size + 1) if k not in taken]
            if not free:
                return "full", attempt, time.time() - start
            code, r = tried(w.raw, "POST", w.sets["spot"], {"appbase_name": f"TEMP person {n}", "appbase_spotnumber": free[0], "appbase_Place@odata.bind": f"/{w.sets['place']}({room})"}, {"Prefer": "return=representation"})
            if code == 200:
                made[n] = r[SPOT + "id"]
                return "got one", attempt, time.time() - start
            if code not in (409, 412):
                return f"{code} {r}", attempt, time.time() - start
        return "gave up", attempt, time.time() - start

    got = next(race(1, people, sign_up))
    words = [g[0] for g in got]
    expect(f"Exactly {size} get a spot, and the rest hear it's full", words.count("got one") == size and words.count("full") == people - size, {k: words.count(k) for k in set(words)})
    say(f"    the slowest answer took {max(g[2] for g in got):.1f} seconds and {max(g[1] for g in got)} tries")
    code, m = tried(w.raw, "POST", w.sets["spot"], {"appbase_name": "TEMP extra", "appbase_spotnumber": 1, "appbase_Place@odata.bind": f"/{w.sets['place']}({room})"})
    expect("Dataverse itself refuses a repeated spot", code in (409, 412), f"{code} {m}"[:160])
    w.raw("PATCH", f"{w.sets['spot']}({next(iter(made.values()))})", {"appbase_spotnumber": None}, {"If-Match": "*"})
    expect("A spot that's given up can go to someone else", sign_up(0, 99)[0] == "got one")
    waiting = [tried(w.raw, "POST", w.sets["spot"], {"appbase_name": "TEMP waiting", "appbase_Place@odata.bind": f"/{w.sets['place']}({room})"})[0] for _ in range(3)]
    expect("Any number of people can wait with no spot", waiting == [200] * 3, waiting)


def clocks():
    w = load()
    say("\nA class at 6 p.m. Eastern, before and after March 9, 2031, when the clocks change")
    local = lambda d: w.raw("GET", f"LocalTimeFromUtcTime(TimeZoneCode=35,UtcTime={stamp(d)})")["LocalTime"][11:16]
    before = datetime(2031, 3, 6, 23)
    expect("The week before, 6 p.m. is 23:00 in UTC", local(before) == "18:00", local(before))
    expect("Adding seven days to the saved time moves the class to 7", local(before + timedelta(days=7)) == "19:00", local(before + timedelta(days=7)))
    expect("Working each day out from the local time keeps it at 6", local(before + timedelta(days=7, hours=-1)) == "18:00", local(before + timedelta(days=7, hours=-1)))


def busy():
    w = load()
    rows, rooms = 5000, 40
    center = place(w, "Center")
    floors = [place(w, f"Floor {i}", center) for i in range(4)]
    room = [place(w, f"Room {i}", floors[i % 4]) for i in range(rooms)]
    kind = {"@odata.type": "Microsoft.Dynamics.CRM." + BOOKING}
    many = [{**kind, **row(w, room[i % rooms], at(8 + (i // rooms) % 12, i // rooms // 12), at(9 + (i // rooms) % 12, i // rooms // 12))} for i in range(rows)]
    start = time.time()
    with ThreadPoolExecutor(5) as p:
        list(p.map(lambda i: w.raw("POST", f"{w.sets['booking']}/Microsoft.Dynamics.CRM.CreateMultiple", {"Targets": many[i:i + 500]}), range(0, rows, 500)))
    say(f"\n{rows} bookings in {rooms} rooms, added in {time.time() - start:.0f} seconds")
    for label, where, want in (("one room", room[0], 1), ("the whole center", center, rooms)):
        took = []
        for i in range(25):
            start = time.time()
            got = len(clashes(w, where, at(8 + i % 10, i % 8), at(9 + i % 10, i % 8)))
            took.append(time.time() - start)
            if got != want:
                expect(f"{label} finds {want}", False, got)
        say(f"    {label}: the middle search took {sorted(took)[12] * 1000:.0f} ms, and the slowest {max(took) * 1000:.0f} ms")


def cleanup():
    w, gone = load(), 0
    for k in ("booking", "spot", "place"):  # only these tests use the tables, so every row goes
        rows = w.a.all(f"{w.sets[k]}?$select={t.T}{k}id")
        with ThreadPoolExecutor(16) as p:
            list(p.map(lambda r: w.a.delete(f"{w.sets[k]}({r[f'{t.T}{k}id']})"), rows))
        gone += len(rows)
    say(f"deleted {gone} records")


if __name__ == "__main__":
    group = {f.__name__: f for f in (setup, clash, together, spots, clocks, busy, cleanup)}
    if len(sys.argv) != 2 or sys.argv[1] not in group:
        raise SystemExit(__doc__)
    began = time.time()
    group[sys.argv[1]]()
    if t.results:
        say(f"\n{sum(t.results)} of {len(t.results)} as expected")
    say(f"took {time.time() - began:.0f} seconds")
