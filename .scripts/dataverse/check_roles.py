"""Check what each module's security roles let a user do, by acting as the test user.

    python .scripts/dataverse/check_roles.py core             # in CORE
    python .scripts/dataverse/check_roles.py investigations   # in DOMAINS, with Investigations' sample data
    python .scripts/dataverse/check_roles.py appeals          # in DOMAINS, with Appeals' sample data
    python .scripts/dataverse/check_roles.py courts           # in DOMAINS, with Court Case Management's sample data
    python .scripts/dataverse/check_roles.py family           # in DOMAINS, with its family and probate sample data
    python .scripts/dataverse/check_roles.py access           # in DOMAINS, with the foundation's and Court Case Management's sample data
    python .scripts/dataverse/check_roles.py workforce        # in DOMAINS, with the Workforce foundation's, Positions' and Personnel's sample data
    python .scripts/dataverse/check_roles.py misconduct       # in DOMAINS, with Misconduct's sample data
    python .scripts/dataverse/check_roles.py eeo              # in DOMAINS, with EEO's sample data
    python .scripts/dataverse/check_roles.py records          # in DOMAINS, with Records Management's sample data

Each check compares what the test user gets with what the role should give, and the script ends with how many
passed. Records it creates are named "TEMP role check", unless a rule names them, and deleted at the end, and at the
start of the next run if a run stops partway. It finds them by that name or by the test user, who creates nothing else. It leaves the test user with Basic User only. See test_user.py and "Testing roles"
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
        for r in user.admin.get(f"{entity_set}?$select={key}&$filter=startswith({'lastname' if entity_set == 'contacts' else 'appbase_name'},'{TEMP}') or _createdby_value eq {user.id}")["value"]:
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


def eventually(get, want):
    """get(), retried for up to 90 seconds until it returns want. For a while after a role changes, Dataverse can serve the
    user's old privileges, in either direction: a call can be denied by a role that allows it, or allowed by one that
    doesn't. A denial ("denied" or 403) only counts when three calls in a row give it, so one stale denial can't pass a role
    that allows too much. Records a retried create leaves behind are TEMP records, which cleanup() removes."""
    if want not in ("denied", 403):
        return wait_for(get, want, 90)
    end, streak = time.time() + 90, 0
    while True:
        got = get()
        streak = streak + 1 if got == want else 0
        if streak == 3 or time.time() > end:
            return got
        time.sleep(2 if got == want else 10)


def created(status_and_body, key):
    status, body = status_and_body
    return status, (body.get(key) if status == 201 else None)


def core():
    user = TestUser("CORE")
    temp = [("appbase_countries", "appbase_countryid"), ("appbase_documents", "appbase_documentid"), ("contacts", "contactid"),
            ("appbase_conflictdeclarations", "appbase_conflictdeclarationid"), ("appbase_decisionappeals", "appbase_decisionappealid"),
            ("appbase_holidaies", "appbase_holidayid")]
    cleanup(user, temp)
    total = {s: len(user.admin.all(f"{s}?$select=createdon")) for s in
             ("appbase_holidaies", "appbase_countries", "appbase_locations", "appbase_documents", "appbase_personalinformations", "contacts")}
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
    a = user.admin
    a.post("appbase_conflictdeclarations", {"appbase_name": TEMP + " by someone else"})
    check("someone else's conflict declaration", eventually(lambda: user.count("appbase_conflictdeclarations"), 0), 0)
    s, _ = user.call("POST", "appbase_conflictdeclarations", {"appbase_name": TEMP})
    check("sign a conflict declaration", s, 204)
    check("conflict declarations, with its own", eventually(lambda: user.count("appbase_conflictdeclarations"), 1), 1)
    appeal = {"appbase_appealforum": 147130235, "appbase_appealresult": 147130248}
    a.post("appbase_decisionappeals", {"appbase_name": TEMP + " by someone else", **appeal})
    check("someone else's decision appeal", eventually(lambda: user.count("appbase_decisionappeals"), 0), 0)
    s, _ = user.call("POST", "appbase_decisionappeals", {"appbase_name": TEMP, **appeal})
    check("record a decision appeal", s, 204)
    check("decision appeals, with its own", eventually(lambda: user.count("appbase_decisionappeals"), 1), 1)
    check("holidays (organization)", user.count("appbase_holidaies"), total["appbase_holidaies"])
    holiday = {"appbase_name": TEMP, "appbase_holidaydate": "2027-01-04", "appbase_holidaycalendar": 147130232}
    s, _ = user.call("POST", "appbase_holidaies", holiday)
    check("create a holiday", s, 403)
    me = user.call("GET", "WhoAmI")[1]["UserId"]
    person = a.get(f"contacts?$select=contactid&$filter=lastname eq '{TEMP}'")["value"][0]["contactid"]
    s, _ = user.call("PATCH", f"systemusers({me})", {"appbase_Person@odata.bind": f"/contacts({person})"})
    check("link its own account to a contact", s, 403)
    s, _ = user.call("POST", "appbase_countries", {"appbase_name": TEMP})
    check("create a country", s, 403)

    print("\nCore - Reference Data Manager")
    user.set_roles(["Basic User", "Core - Reference Data Manager"])
    s, cid = created(user.call("POST", "appbase_countries?$select=appbase_countryid", {"appbase_name": TEMP}, rep), "appbase_countryid")
    check("create a country", s, 201)
    if cid:
        s, _ = user.call("DELETE", f"appbase_countries({cid})")
        check("delete a country", s, 204)
    s, _ = user.call("POST", "appbase_holidaies", holiday)
    check("create a holiday", s, 204)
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
            ("appbase_investigationassignments", "appbase_investigationassignmentid"),
            ("appbase_investigations", "appbase_investigationid"), ("appbase_investigationintakes", "appbase_investigationintakeid")]
    template = a.get("teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq 'Investigation Case Team'")["value"][0]["teamtemplateid"]
    case = a.get("appbase_investigations?$select=appbase_investigationid&$filter=appbase_casenumber eq 'INV-2026-001'")["value"][0]["appbase_investigationid"]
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
    check("cases", eventually(lambda: seen("case"), 0), 0)
    check("findings", eventually(lambda: seen("finding"), 0), 0)
    check("intakes (business unit)", eventually(lambda: seen("intake"), total["intake"]), total["intake"])
    check("complainants", eventually(lambda: seen("complainant"), 0), 0)
    check("evidence types (organization)", eventually(lambda: seen("evidence type"), total["evidence type"]), total["evidence type"])
    check("create a case", user.call("POST", "appbase_investigations", {"appbase_name": TEMP})[0], 403)
    check("semiannual reports", eventually(lambda: seen("semiannual"), "denied"), "denied")

    print("\nSpecial Agent on the sample case's Case Team")
    user.record_team("appbase_investigation", case, template)
    check("cases", eventually(lambda: seen("case"), 1), 1)
    for k in ("finding", "evidence", "interview", "subpoena", "case review", "serious problem"):
        check(f"{k}s on the case", eventually(lambda: seen(k), under[k]), under[k])
    check("complainants (their own team)", eventually(lambda: seen("complainant"), 0), 0)
    check("update the case", user.call("PATCH", f"appbase_investigations({case})", {"appbase_shorttitle": "Procurement Fraud Investigation - IT Equipment"})[0], 204)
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
    check("cases after leaving the team", eventually(lambda: seen("case"), 0), 0)
    check("findings after leaving, only its own", eventually(lambda: seen("finding"), 1 if fid else 0), 1 if fid else 0)

    print("\nSpecial Agent assigned to the sample case, through the assignment flow")
    flow = a.get("workflows?$select=statecode&$filter=name eq 'Investigations - Add Assigned Agents to the Case Team' and type eq 1")["value"]
    if not flow or flow[0]["statecode"] != 1:
        print("  SKIP  the flow is off; pick a connection for Investigations - Dataverse and turn it on")
    else:
        rep_id = {"Prefer": "return=representation"}
        lead = lambda: a.get(f"appbase_investigations({case})?$select=_appbase_leadagent_value").get("_appbase_leadagent_value")
        before = lead()  # before the assignment, because the flow can change it within seconds
        assignment = a.post("appbase_investigationassignments?$select=appbase_investigationassignmentid", {
            "appbase_name": TEMP, "appbase_Investigation@odata.bind": f"/appbase_investigations({case})",
            "appbase_Agent@odata.bind": f"/systemusers({user.id})", "appbase_assignmentrole": 147130109, "appbase_startdate": time.strftime("%Y-%m-%d")}, rep_id)["appbase_investigationassignmentid"]
        check("cases once assigned", wait_for(lambda: seen("case"), 1), 1)
        check("the case's lead agent once assigned as lead", wait_for(lead, user.id), user.id)
        a.patch(f"appbase_investigationassignments({assignment})", {"appbase_enddate": time.strftime("%Y-%m-%d")})
        check("cases once the assignment ends", wait_for(lambda: seen("case"), 0), 0)
        check("the case's lead agent once the assignment ends", wait_for(lead, before), before)

    print("\nSpecial Agent in Charge")
    user.set_roles(["Basic User", "Investigations - Special Agent in Charge"])
    check("cases (business unit)", eventually(lambda: seen("case"), total["case"]), total["case"])
    check("findings (business unit), with the agent's", eventually(lambda: seen("finding"), total["finding"] + (1 if fid else 0)), total["finding"] + (1 if fid else 0))
    check("agency referrals", eventually(lambda: seen("referral"), total["referral"]), total["referral"])
    check("complainants", eventually(lambda: seen("complainant"), 0), 0)
    check("reprisal complaints", eventually(lambda: seen("reprisal"), 0), 0)
    check("case reviews (business unit)", eventually(lambda: seen("case review"), total["case review"]), total["case review"])
    for k in ("semiannual", "serious problem", "peer review"):
        check(f"{k}s (business unit)", eventually(lambda: seen(k), total[k]), total[k])
    check("add a case review", user.call("POST", "appbase_investigationcasereviews",
                                         {"appbase_name": TEMP, "appbase_Investigation@odata.bind": f"/appbase_investigations({case})"})[0], 204)
    if fid:
        check("delete the agent's finding", user.call("DELETE", f"appbase_investigationfindings({fid})")[0], 204)
    for label, entity_set in (("a case", "appbase_investigations"), ("an intake", "appbase_investigationintakes")):
        locked_number(user, label, entity_set, {"appbase_shorttitle": TEMP}, "Investigations - Case Numbers",
                      "appbase_casenumber" if label == "a case" else "appbase_intakenumber")
    user.set_profiles([])
    cleanup(user, temp)

    print("\nHotline Analyst")
    user.set_roles(["Basic User", "Investigations - Hotline Analyst"])
    for k in ("intake", "complainant", "disclosure", "referral", "case"):
        check(f"{k}s (business unit)", eventually(lambda: seen(k), total[k]), total[k])
    for k in ("finding", "evidence", "reprisal"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")

    print("\nWhistleblower Protection Coordinator")
    user.set_roles(["Basic User", "Investigations - Whistleblower Protection Coordinator"])
    for k in ("reprisal", "complainant", "corrective"):
        check(f"{k}s (business unit)", eventually(lambda: seen(k), total[k]), total[k])
    for k in ("disclosure", "finding"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")

    print("\nAgency Action Official")
    user.set_roles(["Basic User", "Investigations - Agency Action Official"])
    check("agency referrals, none shared", eventually(lambda: seen("referral"), 0), 0)
    ref = a.get("appbase_investigationreferrals?$select=appbase_investigationreferralid&$top=1")["value"][0]["appbase_investigationreferralid"]
    user.share("appbase_investigationreferral", ref)
    check("agency referrals, one shared", eventually(lambda: seen("referral"), 1), 1)
    user.share("appbase_investigationreferral", ref, grant=False)
    for k in ("case", "complainant", "intake"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")

    cleanup(user, temp)
    user.set_roles(["Basic User"])


def appeals():
    """The Adjudication foundation's roles and Appeals' roles, on Appeals' sample grant appeal."""
    user = TestUser("DOMAINS")
    a = user.admin
    F = "appbase_adjudication"
    sets = {"case": f"{F}cases", "case type": f"{F}casetypes", "party": f"{F}parties", "filing": f"{F}filings",
            "docket entry": f"{F}docketentries", "session": f"{F}sessions", "decision": f"{F}decisions", "declaration": f"{F}conflictdeclarations",
            "issue": "appbase_appealissues", "question": "appbase_appealpreliminaryquestions", "finding": "appbase_appealfindings",
            "instruction": "appbase_appealinstructions"}
    temp = [(f"{F}cases", f"{F}caseid"), (f"{F}casetypes", f"{F}casetypeid"), ("appbase_appealissues", "appbase_appealissueid"),
            ("appbase_appealfindings", "appbase_appealfindingid"), (f"{F}assignments", f"{F}assignmentid")]
    template = a.get("teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq 'Adjudication Case Team'")["value"][0]["teamtemplateid"]
    case = a.get(f"{F}cases?$select={F}caseid&$filter=appbase_casenumber eq 'GAB-2026-0042'")["value"][0][f"{F}caseid"]
    decision = a.get(f"{F}decisions?$select={F}decisionid&$filter=_appbase_adjudicationcase_value eq {case}")["value"][0][f"{F}decisionid"]
    try:
        user.record_team(f"{F}case", case, template, join=False)
    except Exception:
        pass  # wasn't on it
    cleanup(user, temp)
    total = {k: len(a.all(f"{s}?$select=createdon")) for k, s in sets.items()}
    under = {k: len(a.all(f"{sets[k]}?$select=createdon&$filter=_appbase_adjudicationcase_value eq {case}"))
             for k in ("party", "filing", "docket entry", "decision", "issue", "question")}
    under["finding"] = len(a.all(f"appbase_appealfindings?$select=createdon&$filter=_appbase_decision_value eq {decision}"))
    seen = lambda k: user.count(sets[k])

    def seen_on_case(k):
        status, r = user.call("GET", f"{sets[k]}?$select=createdon&$filter=_appbase_adjudicationcase_value eq {case}")
        return len(r["value"]) if status == 200 else "denied"
    rep = {"Prefer": "return=representation"}
    on_case = {"appbase_name": TEMP, "appbase_AdjudicationCase@odata.bind": f"/{F}cases({case})"}

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    for k in ("case", "issue"):
        check(k, eventually(lambda: seen(k), "denied"), "denied")

    print("\nDocket Clerk, on no case team")
    user.set_roles(["Basic User", "Adjudication - Docket Clerk"])
    check("cases", eventually(lambda: seen("case"), 0), 0)
    check("case types (organization)", eventually(lambda: seen("case type"), total["case type"]), total["case type"])
    check("calendar sessions (business unit)", eventually(lambda: seen("session"), total["session"]), total["session"])
    check("conflict declarations", eventually(lambda: seen("declaration"), "denied"), "denied")
    check("issues", eventually(lambda: seen("issue"), "denied"), "denied")
    check("create a case", eventually(lambda: user.call("POST", f"{F}cases", {"appbase_name": TEMP})[0], 204), 204)
    check("create a case type", eventually(lambda: user.call("POST", f"{F}casetypes", {"appbase_name": TEMP})[0], 403), 403)

    print("\nDocket Clerk on the sample appeal's Case Team")
    user.record_team(f"{F}case", case, template)
    check("cases, with its own", eventually(lambda: seen("case"), 2), 2)
    for k in ("party", "filing", "docket entry", "decision"):
        check(f"{k[:-1] + 'ies' if k.endswith('y') else k + 's'} on the case", seen_on_case(k), under[k])
    check("update the case", eventually(lambda: user.call("PATCH", f"{F}cases({case})", {"appbase_priorityreason": None})[0], 204), 204)
    check("update the decision", eventually(lambda: user.call("PATCH", f"{F}decisions({decision})", {"appbase_returnedreason": None})[0], 403), 403)
    check("delete the case", eventually(lambda: user.call("DELETE", f"{F}cases({case})")[0], 403), 403)
    cleanup(user, temp[:1])  # the clerk's own case, so later counts are only the sample appeal

    print("\nDocket Clerk and Appeals - Case Analyst on the team")
    user.set_roles(["Basic User", "Adjudication - Docket Clerk", "Appeals - Case Analyst"])
    for k in ("issue", "question"):
        check(f"{k}s on the case", eventually(lambda: seen(k), under[k]), under[k])
    check("findings under the case's decision", eventually(lambda: seen("finding"), under["finding"]), under["finding"])
    check("instructions under its findings", eventually(lambda: seen("instruction"), total["instruction"]), total["instruction"])
    check("add an issue", eventually(lambda: user.call("POST", "appbase_appealissues", on_case)[0], 204), 204)
    check("add a finding", user.call("POST", "appbase_appealfindings",
                                     {"appbase_name": TEMP, "appbase_Decision@odata.bind": f"/{F}decisions({decision})"})[0], 403)

    print("\nAdjudicator and Appeals - Docket Attorney on the team")
    user.set_roles(["Basic User", "Adjudication - Adjudicator", "Appeals - Docket Attorney"])
    check("cases", eventually(lambda: seen("case"), 1), 1)
    check("update the decision", eventually(lambda: user.call("PATCH", f"{F}decisions({decision})", {"appbase_returnedreason": None})[0], 204), 204)
    check("add a finding", user.call("POST", "appbase_appealfindings",
                                     {"appbase_name": TEMP, "appbase_Decision@odata.bind": f"/{F}decisions({decision})"})[0], 204)
    check("create a case", eventually(lambda: user.call("POST", f"{F}cases", {"appbase_name": TEMP})[0], 403), 403)
    user.record_team(f"{F}case", case, template, join=False)
    check("cases after leaving the team", eventually(lambda: seen("case"), 0), 0)

    print("\nAdjudicator assigned to the sample appeal, through the assignment flow")
    flow = a.get("workflows?$select=statecode&$filter=name eq 'Adjudication - Add Eligible Adjudicators to the Case Team' and type eq 1")["value"]
    if not flow or flow[0]["statecode"] != 1:
        print("  SKIP  the flow is off; pick a connection for the Dataverse connection reference and turn it on")
    else:
        eligible = 147130173
        assignment = a.post(f"{F}assignments?$select={F}assignmentid", {
            **on_case, "appbase_Adjudicator@odata.bind": f"/systemusers({user.id})", "appbase_eligibilitystatus": eligible,
            "appbase_startdate": time.strftime("%Y-%m-%d")}, rep)[f"{F}assignmentid"]
        check("cases once eligible", wait_for(lambda: seen("case"), 1), 1)
        a.patch(f"{F}assignments({assignment})", {"appbase_eligibilitystatus": eligible + 1})  # Recused
        check("cases once recused", wait_for(lambda: seen("case"), 0), 0)

    print("\nSupervisors")
    user.set_roles(["Basic User", "Adjudication - Supervisor", "Appeals - Supervisor"])
    for k in ("case", "decision", "declaration", "issue", "finding", "instruction"):
        check(f"{k}s (business unit)", eventually(lambda: seen(k), len(a.all(f"{sets[k]}?$select=createdon"))), len(a.all(f"{sets[k]}?$select=createdon")))
    s, tid = created(user.call("POST", f"{F}casetypes?$select={F}casetypeid", {"appbase_name": TEMP}, rep), f"{F}casetypeid")
    check("create a case type", s, 201)

    cleanup(user, temp)
    user.set_roles(["Basic User"])


def courts():
    """The foundation's Deadline privileges and Court Case Management's roles, on the sample Johnson v. Chen."""
    user = TestUser("DOMAINS")
    a = user.admin
    F = "appbase_adjudication"
    sets = {"case": f"{F}cases", "deadline": f"{F}deadlines", "service": "appbase_courtservices", "default request": "appbase_courtdefaultrequests",
            "disposition": "appbase_courtdispositions", "award": "appbase_courtjudgmentawards", "writ": "appbase_courtwrits"}
    temp = [(f"{F}deadlines", f"{F}deadlineid"), ("appbase_courtservices", "appbase_courtserviceid"),
            ("appbase_courtdispositions", "appbase_courtdispositionid"), ("appbase_courtjudgmentawards", "appbase_courtjudgmentawardid")]
    template = a.get("teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq 'Adjudication Case Team'")["value"][0]["teamtemplateid"]
    case = a.get(f"{F}cases?$select={F}caseid&$filter=appbase_casenumber eq 'SC-2026-1547'")["value"][0][f"{F}caseid"]
    judgment = a.get(f"{F}decisions?$select={F}decisionid&$filter=appbase_decisionnumber eq 'SC-2026-1547-J'")["value"][0][f"{F}decisionid"]
    party = a.get(f"{F}parties?$select={F}partyid&$filter=_appbase_adjudicationcase_value eq {case} and appbase_Person/fullname eq 'Linda Chen'")["value"][0][f"{F}partyid"]
    try:
        user.record_team(f"{F}case", case, template, join=False)
    except Exception:
        pass  # wasn't on it
    cleanup(user, temp)
    under = {k: len(a.all(f"{sets[k]}?$select=createdon&$filter=_appbase_adjudicationcase_value eq {case}"))
             for k in ("deadline", "service", "disposition", "writ")}
    under["award"] = len(a.all(f"appbase_courtjudgmentawards?$select=createdon&$filter=_appbase_judgment_value eq {judgment}"))
    seen = lambda k: user.count(sets[k])
    on_case = {"appbase_name": TEMP, "appbase_AdjudicationCase@odata.bind": f"/{F}cases({case})"}
    service = {**on_case, "appbase_PartyServed@odata.bind": f"/{F}parties({party})"}
    deadline = {**on_case, "appbase_duedate": "2026-05-10"}
    disposition = {**on_case, "appbase_disposeddate": "2026-06-10"}
    award = {"appbase_name": TEMP, "appbase_Judgment@odata.bind": f"/{F}decisions({judgment})",
             "appbase_Creditor@odata.bind": f"/{F}parties({party})", "appbase_Debtor@odata.bind": f"/{F}parties({party})"}

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    for k in ("deadline", "service", "writ"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")

    print("\nDocket Clerk and Court - Clerk, on no case team")
    user.set_roles(["Basic User", "Adjudication - Docket Clerk", "Court - Clerk"])
    for k in ("deadline", "service", "default request", "disposition", "award", "writ"):
        check(f"{k}s", eventually(lambda: seen(k), 0), 0)

    print("\nDocket Clerk and Court - Clerk on the sample case's Case Team")
    user.record_team(f"{F}case", case, template)
    for k in ("deadline", "service", "disposition", "writ"):
        check(f"{k}s on the case", eventually(lambda: seen(k), under[k]), under[k])
    check("awards under the case's judgment", eventually(lambda: seen("award"), under["award"]), under["award"])
    check("add a deadline", eventually(lambda: user.call("POST", f"{F}deadlines", deadline)[0], 204), 204)
    check("add a service", eventually(lambda: user.call("POST", "appbase_courtservices", service)[0], 204), 204)
    check("add a disposition", eventually(lambda: user.call("POST", "appbase_courtdispositions", disposition)[0], 204), 204)
    writ = a.get(f"appbase_courtwrits?$select=appbase_courtwritid&$filter=_appbase_adjudicationcase_value eq {case}")["value"][0]["appbase_courtwritid"]
    check("update the writ", eventually(lambda: user.call("PATCH", f"appbase_courtwrits({writ})", {"appbase_exemptionclaimeddate": None})[0], 204), 204)
    check("delete the writ", eventually(lambda: user.call("DELETE", f"appbase_courtwrits({writ})")[0], 403), 403)

    print("\nAdjudicator and Court - Judge on the team")
    user.set_roles(["Basic User", "Adjudication - Adjudicator", "Court - Judge"])
    for k in ("service", "writ"):
        check(f"{k}s on the case", seen(k), under[k] + (1 if k == "service" else 0))  # with the clerk's own service
    check("add a service", eventually(lambda: user.call("POST", "appbase_courtservices", service)[0], 403), 403)
    check("add a disposition", eventually(lambda: user.call("POST", "appbase_courtdispositions", disposition)[0], 204), 204)
    check("add a judgment award", eventually(lambda: user.call("POST", "appbase_courtjudgmentawards", award)[0], 204), 204)
    check("update the writ", eventually(lambda: user.call("PATCH", f"appbase_courtwrits({writ})", {"appbase_exemptionclaimeddate": None})[0], 403), 403)
    user.record_team(f"{F}case", case, template, join=False)
    check("services after leaving the team", seen("service"), 1)  # only the one the clerk role created, which the user owns

    print("\nSupervisors")
    user.set_roles(["Basic User", "Adjudication - Supervisor", "Court - Supervisor"])
    for k in ("deadline", "service", "default request", "disposition", "award", "writ"):
        check(f"{k}s (business unit)", eventually(lambda: seen(k), len(a.all(f"{sets[k]}?$select=createdon"))), len(a.all(f"{sets[k]}?$select=createdon")))

    cleanup(user, temp)
    user.set_roles(["Basic User"])


def family():
    """The foundation's Condition privileges and Court Case Management's family and probate roles, on the sample custody case
    In re the Marriage of Varga and the Estate of Thomas Albright."""
    user = TestUser("DOMAINS")
    a = user.admin
    F = "appbase_adjudication"
    sets = {"condition": f"{F}conditions", "protection order": "appbase_courtprotectionorders", "mediation": "appbase_courtmediations",
            "report": "appbase_courtfiduciaryreports", "bond": "appbase_courtbonds", "case": f"{F}cases", "party": f"{F}parties"}
    temp = [(f"{F}conditions", f"{F}conditionid"), ("appbase_courtmediations", "appbase_courtmediationid"),
            ("appbase_courtbonds", "appbase_courtbondid")]
    template = a.get("teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq 'Adjudication Case Team'")["value"][0]["teamtemplateid"]
    case_id = lambda number: a.get(f"{F}cases?$select={F}caseid&$filter=appbase_casenumber eq '{number}'")["value"][0][f"{F}caseid"]
    custody, estate = case_id("FL-2026-0588"), case_id("PE-2026-0307")
    first = lambda entity_set, key, case, extra="": a.get(f"{entity_set}?$select={key}&$filter=_appbase_adjudicationcase_value eq {case}{extra}")["value"][0][key]
    order = first(f"{F}orders", f"{F}orderid", custody)
    mark = first(f"{F}parties", f"{F}partyid", custody, " and appbase_Person/fullname eq 'Mark Varga'")
    grace = first(f"{F}parties", f"{F}partyid", estate, " and appbase_Person/fullname eq 'Grace Albright'")
    mediation = first("appbase_courtmediations", "appbase_courtmediationid", custody)
    report = first("appbase_courtfiduciaryreports", "appbase_courtfiduciaryreportid", estate, " and appbase_fileddate ne null")
    bond = first("appbase_courtbonds", "appbase_courtbondid", estate)
    for case in (custody, estate):
        try:
            user.record_team(f"{F}case", case, template, join=False)
        except Exception:
            pass  # wasn't on it
    cleanup(user, temp)
    under = lambda k, case: len(a.all(f"{sets[k]}?$select=createdon&$filter=_appbase_adjudicationcase_value eq {case}"))
    everywhere = lambda k: len(a.all(f"{sets[k]}?$select=createdon"))
    seen = lambda k: user.count(sets[k])
    condition = {"appbase_name": TEMP, "appbase_AdjudicationCase@odata.bind": f"/{F}cases({custody})",
                 "appbase_CaseOrder@odata.bind": f"/{F}orders({order})", "appbase_ResponsibleParty@odata.bind": f"/{F}parties({mark})"}
    new_mediation = {"appbase_name": TEMP, "appbase_AdjudicationCase@odata.bind": f"/{F}cases({custody})", "appbase_referreddate": "2026-12-01"}
    new_bond = {"appbase_name": TEMP, "appbase_AdjudicationCase@odata.bind": f"/{F}cases({estate})",
                "appbase_Fiduciary@odata.bind": f"/{F}parties({grace})"}
    note = {"appbase_examinernotes": "Checked by the role test."}

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    for k in ("condition", "protection order", "mediation", "report", "bond"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")

    print("\nDocket Clerk and Court - Clerk, on no case team")
    user.set_roles(["Basic User", "Adjudication - Docket Clerk", "Court - Clerk"], [sets[k] for k in ("condition", "mediation", "report", "bond")])
    for k in ("condition", "protection order", "mediation", "report", "bond"):
        check(f"{k}s", eventually(lambda: seen(k), 0), 0)

    print("\nDocket Clerk and Court - Clerk on the custody and estate cases' teams")
    user.record_team(f"{F}case", custody, template)
    user.record_team(f"{F}case", estate, template)
    check("conditions on the custody case", eventually(lambda: seen("condition"), under("condition", custody)), under("condition", custody))
    check("mediations on the custody case", eventually(lambda: seen("mediation"), under("mediation", custody)), under("mediation", custody))
    check("reports on the estate", eventually(lambda: seen("report"), under("report", estate)), under("report", estate))
    check("bonds on the estate", eventually(lambda: seen("bond"), under("bond", estate)), under("bond", estate))
    check("add a condition", eventually(lambda: user.call("POST", f"{F}conditions", condition)[0], 204), 204)
    check("refer to mediation", eventually(lambda: user.call("POST", "appbase_courtmediations", new_mediation)[0], 204), 204)
    check("add a bond", eventually(lambda: user.call("POST", "appbase_courtbonds", new_bond)[0], 204), 204)
    check("delete a bond", eventually(lambda: user.call("DELETE", f"appbase_courtbonds({bond})")[0], 403), 403)

    print("\nAdjudicator and Court - Judge on the teams")
    user.set_roles(["Basic User", "Adjudication - Adjudicator", "Court - Judge"], [sets["condition"], sets["report"]])
    check("reports on the estate", eventually(lambda: seen("report"), under("report", estate)), under("report", estate))
    check("note on a report", eventually(lambda: user.call("PATCH", f"appbase_courtfiduciaryreports({report})", note)[0], 204), 204)
    check("add a bond", eventually(lambda: user.call("POST", "appbase_courtbonds", new_bond)[0], 403), 403)
    check("update a bond", eventually(lambda: user.call("PATCH", f"appbase_courtbonds({bond})", {"appbase_bondnumber": "NSC-88214"})[0], 403), 403)
    check("add a condition", eventually(lambda: user.call("POST", f"{F}conditions", condition)[0], 204), 204)
    check("refer to mediation", eventually(lambda: user.call("POST", "appbase_courtmediations", new_mediation)[0], 403), 403)

    print("\nCore - User and Court - Mediator on the custody case's team only")
    user.record_team(f"{F}case", custody, template, join=False)
    user.record_team(f"{F}case", estate, template, join=False)
    user.set_roles(["Basic User", "Core - User", "Court - Mediator"], [sets["mediation"], sets["protection order"]])
    user.record_team(f"{F}case", custody, template)  # fails unless the role holds every right the case team gives
    check("mediations on the custody case", seen("mediation"), under("mediation", custody))  # with the clerk's referral
    check("the custody case", eventually(lambda: seen("case"), 1), 1)
    check("parties on the custody case", eventually(lambda: seen("party"), under("party", custody)), under("party", custody))
    check("protection orders (business unit)", eventually(lambda: seen("protection order"), everywhere("protection order")), everywhere("protection order"))
    check("reports", eventually(lambda: seen("report"), "denied"), "denied")
    check("update the mediation", eventually(lambda: user.call("PATCH", f"appbase_courtmediations({mediation})", {"appbase_screeneddate": "2026-07-08"})[0], 204), 204)
    check("refer to mediation", eventually(lambda: user.call("POST", "appbase_courtmediations", new_mediation)[0], 403), 403)
    check("update a party", eventually(lambda: user.call("PATCH", f"{F}parties({mark})", {"appbase_name": "Mark Varga, Respondent"})[0], 403), 403)
    user.record_team(f"{F}case", custody, template, join=False)

    print("\nCore - User and Court - Probate Examiner, on no case team")
    user.set_roles(["Basic User", "Core - User", "Court - Probate Examiner"], [sets["report"], sets["bond"]])
    check("reports (business unit)", eventually(lambda: seen("report"), everywhere("report")), everywhere("report"))
    check("bonds (business unit)", eventually(lambda: seen("bond"), everywhere("bond")), everywhere("bond"))
    check("cases (business unit)", eventually(lambda: seen("case"), everywhere("case")), everywhere("case"))
    check("note on a report", eventually(lambda: user.call("PATCH", f"appbase_courtfiduciaryreports({report})", note)[0], 204), 204)
    check("add a bond", eventually(lambda: user.call("POST", "appbase_courtbonds", new_bond)[0], 204), 204)
    check("mediations", eventually(lambda: seen("mediation"), "denied"), "denied")

    print("\nSupervisors")
    user.set_roles(["Basic User", "Adjudication - Supervisor", "Court - Supervisor"], [sets[k] for k in ("condition", "mediation", "report", "bond")])
    for k in ("condition", "protection order", "mediation", "report", "bond"):
        check(f"{k}s (business unit)", eventually(lambda: seen(k), everywhere(k)), everywhere(k))

    a.patch(f"appbase_courtfiduciaryreports({report})", {"appbase_examinernotes":
            "The inventory values the estate at $410,000, but the bond is $250,000. The bond no longer covers the estate."})
    cleanup(user, temp)
    user.set_roles(["Basic User"])


def access():
    """The foundation's participation and confidentiality records: who sees accommodation requests and internal notes, which
    don't share with the case team, and appearances, interpreter requests and access restrictions, which do. Uses Court Case
    Management's custody case and Johnson v. Chen."""
    user = TestUser("DOMAINS")
    a = user.admin
    F = "appbase_adjudication"
    sets = {k: f"{F}{k}s" for k in ("appearance", "interpreterrequest", "accommodationrequest", "accessrestriction", "internalnote")}
    temp = [(sets["internalnote"], f"{F}internalnoteid"), (sets["accommodationrequest"], f"{F}accommodationrequestid")]
    template = lambda name: a.get(f"teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq '{name}'")["value"][0]["teamtemplateid"]
    case_team, readers = template("Adjudication Case Team"), template("Internal Note Readers")
    case_id = lambda number: a.get(f"{F}cases?$select={F}caseid&$filter=appbase_casenumber eq '{number}'")["value"][0][f"{F}caseid"]
    custody = case_id("FL-2026-0588")
    jvc = a.get(f"{F}cases?$select={F}caseid&$filter=appbase_casenumber eq 'SC-2026-1547'")["value"][0][f"{F}caseid"]
    chen = a.get(f"{F}parties?$select={F}partyid,_appbase_person_value&$filter=_appbase_adjudicationcase_value eq {jvc} "
                 "and appbase_Person/fullname eq 'Linda Chen'")["value"][0]
    judge_note = a.get(f"{sets['internalnote']}?$select={F}internalnoteid&$filter=appbase_name eq 'IN-2026-101'")["value"][0][f"{F}internalnoteid"]
    seat = a.get(f"{sets['accommodationrequest']}?$select={F}accommodationrequestid&$filter=appbase_name eq 'AC-2026-001'")["value"][0][f"{F}accommodationrequestid"]
    for case in (custody, jvc):
        try:
            user.record_team(f"{F}case", case, case_team, join=False)
        except Exception:
            pass  # wasn't on it
    try:
        user.record_team(f"{F}internalnote", judge_note, readers, join=False)
    except Exception:
        pass
    user.share(f"{F}accommodationrequest", seat, grant=False)
    cleanup(user, temp)
    under = lambda k, case: len(a.all(f"{sets[k]}?$select=createdon&$filter=_appbase_adjudicationcase_value eq {case}"))
    everywhere = lambda k: len(a.all(f"{sets[k]}?$select=createdon"))
    seen = lambda k: user.count(sets[k])
    note = lambda case: {"appbase_name": TEMP, "appbase_text": "Checked by the role test.", "appbase_AdjudicationCase@odata.bind": f"/{F}cases({case})"}
    request = {"appbase_name": TEMP, "appbase_request": "Checked by the role test.", "appbase_requesteddate": "2026-12-23",
               "appbase_AdjudicationCase@odata.bind": f"/{F}cases({jvc})", "appbase_Person@odata.bind": f"/contacts({chen['_appbase_person_value']})"}

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    for k in sets:
        check(k + "s", eventually(lambda: seen(k), "denied"), "denied")

    print("\nDocket Clerk and Court - Clerk on the custody case and Johnson v. Chen's teams")
    user.set_roles(["Basic User", "Core - User", "Adjudication - Docket Clerk", "Court - Clerk"], list(sets.values()))
    user.record_team(f"{F}case", custody, case_team)
    user.record_team(f"{F}case", jvc, case_team)
    check("access restrictions on the custody case", eventually(lambda: seen("accessrestriction"), under("accessrestriction", custody)),
          under("accessrestriction", custody))
    check("appearances at Johnson v. Chen's trial", eventually(lambda: seen("appearance"), under("appearance", jvc)), under("appearance", jvc))
    check("interpreter requests in Johnson v. Chen", eventually(lambda: seen("interpreterrequest"), under("interpreterrequest", jvc)),
          under("interpreterrequest", jvc))
    check("accommodation requests someone else took", eventually(lambda: seen("accommodationrequest"), 0), 0)
    check("the judge's internal note", eventually(lambda: seen("internalnote"), 0), 0)
    check("take an accommodation request", eventually(lambda: user.call("POST", sets["accommodationrequest"], request)[0], 204), 204)
    check("the request they took", eventually(lambda: seen("accommodationrequest"), 1), 1)
    check("write an internal note", eventually(lambda: user.call("POST", sets["internalnote"], note(custody))[0], 204), 204)
    check("their own note only", eventually(lambda: seen("internalnote"), 1), 1)
    cleanup(user, temp)

    print("\nAdjudicator and Court - Judge on the teams")
    user.set_roles(["Basic User", "Core - User", "Adjudication - Adjudicator", "Court - Judge"], [sets["appearance"], sets["accessrestriction"]])
    check("accommodation requests not shared with them", eventually(lambda: seen("accommodationrequest"), 0), 0)
    user.share(f"{F}accommodationrequest", seat)
    check("the request the coordinator shared", eventually(lambda: seen("accommodationrequest"), 1), 1)
    check("decide the shared request", eventually(lambda: user.call("PATCH", f"{sets['accommodationrequest']}({seat})",
                                                                    {"appbase_decisionreasons": "Granted as asked, before the case was called."})[0], 204), 204)
    user.share(f"{F}accommodationrequest", seat, grant=False)
    check("add an access restriction", eventually(lambda: user.call("POST", sets["accessrestriction"], {
        "appbase_name": TEMP, "appbase_effectivedate": "2026-12-23", "appbase_AdjudicationCase@odata.bind": f"/{F}cases({custody})"})[0], 403), 403)
    check("the note before they're a reader", eventually(lambda: seen("internalnote"), 0), 0)
    user.record_team(f"{F}internalnote", judge_note, readers)  # fails unless the role reads internal notes
    check("the note once they're a reader", eventually(lambda: seen("internalnote"), 1), 1)
    check("edit a note they only read", eventually(lambda: user.call("PATCH", f"{sets['internalnote']}({judge_note})", {"appbase_name": "For the custody review"})[0], 403), 403)
    user.record_team(f"{F}internalnote", judge_note, readers, join=False)
    for case in (custody, jvc):
        user.record_team(f"{F}case", case, case_team, join=False)

    print("\nSupervisors, on no case team")
    user.set_roles(["Basic User", "Core - User", "Adjudication - Supervisor", "Court - Supervisor"], [sets["appearance"], sets["accessrestriction"]])
    for k in ("appearance", "interpreterrequest", "accessrestriction"):
        check(f"{k}s (business unit)", eventually(lambda: seen(k), everywhere(k)), everywhere(k))
    check("accommodation requests", eventually(lambda: seen("accommodationrequest"), "denied"), "denied")
    check("the judge's internal note", eventually(lambda: seen("internalnote"), 0), 0)

    print("\nCore - User and Adjudication - Access Coordinator")
    user.set_roles(["Basic User", "Core - User", "Adjudication - Access Coordinator"], [sets["accommodationrequest"], sets["interpreterrequest"]])
    check("accommodation requests (business unit)", eventually(lambda: seen("accommodationrequest"), everywhere("accommodationrequest")),
          everywhere("accommodationrequest"))
    check("interpreter requests (business unit)", eventually(lambda: seen("interpreterrequest"), everywhere("interpreterrequest")),
          everywhere("interpreterrequest"))
    check("appearances (business unit)", eventually(lambda: seen("appearance"), everywhere("appearance")), everywhere("appearance"))
    check("access restrictions", eventually(lambda: seen("accessrestriction"), "denied"), "denied")
    check("the judge's internal note", eventually(lambda: seen("internalnote"), 0), 0)
    check("take an accommodation request", eventually(lambda: user.call("POST", sets["accommodationrequest"], request)[0], 204), 204)

    cleanup(user, temp)
    user.set_roles(["Basic User"])


def workforce():
    """The Workforce foundation's roles, with Positions' and Personnel's, on their sample data."""
    user = TestUser("DOMAINS")
    a = user.admin
    sets = {"position": "appbase_positions", "assignment": "appbase_positionassignments", "action": "appbase_personnelactions",
            "action type": "appbase_personnelactiontypes", "job classification": "appbase_jobclassifications",
            "position description": "appbase_positiondescriptions", "accommodation request": "appbase_personnelaccommodationrequests",
            "telework agreement": "appbase_personnelteleworkagreements", "leave donation": "appbase_personnelleavedonations",
            "service milestone": "appbase_personnelservicemilestones"}
    temp = [("appbase_personnelactions", "appbase_personnelactionid"), ("appbase_positiondescriptions", "appbase_positiondescriptionid"),
            ("appbase_personnelleavedonations", "appbase_personnelleavedonationid"), ("appbase_positions", "appbase_positionid"),
            ("appbase_personnelactiontypes", "appbase_personnelactiontypeid"), ("appbase_jobclassifications", "appbase_jobclassificationid")]
    def exact_cleanup():  # not cleanup(): its prefix match is case-insensitive, and "Temporary Promotion" starts with "Temp"
        for entity_set, key in temp:
            for r in a.get(f"{entity_set}?$select={key}&$filter=appbase_name eq '{TEMP}' or _createdby_value eq {user.id}")["value"]:
                a.delete(f"{entity_set}({r[key]})")
                print(f"  deleted {entity_set}({r[key]})")

    exact_cleanup()
    total = {k: len(a.all(f"{v}?$select=createdon")) for k, v in sets.items()}
    seen = lambda k: user.count(sets[k])
    choice = lambda name, label: next(o["Value"] for o in a.get(f"GlobalOptionSetDefinitions(Name='{name}')")["Options"]
                                      if o["Label"]["UserLocalizedLabel"]["Label"] == label)
    employee = a.get("appbase_positionassignments?$select=_appbase_employee_value&$top=1")["value"][0]["_appbase_employee_value"]
    action_type = a.get("appbase_personnelactiontypes?$select=appbase_personnelactiontypeid&$filter=appbase_name eq 'Merit Promotion'")["value"][0]["appbase_personnelactiontypeid"]
    unit = a.get("appbase_organizationunits?$select=appbase_organizationunitid&$filter=appbase_name eq 'Human Resources Department'")["value"][0]["appbase_organizationunitid"]
    position = a.get("appbase_positions?$select=appbase_positionid&$filter=appbase_positionnumber eq 'POS-0016'")["value"][0]["appbase_positionid"]
    action = {"appbase_name": TEMP, "appbase_Employee@odata.bind": f"/contacts({employee})", "appbase_effectivedate": "2027-01-11",
              "appbase_ActionType@odata.bind": f"/appbase_personnelactiontypes({action_type})",
              "appbase_actionstatus": choice("appbase_personnelactionstatus", "Requested")}
    new_position = {"appbase_name": TEMP, "appbase_positionnumber": "TEMP-0001", "appbase_positionstatus": choice("appbase_positionstatus", "Proposed"),
                    "appbase_OrganizationUnit@odata.bind": f"/appbase_organizationunits({unit})"}
    new_type = {"appbase_name": TEMP, "appbase_actioncategory": choice("appbase_personnelactioncategory", "Award"),
                "appbase_assignmenteffect": choice("appbase_personnelassignmenteffect", "None")}
    description = {"appbase_name": TEMP, "appbase_Position@odata.bind": f"/appbase_positions({position})",
                   "appbase_descriptionstatus": choice("appbase_positiondescriptionstatus", "Draft")}
    donation = {"appbase_name": TEMP, "appbase_Donor@odata.bind": f"/contacts({employee})", "appbase_Recipient@odata.bind": f"/contacts({employee})"}

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    for k in ("position", "action", "position description", "accommodation request"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")

    print("\nWorkforce - Supervisor")
    user.set_roles(["Basic User", "Core - User", "Workforce - Supervisor"], readable=[sets["position"]])
    for k in ("position", "assignment", "action type", "job classification"):
        check(f"{k}s (business unit or organization)", eventually(lambda: seen(k), total[k]), total[k])
    check("personnel actions (only their own)", eventually(lambda: seen("action"), 0), 0)
    check("request a personnel action", eventually(lambda: user.call("POST", sets["action"], action)[0], 204), 204)
    check("their own action", eventually(lambda: seen("action"), 1), 1)
    mine = a.get(f"appbase_personnelactions?$select=appbase_personnelactionid&$filter=appbase_name eq '{TEMP}'")["value"][0]["appbase_personnelactionid"]
    check("change their action", eventually(lambda: user.call("PATCH", f"appbase_personnelactions({mine})", {"appbase_justification": "Promotion to team lead."})[0], 204), 204)
    check("delete their action", eventually(lambda: user.call("DELETE", f"appbase_personnelactions({mine})")[0], 403), 403)
    check("add a position", eventually(lambda: user.call("POST", sets["position"], new_position)[0], 403), 403)
    check("position descriptions", eventually(lambda: seen("position description"), "denied"), "denied")

    print("\nWorkforce - HR Specialist")
    user.set_roles(["Basic User", "Core - User", "Workforce - HR Specialist"], readable=[sets["action"]])
    for k in ("position", "assignment", "action", "action type", "job classification"):
        check(f"{k}s", eventually(lambda: seen(k), total[k] + (1 if k == "action" else 0)), total[k] + (1 if k == "action" else 0))
    check("add a position", eventually(lambda: user.call("POST", sets["position"], new_position)[0], 204), 204)
    check("add an action type", eventually(lambda: user.call("POST", sets["action type"], new_type)[0], 204), 204)
    check("delete the action", eventually(lambda: user.call("DELETE", f"appbase_personnelactions({mine})")[0], 204), 204)
    check("accommodation requests", eventually(lambda: seen("accommodation request"), "denied"), "denied")

    print("\nPositions - Classification Specialist")
    user.set_roles(["Basic User", "Core - User", "Positions - Classification Specialist"], readable=[sets["position description"]])
    check("position descriptions", eventually(lambda: seen("position description"), total["position description"]), total["position description"])
    check("draft a position description", eventually(lambda: user.call("POST", sets["position description"], description)[0], 204), 204)
    check("positions, to attach descriptions to (with the specialist's new one)", eventually(lambda: seen("position"), total["position"] + 1), total["position"] + 1)
    check("add a position without the foundation role", eventually(lambda: user.call("POST", sets["position"], new_position)[0], 403), 403)

    print("\nPersonnel - HR Specialist")
    user.set_roles(["Basic User", "Core - User", "Personnel - HR Specialist"], readable=[sets["leave donation"]])
    for k in ("accommodation request", "telework agreement", "leave donation", "service milestone"):
        check(f"{k}s", eventually(lambda: seen(k), total[k]), total[k])
    check("record a leave donation", eventually(lambda: user.call("POST", sets["leave donation"], donation)[0], 204), 204)
    check("personnel actions without the foundation role", eventually(lambda: seen("action"), "denied"), "denied")

    exact_cleanup()
    user.set_roles(["Basic User"])


def one(a, entity_set, name):
    """The ID of the record with this name, as the administrator sees it. TEMP means the test user's newest one, whatever a rule named it."""
    key = next(k for k in a.get(f"{entity_set}?$top=1")["value"][0] if k.startswith("appbase_") and k.endswith("id"))
    if name == TEMP:
        return a.get(f"{entity_set}?$select={key}&$filter=appbase_name eq '{TEMP}' or _createdby_value eq {TestUser.last}&$orderby=createdon desc&$top=1")["value"][0][key]
    return which(a, entity_set, f"appbase_name eq '{name}'")


def which(a, entity_set, condition):
    """The ID of the one record that fits."""
    key = next(k for k in a.get(f"{entity_set}?$top=1")["value"][0] if k.startswith("appbase_") and k.endswith("id"))
    return a.get(f"{entity_set}?$select={key}&$filter={condition}")["value"][0][key]


def option(a, choice, label):
    return next(o["Value"] for o in a.get(f"GlobalOptionSetDefinitions(Name='{choice}')")["Options"] if o["Label"]["UserLocalizedLabel"]["Label"] == label)


def locked_number(user, label, entity_set, body, profile, column, edits=True):
    """Create a case whose number is a locked column: it takes the profile, the number fills itself in and becomes the name, and
    the person who created it can't change it. edits=False is for a role that can't change the case at all. Leaves the test user
    with the profile and one case."""
    a = user.admin
    create = lambda: user.call("POST", entity_set, body)[0]
    user.set_profiles([])
    check(f"create {label}, without the profile", eventually(create, 403), 403)
    key = next(k for k in a.get(f"{entity_set}?$top=1")["value"][0] if k.startswith("appbase_") and k.endswith("id"))
    for r in a.get(f"{entity_set}?$select={key}&$filter=_createdby_value eq {user.id}")["value"]:  # made while the old rights still applied
        a.delete(f"{entity_set}({r[key]})")
    user.set_profiles([profile])
    check(f"create {label}, with it", eventually(create, 204), 204)
    mine = one(a, entity_set, TEMP)
    made = a.get(f"{entity_set}({mine})?$select=appbase_name,{column}")
    check("its name is the number it was given", bool(made[column]) and made["appbase_name"] == made[column], True)
    if not edits:
        return
    check("change its number", eventually(lambda: user.call("PATCH", f"{entity_set}({mine})", {column: "TEMP-1"})[0], 403), 403)
    check("change its name, which goes back to the number", (user.call("PATCH", f"{entity_set}({mine})", {"appbase_name": TEMP})[0],
          a.get(f"{entity_set}({mine})?$select=appbase_name")["appbase_name"] == made[column]), (204, True))


def case_links(user, profile, role, case_set, case_id, lookup, action_lookup):
    """The links from shared tables to a module's cases are secured, since a lookup shows a case's name to people who can't open
    it. HR sees a blank link, and staff who work the cases need the module's field security profile to add or list documents."""
    a = user.admin
    temp = [("appbase_documents", "appbase_documentid")]
    column = f"_{lookup.lower()}_value"
    action = a.get(f"appbase_personnelactions?$select=appbase_personnelactionid&$filter=_{action_lookup}_value ne null&$top=1")["value"][0]["appbase_personnelactionid"]
    document = {"appbase_name": TEMP, f"{lookup}@odata.bind": f"/{case_set}({case_id})"}
    def read(path, value):  # an error isn't a hidden link, so it never passes for one
        status, body = user.call("GET", path)
        return value(body) if status == 200 else status
    link = lambda: read(f"appbase_personnelactions({action})?$select=_{action_lookup}_value", lambda b: b.get(f"_{action_lookup}_value"))
    found = lambda: read(f"appbase_personnelactions?$select=createdon&$filter=_{action_lookup}_value ne null", lambda b: len(b["value"]))
    listed = lambda: read(f"appbase_documents?$select=createdon&$filter={column} eq {case_id} and appbase_name eq '{TEMP}'", lambda b: len(b["value"]))

    print(f"\n{profile}")
    user.set_profiles([])
    user.set_roles(["Basic User", "Core - User", "Workforce - HR Specialist"], ["appbase_personnelactions"])
    check("the case on a personnel action, for HR", eventually(link, None), None)
    check("personnel actions found by their case, for HR", eventually(found, 0), 0)
    user.set_roles(["Basic User", "Core - User", role], ["appbase_documents"])
    check("add a document to a case, without the profile", eventually(lambda: user.call("POST", "appbase_documents", document)[0], 403), 403)
    user.set_profiles([profile])
    check("add a document to a case, with it", eventually(lambda: user.call("POST", "appbase_documents", document)[0], 204), 204)
    check("the case's documents, with it", eventually(listed, 1), 1)
    user.set_profiles([])
    cleanup(user, temp)


def misconduct():
    """Misconduct's roles and the foundation's employee relations role, on Misconduct's sample data: who sees a report, and that
    adverse actions stay with employee relations and the officials they're shared with."""
    user = TestUser("DOMAINS")
    a = user.admin
    M, D = "appbase_misconduct", "appbase_adverseaction"
    sets = {"report": M + "reports", "party": M + "parties", "allegation": M + "allegations", "access grant": M + "accessgrants", "interim measure": M + "interimmeasures",
            "inquiry": M + "inquiries", "statement": M + "statements", "corrective action": M + "correctiveactions",
            "adverse action": D + "s", "ground": D + "grounds", "material": D + "materials", "reply": D + "replies", "appeal": "appbase_decisionappeals"}
    temp = [(M + "statements", M + "statementid"), (M + "inquiries", M + "inquiryid"), (M + "interimmeasures", M + "interimmeasureid"),
            (M + "correctiveactions", M + "correctiveactionid"), (M + "reports", M + "reportid")]
    def remove_actions():  # an adverse action numbers itself, so TEMP is in its appeal rights
        for r in a.get(f"{D}s?$select={D}id&$filter=appbase_appealrights eq '{TEMP}'")["value"]:
            a.delete(f"{D}s({r[D + 'id']})")

    cleanup(user, temp)
    remove_actions()
    total = {k: len(a.all(f"{v}?$select=createdon")) for k, v in sets.items()}
    seen = lambda k: user.count(sets[k])
    template = lambda name: a.get(f"teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq '{name}'")["value"][0]["teamtemplateid"]
    report_team = template("Misconduct Report Team")
    report = one(a, sets["report"], "MR-2026-007")
    action = one(a, sets["adverse action"], "AA-2026-001")
    party = which(a, sets["party"], f"_{M}report_value eq {report} and appbase_Person/fullname eq 'Kenneth Cox'")
    inquiry_id = which(a, sets["inquiry"], f"_{M}report_value eq {report}")
    employee = a.get(f"{sets['adverse action']}({action})?$select=_appbase_employee_value")["_appbase_employee_value"]
    on = lambda k, parent, rid: len(a.all(f"{sets[k]}?$select=createdon&$filter=_{parent}_value eq {rid}"))
    of_report = lambda k: on(k, M + "report", report)
    status = lambda method, path, body=None: user.call(method, path, body)[0]
    REPORT = f"/{M}reports({report})"
    new_report = {"appbase_shorttitle": TEMP, "appbase_receiveddate": "2026-12-28", "appbase_reportstatus": option(a, M + "reportstatus", "Received")}
    under = {"appbase_name": TEMP, "appbase_MisconductReport@odata.bind": REPORT}
    new_action = {"appbase_appealrights": TEMP, "appbase_adverseactionbasis": option(a, D + "basis", "Conduct"),
                  "appbase_adverseactionstatus": option(a, D + "status", "Proposed"), "appbase_Employee@odata.bind": f"/contacts({employee})"}
    appeals = [r["appbase_decisionappealid"] for r in a.all(f"{sets['appeal']}?$select=appbase_decisionappealid&$filter=_{D}_value eq {action}")]
    def share_action(grant=True):  # as the flow does through the action's team, which takes a while to reach a test
        user.share(D, action, "ReadAccess,AppendToAccess", grant)
        for appeal in appeals:
            user.share("appbase_decisionappeal", appeal, "ReadAccess", grant)

    for undo in (lambda: user.record_team(M + "report", report, report_team, join=False), lambda: share_action(False)):
        try:
            undo()
        except Exception:
            pass  # wasn't on it

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    for k in ("report", "adverse action"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")

    print("\nMisconduct - Fact-Finder")
    user.set_roles(["Basic User", "Core - User", "Misconduct - Fact-Finder"], [sets["report"], sets["statement"]])
    check("reports, on no team", eventually(lambda: seen("report"), 0), 0)
    check("statements, on no team", eventually(lambda: seen("statement"), 0), 0)
    user.record_team(M + "report", report, report_team)
    check("the report they were given", eventually(lambda: seen("report"), 1), 1)
    for k in ("party", "allegation", "inquiry"):
        check(f"its {k} records", eventually(lambda: seen(k), of_report(k)), of_report(k))
    check("its statements, two levels down", eventually(lambda: seen("statement"), 1), 1)
    check("change the report", eventually(lambda: status("PATCH", REPORT[1:], {"appbase_name": "Time Records Falsified Over Two Pay Periods"}), 403), 403)
    check("start their own inquiry", eventually(lambda: status("POST", sets["inquiry"], under), 204), 204)
    mine = one(a, sets["inquiry"], TEMP)
    statement = {"appbase_name": TEMP, "appbase_MisconductInquiry@odata.bind": f"/{M}inquiries({mine})", "appbase_MisconductParty@odata.bind": f"/{M}parties({party})"}
    check("take a statement", eventually(lambda: status("POST", sets["statement"], statement), 204), 204)
    check("change someone else's inquiry", eventually(lambda: status("PATCH", f"{M}inquiries({inquiry_id})", {"appbase_name": "Management inquiry - MR-2026-007"}), 403), 403)
    for k in ("corrective action", "access grant", "adverse action", "ground"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")
    user.record_team(M + "report", report, report_team, join=False)
    check("reports, once access ends", eventually(lambda: seen("report"), 0), 0)
    cleanup(user, temp)

    print("\nMisconduct - Manager")
    user.set_roles(["Basic User", "Core - User", "Misconduct - Manager"], [sets["report"], sets["corrective action"], sets["adverse action"]])
    check("reports, on no team", eventually(lambda: seen("report"), 0), 0)
    check("adverse actions, on no team", eventually(lambda: seen("adverse action"), 0), 0)
    locked_number(user, "a report", sets["report"], new_report, "Misconduct - Case Links", "appbase_reportnumber", edits=False)
    check("their own report", eventually(lambda: seen("report"), 1), 1)
    user.record_team(M + "report", report, report_team)
    check("their own and the report they were given", eventually(lambda: seen("report"), 2), 2)
    check("add an interim measure", eventually(lambda: status("POST", sets["interim measure"], under), 204), 204)
    check("record a corrective action decision", eventually(lambda: status("POST", sets["corrective action"], under), 204), 204)
    check("statements", eventually(lambda: seen("statement"), "denied"), "denied")
    check("access grants", eventually(lambda: seen("access grant"), "denied"), "denied")
    check("adverse actions, from the report's team", eventually(lambda: seen("adverse action"), 0), 0)
    share_action()
    check("the adverse action they were given", eventually(lambda: seen("adverse action"), 1), 1)
    for k in ("ground", "material", "reply", "appeal"):
        check(f"its {k} records", eventually(lambda: seen(k), on(k, D, action)), on(k, D, action))
    check("change the adverse action", eventually(lambda: status("PATCH", f"{D}s({action})", {"appbase_suspensiondays": 5}), 403), 403)
    user.record_team(M + "report", report, report_team, join=False)
    share_action(False)
    cleanup(user, temp)

    print("\nMisconduct - Anti-Harassment Coordinator")
    user.set_roles(["Basic User", "Core - User", "Misconduct - Anti-Harassment Coordinator"], [sets["report"], sets["access grant"]])
    for k in ("report", "party", "allegation", "access grant", "interim measure", "inquiry", "statement", "corrective action"):
        check(f"{k}s (business unit)", eventually(lambda: seen(k), total[k]), total[k])
    locked_number(user, "a report", sets["report"], new_report, "Misconduct - Case Links", "appbase_reportnumber")
    for k in ("adverse action", "ground", "reply"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")
    check(f"appeals (only their own, of {total['appeal']})", eventually(lambda: seen("appeal"), 0), 0)  # Core - User reads the appeals someone owns
    cleanup(user, temp)

    print("\nEmployee Relations Specialist, in Workforce and Misconduct")
    user.set_profiles([])
    user.set_roles(["Basic User", "Core - User", "Workforce - Employee Relations Specialist", "Misconduct - Employee Relations Specialist"], [sets["adverse action"], sets["report"]])
    for k in ("adverse action", "ground", "material", "reply"):
        check(f"{k}s (business unit)", eventually(lambda: seen(k), total[k]), total[k])
    check("reports, without a grant", eventually(lambda: seen("report"), 0), 0)
    check("propose an action, without the profile that numbers it", eventually(lambda: status("POST", sets["adverse action"], new_action), 403), 403)
    user.set_profiles(["Workforce - Adverse Action Links"])
    check("propose an action, with it", eventually(lambda: status("POST", sets["adverse action"], new_action), 204), 204)
    made = a.get(f"{D}s?$select={D}id,appbase_name,appbase_actionnumber&$filter=appbase_appealrights eq '{TEMP}'")["value"]
    check("its name is its number", [r["appbase_name"] == r["appbase_actionnumber"] != None for r in made], [True])
    check("delete it", eventually(lambda: status("DELETE", f"{D}s({made[0][D + 'id']})"), 204), 204)
    user.set_profiles([])
    user.record_team(M + "report", report, report_team)
    check("the report they were given", eventually(lambda: seen("report"), 1), 1)
    check("its corrective action decision", eventually(lambda: seen("corrective action"), of_report("corrective action")), of_report("corrective action"))
    user.record_team(M + "report", report, report_team, join=False)

    cleanup(user, temp)
    remove_actions()
    case_links(user, "Misconduct - Case Links", "Misconduct - Anti-Harassment Coordinator", sets["report"], report, "appbase_MisconductReport", D)
    user.set_roles(["Basic User"])


def eeo():
    """EEO's roles, on its sample data: who sees a complaint, and that dispute resolution and settlements stay out of its file."""
    user = TestUser("DOMAINS")
    a = user.admin
    E = "appbase_eeo"
    sets = {"request": E + "requests", "complaint": E + "complaints", "claim": E + "claims", "proposed dismissal": E + "proposeddismissals", "ADR session": E + "adrsessions",
            "settlement": E + "settlements", "investigation": E + "investigations", "sworn statement": E + "swornstatements", "decision": E + "finaldecisions",
            "relief item": E + "reliefs", "appeal": E + "appeals"}
    temp = [(E + "swornstatements", E + "swornstatementid"), (E + "investigations", E + "investigationid"), (E + "finaldecisions", E + "finaldecisionid"),
            (E + "adrsessions", E + "adrsessionid"), (E + "claims", E + "claimid"), (E + "requests", E + "requestid")]
    cleanup(user, temp)
    total = {k: len(a.all(f"{v}?$select=createdon")) for k, v in sets.items()}
    seen = lambda k: user.count(sets[k])
    team = a.get("teamtemplates?$select=teamtemplateid&$filter=teamtemplatename eq 'EEO Complaint Team'")["value"][0]["teamtemplateid"]
    complaint = one(a, sets["complaint"], "EEO-2026-001")
    investigation = which(a, sets["investigation"], f"_{E}complaint_value eq {complaint}")
    person = a.get(f"{sets['complaint']}({complaint})?$select=_appbase_complainantperson_value")["_appbase_complainantperson_value"]
    of = lambda k: len(a.all(f"{sets[k]}?$select=createdon&$filter=_{E}complaint_value eq {complaint}"))
    statements = len(a.all(f"{sets['sworn statement']}?$select=createdon&$filter=_{E}investigation_value eq {investigation}"))
    status = lambda method, path, body=None: user.call(method, path, body)[0]
    under = {"appbase_name": TEMP, "appbase_EEOComplaint@odata.bind": f"/{E}complaints({complaint})"}
    request = {"appbase_shorttitle": TEMP, "appbase_RequesterPerson@odata.bind": f"/contacts({person})", "appbase_receiveddate": "2027-04-12",
               "appbase_applicablerules": option(a, E + "applicablerules", "Revised Part 1614")}
    rename = {"appbase_name": "EEO-2026-001"}
    try:
        user.record_team(E + "complaint", complaint, team, join=False)
    except Exception:
        pass  # wasn't on it

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    for k in ("request", "complaint"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")

    print("\nEEO - Specialist")
    user.set_roles(["Basic User", "Core - User", "EEO - Specialist"], [sets["request"], sets["complaint"]])
    for k in ("request", "complaint", "settlement"):
        check(f"{k}s, on no team", eventually(lambda: seen(k), 0), 0)
    locked_number(user, "a request", sets["request"], request, "EEO - Case Links", "appbase_requestnumber")
    check("offer dispute resolution", eventually(lambda: status("POST", sets["ADR session"], {
        "appbase_name": TEMP, "appbase_RequestForResolution@odata.bind": f"/{E}requests({one(a, sets['request'], TEMP)})"}), 204), 204)
    user.record_team(E + "complaint", complaint, team)
    check("the complaint they were given", eventually(lambda: seen("complaint"), 1), 1)
    for k in ("claim", "proposed dismissal", "investigation", "decision", "relief item"):
        check(f"its {k}s", eventually(lambda: seen(k), of(k)), of(k))
    check("its request, which doesn't come with the team", eventually(lambda: seen("request"), 1), 1)  # only the one they took
    check("delete their request", eventually(lambda: status("DELETE", f"{E}requests({one(a, sets['request'], TEMP)})"), 403), 403)
    cleanup(user, temp)

    print("\nEEO - Investigator, on the team")
    user.set_roles(["Basic User", "Core - User", "EEO - Investigator"], [sets["complaint"], sets["sworn statement"]])
    check("the complaint", eventually(lambda: seen("complaint"), 1), 1)
    check("its claims", eventually(lambda: seen("claim"), of("claim")), of("claim"))
    check("its sworn statements, two levels down", eventually(lambda: seen("sworn statement"), statements), statements)
    check("start an investigation", eventually(lambda: status("POST", sets["investigation"], under), 204), 204)
    check("take a sworn statement", eventually(lambda: status("POST", sets["sworn statement"], {
        "appbase_name": TEMP, "appbase_EEOInvestigation@odata.bind": f"/{E}investigations({one(a, sets['investigation'], TEMP)})",
        "appbase_WitnessPerson@odata.bind": f"/contacts({person})"}), 204), 204)
    check("change the complaint", eventually(lambda: status("PATCH", f"{E}complaints({complaint})", rename), 403), 403)
    for k in ("request", "ADR session", "settlement", "decision", "relief item"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")
    cleanup(user, temp)

    print("\nEEO - Decision Writer, on the team")
    user.set_roles(["Basic User", "Core - User", "EEO - Decision Writer"], [sets["complaint"], sets["decision"]])
    check("the complaint", eventually(lambda: seen("complaint"), 1), 1)
    for k in ("claim", "investigation", "decision"):
        check(f"its {k}s", eventually(lambda: seen(k), of(k)), of(k))
    check("write a decision", eventually(lambda: status("POST", sets["decision"], under), 204), 204)
    check("start an investigation", eventually(lambda: status("POST", sets["investigation"], under), 403), 403)
    for k in ("ADR session", "settlement", "request"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")
    user.record_team(E + "complaint", complaint, team, join=False)
    cleanup(user, temp)

    print("\nEEO - Director, on no team")
    user.set_roles(["Basic User", "Core - User", "EEO - Director"], [sets["request"], sets["appeal"]])
    for k in sets:
        check(f"{k}s (business unit)", eventually(lambda: seen(k), total[k]), total[k])
    check("add a claim", eventually(lambda: status("POST", sets["claim"], under), 204), 204)
    check("delete it", eventually(lambda: status("DELETE", f"{E}claims({one(a, sets['claim'], TEMP)})"), 204), 204)

    cleanup(user, temp)
    case_links(user, "EEO - Case Links", "EEO - Director", E + "complaints", one(a, sets["complaint"], "EEO-2026-001"), "appbase_EEOComplaint", "appbase_eeorelief")
    user.set_roles(["Basic User"])


def records():
    """Records Management's roles, on its sample data: who approves disposal, and that a custodian sees only their own work."""
    user = TestUser("DOMAINS")
    a = user.admin
    sets = {"schedule": "appbase_recordsschedules", "schedule item": "appbase_recordsscheduleitems", "retention record": "appbase_retentionrecords", "hold": "appbase_recordsholds",
            "held record": "appbase_heldrecords", "search": "appbase_recordssearchs", "release": "appbase_publicreleases"}
    temp = [("appbase_heldrecords", "appbase_heldrecordid"), ("appbase_recordssearchs", "appbase_recordssearchid"), ("appbase_recordsholds", "appbase_recordsholdid"),
            ("appbase_retentionrecords", "appbase_retentionrecordid"), ("appbase_publicreleases", "appbase_publicreleaseid"), ("appbase_recordsscheduleitems", "appbase_recordsscheduleitemid")]
    cleanup(user, temp)
    total = {k: len(a.all(f"{v}?$select=createdon")) for k, v in sets.items()}
    seen = lambda k: user.count(sets[k])
    status = lambda method, path, body=None: user.call(method, path, body)[0]
    now = "2026-12-29T15:00:00Z"
    schedule = one(a, sets["schedule"], "Employee Relations Records")
    item = one(a, sets["schedule item"], "EEO formal complaints")
    file = one(a, sets["retention record"], "EEO-2018-004")
    search = one(a, sets["search"], "1:26-cv-00417, Information Technology Department")
    me = a.get(f"{sets['search']}({search})?$select=_ownerid_value")["_ownerid_value"]
    document = a.get(f"{sets['release']}?$select=_appbase_document_value&$top=1")["value"][0]["_appbase_document_value"]
    new_file = {"appbase_name": TEMP, "appbase_retentionstatus": option(a, "appbase_retentionstatus", "Open File"),
                "appbase_ScheduleItem@odata.bind": f"/{sets['schedule item']}({item})"}
    new_hold = {"appbase_name": TEMP, "appbase_recordsholdtype": option(a, "appbase_recordsholdtype", "Other"), "appbase_scope": TEMP, "appbase_placeddatetime": now}
    new_release = {"appbase_name": TEMP, "appbase_editionnumber": 1, "appbase_publicreleasestatus": option(a, "appbase_publicreleasestatus", "Draft"),
                   "appbase_Document@odata.bind": f"/appbase_documents({document})"}
    new_search = {"appbase_name": TEMP, "appbase_recordssearchtype": option(a, "appbase_recordssearchtype", "FOIA Request"), "appbase_scope": TEMP,
                  "appbase_recordssearchstatus": option(a, "appbase_recordssearchstatus", "Assigned")}
    new_item = {"appbase_name": TEMP, "appbase_itemnumber": "T1", "appbase_cutoffevent": TEMP, "appbase_recordsdisposition": option(a, "appbase_recordsdisposition", "Destroy"),
                "appbase_RecordsSchedule@odata.bind": f"/{sets['schedule']}({schedule})"}
    approve = {"appbase_retentionstatus": option(a, "appbase_retentionstatus", "Disposal Approved")}
    held = lambda: {"appbase_name": TEMP, "appbase_helddatetime": now, "appbase_RecordsHold@odata.bind": f"/{sets['hold']}({one(a, sets['hold'], TEMP)})",
                    "appbase_RetentionRecord@odata.bind": f"/{sets['retention record']}({one(a, sets['retention record'], TEMP)})"}

    print("\nBasic User only")
    user.set_roles(["Basic User"])
    for k in sets:
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")

    print("\nRecords Management - Custodian")
    user.set_roles(["Basic User", "Core - User", "Records Management - Custodian"], [sets["search"], sets["schedule"]])
    for k in ("schedule", "schedule item"):
        check(f"{k}s (organization)", eventually(lambda: seen(k), total[k]), total[k])
    for k in ("retention record", "hold", "held record", "search"):
        check(f"{k}s, owning none", eventually(lambda: seen(k), 0), 0)
    check("releases", eventually(lambda: seen("release"), "denied"), "denied")
    a.patch(f"{sets['search']}({search})", {"ownerid@odata.bind": f"/systemusers({user.id})"})
    check("a search assigned to them", eventually(lambda: seen("search"), 1), 1)
    check("work that search", eventually(lambda: status("PATCH", f"{sets['search']}({search})", {"appbase_requestnumber": "1:26-cv-00417"}), 204), 204)
    check("add a search", eventually(lambda: status("POST", sets["search"], new_search), 403), 403)
    check("place a hold", eventually(lambda: status("POST", sets["hold"], new_hold), 204), 204)
    check("add a retention record for a file", eventually(lambda: status("POST", sets["retention record"], new_file), 204), 204)
    check("put the file under the hold", eventually(lambda: status("POST", sets["held record"], held()), 204), 204)
    check("approve its disposal", eventually(lambda: status("PATCH", f"{sets['retention record']}({one(a, sets['retention record'], TEMP)})", approve), 403), 403)
    check("change a schedule item", eventually(lambda: status("PATCH", f"{sets['schedule item']}({item})", {"appbase_itemnumber": "111"}), 403), 403)
    a.patch(f"{sets['search']}({search})", {"ownerid@odata.bind": f"/systemusers({me})"})
    cleanup(user, temp)

    print("\nRecords Management - Records Officer")
    user.set_roles(["Basic User", "Core - User", "Records Management - Records Officer"], [sets["retention record"], sets["search"]])
    for k in ("schedule", "schedule item", "retention record", "hold", "held record", "search"):
        check(f"{k}s", eventually(lambda: seen(k), total[k]), total[k])
    check("releases", eventually(lambda: seen("release"), "denied"), "denied")
    check("add a schedule item", eventually(lambda: status("POST", sets["schedule item"], new_item), 204), 204)
    check("delete it", eventually(lambda: status("DELETE", f"{sets['schedule item']}({one(a, sets['schedule item'], TEMP)})"), 204), 204)
    check("change someone else's file", eventually(lambda: status("PATCH", f"{sets['retention record']}({file})", {"appbase_name": "EEO-2018-004"}), 204), 204)
    check("add a retention record", eventually(lambda: status("POST", sets["retention record"], new_file), 204), 204)
    check("assign a search", eventually(lambda: status("PATCH", f"{sets['search']}({search})", {"ownerid@odata.bind": f"/systemusers({user.id})"}), 204), 204)
    a.patch(f"{sets['search']}({search})", {"ownerid@odata.bind": f"/systemusers({me})"})
    cleanup(user, temp)

    print("\nRecords Management - Release Approver")
    user.set_roles(["Basic User", "Core - User", "Records Management - Release Approver"], [sets["release"]])
    check("releases (business unit)", eventually(lambda: seen("release"), total["release"]), total["release"])
    check("read the document a release names", eventually(lambda: status("GET", f"appbase_documents({document})?$select=appbase_name"), 200), 200)
    check("change that document", eventually(lambda: status("PATCH", f"appbase_documents({document})", {"appbase_name": TEMP}), 403), 403)
    check("add a release", eventually(lambda: status("POST", sets["release"], new_release), 204), 204)
    check("publish it", eventually(lambda: status("PATCH", f"{sets['release']}({one(a, sets['release'], TEMP)})", {
        "appbase_publicreleasestatus": option(a, "appbase_publicreleasestatus", "Published")}), 204), 204)
    for k in ("retention record", "hold", "search"):
        check(f"{k}s", eventually(lambda: seen(k), "denied"), "denied")
    cleanup(user, temp)
    user.set_roles(["Basic User"])


if __name__ == "__main__":
    suites = {"core": core, "investigations": investigations, "appeals": appeals, "courts": courts, "family": family, "access": access, "workforce": workforce,
              "misconduct": misconduct, "eeo": eeo, "records": records}
    if len(sys.argv) != 2 or sys.argv[1] not in suites:
        raise SystemExit(f"Usage: check_roles.py {'|'.join(suites)}")
    suites[sys.argv[1]]()
    print(f"\n{sum(results)} of {len(results)} checks passed")
    sys.exit(0 if all(results) else 1)
