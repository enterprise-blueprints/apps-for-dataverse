# Crosswalk: Federal hiring

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#hiring) · [Module](../../workforce/hiring)

**December 30, 2026** · Library domain `us.federal.hiring`, release 0.19.0-draft.1 · Module `appbase_hiring` 1.2.1.0

This crosswalk compares the data model in the library's Federal hiring domain with the tables in the Hiring module. The [generated comparison](#appendix-generated-comparison) at the end lists the facts; the sections above it record what they mean and what to do about them.

Of the domain's 22 own records, 10 have a table. The module covers an ordinary hire from request to offer. It lacks what makes a hire a public sector one: categories and certificates, veterans' preference, conflict checks for raters, and onboarding.

## Records that match

"Fit" says how closely the table covers the library's record. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Table | Fit | Differences |
| --- | --- | --- | --- |
| Position | Position, in the Workforce foundation | Close | Pay plan and risk level have no columns. See the [Positions crosswalk](positions.md). |
| Hiring request | HR Workforce Request | Close | Confirmation that funds are available has no column. Funding Source is free text. The library's request points to its vacancy, so one vacancy can fill several. In the module the vacancy points to one request. |
| Vacancy | HR Requisition | Partial | The hiring path has no column, so nothing says who may apply. |
| Public release | HR Requisition Posting | Partial | Both have one for each place, with its own dates. The library's keeps every edition, what changed and who may apply. |
| Assessment plan | HR Requisition Requirement | Partial | The module lists requirements and their weights. There's no plan as a whole, with its hurdles, quality categories, ranking method, cutoff and approval. |
| Applicant | HR Candidate | Partial | Points to a contact, but also keeps its own name, email, phone and address. The library keeps those on the application, as the person gave them. |
| Application | HR Application | Partial | Qualified, referred and hired aren't states. Its two status columns, Stage and Decision Status, follow private sector steps. Quality category, consent to share, and the proof and decision for veterans' preference aren't there. |
| Rating | HR Application Skill Assessment, HR Evaluation | Partial | Two tables hold a score for one competency, and a third, HR Application Evaluation, holds the overall one. None requires the rater to declare conflicts first. |
| Interview | HR Interview | Partial | The panel is free text. The question set, scores and accommodation have no columns. |
| Selection | HR Selection Decision | Partial | Has approvals by the hiring manager, HR and an executive. It isn't tied to a certificate, or to the request it fills. |
| Offer | HR Offer | Close | Tentative and final offers aren't told apart. The module adds negotiation. |
| Pre-employment check | HR Pre-Hire Requirement | Close | The library adds the day a person may start and any limit on their work. The module adds the vendor, the cost and whether the check blocks the start date. |

## In the library, not in the module

Nothing here is approved or built. The rounds are suggestions.

| Library entity | What it is | Suggested round |
| --- | --- | --- |
| Certificate, Certificate candidate | The list referred to the hiring manager, and each person on it | First |
| Conflict declaration | A rater's statement of any conflict, before rating. It's built in Core and needs a lookup from Hiring. | First |
| Priority claim | A claim to be considered first, such as by a displaced employee | First |
| Selection review | A committee's review of a selection before the offer | First |
| Reference | What one reference said | First |
| Onboarding, Employment eligibility verification, PIV credential | The first day, the Form I-9 and the ID card | Second |
| Pass-over request | The agency's request to pass over a veteran with preference | Second, for federal agencies and states with similar rules |
| Certificate share | Letting another office hire from the same list | Second |
| Demographic survey, Applicant flow request | Voluntary survey answers, kept away from the people who decide | Later. They need strict access rules of their own. |
| Retention, Records search | How long files are kept, and searches of them | Connect them to [Records Management](../../features/records-management/DESIGN.md), as Investigations, Adjudication, EEO and Misconduct already are. |
| Task, Message | Staff tasks and letters | Core's Action Item, and Dataverse's Email and Letter activities. |
| Contact | Questions from applicants | Waits for the shared Public Contact feature |
| Suggestion | An AI agent's suggestion | On hold. Microsoft Agent 365 governs the agents, and no module has one of its own yet. |

*Changed December 30, 2026:* the suitability decision and its appeal have left this list. The library moved them to its new Personnel vetting domain, and Hiring sees only a status.

## In the module, not in the library

*Changed December 30, 2026:* the library now has an offer's expiry and decline reason, and an announcement for each place, so they've left this list.

- **What was negotiated** on an offer.
- **What a job requires,** as records with a weight, a level and whether each is required or preferred.
- **HR Application Evaluation** is a third place to score an application. It should be merged, not offered to the library.

## Decisions this crosswalk raises

The [Positions and Hiring design](../proposals/positions-and-hiring.md) takes these further. Nothing is built until the maintainer has seen the patterns across every domain.

New tables and columns come to the maintainer as a proposal before they're built.

1. **Rework the applicant and the application.** Move HR Candidate's name, email, phone and address to Contact, and give the application one status with the library's states. *Recommended: yes, first, because later records build on it.*
2. **Merge the three scoring tables into one rating,** for one rater, competency and application, that requires a conflict declaration. *Recommended: yes.*
3. **Add certificates and quality categories,** with a record for each candidate on a certificate. A state's or city's eligible list is a different record: it outlasts one vacancy and can supply many certificates. *Recommended: certificates in the first round, and eligible lists after a state or city procurement has been tested.*
4. **Keep the requisition and its postings as two tables.** *Recommended: yes, and offer the split to the library.*
5. **Drop the "HR" from table names,** as Appeals and EEO did when they were rebuilt. *Recommended: yes, while nothing is in use.*

## Not compared yet

- The library's requirements and their acceptance criteria.
- Choice values beyond the status fields.
- The library's components and how the module's forms, views and app map to them.

<!-- crosswalk:begin -->

## Appendix: generated comparison

Generated by `.scripts/crosswalk.py` from library domain `us.federal.hiring` release 0.19.0-draft.1 and module `appbase_hiring` 1.2.1.0. Don't edit this part: confirm or correct a match in [hiring.json](hiring.json) and run `python .scripts/crosswalk.py hiring` again.

The library describes 36 entities, 14 of them from its shared patterns, with 2 lifecycles and 32 requirements. The module has 13 tables. 14 entities have a matching table: 14 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Hiring request | HR Workforce Request | confirmed | office → Requesting Organization Unit; positionId → Position; fundingConfirmed → (no column, confirmed); requestedBy → Requested By; approvedAt → Approval Date; vacancyId → (no column, confirmed) | – |
| Vacancy | HR Requisition | confirmed | announcementNumber → Requisition Number; hiringPath → (no column, confirmed); opensAt → Opening Date; closesAt → Closing Date; status → Stage | historyException |
| Assessment plan | HR Requisition Requirement | confirmed | vacancyId → HR Requisition; competencies → Competency | questions, categories, approvedBy, hurdles, rankingMethod, referralCutoff, questionnaireException |
| Applicant | HR Candidate | confirmed | name → Name; contact → Person | loginRef |
| Application | HR Application | confirmed | vacancyId → HR Requisition; applicantId → HR Candidate; releaseId → HR Requisition Posting; applicantName → (no column, confirmed); applicantEmail → (no column, confirmed); applicantPhone → (no column, confirmed); applicantAddress → (no column, confirmed); submittedAt → Application Date; documents → Resume Document; eligibility → Eligibility Status ~; reason → Disqualification Reason; preferenceClaimed → Veteran Preference Claimed; status → Stage | answers, preferenceProof, preferenceDecision, hurdleReached, category, essayAnswers, shareConsent, heardFrom |
| Rating | HR Application Skill Assessment, HR Evaluation | confirmed | applicationId → HR Application; competency → Competency; score → Score; rater → Assessed By; ratedAt → Assessment Date | declarationId |
| Interview | HR Interview | confirmed | applicationId → HR Application; scheduledAt → Scheduled Date Time; panel → Interview Panel ~ | questionSet, scores, accommodation |
| Selection | HR Selection Decision | confirmed | certificateCandidateId → (no column, confirmed); requestId → (no column, confirmed); decidedBy → Hiring Manager; decidedAt → Decision Date | passoverId |
| Offer | HR Offer | confirmed | applicationId → HR Application; kind → (no column, confirmed); grade → Pay Grade ~; salary → Offered Salary ~; startsAt → Actual Start Date; sentAt → Offer Sent Date ~; expiresAt → Offer Expiration Date; acceptedAt → Final Acceptance Date; declineReason → Decline Reason | step, declinedAt, backgroundFormsOpenedAt |
| Pre-employment check | HR Pre-Hire Requirement | confirmed | offerId → HR Offer; kind → Requirement Type; status → Completion Status; startedAt → Initiated Date; clearedAt → Completed Date | mayStartAt, workLimits |

### Shared records

These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Position | Position (Workforce Foundation) | confirmed | positionNumber → Position Number; organization → Organization Unit; series → Job Series; payPlan → (no column, confirmed); grade → Pay Grade; status → Position Status; descriptionId → (no column, confirmed); riskLevel → (no column, confirmed); releasedAt → Released For Filling Date | title |
| Task | Action Item (Core) | confirmed | dueAt → Due Date | requestId, kind, ownerId, state, remindedAt, completedAt |
| Public release | HR Requisition Posting | confirmed | vacancyId → HR Requisition; publishedAt → Posted Date; address → External URL; summary → Job Summary ~; opensAt → Posting Start Date; closesAt → Posting End Date; postedTo → Posting Channel | edition, approvedBy, replacesId, correction, withdrawnAt, audience |
| Personnel action | Personnel Action (Workforce Foundation) | confirmed | offerId → (no column, confirmed); employee → Employee; source → Action Source; natureOfAction → Action Type; authority → Legal Authority; effectiveAt → Effective Date; requestedBy → Requested By; requestedAt → Requested On; approvedBy → Approved By; approvedAt → Approved On; status → Action Status | – |

No table: Conflict declaration (Conflicts of interest); Placement priority (Shared record); Message (Letters); Contact (Public contact); Suggestion (AI assistance); Retention (Records retention); Records schedule item (Shared record); Records hold (Shared record); Held record (Shared record); Records search (Records searches and holds).

### Library entities with no table

"Confirmed" means the .json file records that the module has no table for it; the others have no table the script could suggest.

| Library entity | Fields | Note |
| --- | --- | --- |
| Priority claim | applicationId, program, proof, lastGrade, commutingArea, wellQualified, reason, secondReviewer, secondReviewedAt, result, otherPriorityHire, exceptionReason, vacancyCanceled, noticeSentAt, placementId | confirmed |
| Certificate | vacancyId, kind, reason, selectionRule, issuedAt, issuedTo, returnedAt, amends, auditResult | confirmed |
| Certificate candidate | certificateId, applicationId, order, category, score, preference, action, actionReason, actionAt, restoredAt | confirmed |
| Certificate share | certificateId, direction, office, sharedAt, expiresAt, jobAnalysisChecked, candidatesNotifiedAt, employeesNotifiedAt, selections | confirmed |
| Pass-over request | certificateId, applicationId, reasons, decidedBy, veteranNotifiedAt, responseDueAt, response, sentToOpmAt, decision, decidedAt | confirmed |
| Reference | applicationId, name, relationship, consentAt, requestedAt, answers, recordedBy, recordedAt | confirmed |
| Selection review | selectionId, sentAt, exception, decision, reason, decidedBy, decidedAt | confirmed |
| Onboarding | offerId, formsComplete, sentToPayrollAt, enteredOnDutyAt, oathAt, affidavitsSignedAt, equipmentReadyAt, accountsReadyAt, workspaceReadyAt, readyOnFirstDay | confirmed |
| Employment eligibility verification | onboardingId, section1At, documents, examinedBy, section2At, caseNumber, caseCreatedAt, delayReason, result, mismatchNoticeAt, employeeDecision, referredAt, closedAt, status | confirmed |
| PIV credential | onboardingId, sponsoredAt, identityDocuments, enrolledAt, fingerprintsAdjudicatedAt, investigationStartedAt, authorizedAt, issuedAt, expiresAt, status | confirmed |
| Applicant flow request | purpose, authority, scope, requestedBy, requestedAt, opmDecision, receivedAt, deleteAfter | confirmed |
| Demographic survey | applicationId, sex, ethnicity, race, disability, flowRequestId, answeredAt | confirmed |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Position (Workforce Foundation) | Abolished Date, Bargaining Unit, Career Ladder Grade, Description, Employment Type, Established Date, Full Time Equivalent, Funding Code, Grade Rank, Job Classification, Location, Management, Personnel Type, Position Designation, Program, Reports To Position, Required Clearance Level, Requires Clearance, Supervisory |
| HR Workforce Request | Approved By, Business Justification, Decision Status, Description, Employment Type, Estimated Annual Cost, Estimated Annual Cost (Base), Funding Source, Is New Position, Job Series, Pay Grade, Position Count, Position Title, Priority, Proposed Start Date, Related Requisition, Replaces Person, Request Number, Request Type, Requested Date, Stage |
| HR Requisition | Approval Date, Approved By, Decision Status, Description, Employment Type, Funding Source, Hiring Manager, Hiring Organization Unit, Internal Only, Is Open Until Filled, Is Remote Eligible, Job Description, Job Series, Key Responsibilities, Legal Authority, Number of Openings, Pay Grade, Position, Position Designation, Position Title, Posting Required, Priority, Recruiter, Required Security Clearance, Salary Range Maximum, Salary Range Maximum (Base), Salary Range Minimum, Salary Range Minimum (Base), Target Start Date, Total Applications Received, Total Qualified Applications, Work Location, Workforce Request |
| Action Item (Core) | (Deprecated) Process Stage, (Deprecated) Traversed Path, Activity Additional Parameters, Activity Type, Actual Duration, Actual End, Actual Start, BCC, Category, CC, Customers, Date Delivery Last Attempted, Date Sent, Delay activity processing until, Delivery Priority, Description, Exchange Item ID, Exchange WebLink, From, Is Billed, Is Private, Is Regular Activity, Is Workflow Created, Last On Hold Time, Last SLA applied, Left Voice Mail, On Hold Time (Minutes), Optional Attendees, Organizer, Outsource Vendors, Parent Action Item, Priority, Process, Recurring Instance Type, Regarding, Required Attendees, Resources, Scheduled Duration, Sender's Mailbox, Series Id, SLA, Social Channel, Sort Date, Start Date, To, Virtual Regarding ID, Virtual Regarding Type |
| HR Requisition Requirement | Credential, Description, Evaluation Criteria, Is Preferred, Is Required, Minimum Years Experience, Required Proficiency Level, Requirement Category, Requirement Type, Weight |
| HR Requisition Posting | Application Count, Application Instructions, Job Description, Job Title, Posted By, Publication Status, Stage, View Count |
| HR Candidate | Address, Candidate Number, Candidate Source, City, Country, Current Employer, Current Job Title, Description, Email, Expected Salary, Expected Salary (Base), First Name, Highest Education Level, Is Internal, Last Name, LinkedIn Profile, Mobile Phone, Opt In Communications, Phone, Portfolio URL, Postal Code, Privacy Consent, Referral Source, Referred By, Requires Sponsorship, Resume Document, Stage, State or Province, Total Applications, Veteran Status, Willing to Relocate, Years of Experience |
| HR Application | Application Number, Application Source, Cover Letter, Decision Status, Description, Is Internal, Last Activity Date, Minimum Qualifications Met, Stage Updated Date, Total Interviews, Total Score |
| HR Application Skill Assessment | Comments, Completion Status, Evidence, HR Requisition Requirement, Proficiency Level, Weight, Weighted Score |
| HR Evaluation | Comments, Competency, Evaluation Category, Evaluation Date, Evaluator, HR Application, HR Interview, Rating, Score, Supporting Evidence |
| HR Interview | Application Stage, Attendance Status, Concerns Raised, Conducted Date Time, Duration (Minutes), Follow Up Notes, Follow Up Required, HR Requisition, Interview Location, Interview Notes, Interview Type, Overall Impression, Primary Interviewer, Recommend for Hire, Stage, Strengths Observed, Virtual Meeting URL |
| HR Selection Decision | Decision Number, Decision Status, Description, Executive Approval, Executive Approval Date, Executive Approval Required, Executive Approver, Formal Decision, Hiring Manager Approval, Hiring Manager Approval Date, HR Approval, HR Approval Date, HR Approver, HR Requisition, Legal Authority, Offer Date, Offer Extended, Related Offer, Selected Application, Selected Candidate, Selection Ranking, Selection Rationale, Stage |
| HR Offer | Benefits Summary, Candidate Response, Contingencies, Decision Status, Employment Terms, Employment Type, Extended By, HR Candidate, HR Selection Decision, Negotiation Notes, Negotiation Requested, Offer Date, Offer Document, Offer Number, Offered Salary (Base), Organization Unit, Other Compensation, Position Title, Proposed Start Date, Relocation Allowance, Relocation Allowance (Base), Response Received Date, Salary Frequency, Sign On Bonus, Sign On Bonus (Base), Stage, Work Location |
| Personnel Action (Workforce Foundation) | Action Number, Adverse Action, Corrects Action, Filed On, From Employment Type, From FTE, From Location, From Organization Unit, From Pay Grade, From Position, From Salary, From Salary (Base), From Step, Justification, Notified On, Prepared By, Prepared On, Remarks, Reported On, Return Reason, To Employment Type, To FTE, To Location, To Organization Unit, To Pay Grade, To Position, To Salary, To Salary (Base), To Step, Selection Decision |
| HR Pre-Hire Requirement | Assigned To, Cost, Cost (Base), Description, HR Candidate, Is Blocking, Required By Date, Result, Result Details, Supporting Document, Vendor |

### Module tables with no library entity

| Module table | Columns | Description |
| --- | --- | --- |
| HR Application Evaluation (`appbase_hrapplicationevaluation`) | 13 |  |

### Relationships

Of the library's 14 relationships between two matched entities, the module has 11 as lookups, 0 as lookups the other way round, and lacks 3.

| Library relationship | In the module |
| --- | --- |
| Task → Hiring request (`requestId`) | missing: Action Item (Core) has no lookup to HR Workforce Request |
| Selection → Hiring request (`requestId`) | missing: HR Selection Decision has no lookup to HR Workforce Request |
| Personnel action → Offer (`offerId`) | missing: Personnel Action (Workforce Foundation) has no lookup to HR Offer |

### Lifecycles

**Application**: Received, Qualified, Not qualified, Referred, Not referred, Selected, Not selected, Hired, Withdrawn.

- HR Application, Decision Status: has Referred = Deferred; lacks Received, Qualified, Not qualified, Not referred, Selected, Not selected, Hired, Withdrawn; adds Pending, Approved, Rejected, Canceled.

**Employment eligibility verification**: Started, Documents examined, Case created, Mismatch, Referred, Authorized, Final nonconfirmation.

No table matches this lifecycle's entity.

<!-- crosswalk:end -->
