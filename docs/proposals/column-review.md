# Review: every column, side by side

[Backlog](../backlog.md) · [Review of every table](table-review.md) · [Columns for the rest of Core](core-columns.md) · [Build order](patterns-and-build-order.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** **The maintainer approved all seven [decisions](#decisions) the same day,** and the columns pages and conventions now follow them. Nothing here is built. The tables below show each name as it was before. Each page had been checked against the others for table names only, so this compares the columns and choices, and looks at the tables once more now that their columns are written.

## In short

- **The tables hold.** I compared every pair of designed tables, and no two should merge. The layers hold too: no lookup points sideways or up.
- **One thing should move to Core:** how far a project's cost and finish date have slipped. Projects and Capital Projects each work it out today.
- **Two problems could break something.** Eleven choices share a name but hold different values, and a due date means two different things.
- **Most of the rest is wording.** 70 columns use a second name for something that already has one, and 30 dates don't follow our naming rule.

## What I compared

**About 9,900 columns in about 640 designed tables,** read from the 30 columns pages by a script, along with the tables and 525 choices in today's solutions. I looked for:

- Choices with the same name and different values, or the same values under different names.
- Columns with the same name and different types, or nearly the same name.
- Lookups to a table that's missing, or in a layer the table can't use.
- Columns that several modules add to one shared table.
- Tables that share many of their columns.

## What could break

### Eleven choice names used more than once

Our choices are global, and Dataverse finds a global choice by its name. Two solutions that each ship an "Evidence Kind" would be changing the same list. An agency that installs both could get mixed values, or a failed import. We already give every table a [name of its own](table-review.md#names-used-twice), and choices need the same rule.

**The columns keep their names.** Only the choice behind each one changes:

| Choice today | Used by | Becomes |
| --- | --- | --- |
| Answer Kind | Staff Question, Enforcement Case | Staff Answer Kind, Enforcement Answer Kind |
| Application Status | Hiring Application, Regulatory Application | Hiring Application Status, Regulatory Application Status |
| Check Method | Contract Performance Standard, Identity Check | Performance Check Method, Identity Check Method |
| Close Reason | Debt, Public Records Request, Civil Rights Case | Debt Close Reason, Records Request Close Reason, Civil Rights Close Reason |
| Complaint Status | Service Complaint, Regulatory Complaint | Service Complaint Status, Regulatory Complaint Status |
| Evidence Kind | Civil Rights Evidence, Regulatory Evidence | Civil Rights Evidence Kind, Regulatory Evidence Kind |
| Fuel Type | Vehicle, Household Bill | Vehicle Fuel Type, Household Fuel Type |
| Held By | Disclosed Interest, Authorization Type | Interest Held By, Authorization Holder Kind |
| Pause Reason | Records Request Pause, IT Request Pause, Application Pause, Civil Rights Case | Records Request Pause Reason, IT Request Pause Reason, Application Pause Reason, Civil Rights Pause Reason |
| Review Result | Hiring Selection Review, Plan Review | Selection Review Result, Permit Plan Review Result |
| Risk Level | Position, Site Risk Rating | Position Risk Level, Site Risk Level |

**Five more match a choice that's already built,** with other values:

| New choice | Already built | Becomes |
| --- | --- | --- |
| Item Assignment Status, on [Executive Item Assignment](correspondence-and-legal-columns.md#executive-item-assignment) | In Core, used by Shift Scheduling and Project Tracking | Executive Assignment Status |
| Payment Method, on [Payment Received](fees-and-debts-columns.md#payment-received) | In Core, used for expenses and payments | Received Payment Method |
| Payment Status, on Payment Received | In Core, used by six modules | Received Payment Status |
| Recommendation Status, on [Recommendation](oversight-audits-ethics-columns.md#recommendation) | In Core, used by Investigations | Oversight Recommendation Status |
| Service Type, on [Service Period](performance-separations-retirement-labor-columns.md#service-period) | In Programs and Services | Service Period Type |

### A due date means two things

Our [rule](../design-conventions.md#shared-patterns) keeps the first date and the new date when a deadline moves. It doesn't say which one is called Due Date, and the pages chose differently:

- **In 11 tables, Due Date is the date that counts now.** First Due Date, or a name close to it, keeps the original.
- **In nine, Due Date stays at the original,** and the new date sits in Extended Due Date or New Due Date.

In those nine, a view or a reminder that reads Due Date would call something late when it has more time. **I'd use the first way everywhere.** Extended Due Date and New Due Date go away, and each table gets a First Due Date instead, so the number of columns stays the same:

[Grant Progress Report](grants-and-budget-columns.md#grant-progress-report), [Existing Rule Review](notice-rulemaking-zoning-columns.md#existing-rule-review), [Oversight Records Request](oversight-audits-ethics-columns.md#oversight-records-request), [Disclosure Report](oversight-audits-ethics-columns.md#disclosure-report), [Disclosure Question](oversight-audits-ethics-columns.md#disclosure-question), [Conflict Remedy](oversight-audits-ethics-columns.md#conflict-remedy), [Medical Documentation](personnel-and-learning-columns.md#medical-documentation), [Grievance Step](performance-separations-retirement-labor-columns.md#grievance-step) (First Answer Due Date) and [Adverse Action](personnel-and-learning-columns.md#adverse-action) (First Reply Due Date).

Work Order's Original Due Date becomes First Due Date too. On [Award Requirement](money-in-and-out-columns.md#award-requirement), First Due Date and Last Due Date mean the first and last of a repeating report, so they become Repeats From Date and Repeats Until Date. The records that log each move, such as Corrective Action Date Change, already agree on Old Due Date and New Due Date, and stay.

## What I'd restructure

### Cost and schedule slip: one place, on the initiative

[Project](projects-columns.md#project) and [Capital Project](real-property-and-capital-projects-columns.md#capital-project) each have the same six worked-out columns: First Cost, Latest Cost, Cost Growth Percent, First Finish Date, Latest Finish Date and Days Later Than First. All six come from Core's [Initiative Estimate](core-columns.md#initiative-estimate), which belongs to Core's Organization Initiative.

**Put the six on Organization Initiative.** One flow in Core keeps them up to date. [Recovery Project](emergency-and-recovery-columns.md#recovery-project) gets them without adding anything, and leaders can list every project's slip in one view, whichever module runs it. Each module's form shows them through its link to the initiative. The other way is to keep both copies, with a flow in each module that has to give the same answer.

It takes out 12 columns and adds six. They get built with Initiative Estimate, in step 10.

### Who builds a column on a shared table

Modules add about 190 lookups and columns to the tables in Core and the shared features. The lookups are fine. Some of the other columns would suit anyone, and the pages don't always say whose they are. If one module adds a plain Is Chargeable to Core's Time Entry, the next module that needs it can't use it, and can't add its own under that name.

**I'd add a rule:** a column that any module could use is built in the shared table's own solution. A module adds only its lookups and the columns that mean nothing outside it, and those start with the module's subject.

| Table | Built with the table | Why |
| --- | --- | --- |
| Fee | Period Start Date, Period End Date | Regulatory asked for them. Benefits Enrollment's monthly bill and a lease charge need them too. |
| Fee Schedule Item | Organization Unit, Funding Source, Withdrawal Refund Percent | Any office can set its own price |
| Balance Entry | Refund Returned Date | Any refund can come back |
| Review Request | First Due Date, Settled By, Settlement Notes, Must Answer | Eleven designs use this table |
| Document | Final Date, Is Privileged | The page already says any module can use them |
| Recusal | Recused Organization Unit | |
| Financial Assurance | Cost To Cover, Holder Told Date | Contracts and leases use this table too |
| Agreement | End Reason, and the nine from [Interagency Agreements](money-in-and-out-columns.md#links-and-columns-these-add) | Leases, union contracts and settlements are agreements too |
| Decision Appeal | Conference Date Time | |

**Five on Time Entry stay with Legal Matters,** and get its name: Legal Chargeable, Legal Charged Amount, Legal Held From Statement Date, Legal Charge Question and Legal Charge Answer.

### Questions and answers: one set of names, not one table

Ten tables hold a question, who asked it and the answer: questions from vendors, budget examiners, ethics reviewers, auditors, contractors, callers and others. Nobody needs to see them together, and who may read each one differs, so by [our test](patterns-and-build-order.md#how-i-decided) they shouldn't share a table. But the question is called Question, Question Text or Review Comment, and the answer is called Answer, Answer Text, Filer Answer, Note Answer or Applicant Answer.

**I'd add a shape to the conventions:** Question Text, Asked By, Asked Date, Due Date, Answer Text, Answered By and Answered Date. Leave out what a table doesn't need.

### Tables that look alike and should stay apart

| Tables | Why they stay apart |
| --- | --- |
| Service Target (IT Services) and Maintenance Response Target (Facilities) | Six of their columns match, but only two domains have one. A third would be the time to make one in Core. |
| Corrective Action Date Change and Executive Assignment Date Change | Each one moves its own due date. They already use the same names. |
| Evaluation Factor and Grant Criterion | Scoring is a [rule, not a table](patterns-and-build-order.md#the-open-patterns) |
| Invoice, Reimbursement Claim and Grant Payment Request | A bill we owe, money we ask a funder for, and money a grantee asks us for |
| Internal Charge (Property) and Legal Statement | One is a single charge, the other a bill for many hours. Only two areas bill other offices. |
| Project and Capital Project | What's left after the change above is different |

## Choices to share

**Two small choices for Core.** Nine columns have yes, no and one more answer, each with a choice of its own:

| New choice in Core | Used by |
| --- | --- |
| Yes No Not Sure | Damage Item's Insurance Cover, Asset Loss Report Item's Held Private Data, Rule Text's Very Different, Protective Action's Adult Can Decide |
| Yes No Not Checked | Evacuation Order's Alert Reached Area, IT System's AI Use, System Change's Affects Security, System Connection's Needs Agreement, Board Application Choice's Meets The Qualifications |

**One more that two modules share.** [Control Deficiency](internal-controls-columns.md#control-deficiency) and [Security Weakness](system-authorization-columns.md#security-weakness) have the same five statuses and mean the same by them. Our rule puts a choice that two modules use in Core, as **Weakness Status.**

**One that Core already has.** Public Contact's Contact Direction holds Incoming and Outgoing, the same as Core's Referral Direction.

**Two should start in Core.** Clock Start is planned for Public Records in step 2, then moves to Core in step 6. Notice Delivery Method is planned for the Workforce foundation in step 7, then moves in step 9. Building each in Core the first time saves the move.

Two other pairs hold the same values by chance: the statuses of Assessment Cycle and Appraisal Cycle, and those of Reading Assignment and Performance Measure. I'd leave them, because one could change without the other.

## Names to line up

### Rules I'd add

- **A date says what happened, and a reason names the act:** Returned Date, but Return Reason.
- **Decision Date and Decision Reason,** never Decided Date or Decision Reasons. The conventions already ask for the first.
- **Sort Order** for the order things show in. Line Number and Step Order stay, because people read those.
- **Canceled,** with one L. The designs use it 39 times and Cancelled five times. The built choices use Cancelled 27 times and Canceled twice, so their labels change when each module is next worked on.

### Columns with a second name

| Today | Becomes | Where |
| --- | --- | --- |
| Answer Date | Answered Date | [HR Benefit Carrier Update](benefits-enrollment-columns.md#hr-benefit-carrier-update), [HR Benefit Continuation Offer](benefits-enrollment-columns.md#hr-benefit-continuation-offer), [Recovery Project Change](emergency-and-recovery-columns.md#recovery-project-change), [Service Referral](human-services-columns.md#service-referral), [Award Change](money-in-and-out-columns.md#award-change), [Other Help](money-in-and-out-columns.md#other-help), [Enforcement Case](regulatory-columns.md#enforcement-case), [Plan Review Comment](regulatory-columns.md#plan-review-comment), [Visit Date Offer](regulatory-columns.md#visit-date-offer), [Education Audit](regulatory-columns.md#education-audit) |
| Canceled Reason | Cancel Reason | [Board Meeting](boards-and-commissions-columns.md#board-meeting), [Travel Request](time-and-travel-columns.md#travel-request), [Safety Inspection](workplace-safety-columns.md#safety-inspection) |
| Closed Reason | Close Reason | [Executive Item](correspondence-and-legal-columns.md#executive-item) |
| Closing Reason | Close Reason | [Regulatory Complaint](regulatory-columns.md#regulatory-complaint) |
| Decided Date | Decision Date | [Legal Claim](correspondence-and-legal-columns.md#legal-claim), [Access Review Item](it-services-columns.md#access-review-item), [Adverse Action](personnel-and-learning-columns.md#adverse-action), [Employment Eligibility](protective-employment-housing-columns.md#employment-eligibility), [Benefit Decision](public-services-columns.md#benefit-decision), [Proposed Change](public-services-columns.md#proposed-change), [Inspection Review](regulatory-columns.md#inspection-review) |
| Decided Date Time | Decision Date Time | [Evacuation Order](emergency-and-recovery-columns.md#evacuation-order), [Abuse Report](protective-employment-housing-columns.md#abuse-report) |
| Decision Reasons | Decision Reason | [Proposed Denial](positions-hiring-vetting-columns.md#proposed-denial), [Regulatory Application](regulatory-columns.md#regulatory-application), [Enforcement Case](regulatory-columns.md#enforcement-case), [Applicant Request](regulatory-columns.md#applicant-request), [Exam Change Request](regulatory-columns.md#exam-change-request) |
| Dropped Reason | Drop Reason | [Audit Finding](oversight-audits-ethics-columns.md#audit-finding), [Punch List Item](real-property-and-capital-projects-columns.md#punch-list-item) |
| Ended Reason | End Reason | [Older Use](notice-rulemaking-zoning-columns.md#older-use), [System Authorization](system-authorization-columns.md#system-authorization-first-round) |
| Excused Reason | Excuse Reason | [Board Member Requirement](boards-and-commissions-columns.md#board-member-requirement), [Item Held](core-columns.md#item-held), [Directive Acknowledgment](policy-and-directives-columns.md#directive-acknowledgment) |
| Finance Reference | Finance Reference Number | [Balance Entry](fees-and-debts-columns.md#balance-entry) |
| Complete Date | Found Complete Date | [Purchase Request](financial-columns.md#purchase-request), [Classification Action](positions-hiring-vetting-columns.md#classification-action), [Benefit Filing](public-services-columns.md#benefit-filing), [Civil Rights Case](public-services-columns.md#civil-rights-case), [Data Request](public-services-columns.md#data-request), [Regulatory Application](regulatory-columns.md#regulatory-application), [Past Record Question](regulatory-columns.md#past-record-question) |
| Last Review Date | Last Reviewed Date | [IT Access Assignment](it-services-columns.md#it-access-assignment), [Incentive](personnel-and-learning-columns.md#incentive), [Telework Agreement](personnel-and-learning-columns.md#telework-agreement) |
| Last Test Date | Last Tested Date | [Control](internal-controls-columns.md#control), [System Control](system-authorization-columns.md#system-control) |
| Reopened Reason | Reopen Reason | [Legal Matter](correspondence-and-legal-columns.md#legal-matter) |
| Request Date | Requested Date | [Waiver Request](fees-and-debts-columns.md#waiver-request), [Telework Agreement](personnel-and-learning-columns.md#telework-agreement), [Project Change Request](projects-columns.md#project-change-request) |
| Returned Reason | Return Reason | [Payment Received](fees-and-debts-columns.md#payment-received), [Existing Rule Review](notice-rulemaking-zoning-columns.md#existing-rule-review), [Supplier Answer](public-services-columns.md#supplier-answer) |
| Review Date | Reviewed Date | [Quality Review](core-columns.md#quality-review), [Grant Risk Review](grants-and-budget-columns.md#grant-risk-review), [Grant Progress Report](grants-and-budget-columns.md#grant-progress-report), [Progress Review](performance-separations-retirement-labor-columns.md#progress-review), [Property Appraisal](real-property-and-capital-projects-columns.md#property-appraisal), [Goal Review](strategic-planning-columns.md#goal-review) |
| Sequence Number | Sort Order | [Evaluation Factor](financial-columns.md#evaluation-factor), [Grant Criterion](grants-and-budget-columns.md#grant-criterion), [Grant Document Requirement](grants-and-budget-columns.md#grant-document-requirement) |
| Sequence Order | Sort Order | [Learning Path Course](personnel-and-learning-columns.md#learning-path-course) |
| Check Order | Sort Order | [Eligibility Rule](public-services-columns.md#eligibility-rule) |
| Line Order | Sort Order | [Calculation Line](public-services-columns.md#calculation-line) |
| Display Order | Sort Order | [Authorization Requirement](regulatory-columns.md#authorization-requirement) |
| Turned Off Reason | Turn Off Reason | [Fuel Access](facilities-and-fleet-columns.md#fuel-access) |

**Found Complete Date** keeps two ideas apart. Complete Date is when an application had everything it needed, and six other tables use Completed Date for when the work was done.

### Dates that don't follow the rule

Our conventions end a date's name with Date, or with Date Time when it keeps the time. Certified Date and Statement Signed Date keep the time today, so they need the longer ending.

| Today | Becomes | Where |
| --- | --- | --- |
| Last Day To Act | Act By Date | [HR Benefit Life Event](benefits-enrollment-columns.md#hr-benefit-life-event) |
| Empty Since | Empty Since Date | [Board Seat](boards-and-commissions-columns.md#board-seat) |
| Latest Agenda Post Time | Latest Agenda Post Date Time | [Board Meeting](boards-and-commissions-columns.md#board-meeting) |
| Announced End Time | Announced End Date Time | [Board Closed Session](boards-and-commissions-columns.md#board-closed-session) |
| Extended To | Extended To Date Time | [Board Closed Session](boards-and-commissions-columns.md#board-closed-session) |
| Last Day To Claim | Claim By Date | [Legal Claim](correspondence-and-legal-columns.md#legal-claim) |
| Last Day To Sue | Sue By Date | [Legal Claim](correspondence-and-legal-columns.md#legal-claim) |
| Closing DateTime | Closing Date Time | [Solicitation](financial-columns.md#solicitation), [Funding Opportunity](grants-and-budget-columns.md#funding-opportunity) |
| New Closing DateTime | New Closing Date Time | [Solicitation Amendment](financial-columns.md#solicitation-amendment) |
| Received DateTime | Received Date Time | [Proposal](financial-columns.md#proposal), [Grant Application](grants-and-budget-columns.md#grant-application) |
| Last Day To Commit | Commit By Date | [Agreement Funding](money-in-and-out-columns.md#agreement-funding) |
| Last Day To Bill | Bill By Date | [Agreement Funding](money-in-and-out-columns.md#agreement-funding) |
| Hearing Continued To | Hearing Continued To Date Time | [Public Notice](notice-rulemaking-zoning-columns.md#public-notice) |
| Last Day To Adopt | Latest Adoption Date | [Rule Project](notice-rulemaking-zoning-columns.md#rule-project) |
| May End On | May End Date | [Older Use](notice-rulemaking-zoning-columns.md#older-use) |
| Last Day Worked | Last Worked Date | [Separation](performance-separations-retirement-labor-columns.md#separation) |
| Next Deadline | Next Deadline Date | [Handover Item](performance-separations-retirement-labor-columns.md#handover-item) |
| Out Of Service Since | Out Of Service Since Date Time | [Asset](property-columns.md#asset) |
| Date That Matters | Key Date | [Lease Date](real-property-and-capital-projects-columns.md#lease-date) |
| Scheduled Start | Scheduled Start Date Time | [Enforcement Hearing](regulatory-columns.md#enforcement-hearing) |
| Certified Date | Certified Date Time | [Timesheet](time-and-travel-columns.md#timesheet) |
| Statement Signed Date | Statement Signed Date Time | [Expense Report](time-and-travel-columns.md#expense-report) |

The times also include three pairs, each in one row on its page:

| Today | Becomes | Where |
| --- | --- | --- |
| Out Of Service From, Out Of Service Until | Out Of Service Start Date Time, Out Of Service End Date Time | [Work Order](property-columns.md#work-order) |
| Scheduled Start, Scheduled End | Scheduled Start Date Time, Scheduled End Date Time | [Regulatory Inspection](regulatory-columns.md#regulatory-inspection) |
| Signed In Time, Left Time | Signed In Date Time, Left Date Time | [Exam Seat](regulatory-columns.md#exam-seat) |

### Types and people

| Change | Where | Why |
| --- | --- | --- |
| Holiday Calendar becomes Core's choice | Board Meeting Rules | It's a lookup there, to a table that doesn't exist |
| State Or Province and Country become lookups | Board Application, Public Contact, Benefit Filing, Civil Rights Party | They're text there, and lookups in the other four tables that keep a typed address |
| Score and Highest Score become decimals | Training Completion, Project Criterion | They're decimals everywhere else |
| Responsible Person and Backup Person become Responsible User and Backup User | Legal Matter Date, and Lease Date for the first | They point to users. [Our rule](people.md#how-to-choose) saves "Person" for a contact. |
| Second Look Person becomes Second Look By, and Designated Person becomes Designated User | Legal Claim, Oversight Designation | The same |

## Decisions

Every decision is approved.

1. **Give every choice a name of its own,** as listed, and make it a rule. *Approved.*
2. **Make Due Date the date that counts now,** everywhere, with First Due Date for the original. *Approved.*
3. **Move the six cost and schedule columns to Organization Initiative.** *Approved.*
4. **Build a column any module could use with the shared table,** and name the rest for their module. *Approved.*
5. **Use one set of names for questions and answers,** and keep the tables apart. *Approved.*
6. **Add three shared choices to Core,** use Referral Direction for contacts, and build Clock Start and Notice Delivery Method in Core from the start. *Approved.*
7. **Line up the names, dates and types,** as listed. *Approved.*

The columns pages and the conventions changed together on January 1, 2027. No step in the build order moves.

**Applying them turned up a few more of the same kind:**

- **Turn Off Reason** became the name of two choices once Fuel Access's column was renamed. They're now Fuel Access Turn Off Reason and IT Access Turn Off Reason.
- **Five longer names** broke the same rules: Eligibility Decision Date, Renewal Decision Date, Challenge Decision Date, Hearing Cancel Reason and Voucher End Reason.
- **The totals** on the columns pages are still the ones from before.

## What hasn't been checked

- **Two solutions with the same choice name.** I didn't try installing both. The fix costs nothing, so I'd make it without a test.
- **Each column's purpose.** A script found the matches by name, type and values, and I read the ones it found. Two columns that mean the same thing under unrelated names could still be there.
- **The built modules against each other.** I compared the designs with them, but didn't look for repeats among the built ones, since most are being reworked.
- **The library.** Some of these records are shared there under today's column names, so decisions 2 and 7 may need matching changes.
- **Core's list of states.** I didn't check whether it covers provinces in other countries, which decision 7 needs for a typed address.
