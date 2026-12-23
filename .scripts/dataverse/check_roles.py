"""Check what each module's security roles let a user do, by acting as the test user.

    python .scripts/dataverse/check_roles.py core             # in CORE
    python .scripts/dataverse/check_roles.py investigations   # in DOMAINS, with Investigations' sample data

Each check compares what the test user gets with what the role should give, and the script ends with how many
passed. Records it creates are named "TEMP role check" and deleted at the end, and at the start of the next
run if a run stops partway. It leaves the test user with Basic User only. See test_user.py and "Testing roles"
in docs/building.md.
"""
import sys
import time

from test_user import TestUser

TEMP = "TEMP role check"
results = []


def check(label, got, want):
    results.append(got == want)
    print(f"  {'PASS' if got == want else 'FAIL'}  {label}: got {got}, want {want}")


def cleanup(user, sets):
    for entity_set, key in sets:
        for r in user.admin.get(f"{entity_set}?$select={key}&$filter=startswith({'lastname' if entity_set == 'contacts' else 'appbase_name'},'TEMP')")["value"]:
            user.admin.delete(f"{entity_set}({r[key]})")
            print(f"  deleted {entity_set}({r[key]})")


def wait_for(get, want, seconds=180):
    """Poll get() until it returns want or time runs out, for changes a flow makes after a while. Returns the last value."""
    end = time.time() + seconds
    while True:
        got = get()
        if got == want or time.time() > end:
            return got
        time.sleep(10)


def created(status_and_body, key):
    status, body = status_and_body
    return status, (body.get(key) if status == 201 else None)


def core():
    user = TestUser("CORE")
    temp = [("appbase_countries", "appbase_countryid"), ("appbase_documents", "appbase_documentid"), ("contacts", "contactid")]
    cleanup(user, temp)
    total = {s: len(user.admin.all(f"{s}?$select=createdon")) for s in
             ("appbase_countries", "appbase_locations", "appbase_documents", "appbase_personalinformations", "contacts")}
    rep = {"Prefer": "return=representation"}

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    check("read countries", user.count("appbase_countries"), "denied")

    print("\nCore - User")
    user.set_roles(["Basic User", "Core - User"])
    check("countries (organization)", user.count("appbase_countries"), total["appbase_countries"])
    check("locations (organization)", user.count("appbase_locations"), total["appbase_locations"])
    check("contacts (organization)", user.count("contacts"), total["contacts"])
    check("personal information", user.count("appbase_personalinformations"), "denied")
    check("privacy consents", user.count("appbase_privacyconsents"), "denied")
    check("credential assignments", user.count("appbase_credentialassignments"), "denied")
    check("documents, none of its own", user.count("appbase_documents"), 0)
    s, _ = user.call("POST", "contacts?$select=contactid", {"lastname": TEMP}, rep)
    check("create a contact", s, 201)
    s, _ = user.call("POST", "appbase_documents?$select=appbase_documentid", {"appbase_name": TEMP}, rep)
    check("create a document", s, 201)
    check("documents, with its own", user.count("appbase_documents"), 1)
    s, _ = user.call("POST", "appbase_countries", {"appbase_name": TEMP})
    check("create a country", s, 403)

    print("\nCore - Reference Data Manager")
    user.set_roles(["Basic User", "Core - Reference Data Manager"])
    s, cid = created(user.call("POST", "appbase_countries?$select=appbase_countryid", {"appbase_name": TEMP}, rep), "appbase_countryid")
    check("create a country", s, 201)
    if cid:
        s, _ = user.call("DELETE", f"appbase_countries({cid})")
        check("delete a country", s, 204)
    check("documents", user.count("appbase_documents"), "denied")

    cleanup(user, temp)
    user.set_roles(["Basic User"])


def investigations():
    user = TestUser("DOMAINS")
    a = user.admin
    sets = {"case": "appbase_investigations", "intake": "appbase_investigationintakes", "complainant": "appbase_investigationcomplainants",
            "finding": "appbase_investigationfindings", "evidence": "appbase_evidenceitems", "referral": "appbase_investigationreferrals",
            "reprisal": "appbase_investigationreprisalcomplaints", "disclosure": "appbase_investigationidentitydisclosures",
            "corrective": "appbase_investigationcorrectiveactions", "interview": "appbase_investigationinterviews",
            "evidence type": "appbase_evidencetypes", "subpoena": "appbase_investigationsubpoenas", "case review": "appbase_investigationcasereviews",
            "serious problem": "appbase_investigationseriousproblemreports", "semiannual": "appbase_investigationsemiannualreports",
            "peer review": "appbase_investigationpeerreviews"}
    temp = [("appbase_investigationfindings", "appbase_investigationfindingid"), ("appbase_evidencecustodyrecords", "appbase_evidencecustodyrecordid"),
            ("appbase_investigationsubpoenas", "appbase_investigationsubpoenaid"), ("appbase_investigationcasereviews", "appbase_investigationcasereviewid"),
            ("appbase_investigationassignments", "appbase_investigationassignmentid")]
    template = a.get("teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq 'Investigation Case Team'")["value"][0]["teamtemplateid"]
    case = a.get("appbase_investigations?$select=appbase_investigationid&$filter=appbase_name eq 'Procurement Fraud Investigation - IT Equipment'")["value"][0]["appbase_investigationid"]
    try:
        user.record_team("appbase_investigation", case, template, join=False)
    except Exception:
        pass  # wasn't on it
    cleanup(user, temp)
    total = {k: len(a.all(f"{s}?$select=createdon")) for k, s in sets.items()}
    under = {k: len(a.all(f"{sets[k]}?$select=createdon&$filter=_appbase_investigation_value eq {case}"))
             for k in ("finding", "evidence", "interview", "subpoena", "case review", "serious problem")}
    seen = lambda k: user.count(sets[k])
    rep = {"Prefer": "return=representation"}

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    for k in ("case", "intake", "complainant"):
        check(k, seen(k), "denied")

    print("\nSpecial Agent, on no case team")
    user.set_roles(["Basic User", "Investigations - Special Agent"])
    check("cases", seen("case"), 0)
    check("findings", seen("finding"), 0)
    check("intakes (business unit)", seen("intake"), total["intake"])
    check("complainants", seen("complainant"), 0)
    check("evidence types (organization)", seen("evidence type"), total["evidence type"])
    check("create a case", user.call("POST", "appbase_investigations", {"appbase_name": TEMP})[0], 403)
    check("semiannual reports", seen("semiannual"), "denied")

    print("\nSpecial Agent on the sample case's Case Team")
    user.record_team("appbase_investigation", case, template)
    check("cases", seen("case"), 1)
    for k in ("finding", "evidence", "interview", "subpoena", "case review", "serious problem"):
        check(f"{k}s on the case", seen(k), under[k])
    check("complainants (their own team)", seen("complainant"), 0)
    check("update the case", user.call("PATCH", f"appbase_investigations({case})", {"appbase_name": "Procurement Fraud Investigation - IT Equipment"})[0], 204)
    check("delete the case", user.call("DELETE", f"appbase_investigations({case})")[0], 403)
    s, fid = created(user.call("POST", "appbase_investigationfindings?$select=appbase_investigationfindingid",
                               {"appbase_name": TEMP, "appbase_Investigation@odata.bind": f"/appbase_investigations({case})"}, rep),
                     "appbase_investigationfindingid")
    check("add a finding", s, 201)
    item = a.get(f"appbase_evidenceitems?$select=appbase_evidenceitemid&$filter=_appbase_investigation_value eq {case}&$top=1")["value"][0]["appbase_evidenceitemid"]
    s, cid = created(user.call("POST", "appbase_evidencecustodyrecords?$select=appbase_evidencecustodyrecordid",
                               {"appbase_name": TEMP, "appbase_EvidenceItem@odata.bind": f"/appbase_evidenceitems({item})"}, rep),
                     "appbase_evidencecustodyrecordid")
    check("add a custody record", s, 201)
    if cid:
        check("change its own custody record", user.call("PATCH", f"appbase_evidencecustodyrecords({cid})", {"appbase_name": TEMP + " changed"})[0], 403)
        check("delete its own custody record", user.call("DELETE", f"appbase_evidencecustodyrecords({cid})")[0], 403)
    on_case = {"appbase_name": TEMP, "appbase_Investigation@odata.bind": f"/appbase_investigations({case})"}
    check("add a subpoena", user.call("POST", "appbase_investigationsubpoenas", on_case)[0], 204)
    check("add a case review", user.call("POST", "appbase_investigationcasereviews", on_case)[0], 403)
    user.record_team("appbase_investigation", case, template, join=False)
    check("cases after leaving the team", seen("case"), 0)
    check("findings after leaving, only its own", seen("finding"), 1 if fid else 0)

    print("\nSpecial Agent assigned to the sample case, through the assignment flow")
    flow = a.get("workflows?$select=statecode&$filter=name eq 'Investigations - Add Assigned Agents to the Case Team' and type eq 1")["value"]
    if not flow or flow[0]["statecode"] != 1:
        print("  SKIP  the flow is off; pick a connection for Investigations - Dataverse and turn it on")
    else:
        rep_id = {"Prefer": "return=representation"}
        assignment = a.post("appbase_investigationassignments?$select=appbase_investigationassignmentid", {
            "appbase_name": TEMP, "appbase_Investigation@odata.bind": f"/appbase_investigations({case})",
            "appbase_Agent@odata.bind": f"/systemusers({user.id})", "appbase_assignmentrole": 147130109, "appbase_startdate": time.strftime("%Y-%m-%d")}, rep_id)["appbase_investigationassignmentid"]
        lead = lambda: a.get(f"appbase_investigations({case})?$select=_appbase_leadagent_value").get("_appbase_leadagent_value")
        before = lead()
        check("cases once assigned", wait_for(lambda: seen("case"), 1), 1)
        check("the case's lead agent once assigned as lead", wait_for(lead, user.id), user.id)
        a.patch(f"appbase_investigationassignments({assignment})", {"appbase_enddate": time.strftime("%Y-%m-%d")})
        check("cases once the assignment ends", wait_for(lambda: seen("case"), 0), 0)
        check("the case's lead agent once the assignment ends", wait_for(lead, before), before)

    print("\nSpecial Agent in Charge")
    user.set_roles(["Basic User", "Investigations - Special Agent in Charge"])
    check("cases (business unit)", seen("case"), total["case"])
    check("findings (business unit), with the agent's", seen("finding"), total["finding"] + (1 if fid else 0))
    check("agency referrals", seen("referral"), total["referral"])
    check("complainants", seen("complainant"), 0)
    check("reprisal complaints", seen("reprisal"), 0)
    check("case reviews (business unit)", seen("case review"), total["case review"])
    for k in ("semiannual", "serious problem", "peer review"):
        check(f"{k}s (business unit)", seen(k), total[k])
    check("add a case review", user.call("POST", "appbase_investigationcasereviews",
                                         {"appbase_name": TEMP, "appbase_Investigation@odata.bind": f"/appbase_investigations({case})"})[0], 204)
    if fid:
        check("delete the agent's finding", user.call("DELETE", f"appbase_investigationfindings({fid})")[0], 204)

    print("\nHotline Analyst")
    user.set_roles(["Basic User", "Investigations - Hotline Analyst"])
    for k in ("intake", "complainant", "disclosure", "referral", "case"):
        check(f"{k}s (business unit)", seen(k), total[k])
    for k in ("finding", "evidence", "reprisal"):
        check(f"{k}s", seen(k), "denied")

    print("\nWhistleblower Protection Coordinator")
    user.set_roles(["Basic User", "Investigations - Whistleblower Protection Coordinator"])
    for k in ("reprisal", "complainant", "corrective"):
        check(f"{k}s (business unit)", seen(k), total[k])
    for k in ("disclosure", "finding"):
        check(f"{k}s", seen(k), "denied")

    print("\nAgency Action Official")
    user.set_roles(["Basic User", "Investigations - Agency Action Official"])
    check("agency referrals, none shared", seen("referral"), 0)
    ref = a.get("appbase_investigationreferrals?$select=appbase_investigationreferralid&$top=1")["value"][0]["appbase_investigationreferralid"]
    user.share("appbase_investigationreferral", ref)
    check("agency referrals, one shared", seen("referral"), 1)
    user.share("appbase_investigationreferral", ref, grant=False)
    for k in ("case", "complainant", "intake"):
        check(f"{k}s", seen(k), "denied")

    cleanup(user, temp)
    user.set_roles(["Basic User"])


if __name__ == "__main__":
    suites = {"core": core, "investigations": investigations}
    if len(sys.argv) != 2 or sys.argv[1] not in suites:
        raise SystemExit(f"Usage: check_roles.py {'|'.join(suites)}")
    suites[sys.argv[1]]()
    print(f"\n{sum(results)} of {len(results)} checks passed")
    sys.exit(0 if all(results) else 1)
