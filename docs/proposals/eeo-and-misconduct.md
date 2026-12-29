# Proposal: EEO and Misconduct, split from Dispute Resolution

[Domain alignment](domain-alignment.md) · [Workforce foundation](workforce-foundation.md) · [Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

**Proposed and approved December 28, 2026, and built the same day.** As built, the Conflict Declaration's signed date is Signed DateTime, and Misconduct has four flows rather than three, because the manager's decision deadline starts from the inquiry and a flow has one trigger. Dispute Resolution stays until the maintainer approves its removal.

Dispute Resolution handles every workplace dispute with one generic case. The library has two domains for that work: [Federal EEO complaints](https://enterprise-blueprints.github.io/#eeo) and [Workplace misconduct and discipline](https://enterprise-blueprints.github.io/#misconduct). This proposal replaces Dispute Resolution with a module for each, built on Core and the Workforce foundation, and says what the first round of each one holds.

## In short

- **EEO** (`workforce/eeo`) gets 11 tables, from the request for resolution to relief and appeal.
- **Misconduct** (`workforce/misconduct`) gets 13 tables, from the report through the inquiry to discipline and appeal.
- **The two share no records.** The library keeps the anti-harassment coordinator out of EEO complaints about the same conduct, so a shared case would work against the design. Neither module needs a new foundation table.
- **Discipline and relief reach Personnel through the Workforce foundation's personnel action.** This is the second use of the handoff rule, after Hiring.
- **Core gets one table,** the Conflict Declaration that the domain alignment already planned.
- **A second round** adds 8 more tables: 5 in EEO and 3 in Misconduct.

## Questions for the maintainer

1. **Build EEO for the new federal rule.** The EEOC's [final rule of December 9, 2026](https://www.federalregister.gov/documents/2026/12/09/2026-24991/federal-sector-equal-employment-opportunity) applies to matters started on or after April 8, 2027. It replaces mandatory counseling with a request for resolution. Matters started earlier finish under the former rules. The proposal follows the library: it models the new process, and an Applicable Rules column marks older matters, whose dates staff enter by hand. It has no counseling or hearing tables. The alternative is to model both processes, for a set of cases that only shrinks.
2. **Give an allegation its own table in Misconduct.** The library keeps a report's allegations and the inquiry's findings as text, but asks for a finding on each allegation. A table makes that countable, and it carries over Dispute Issue and Dispute Finding. A charge gets a table for the same reason: the deciding official sustains or drops each one.
3. **Keep EEO practitioners and fact-finders as contacts.** The library gives each a record with training and clearance. [People are contacts](../design-conventions.md#people-are-contacts) here, so their training goes in Core's Credential Assignment. No new table.
4. **Build Core's Conflict Declaration now.** Both modules need one, and the alternative is a third and fourth copy. Investigations and the Adjudication foundation keep theirs until a later merge.
5. **Remove Dispute Resolution when both modules are in.** The domain alignment had it wait for Civil Rights too. Civil Rights will be built from the library, and Dispute Resolution's design stays in the repository's history, so keeping it only leaves three overlapping modules.
6. **Build in this order:** Core, then Misconduct, then EEO, as one round. If you'd rather review in two steps, the natural break is after Misconduct, whose disciplinary action exercises the new personnel action most.

## What happens to Dispute Resolution's tables

All 13 are replaced, not migrated. Nothing is released to an agency that would need an upgrade path.

| Dispute Resolution table | In EEO | In Misconduct |
| --- | --- | --- |
| Dispute Intake | Request For Resolution | Misconduct Report |
| Dispute | EEO Complaint | Misconduct Report |
| Dispute Issue | EEO Claim | Misconduct Allegation |
| Dispute Party | Columns on the request and complaint | Misconduct Party |
| Dispute Investigation | EEO Investigation | Misconduct Inquiry |
| Dispute Interview | EEO Sworn Statement | Misconduct Statement |
| Dispute Evidence | Core's Document | Core's Document, and Material Relied On |
| Dispute Finding | The decision's result on each claim | The finding on each allegation |
| Dispute Mediation | ADR Session, EEO Settlement | The report's Handling, set to Mediation |
| Dispute Determination | Final Agency Decision | Disciplinary Action |
| Dispute Corrective Action | EEO Relief | Corrective Action Decision |
| Dispute Appeal | EEO Appeal | Discipline Appeal |
| Dispute Referral | Columns on the request | Handling and reference number on the report |

Wage, safety and general grievances, which Dispute Resolution also took, match neither library domain. They have no home after the split. The library has no domain for negotiated or administrative grievances, which could be worth proposing.

## How to read the tables

Schema names are the display name's words after `appbase_`, as the [naming convention](../design-conventions.md#column-types) sets out. Every table also has a required Name and its owner. "Yes/No" is Core's `appbase_yesno`. Choices are listed under each module, and dates are date only unless marked "date and time". Every table is user-owned.

## Core

**Conflict Declaration** (`appbase_ConflictDeclaration`): a signed statement that a person has, or doesn't have, a tie to the people in a matter.

| Column | Type | Notes |
| --- | --- | --- |
| Declared By | Lookup to User | Someone who signs in and does the work |
| Declared By Person | Lookup to Contact | A contract investigator, neutral or fact-finder who doesn't use the app |
| Has Conflict | Yes/No | |
| Declared Conflicts | Long text | |
| Recused | Yes/No | |
| Signed Date | Date and time | Blank until signed |

Each module adds a lookup to its own case, under the [handoff rules](../design-conventions.md#handoffs-between-domains). Core - User gets the table at User depth.

## EEO

Solution `appbase_eeo`, "App Base - EEO". It depends on Core and the Workforce foundation.

### Request For Resolution (`appbase_EEORequest`)

An employee's or applicant's request for help before any complaint.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number | Text | |
| Requester Person | Lookup to Contact, required | |
| Requester Relationship | Choice, EEO Requester Relationship | |
| Representative Person | Lookup to Contact | |
| Organization Unit | Lookup to Organization Unit | The office where it happened |
| Received Date | Date, required | |
| Matter Date | Date | The act, or the effective date of a personnel action |
| Timely | Yes/No | Within 45 days |
| Late Reason | Long text | |
| Matters | Long text | What the agency did, in the person's words |
| Bases | Choices, EEO Basis | |
| Relief Sought | Long text | |
| Applicable Rules | Choice, EEO Applicable Rules, required | |
| Rights Sent Date | Date | |
| Resolution Due Date | Date | 45 days after receipt |
| Extended Due Date | Date | Up to 15 days more |
| ADR Offered | Yes/No | |
| Name Disclosure Allowed Date | Date | Until this is set, the name stays in the EEO office |
| Other Process | Choice, EEO Other Process | A grievance, Board appeal or lawsuit on the same matter |
| Inquiry Notes | Long text | |
| Resolution Summary | Long text | |
| Notice Of Right To File Date | Date | Sent within 7 days |
| Request Outcome | Choice, EEO Request Outcome | |
| Closed Date | Date | |

### EEO Complaint (`appbase_EEOComplaint`)

A formal complaint. The parent of the records below, with an access team.

| Column | Type | Notes |
| --- | --- | --- |
| Complaint Number | Text, required | |
| Request For Resolution | Lookup | |
| Complainant Person | Lookup to Contact, required | |
| Representative Person | Lookup to Contact | |
| Organization Unit | Lookup to Organization Unit | |
| Complaint Status | Choice, EEO Complaint Status, required | The library's lifecycle |
| Applicable Rules | Choice, EEO Applicable Rules, required | |
| Filed Date | Date, required | |
| Mixed Case | Yes/No | The Merit Systems Protection Board could hear it |
| Group Claim Details | Long text | A claim raised for a group, recorded but not decided |
| Processed With Complaint | Lookup to EEO Complaint | Consolidated or joint processing |
| Accepted Date | Date | |
| Investigation Due Date | Date | |
| Decision Due Date | Date | |
| Extension Details | Long text | Extensions and tolled days, with reasons |
| Withdrawn Date | Date | |
| Court Name, Court Filed Date | Text, date | When the complainant sues |
| End Reason | Choice, EEO End Reason | |
| Closed Date | Date | |

### EEO Claim (`appbase_EEOClaim`)

One challenged action, with its basis, and the decision to accept or dismiss it.

| Column | Type | Notes |
| --- | --- | --- |
| EEO Complaint | Lookup, required | |
| Challenged Action | Choice, EEO Challenged Action | |
| Bases | Choices, EEO Basis | |
| Legal Authority | Lookup to Legal Authority | Title VII, ADEA, the Rehabilitation Act and so on |
| Act Date | Date | |
| Timely | Yes/No | |
| Responsible Official Person | Lookup to Contact | |
| Claim Source | Choice, EEO Claim Source | |
| Claim Disposition | Choice, EEO Claim Disposition | |
| Dismissal Ground | Choice, EEO Dismissal Ground | |
| Disposition Date | Date | |
| Liability Finding | Choice, EEO Liability Finding | |
| Finding Rationale | Rich text | |
| Description | Long text | |

### Proposed Dismissal (`appbase_EEOProposedDismissal`)

The notice the new rule requires before any claim is dismissed. Its claims come from a many-to-many relationship with EEO Claim.

| Column | Type | Notes |
| --- | --- | --- |
| EEO Complaint | Lookup, required | |
| Rationale | Long text | |
| Sent Date, Response Due Date, Response Date | Date | At least 15 days to respond |
| Response | Long text | |
| Decision | Choice, EEO Dismissal Decision | |

### ADR Session (`appbase_EEOADRSession`)

| Column | Type | Notes |
| --- | --- | --- |
| Request For Resolution, EEO Complaint | Lookups | One is filled in |
| ADR Method | Choice, EEO ADR Method | |
| Neutral Person | Lookup to Contact | |
| Settlement Official Person | Lookup to Contact | |
| Offered Date, Accepted Date | Date | Accepted Date is the written agreement to take part |
| Session DateTime | Date and time | |
| ADR Outcome | Choice, EEO ADR Outcome | |
| Attendees | Long text | |

It has no notes column. What is said in ADR stays out of the complaint file.

### EEO Settlement (`appbase_EEOSettlement`)

| Column | Type | Notes |
| --- | --- | --- |
| Request For Resolution, EEO Complaint, ADR Session | Lookups | |
| Terms | Rich text | |
| Signed Date | Date | |
| Signed By Person | Lookup to Contact | The official with settlement authority |
| Document | Lookup to Document | |
| Implemented Date | Date | |

### EEO Investigation (`appbase_EEOInvestigation`)

| Column | Type | Notes |
| --- | --- | --- |
| EEO Complaint | Lookup, required | |
| Investigation Type | Choice, EEO Investigation Type | Liability, Relief, Supplemental |
| Investigation Status | Choice, EEO Investigation Status | |
| Investigator Person | Lookup to Contact | Often a contractor |
| Investigator | Lookup to User | Filled in when the investigator uses the app |
| Assigned Date, Due Date | Date | |
| Investigation Plan | Rich text | |
| Plan Approved By, Plan Approved Date | Lookup to User, date | Before anyone is contacted |
| Draft Reviewed Date | Date | |
| Gaps Named | Long text | What the parties said was missing, and the answer |
| File Sent Date | Date | Starts the 60 days to decide |
| Delay Notice Date | Date | |
| Investigation Cost | Currency | |

### EEO Sworn Statement (`appbase_EEOSwornStatement`)

| Column | Type | Notes |
| --- | --- | --- |
| EEO Investigation | Lookup, required | |
| Witness Person | Lookup to Contact, required | |
| Witness Role | Choice, EEO Witness Role | |
| Requested Date, Due Date, Sworn Date | Date | |
| Failure Noted | Yes/No | The witness didn't answer |
| Rebuts Statement, Replaces Statement | Lookups to Sworn Statement | |
| Document | Lookup to Document | |

### Final Agency Decision (`appbase_EEOFinalDecision`)

| Column | Type | Notes |
| --- | --- | --- |
| EEO Complaint | Lookup, required | |
| Decision Type | Choice, EEO Decision Type | Dismissal, Liability, Relief |
| Decision Result | Choice, EEO Liability Finding | |
| Decision Text | Rich text | |
| Drafted By, Issued By | Lookups to User | |
| Issued Date | Date | |
| Received Date | Date | Starts the 30 days to appeal |
| Appeal Due Date | Date | |
| Document | Lookup to Document | |

### EEO Relief (`appbase_EEORelief`)

One term of a settlement or decision, with its owner and proof.

| Column | Type | Notes |
| --- | --- | --- |
| EEO Complaint, EEO Settlement, Final Agency Decision | Lookups | |
| Relief Type | Choice, EEO Relief Type | |
| Relief Amount | Currency | |
| Responsible Person | Lookup to Contact | Such as the payroll office's contact |
| Personnel Action Type | Lookup to Personnel Action Type | Filled in when the term changes the employee's position or pay |
| Effective Date | Date | |
| Due Date, Completed Date | Date | |
| Proof Document | Lookup to Document | |

### EEO Appeal (`appbase_EEOAppeal`)

| Column | Type | Notes |
| --- | --- | --- |
| EEO Complaint, Final Agency Decision | Lookups, complaint required | |
| Appeal Forum | Choice, EEO Appeal Forum | EEOC, Merit Systems Protection Board |
| Forum Reference Number | Text | |
| Filed Date, Notice Received Date | Date | |
| File Due Date, File Sent Date | Date | |
| Response Due Date, Response Date | Date | |
| Appeal Outcome | Choice, EEO Appeal Outcome | |
| Decided Date | Date | |
| Orders | Long text | |

### EEO's choices

| Choice | Values |
| --- | --- |
| EEO Applicable Rules | Revised Part 1614, Former Part 1614, State or Local Rules |
| EEO Requester Relationship | Employee, Former Employee, Applicant, Contractor |
| EEO Basis | Race, Color, Religion, Sex, National Origin, Age, Disability, Genetic Information, Pregnancy, Reprisal |
| EEO Other Process | None, Negotiated Grievance, Board Appeal, Civil Action |
| EEO Request Outcome | Resolved, Notice Of Right To File Sent, Withdrawn |
| EEO Complaint Status | Filed, Dismissal Proposed, Investigating, Deciding Liability, Deciding Relief, Decided, On Appeal, Closed |
| EEO End Reason | Settled, Dismissed, No Discrimination, Relief Completed, Withdrawn, Civil Action |
| EEO Challenged Action | Hiring, Promotion, Removal, Suspension, Reprimand, Reassignment, Performance Evaluation, Pay, Harassment, Reasonable Accommodation, Training, Working Conditions, Other |
| EEO Claim Source | Original Complaint, Amendment, Supplement |
| EEO Claim Disposition | Pending, Accepted, Dismissed, Withdrawn, Settled |
| EEO Dismissal Ground | No Plausible Claim, Untimely, Same Matter Elsewhere, Preliminary Step, Not Raised In Request, Other |
| EEO Dismissal Decision | Pending, Claims Accepted, Claims Dismissed In Part, Complaint Dismissed |
| EEO Liability Finding | Discrimination Found, No Discrimination Found, Not Decided |
| EEO ADR Method | Mediation, Facilitation, Neutral Evaluation, Other |
| EEO ADR Outcome | Pending, Settled, Settled In Part, Not Settled, Declined |
| EEO Investigation Type | Liability, Relief, Supplemental |
| EEO Investigation Status | Assigned, Planning, Collecting Evidence, Draft Review, Returned, File Sent, Paused |
| EEO Witness Role | Complainant, Responsible Official, Witness, Comparator, Expert |
| EEO Decision Type | Dismissal, Liability, Relief |
| EEO Relief Type | Back Pay, Reinstatement, Retroactive Promotion, Compensatory Damages, Attorney Fees, Reasonable Accommodation, Training, Record Correction, Notice Posting, Other |
| EEO Appeal Forum | EEOC, Merit Systems Protection Board, State Or Local Agency |
| EEO Appeal Outcome | Pending, Affirmed, Modified, Reversed, Remanded, Dismissed |

### EEO's flows

All flows in this proposal are saved off, for the maintainer to connect and turn on. Dates that land on a weekend move to Monday. Core has no holiday calendar, so staff move a date that lands on a holiday.

- **EEO - Set a Request's Resolution Date.** Sets Resolution Due Date to 45 days after receipt.
- **EEO - Set a Complaint's Deadlines.** Sets Investigation Due Date to 180 days after filing, adds 30 days when a dismissal is proposed, and sets Decision Due Date to 60 days after the file is sent. A mixed case instead gets a Decision Due Date 120 days after filing.
- **EEO - Request the Personnel Action for Relief.** When a relief item has a Personnel Action Type and an Effective Date, it creates a Requested personnel action for the complainant, with EEO Complaint as its source.

The two date flows run only for Revised Part 1614.

### EEO's roles and access

| Role | Access |
| --- | --- |
| EEO - Specialist | Works the requests and complaints they own or whose team they're on, including ADR and settlements |
| EEO - Investigator | Reads the complaint and claims, and works investigations and statements, through the complaint's access team. No requests, ADR or settlements. |
| EEO - Decision Writer | Reads the complaint, claims and investigation, and writes decisions, through the access team. No ADR or settlements. |
| EEO - Director | Everything across the business unit, with delete, assign and share |

- Sharing cascades from the complaint to its claims, proposed dismissals, investigations, statements, decisions, relief and appeals.
- It doesn't cascade to the request, ADR sessions or settlements. The complaint still points at its request, so that lookup shows a name without opening the record.
- Agency representatives and responsible officials get no role. The library gives them a separate workspace showing only what is sent to them, which is a later portal.

## Misconduct

Solution `appbase_misconduct`, "App Base - Misconduct". It depends on Core and the Workforce foundation.

### Misconduct Report (`appbase_MisconductReport`)

The parent of the inquiry records, with an access team.

| Column | Type | Notes |
| --- | --- | --- |
| Report Number | Text, required | |
| Report Status | Choice, Misconduct Report Status, required | The library's lifecycle |
| Received Date | Date, required | |
| Report Source | Choice, Misconduct Report Source | |
| Received By | Lookup to User | |
| Forward Due Date, Forwarded Date | Date | Supervisors pass a report on within 10 days |
| Misconduct Type | Choice, Misconduct Type | |
| Organization Unit | Lookup to Organization Unit | |
| Description | Long text | |
| Significant | Yes/No | A senior official, sexual assault or likely public attention |
| Handling | Choice, Misconduct Handling | |
| Handling Reason | Long text | |
| Identity Disclosure Reason | Long text | Why the accused must be told who reported |
| External Reference Number | Text | From the Inspector General or the EEO office |
| Response Due Date, Response Date | Date | The answer owed to the Inspector General |
| Closed Date | Date | |

### Misconduct Party (`appbase_MisconductParty`)

| Column | Type | Notes |
| --- | --- | --- |
| Misconduct Report | Lookup, required | |
| Person | Lookup to Contact, required | |
| Party Role | Choice, Misconduct Party Role, required | |
| Position | Lookup to Position | Workforce foundation |
| Organization Unit | Lookup to Organization Unit | |
| Supervisor Person | Lookup to Contact | Used to pick someone outside the chain of command |
| Bargaining Unit Employee | Yes/No | Union representation rights |

### Misconduct Allegation (`appbase_MisconductAllegation`)

| Column | Type | Notes |
| --- | --- | --- |
| Misconduct Report | Lookup, required | |
| Accused Party | Lookup to Misconduct Party | |
| Misconduct Type | Choice, Misconduct Type | |
| Alleged Date, Location | Date, lookup to Location | |
| Description | Long text | |
| Finding Result | Choice, Core's `appbase_findingresult` | |
| Finding Rationale | Rich text | |
| Policy Violated | Lookup to Legal Authority | |

### Misconduct Access Grant (`appbase_MisconductAccessGrant`)

| Column | Type | Notes |
| --- | --- | --- |
| Misconduct Report | Lookup, required | |
| Granted To | Lookup to User, required | |
| Access Reason | Long text, required | |
| Granted By, Granted Date | Lookup to User, date | |
| Ended Date | Date | |

### Interim Measure (`appbase_MisconductInterimMeasure`)

| Column | Type | Notes |
| --- | --- | --- |
| Misconduct Report | Lookup, required | |
| Affected Party | Lookup to Misconduct Party | |
| Measure Type | Choice, Interim Measure Type | |
| Consent Given | Yes/No | Needed when it changes the reporting employee's work |
| Start Date, Next Review Date, End Date | Date | Reviewed every two weeks |
| Description | Long text | |

### Misconduct Inquiry (`appbase_MisconductInquiry`)

| Column | Type | Notes |
| --- | --- | --- |
| Misconduct Report | Lookup, required | |
| Inquiry Type | Choice, Misconduct Inquiry Type | Management Inquiry, Formal Investigation |
| Inquiry Status | Choice, Misconduct Inquiry Status | |
| Fact Finder Person, Fact Finder | Lookups to Contact and User | As for EEO's investigator |
| Start Date, Due Date, Extended Due Date | Date | |
| Plan Check In Date | Date | |
| Escalated Date | Date | When an inquiry becomes an investigation |
| Findings Summary | Rich text | |
| Reported Date | Date | |
| Reviewed By, Reviewed Date | Lookup to User, date | |
| Deciding Manager Person | Lookup to Contact | |
| Sent To Manager Date | Date | Starts the 60 days |

### Misconduct Statement (`appbase_MisconductStatement`)

| Column | Type | Notes |
| --- | --- | --- |
| Misconduct Inquiry | Lookup, required | |
| Misconduct Party | Lookup, required | |
| Interview DateTime | Date and time | |
| Interview Mode | Choice, Core's `appbase_participationmode` | |
| Representative Person | Lookup to Contact | |
| Rights Given | Yes/No | |
| Statement Text | Rich text | |
| Corrections | Long text | |
| Signed Date | Date | |
| Document | Lookup to Document | |

### Corrective Action Decision (`appbase_MisconductCorrectiveAction`)

| Column | Type | Notes |
| --- | --- | --- |
| Misconduct Report | Lookup, required | |
| Misconduct Inquiry | Lookup | Blank when the facts needed no inquiry |
| Misconduct Party | Lookup | |
| Corrective Action Type | Choice, Corrective Action Type | |
| Decision Reason | Long text | Why this action, and not a lighter or heavier one |
| Office Steps | Long text | Steps to prevent it happening again |
| Decided By Person | Lookup to Contact | |
| Confirmed By | Lookup to User | The employee relations specialist |
| Due Date, Decided Date | Date | |

### Disciplinary Action (`appbase_DisciplinaryAction`)

The proposal, the decision and the action's file. It has its own access team. The name drops the "Misconduct" prefix because it's the term everyone uses.

| Column | Type | Notes |
| --- | --- | --- |
| Action Number | Text | |
| Corrective Action Decision | Lookup | |
| Employee | Lookup to Contact, required | |
| Position | Lookup to Position | |
| Action Status | Choice, Disciplinary Action Status, required | The library's lifecycle |
| Proposed Penalty, Decided Penalty | Choice, Disciplinary Penalty | |
| Suspension Days | Whole number | |
| Penalty Factors | Rich text | |
| Legal Authority | Lookup to Legal Authority | |
| Proposing Official Person, Deciding Official Person | Lookups to Contact | |
| Proposed Date, Reply Due Date, Extended Reply Due Date | Date | |
| Decision Reason | Rich text | |
| Decided Date, Effective Date | Date | |
| Appeal Rights | Long text | |
| Personnel Action Type | Lookup to Personnel Action Type | Blank for a reprimand |
| Reprimand Removal Date | Date | When a reprimand comes out of the file |
| Withdrawal Reason | Long text | |

### Disciplinary Charge (`appbase_DisciplinaryCharge`)

| Column | Type | Notes |
| --- | --- | --- |
| Disciplinary Action | Lookup, required | |
| Misconduct Allegation | Lookup | |
| Specifications | Long text | |
| Charge Result | Choice, Disciplinary Charge Result | |

### Material Relied On (`appbase_DisciplinaryMaterial`)

| Column | Type | Notes |
| --- | --- | --- |
| Disciplinary Action | Lookup, required | |
| Document | Lookup to Document, required | |
| Added Date, Disclosed Date | Date | Anything added after the proposal must be disclosed before the decision |

### Disciplinary Reply (`appbase_DisciplinaryReply`)

| Column | Type | Notes |
| --- | --- | --- |
| Disciplinary Action | Lookup, required | |
| Representative Person, Designated Date | Lookup to Contact, date | |
| Received Date | Date | |
| Written Reply, Oral Reply Summary | Rich text | |
| Heard By Person | Lookup to Contact | |
| Medical Documentation Received | Yes/No | The document itself is restricted |

### Discipline Appeal (`appbase_DisciplinaryAppeal`)

| Column | Type | Notes |
| --- | --- | --- |
| Disciplinary Action | Lookup, required | |
| Appeal Forum | Choice, Discipline Appeal Forum | |
| Forum Reference Number | Text | |
| Filed Date, Decided Date | Date | |
| Appeal Result | Choice, Discipline Appeal Result | |
| Result Reason | Long text | |

### Misconduct's choices

| Choice | Values |
| --- | --- |
| Misconduct Report Status | Received, Under Inquiry, With Management, Closed |
| Misconduct Report Source | Supervisor, Other Manager, Coordinator, Hotline, Online Form, Inspector General, EEO Office |
| Misconduct Type | Sexual Harassment, Other Harassment, Retaliation, Threat Or Violence, Misuse Of Resources, Attendance, Insubordination, Falsification, Conflict Of Interest, Other |
| Misconduct Handling | Management Inquiry, Formal Investigation, Referred To Inspector General, Referred To Police, Mediation, Conflict Resolution Program, No Further Action |
| Misconduct Party Role | Reporting Employee, Affected Employee, Accused Employee, Witness |
| Interim Measure Type | Schedule Change, Workspace Separation, Reporting Line Change, Telework, No Contact Instruction, Different Duties, Other |
| Misconduct Inquiry Type | Management Inquiry, Formal Investigation |
| Misconduct Inquiry Status | Assigned, In Progress, Reported, Returned, Reviewed |
| Corrective Action Type | No Action, Counseling, Training, Change In Duties, Written Reprimand, Proposed Discipline |
| Disciplinary Action Status | Proposed, Answered, Decided, Appealed, Withdrawn, Closed |
| Disciplinary Penalty | Written Reprimand, Suspension Of 14 Days Or Less, Suspension Over 14 Days, Demotion, Removal, None |
| Disciplinary Charge Result | Pending, Sustained, Sustained In Part, Not Sustained, Withdrawn |
| Discipline Appeal Forum | Merit Systems Protection Board, Negotiated Grievance, Administrative Grievance, EEO Complaint, Office Of Special Counsel, State Or Local Board |
| Discipline Appeal Result | Pending, Sustained, Mitigated, Reversed, Settled, Dismissed |

### Misconduct's flows

- **Misconduct - Set a Report's Deadlines.** Sets Forward Due Date to 10 days after receipt. When the findings go to the manager, it creates the Corrective Action Decision with a due date 60 days later.
- **Misconduct - Give Access to a Report.** An access grant adds the user to the report's access team, and ending the grant removes them.
- **Misconduct - Request the Personnel Action for Discipline.** When an action is Decided and has a Personnel Action Type and an Effective Date, it creates a Requested personnel action for the employee, with Workplace Misconduct as its source.

### Misconduct's roles and access

| Role | Access |
| --- | --- |
| Misconduct - Anti-Harassment Coordinator | Reports, and everything under them, across the business unit. No disciplinary actions. |
| Misconduct - Fact-Finder | The reports they've been given access to, and their own inquiries and statements |
| Misconduct - Manager | Creates reports. Works the interim measures and corrective action decisions, and sees the reports and disciplinary actions, that they own or have been given access to. |
| Misconduct - Employee Relations Specialist | Disciplinary actions, and everything under them, across the business unit. Reports only by access grant. |

- Sharing cascades from the report to its parties, allegations, measures, inquiries, statements and corrective action decisions.
- It doesn't cascade to disciplinary actions, whose file goes only to employee relations and the proposing and deciding officials. The accused and reporting employees get no role.

## Handoffs

| From | To | How |
| --- | --- | --- |
| Misconduct's decided action | Personnel | A Requested personnel action. Misconduct adds a Disciplinary Action lookup to Personnel Action. |
| EEO's relief | Personnel | A Requested personnel action. EEO adds an EEO Relief lookup to Personnel Action. |
| EEO's finding of discrimination | Misconduct | A new report with EEO Office as its source and the complaint number as its reference. The domain alignment routed this through the personnel action, but a personnel action exists only after discipline is decided, so it can't start the process. |
| Investigations' referral | Misconduct | A report with the Inspector General's reference number and response due date |
| Either module's decision | Appeals | The appeal's forum and reference number. No shared record. |

EEO and Misconduct each add a lookup to their case on Core's Document and Conflict Declaration. Letters are Dataverse emails and letters regarding the case, drafted from Core's Content Template, and tasks are Core's Action Items.

## Second round

| Module | Tables | Why later |
| --- | --- | --- |
| EEO | Offer of resolution, age discrimination notice, finding of discrimination notice, noncompliance claim, complaint data report | Reporting and less common paths. The first round's records feed the reports. |
| Misconduct | Leave placement, discipline settlement, resignation note | Each has its own detailed legal limits |

Anti-harassment training completions belong to Learning. Records retention, records searches and AI suggestions wait for their Shared features.

## Sample data

Dispute Resolution's 21 sample disputes are re-created in whichever module fits. Age, religion, disability, pregnancy and race cases go to EEO, and harassment, bullying and nepotism cases go to Misconduct. Wage and safety disputes are dropped. One new misconduct case runs from a report through a suspension to its personnel action, and one EEO case runs from a request to a retroactive promotion.

## Breaking changes

Dispute Resolution, with its 13 tables, 17 choices and app, is removed from the repository and from APP BASE - DOMAINS once both modules are in. That can't be undone in the environment, so it happens last, after the sample data has moved and the role checks pass.

## Library changes

- Make a misconduct report's allegations a record, with a finding on each.
- Make a disciplinary action's charges a record, with a result on each.
- Lead EEO's finding of discrimination into Misconduct's report step, rather than straight to choosing an action.
