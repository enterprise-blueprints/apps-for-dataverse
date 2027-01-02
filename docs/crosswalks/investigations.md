# Crosswalk: Inspector General investigations

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#investigations) · [Module](../../oversight/investigations)

**December 21, 2026** · Library domain `us.federal.investigations`, release 0.19.0-draft.1 · Module `appbase_investigations` 1.2.1.0

This crosswalk compares the data model in the library's Inspector General investigations domain with the tables in the Investigations module. The library describes 48 entities, 3 lifecycles and 41 requirements. The module has 28 tables. This first pass compares records and their fields. It doesn't yet test the module against the library's 38 requirements. The [generated comparison](#appendix-generated-comparison) at the end lists the facts field by field, for the module as it is now; see [Crosswalks](../building.md#crosswalks).

In short, the two agree on the core case file: the complaint, the investigation, the people in it, interviews, evidence and the report. Since January 2, 2027 the library also keeps each allegation, finding and change of custody as a record, as the module does. The library covers the work an Office of Inspector General must do around the case. That includes protecting complainants' identities, reprisal complaints, subpoenas and supervisory reviews, which the module has added since, and the semiannual report to Congress, which it doesn't have yet.

## Records that match

"Fit" says how closely the module's table covers the library's entity. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Module table | Fit | Differences |
| --- | --- | --- | --- |
| Complaint | Investigation Intake | Close | The module has the anonymous flag, contact method, priority, disposition with a rationale, and who screened it and when. It lacks a confidentiality flag, category, program, estimated loss, a link to a data lead and a reprisal flag. In the library an allegation is a record from the complaint on. In the module it stays a text summary until a case opens. |
| Investigation | Investigation | Close | Case number, category, judicial district, lead agent, priority, status, and open and close dates all match. The module lacks a litigation hold, a retention date, what the case is waiting on and its last activity. |
| Person in a case | Investigation Party | Close | Both record a person's role in one case. The module uses a role table. It lacks the library's employee, senior employee and bargaining unit flags, which drive notices and semiannual reporting. |
| Interview | Investigation Interview, Investigation Interview Participant | Partial | Scheduling, location, recording, transcript and summary all match. The module lacks the warning given to the person (Miranda, Garrity or Kalkines) and when it was signed, and whether the person asked for confidentiality. |
| Evidence item | Evidence Item | Close | What it is, where it came from, who obtained it and where it's kept match. It lacks the library's disposition, disposal date and barcode. |
| Custody entry | Evidence Custody Record | Close | Both sides of each transfer, the seal, the purpose, the condition and the witness match. The module lacks a link from a correction to the entry it corrects. |
| Allegation | Investigation Allegation | Partial | The number, kind, person, date, rule and estimated loss match. The module lacks links to the complaint and the referral, the proposed disposition, and the agency's answer. |
| Finding | Investigation Finding | Close | The allegation, result, facts, rule, reasoning and amount match. The module lacks the report it's in, the subject's response and the answer to it. |
| Evidence for a finding | Evidence Link | Close | The finding, the exhibit or interview and why it matters match. The module lacks a link to a document, the place in it, and whether it helps the subject. It can also support an allegation or an issue. |
| Report of investigation | Investigation Report | Partial | Versions, approval, distribution and security classification match. The module lacks exculpatory information, control weaknesses and the record of drafts returned for changes. |
| Agency referral | Investigation Referral (Agency Referral) | Close | Built in 2.0.0.0: the referral starts from the intake, with an optional investigation, and has the inquiry official, independence statement and sufficiency review. The library links each allegation the agency must address and its answer. The module has no such link, so Referral Summary and Response Summary hold them as text. |
| Prosecutive referral | Investigation Prosecutive Referral, Investigation Judicial Action | Close | Built in 2.0.0.0: the prosecutor, district, consultation, presentation, decision and declination reason, with each indictment, plea, conviction and sentence as a judicial action. Restitution and fines are recovery records linked to the referral. The module lacks the date the Department of Justice received a case, which the semiannual report needs. |
| Reprisal complaint | Reprisal Complaint (`appbase_InvestigationReprisalComplaint`) | Close | Built in 2.1.0.0, with every field the library lists. It links to the complainant, which carries the intake, rather than to the complaint directly, and it's a child of the complainant so it shares the complainant's protection. Its deadlines are plain dates, and a Legal Authority lookup names the law that sets them, so state and local whistleblower laws fit too. It adds the date of the disclosure, which the contributing factor test weighs. |
| Subpoena | Subpoena (`appbase_InvestigationSubpoena`) | Close | Built in 3.0.0.0, with every field the library lists. The recipient is a person or an organization, following the convention's pair of lookups. It adds a number, a status from draft to compliance, and a flag for a financial institution, which means each customer whose records are sought is owed a notice. |
| Customer notice | Customer Notice (`appbase_InvestigationCustomerNotice`) | Close | Built in 3.0.0.0, with every field the library lists. Delivery Method uses Core's choice, since in person or by mail sets a 10- or 14-day objection period. The objection due date is a plain date. |
| Oversight records request | Records Request (`appbase_InvestigationRecordsRequest`) | Close | Built in 3.0.0.0. The office is a Core Organization Unit. A refusal is a value of Request Status, which also covers partial answers. It lacks a new due date, the reason for a delay and the date it went to a supervisor. All three are in the [approved columns](../proposals/oversight-audits-ethics-columns.md#oversight-records-request). |
| Case review | Case Review (`appbase_InvestigationCaseReview`) | Close | Built in 3.0.0.0, with every field the library lists. Review Decision has the library's four outcomes: continue, reassign, add resources or escalate. The Cases Due for Review view lists open cases with no review in 90 days. |
| Assignment | Assignment (`appbase_InvestigationAssignment`) | Close | Built in 3.0.0.0. The agent is a user, because agents sign in to work the case. It adds the agent's role on the case: lead, co-agent or support. A flow puts the agent on the case's Case Team and sets Investigation's Lead Agent, a user, from the open lead assignment. |
| Conflict declaration | Conflict Declaration (`appbase_InvestigationConflictDeclaration`) | Close | Built in 3.0.0.0. The agent is a user. It adds whether there's a conflict and whether the agent was recused, so both can be listed and counted. |
| FBI notice | Law Enforcement Notice (`appbase_InvestigationLawEnforcementNotice`) | Close | Built in 3.0.0.0, under a general name so state and local offices can record notices to a state police agency or an attorney general. The FBI field office is an account. Direction uses Core's Referral Direction, and the investigation is optional because an incoming notice can come before any case. |
| Office report | Semiannual Report (`appbase_InvestigationSemiannualReport`) | Partial | Built in 3.0.0.0, with a column for each count. The library now keeps each number as a figure of its own, and the period and due date on a Required report. The [approved design](../proposals/oversight-audits-ethics-columns.md#office-report) does the same. Its peer review is a lookup. |
| Serious problem report | Serious Problem Report (`appbase_InvestigationSeriousProblemReport`) | Close | Built in 3.0.0.0, with every field the library lists. Drafted By is a user. It has the 7-day due date and links the semiannual report that lists it. |
| Interference with the office | Interference (`appbase_InvestigationInterference`) | Close | Built in 3.0.0.0, with every field the library lists. Interference Type holds the library's kind. It adds a link to the records request a refusal started with. |
| Peer review, Peer review case | Peer Review (`appbase_InvestigationPeerReview`), Peer Review Case | Close | Built in 3.0.0.0. Each sampled case is a Peer Review Case with any exception found, and each recommendation is a Core Action Item regarding the review. It covers only reviews of this office, and the library now covers the ones it does of others too. Limiting reviewers to the sampled cases is still to build. |
| Recommendation | Investigation Recommendation | Partial | The library adds the money, the first target date and why it closed, and keeps each answer from the agency as a Recommendation response. The module keeps one management response. |
| Agency action, Corrective action | Investigation Corrective Action | Partial | The library has one record for the action on a finding, such as discipline, and another for a fix that someone else checks. The module has one table for both. It can also point to a reprisal complaint, as the library's agency action does. |
| Recovery | Investigation Recovery Record | Partial | Both record who owes the money, the amount and its status. The library also keeps what was collected, offset and written off, with the finance office's number for the debt. |
| Case document | Core's Document table | Partial | Module tables link to a shared document through "Supporting Document" lookups. The library's case document has a purpose, a hash, a version, named readers and restrictions. |
| Time entry | Investigation (hours fields) | Partial | The module keeps estimated and actual hours as totals on the case. The library records each person's hours per day. Time, Travel & Expenses already has a time entry table that could serve here. |
| Public release | Public Release (`appbase_PublicRelease`) | Close | In [Records Management](../../features/records-management/DESIGN.md), linked to the Investigation Report, with editions, approval, corrections and withdrawal. The report's own "Is Public" and "External Release Authorized" flags are still there. |
| Retention | Retention Record (`appbase_RetentionRecord`) | Close | In [Records Management](../../features/records-management/DESIGN.md). A flow starts it when the investigation closes. Holds are records of their own. |
| Records search | Records Search (`appbase_RecordsSearch`) | Close | In [Records Management](../../features/records-management/DESIGN.md), with the hold it placed. |

## In the library, not in the module

These are candidates to add to the module. The groups are a suggested order.

**Protecting complainants.** These come first, because the library treats source protection as a design principle rather than a feature.

- **Complainant**, which keeps the person's identity apart from the complaints they make. The person stays a contact, under this project's modeling rule. A restricted Investigation Complainant record holds the link between the intake and that contact, and the protection comes from securing that record. Built in 2.0.0.0; see [decision 2](#decisions-this-crosswalk-raises).
- **Identity disclosure**, which logs each time a complainant's identity is shared, why, and with whose approval. Built in 2.0.0.0 as Investigation Identity Disclosure.
- **Reprisal complaint**, which follows a whistleblower reprisal complaint from receipt through findings to a decision and relief. It has its own lifecycle and statutory deadlines. Built in 2.1.0.0 as Reprisal Complaint; see [Records that match](#records-that-match).

**Running an investigation.** Subpoenas, customer notices, records requests, case reviews, assignments, conflict declarations and FBI notices are built in 3.0.0.0; see [Records that match](#records-that-match).

**Still to decide.**

- **Task** and **Message**, which cover the leads in a case and letters to complainants. Dataverse's own tasks and emails, or Process Automation's action items, may cover these. That's a design choice, not a missing table.

**Working with audits.** Three records came with the ones that Audits and Investigations share in the library: a **Recommendation response**, an **Office report figure** and an **Oversight referral**. All three are in the [approved columns](../proposals/oversight-audits-ethics-columns.md) for the Oversight foundation. A **Required report** is planned for [Core](../proposals/core-columns.md#required-report).

**Reporting and oversight.** Semiannual reports, serious problem reports, interference with the office and peer reviews are built in 3.0.0.0; see [Records that match](#records-that-match).

**Analytics and AI.**

- **Data lead**, which covers leads that rules find in agency data, before anyone complains.
- **Suggestion**, which records what an AI assistant proposed and whether a person accepted it.

## In the module, not in the library

These are candidates to offer the library's investigations domain.

- **Evidence access and storage.** Evidence Access Log records each time someone viewed or downloaded an item. Evidence Storage Location describes the places evidence is kept.
- **Issues.** Investigation Issue breaks an allegation into the questions it raises.
- **The investigation plan.** Investigation Plan records scope, objectives, methodology, resources, risks and approval. The library has only the plan's approval date on the case.
- **Related cases and locations.** Investigation Related Cases and Investigation Location link a case to other cases and places.
- **The case outcome.** Investigation Outcome counts substantiated, unsubstantiated and inconclusive allegations, with lessons learned.
- **Reference tables.** Investigative types carry a standard duration and flag legal review. Referral types carry a standard response time.

## Decisions this crosswalk raises

1. **How people are modeled.** *Decided: every person is a contact.* This applies across all modules, whatever the person's role: staff, complainants, subjects or witnesses. The module already does this for nearly every lookup, so ones like Lead Investigator, Received By and Subject Person stay as they are. Six approval and recording lookups point to users on purpose, because they record the app user who took the action. The [module's design notes](../../oversight/investigations/DESIGN.md#people) list them. Where the library has a person entity, such as Complainant, Person in a case or an agent, the module uses Contact, with any role-specific data on a relationship record such as Investigation Party. This keeps the number of tables down across the modules.
2. **How complainants are protected.** *Decided: a separate, restricted complainant record.* The intake loses its four reporter fields (Reporter Person, Reporter Contact, Reporter Name and Reporter Account). A small complainant record links the intake to the contact, with confidentiality requested and consent to disclose. Record-level security restricts it: hotline analysts read it through their role, and the agents on a case get it through the case's access team. Column-level security was considered, but it works by role across every record, so it can't limit the identity to the agents on one case. An Identity disclosure record logs each time the identity is shared, with the reason, the recipient, whether the complainant consented and who approved it. The complainant never appears as an Investigation Party, because parties are visible to everyone on the case. See the [module's design notes](../../oversight/investigations/DESIGN.md#protecting-complainants).
3. **How the lifecycles line up.** *Decided: each record owns its own lifecycle.* The intake follows the library's complaint states: received, screened, then a decision to investigate, refer or close, with declined and duplicate as reasons for closing. Intake Status, Screening Status and Disposition collapse toward that. The investigation follows the library's case states (Opened, Active, Reported, With prosecutors, With the agency and Closed) and drops Intake and Screening from its status. Built in Investigations 2.0.0.0: Screening Status is gone, and Intake Status, Disposition and Case Status use the library's states.
4. **Where a referral starts.** *Decided: where the library says. Built in 2.0.0.0.* An agency referral starts from the intake, with an optional link to an investigation. A prosecutive referral starts from an investigation.
5. **Whether agency and prosecutive referrals stay one table.** *Decided: split them. Built in 2.0.0.0.* Keeping one table would have given one list of everything sent out and no data move. But the two kinds share few columns, hang off different records and need different security, so one table would be half empty on every row. The existing referral table becomes the agency referral: due date, inquiry official, the agency's findings and the hotline's review of whether the response is sufficient. A new prosecutive referral records the office, when the case was presented, the decision and reason, and its results, which connect to the module's existing Outcome and Recovery records instead of repeating them.

The library calls the intake a Complaint. Its display name can follow; renaming the table itself waits for the field cleanup pass.

## Not compared yet

- The library's 38 requirements and their acceptance criteria.
- Choice values beyond the status fields, such as allegation types, finding results and evidence categories.
- The library's 25 components and how the module's forms, views and app map to them.

<!-- crosswalk:begin -->

## Appendix: generated comparison

Generated by `.scripts/crosswalk.py` from library domain `us.federal.investigations` release 0.19.0-draft.1 and module `appbase_investigations` 3.0.0.0. Don't edit this part: confirm or correct a match in [investigations.json](investigations.json) and run `python .scripts/crosswalk.py investigations` again.

The library describes 48 entities, 25 of them from its shared patterns, with 3 lifecycles and 41 requirements. The module has 45 tables. 39 entities have a matching table: 39 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Complaint | Investigation Intake | confirmed | referenceCode → Intake Number; receivedAt → Intake Date Time; channel → Method of Contact; anonymous → Is Anonymous; whatHappened → Allegation Summary; priority → Priority; disposition → Disposition; reason → Disposition Rationale; decidedBy → Screened By; decidedAt → Screening Date | confidential, complainantId, program, leadId, reprisalAlleged, weaknessCaseId, oversightReferralId |
| Allegation | Investigation Allegation | confirmed | caseId → Investigation; personId → Subject Person; number → Allegation Number ~; allegation → Description; category → Allegation Type; office → Subject Organization Unit; happenedAt → Alleged Date; possibleViolation → Legal Authority; estimatedLoss → Estimated Monetary Impact | complaintId, referralId, proposedDisposition, agencyFinding, agencyFacts |
| Complainant | Investigation Complainant | confirmed | name → Complainant Number; employee → Is Employee; confidentialityRequested → Confidentiality Requested; consentToDisclose → Consent To Disclose | contact |
| Identity disclosure | Investigation Identity Disclosure | confirmed | complainantId → Complainant; disclosedTo → Disclosed To Account ~; reason → Disclosure Reason ~; consented → Complainant Consented ~; approvedBy → Approved By; disclosedAt → Disclosure Date ~ | – |
| Agency referral | Agency Referral | confirmed | complaintId → Intake; office → Referred To Organization Unit; responseRequired → Response Required; dueAt → Response Due Date; sentAt → Referral Date; inquiryOfficial → Inquiry Official; respondedAt → Response Received Date; sufficiency → Sufficiency Decision ~; reviewedAt → Sufficiency Decision Date; independenceSignedAt → Independence Statement Signed | method, reviewedBy |
| Reprisal complaint | Reprisal Complaint | confirmed | complaintId → (no column, confirmed); complainantId → Complainant; caseId → Investigation; employer → Employer; contractOrGrant → Contract Or Grant; disclosure → Protected Disclosure ~; disclosedTo → Disclosed To; harm → Alleged Harm ~; reprisalAt → Reprisal Date; receivedAt → Received Date; firstDueAt → Findings Due Date; dueAt → Extended Due Date; agreedAt → Extension Agreed Date ~; screening → Screening Rationale ~; findings → Findings; reportedAt → Findings Reported Date ~; decisionDueAt → Decision Due Date; decision → Decision Rationale ~; relief → Relief Ordered; decidedAt → Decision Date; compliedAt → Employer Complied Date ~; enforcementFiledAt → Enforcement Filed Date; courtOpenFrom → Court Access Date; suitDeadline → Last Court Filing Date | – |
| Investigation | Investigation | confirmed | caseNumber → Case Number; kind → Investigative Type; category → Investigative Category ~; district → Judicial District ~; leadAgentId → Lead Agent; priority → Priority; status → Case Status ~; openedAt → Investigation Start Date; closedAt → Closure Date ~ | complaintId, coordination, planApprovedAt, results, waitingOn, lastActivityAt |
| Person in a case | Investigation Party | confirmed | caseId → Investigation; role → Investigative Party Role ~; name → Party Number | employee, seniorEmployee, bargainingUnit |
| Interview | Investigation Interview, Investigation Interview Participant | confirmed | caseId → Investigation; personId → Person; recording → Recording Authorized ~; memorandum → Interview Summary; interviewedAt → Actual Date Time | warning, warningSignedAt, present, confidentialityRequested |
| Case document | Document (Core) | confirmed | version → Version | caseId, purpose, title, format, hash, confidential, namedReaders, addedBy, addedAt, restriction |
| Evidence item | Evidence Item | confirmed | caseId → Investigation; description → Description; source → Source Account ~; obtainedBy → Collected By; obtainedAt → Collection Date; location → Evidence Storage Location ~; hash → Digital Hash ~ | disposition, disposedAt, barcode |
| Custody entry | Evidence Custody Record | confirmed | evidenceId → Evidence Item; kind → Custody Event Type; happenedAt → Event Date Time; fromPerson → From Custodian; toPerson → To Custodian; fromPlace → From Location; toPlace → To Location; purpose → Purpose; sealNumber → Seal Number; sealIntact → Seal Intact; condition → Condition After; witness → Witness; recordedBy → Recorded By | correctsCustodyEntryId |
| Subpoena | Subpoena | confirmed | caseId → Investigation; recipient → Recipient Account ~; records → Records Requested ~; signedBy → Signed By; servedAt → Served Date; dueAt → Due Date; compliedAt → Complied Date | – |
| Customer notice | Customer Notice | confirmed | subpoenaId → Subpoena; customer → Customer; sentAt → Sent Date; method → Delivery Method ~; objectionDueAt → Objection Due Date; challenge → Challenge Filed ~; challengeResult → Challenge Result; delayedUntil → Delayed Until Date; delayOrder → Delay Order; sharedWith → Shared With; certifiedBy → Certified By; shareNoticeAt → Share Notice Date | – |
| FBI notice | Law Enforcement Notice | confirmed | caseId → Investigation; fieldOffice → Agency Office; direction → Direction; subjects → Subjects; allegation → Allegation Summary ~; reason → Notice Reason ~; dueAt → Due Date; sentAt → Notice Date | – |
| Case review | Case Review | confirmed | caseId → Investigation; reviewedBy → Reviewed By; reviewedAt → Review Date ~; decision → Review Decision ~; nextSteps → Next Steps; nextReviewAt → Next Review Date | – |
| Assignment | Assignment | confirmed | caseId → Investigation; agentId → Agent; assignedBy → Assigned By; assignedAt → Start Date; endedAt → End Date; reason → Reassignment Reason ~ | – |
| Report of investigation | Investigation Report | confirmed | caseId → Investigation; version → Version Number ~; approvedBy → Approved By; approvedAt → Approval Date; copies → Distribution List; draftedAt → Prepared Date | exculpatory, controlWeaknesses, returns |
| Finding | Investigation Finding | confirmed | caseId → Investigation; allegationId → Investigation Allegation; number → Finding Number ~; result → Finding Result ~; facts → Basis; ruleBroken → Legal Standard Applied; reasoning → Analysis; amountLost → Monetary Impact; madeBy → Determined By; madeAt → Finding Date | reportId, subjectResponse, answerToSubject |
| Evidence for a finding | Evidence Link | confirmed | findingId → Investigation Finding; evidenceId → Evidence Item; interviewId → Investigation Interview; whatItShows → Relevance | documentId, whereInIt, helpsSubject |
| Prosecutive referral | Investigation Prosecutive Referral, Investigation Judicial Action | confirmed | caseId → Investigation; office → Prosecutor Account; presentedAt → Presented Date; decision → Prosecution Decision ~; decidedAt → Decision Date; reason → Declination Reason ~; consultedAt → Consultation Date | indictments, convictions, advice |
| Agency action | Investigation Corrective Action | confirmed | caseId → Investigation; findingId → Investigation Finding; action → Action Number ~; dueAt → Due Date; reprisalId → Reprisal Complaint | reportId, referralId, allegationId, decidedBy, reportedAt, appealed, appealResult |

### Shared records

These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Oversight records request | Records Request | confirmed | caseId → Investigation; office → Office; items → Records Requested; sentAt → Sent Date; dueAt → Due Date; receivedAt → Received Date; status → Request Status ~; reportedToHeadAt → Reported To Agency Head Date | firstDueAt, delayReason, escalatedAt |
| Time entry | Investigation | confirmed | caseId → (the record itself); hours → Actual Hours ~; category → Investigative Category ~ | workedOn, activity, approvedBy, approvedAt, correctsTimeId, personnelId |
| Recommendation | Investigation Recommendation | confirmed | caseId → Investigation; text → Recommended Action; addressee → Recommended To; issuedAt → Recommendation Date; decision → Recommendation Status; decidedAt → Response Date; status → Implementation Status | reportId, number, firstTargetDate, targetDate, questionedCosts, unsupportedCosts, betterUse, disallowed, betterUseAgreed, closureReason, closureEvidence, closedBy, closedAt |
| Recovery | Investigation Recovery Record | confirmed | caseId → Investigation; prosecutionId → Prosecutive Referral; debtor → Recovered From Person; kind → Recovery Type; amount → Recovery Amount ~; status → Recovery Status ~ | actionId, agreedAt, receivableNumber, recordedAt, collected, offset, writtenOff, closedAt |
| Conflict declaration | Conflict Declaration | confirmed | caseId → Investigation; agentId → Agent; signedAt → Signed Date; conflicts → Has Conflict ~ | recusalsCheckedAt, recusalResult |
| Public release | Public Release (Records Management) | confirmed | reportId → Investigation Report; summary → Summary; edition → Edition Number ~; approvedBy → Approved By; publishedAt → Published DateTime; address → Public Address ~; replacesId → Replaces Release; correction → Correction Details ~; withdrawnAt → Withdrawn Date | – |
| Serious problem report | Serious Problem Report | confirmed | caseId → Investigation; problem → Description; facts → Supporting Facts ~; draftedBy → Drafted By; sentToHeadAt → Sent To Agency Head Date; headComments → Agency Head Comments ~; sendBy → Congress Due Date; sentToCongressAt → Sent To Congress Date; officeReportId → Semiannual Report | – |
| Office report | Semiannual Report | confirmed | status → Report Status ~; retaliationOutcomes → Retaliation Accountability; peerReviewId → Peer Review; signedAt → Signed Date; dueToHeadAt → Agency Head Due Date; sentToHeadAt → Sent To Agency Head Date; headComments → Agency Head Comments ~ | requiredReportId, mainProblems, signedBy |
| Interference with the office | Interference | confirmed | caseId → Investigation; kind → Interference Type; description → Description; agencyReason → Agency Reason; oversightRequestId → Records Request; startedAt → Start Date ~; endedAt → End Date; recordedBy → Recorded By; officeReportId → Semiannual Report | – |
| Peer review | Peer Review | confirmed | otherOffice → Reviewing Office; periodStart → Review Period Start Date ~; periodEnd → Review Period End Date ~; closedFiles → Cases Closed; sampledFiles → Cases Sampled; exceptions → Exceptions Found ~; rating → Peer Review Rating; issuedAt → Issued Date | direction, kind, openRecommendations |
| Peer review case | Peer Review Case | confirmed | caseId → Investigation; peerReviewId → Peer Review; exception → Exception Details ~ | details |
| Corrective action | Investigation Corrective Action | confirmed | problem → Description; office → Assigned Organization Unit; plan → Implementation Plan; ownerId → Assigned To; dueAt → Due Date; status → Action Status ~; completedAt → Completion Date; checkedBy → Verified By; checkedAt → Verification Date; checkResult → Verification Notes | peerReviewId, cause, source, firstDueAt, completedBy |
| Retention | Retention Record (Records Management) | confirmed | scheduleItemId → Schedule Item; cutoffAt → Cutoff Date; disposeAfter → Dispose After Date; action → Disposition Completed; onHold → On Hold; approvedBy → Approved By; disposedAt → Disposed Date; caseId → Investigation | – |
| Records schedule item | Records Schedule Item (Records Management) | confirmed | schedule → Records Schedule; itemNumber → Item Number; authorityNumber → Authority Number; description → Description; cutoffEvent → Cutoff Event; period → Retention Period; periodUnit → Retention Period Unit; disposition → Records Disposition; replacedByItemId → Superseded By Item | – |
| Records hold | Records Hold (Records Management) | confirmed | kind → Records Hold Type; referenceNumber → Reference Number; scope → Scope; requestedBy → Requested By Person; placedBy → Placed By; placedAt → Placed DateTime; releasedBy → Released By; releasedAt → Released DateTime; releaseReason → Release Reason | – |
| Held record | Held Record (Records Management) | confirmed | recordsHoldId → Records Hold; retentionId → Retention Record; heldAt → Held DateTime; releasedAt → Released DateTime | – |
| Records search | Records Search (Records Management) | confirmed | request → Request Number ~; kind → Records Search Type; requestedBy → Requested By Account ~; scope → Scope; dueAt → Due Date; custodian → Custodian; recordsHoldId → Records Hold; locations → Locations Searched ~; terms → Search Terms ~; result → Result Details ~; returnedAt → Returned Date; caseId → Investigation | – |

No table: Oversight referral (Shared record); Review request (Shared record); Recommendation response (Shared record); Task (Staff tasks); Message (Letters); Office report figure (Shared record); Required report (Shared record); Suggestion (AI assistance).

### Library entities with no table

"Confirmed" means the .json file records that the module has no table for it; the others have no table the script could suggest.

| Library entity | Fields | Note |
| --- | --- | --- |
| Data lead | rule, dataSource, records, estimatedLoss, flaggedAt, reviewedBy, decision, reason, complaintId | confirmed |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Investigation Intake | Incident Date, Incident Description, Incident Location, Intake Status, Notes, Potential Investigative Type, Received By, Related Investigation, Reported Date, Screening Notes, Short Title, Subject Account, Subject Organization Unit, Subject Person, Supporting Document |
| Investigation Allegation | Allegation Status, Estimated Monetary Impact (Base), Impacted Account, Impacted Person, Notes, Policy Violated, Regulation Violated, Severity Level, Subject Account |
| Investigation Complainant | Account, Details, Intake, Person |
| Investigation Identity Disclosure | Complainant Notified, Details, Disclosed To Person, Investigation |
| Agency Referral | Investigation, Investigative Referral Type, Justification, Notes, Referral Status, Referral Summary, Referred By, Referred To Account, Referred To Contact, Response Summary, Steps Still Needed, Supporting Document |
| Reprisal Complaint | Complaint Status, Decline Reason, Disclosure Date, Finding Result, Legal Authority, Relief Amount, Relief Amount (Base), Reprisal Found |
| Investigation | Actual Completion Date, Assigned Organization Unit, Background, Closure Rationale, Compliance Framework, Estimated Hours, Intake Date, Investigation Budget, Investigation Budget (Base), Investigation Team, Is Confidential, Legal Authority, Notes, Overall Disposition, Parent Investigation, Primary Location, Related Investigation, Reporting Organization Unit, Security Classification, Severity Level, Short Title, Subject Summary, Target Completion Date, Total Allegations, Total Findings, Visibility |
| Investigation Party | Account, Confidentiality Level, Contact Information, Cooperation Status, First Contact Date, Is Protected, Last Contact Date, Notes, Organization Unit, Party Type, Person |
| Investigation Interview | Attendance Status, Cooperation Status, Duration (Minutes), Follow Up Notes, Follow Up Required, Interview Location, Interview Number, Interview Subject, Interview Type, Key Statements, Notes, Primary Interviewer, Recording Location, Scheduled Date Time, Subject Representation, Supporting Document, Transcript Available, Transcript Document, Virtual Meeting URL |
| Investigation Interview Participant | Attendance Confirmed, Attendance Status, Cooperation Status, Investigation Interview, Notes, Participant Role |
| Document (Core) | Author, Description, Document Number, External Author, File Name, File Size, File URL, General Category, Owning Organization Unit, Publication Date, Publication Status, Security Classification |
| Evidence Item | Chain of Custody Verified, Current Custodian, Evidence Status, Evidence Type, File Format, File Size (MB), Is Copy, Is Original, Notes, Physical Description, Potential Evidentiary Value, Relevance, Security Classification, Serial Number, Source Location, Source Person, Supporting Document |
| Evidence Custody Record | Condition Before, Notes |
| Subpoena | Financial Institution, Recipient Person, Reviewed By, Signed Date, Subpoena Status |
| Assignment | Assignment Role |
| Investigation Report | Approval Status, Distribution Date, External Release Authorized, Is Public, Notes, Prepared By, Report Document, Report Number, Report Status, Report Summary, Report Type, Security Classification |
| Investigation Finding | Evidence Summary, Finding Status, Finding Type, Investigative Issue, Monetary Impact (Base), Notes, Policy Reference, Requires Corrective Action, Requires Referral, Severity Level, Supporting Document |
| Evidence Link | Investigation, Investigation Allegation, Investigative Issue, Link Type, Notes |
| Investigation Prosecutive Referral | Adjudication Type, Details, Judicial District, Prosecutor Person |
| Investigation Judicial Action | Action Date, Action Type, Details, Prosecutive Referral, Subject Person |
| Investigation Corrective Action | Action Type, Investigation Recommendation, Notes, Priority, Progress Notes, Verification Required |
| Investigation Recommendation | Estimated Cost, Estimated Cost (Base), Expected Benefit, Investigation Finding, Management Response, Notes, Priority, Rationale, Recommendation Type, Recommended By, Related Corrective Action, Response By, Response Required By Date |
| Investigation Recovery Record | Asset Description, Current Value, Current Value (Base), Disposition, Investigation Finding, Notes, Payment Reference, Recorded By, Recovered From Account, Recovery Amount (Base), Recovery Date, Recovery Method, Supporting Document |
| Conflict Declaration | Declared Conflicts, Recused |
| Public Release (Records Management) | Approved DateTime, Document, Information Omitted, Public Release Status, Withdrawal Reason |
| Semiannual Report | Congress Due Date, Convictions, Counting Method, Indictments, Justice Referrals, Period End Date, Period Start Date, Records Refusals Reported, Recoveries, Recoveries (Base), Report Document, Reports Issued, Retaliation Findings, Senior Employee Cases Not Disclosed, Senior Employee Cases Substantiated, Sent To Congress Date, Serious Problem Reports, State And Local Referrals |
| Peer Review | Report Document |
| Peer Review Case | Exception Found |
| Retention Record (Records Management) | Approved DateTime, Description, Disposed By, Document, Organization Unit, Retention Status, Return Reason, Storage Location, Transfer Reference |
| Records Schedule Item (Records Management) | Default For, Organization Id |
| Records Hold (Records Management) | Requested By Account |
| Records Search (Records Management) | Organization Unit, Records Found, Records Search Status, Requested By Person |

### Module tables with no library entity

| Module table | Columns | Description |
| --- | --- | --- |
| Evidence Access Log (`appbase_evidenceaccesslog`) | 11 |  |
| Evidence Storage Location (`appbase_evidencestoragelocation`) | 11 |  |
| Evidence Type (`appbase_evidencetype`) | 6 |  |
| Investigation Issue (`appbase_investigationissue`) | 12 |  |
| Investigation Location (`appbase_investigationlocation`) | 8 |  |
| Investigation Outcome (`appbase_investigationoutcome`) | 21 |  |
| Investigation Plan (`appbase_investigationplan`) | 17 |  |
| Investigation Related Cases (`appbase_investigationrelatedcases`) | 6 |  |
| Investigative Category (`appbase_investigativecategory`) | 4 |  |
| Investigative Issue (`appbase_investigativeissue`) | 1 |  |
| Investigative Party Role (`appbase_investigativepartyrole`) | 6 |  |
| Investigative Referral Type (`appbase_investigativereferraltype`) | 7 |  |
| Investigative Type (`appbase_investigativetype`) | 7 |  |

### Relationships

Of the library's 59 relationships between two matched entities, the module has 43 as lookups, 2 as lookups the other way round, and lacks 14.

| Library relationship | In the module |
| --- | --- |
| Complaint → Complainant (`complainantId`) | the other way round: Investigation Complainant looks up Investigation Intake |
| Investigation → Complaint (`complaintId`) | the other way round: Investigation Intake looks up Investigation |
| Interview → Person in a case (`personId`) | missing: Investigation Interview, Investigation Interview Participant has no lookup to Investigation Party |
| Agency action → Report of investigation (`reportId`) | missing: Investigation Corrective Action has no lookup to Investigation Report |
| Agency action → Agency referral (`referralId`) | missing: Investigation Corrective Action has no lookup to Agency Referral |
| Case document → Investigation (`caseId`) | missing: Document (Core) has no lookup to Investigation |
| Reprisal complaint → Complaint (`complaintId`) | missing: Reprisal Complaint has no lookup to Investigation Intake |
| Recommendation → Report of investigation (`reportId`) | missing: Investigation Recommendation has no lookup to Investigation Report |
| Recovery → Agency action (`actionId`) | missing: Investigation Recovery Record has no lookup to Investigation Corrective Action |
| Corrective action → Peer review (`peerReviewId`) | missing: Investigation Corrective Action has no lookup to Peer Review |
| Allegation → Complaint (`complaintId`) | missing: Investigation Allegation has no lookup to Investigation Intake |
| Allegation → Agency referral (`referralId`) | missing: Investigation Allegation has no lookup to Agency Referral |
| Allegation → Person in a case (`personId`) | missing: Investigation Allegation has no lookup to Investigation Party |
| Finding → Report of investigation (`reportId`) | missing: Investigation Finding has no lookup to Investigation Report |
| Evidence for a finding → Case document (`documentId`) | missing: Evidence Link has no lookup to Document (Core) |
| Agency action → Allegation (`allegationId`) | missing: Investigation Corrective Action has no lookup to Investigation Allegation |

### Lifecycles

**Complaint**: Received, Screened, Referred, Investigating, Closed.

- Investigation Intake, Intake Status: has Received, Screened, Referred, Investigating, Closed.

**Investigation**: Opened, Active, Reported, With prosecutors, With the agency, Closed.

- Investigation, Case Status: has Opened, Active, Reported, With prosecutors, With the agency, Closed.

**Reprisal complaint**: Received, Investigating, Not investigated, Findings reported, Decided.

- Reprisal Complaint, Complaint Status: has Received, Investigating, Not investigated, Findings reported, Decided.

<!-- crosswalk:end -->
