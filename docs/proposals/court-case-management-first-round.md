# Proposal: Court Case Management, first round

[Court case management crosswalk](../crosswalks/courts.md) · [Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Adjudication first round](adjudication-first-round.md)

**Proposed and built December 23, 2026.** The maintainer approved this proposal and left individual fields to the build. What was built is in [Court Case Management's design notes](../../adjudication/court-case-management/DESIGN.md). It differs in one way: judges hold a third role, Court - Judge, because sharing a case doesn't reach records their roles have no privileges on.

This proposal turns the [Court case management crosswalk's](../crosswalks/courts.md#decisions-this-crosswalk-raises) first round into tables, columns and choices. It adds a **Court Case Management** module for state and local trial courts, built on the Adjudication foundation like Appeals. Its first round follows a civil case, such as a small claims or landlord-tenant case, from service through default or judgment to enforcement: the library's processes Serve the other side, Get a default, Manage the case, Decide and enter judgment and Enforce the judgment. Family and probate come in the second round, and access and the record in the third.

The foundation already holds most of what a civil case needs: the case and its type, parties, representation, filings, the docket, calendar sessions, hearings, motions, orders, decisions and judge assignments. This round adds a few columns and one table to the foundation, five tables to the new module, and columns the module adds to the foundation's case and decision.

## Questions for the maintainer

1. **Case Status.** Add **Served**, **At Issue** and **Reopened** to the foundation's Case Status, which has Received, Docketed, Active, Decided, Dismissed and Closed. A civil case's status matters for time standards and reports: a case that isn't served or at issue is managed differently. Appeals doesn't use the new values. The library's "Filed" is Docketed, and "Disposed" is Decided or Dismissed.
2. **Deadline in the foundation.** Deadlines are computed from a rule and an event, such as 30 days to respond after service. Appeals needs them in its second round, so the table goes in the foundation now rather than in the court module.
3. **A judgment is a Decision.** The court module adds the columns a judgment needs to the foundation's Decision, such as the entry date, a stay of enforcement and the expiry, and keeps the awards a judgment makes in their own table. The alternative is a separate Judgment table in the module, which would duplicate the decision's draft, signature and versions.
4. **Disposition by claim and party.** A new Disposition table in the module records the end of each claim as to each party, using the foundation's Disposition Type choice with one new value, **Stricken**. Appeals decides by issue through its findings and doesn't need it.
5. **Rounds.** Civil first, then family and probate, then access and the record, as under [Later rounds](#later-rounds).

## How to read the tables

Each table lists its columns with their schema names, which follow the [naming convention](../design-conventions.md#column-types): `appbase_` and PascalCase, dates ending in Date or DateTime, yes or no using Core's `appbase_yesno`, and lookups named for the role. Every table also has `appbase_Name`, its owner and Dataverse's own status. "New choice" means a global choice in that solution. Its values are listed under [Choices](#choices).

## Changes to the Adjudication foundation

Solution `appbase_adjudicationfoundation`, in `foundation/adjudication`, built in APP BASE - FOUNDATION. All of these add to the foundation; none removes anything, so Appeals is unaffected.

### New values in existing choices

| Choice | New values |
| --- | --- |
| `appbase_adjudicationcasestatus` | Served and At Issue, after Docketed; Reopened, after Dismissed |
| `appbase_adjudicationdispositiontype` | Stricken |
| `appbase_adjudicationdocketentrytype` | Service Recorded, Default Entered, Judgment Entered, Writ Issued |

### Deadline

`appbase_AdjudicationDeadline`, user-owned, under the case. A due date the rules set from an event, such as the time to respond after service or to file disclosures after a scheduling order (`req.proof`, `req.schedule`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Deadline Type | `appbase_DeadlineType` | New choice | Response, Service, Disclosure, Filing, Hearing Preparation, Report, Compliance, Post Judgment Motion, Appeal, Other |
| Rule | `appbase_Rule` | Text | The rule that sets it, such as "30 days after personal service" |
| Triggering Entry | `appbase_TriggeringEntry` | Lookup to Docket Entry | The event it runs from |
| Responsible Party | `appbase_ResponsibleParty` | Lookup to Case Party | Blank when the court must act |
| Due Date | `appbase_DueDate` | Date only | Required |
| Extended To Date | `appbase_ExtendedToDate` | Date only | The due date after an extension |
| Extension Order | `appbase_ExtensionOrder` | Lookup to Case Order | The order that extended it |
| Met Date | `appbase_MetDate` | Date only | |
| Deadline Status | `appbase_DeadlineStatus` | New choice | Open, Met, Missed, Extended, Vacated |

### New columns on foundation tables

| Table | Column | Schema name | Type | Notes |
| --- | --- | --- | --- | --- |
| Motion | Submitted Date Time | `appbase_SubmittedDateTime` | Date and time | When the motion was submitted for decision. The days under submission run from it (`req.submitted`). |
| Filing | Responds To Motion | `appbase_RespondsToMotion` | Lookup to Motion | An opposition or reply points to its motion. |
| Filing | Priority | `appbase_Priority` | Core's `appbase_priority` | Urgent filings, such as protection order petitions, come first in the review queue. |
| Docket Entry | Corrects Entry | `appbase_CorrectsEntry` | Lookup to Docket Entry | A correction is a new entry that points to the one it corrects. |

## Court Case Management

Solution `appbase_courtcasemanagement`, "App Base - Court Case Management", in `adjudication/court-case-management`. It's built in APP BASE - DOMAINS and depends on Core and the Adjudication foundation. Its tables start with `appbase_Court`.

### Columns Court Case Management adds to Adjudication Case

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Track | `appbase_Track` | New choice | Streamlined, General or Complex, the caseflow track that sets the case's schedule (`req.track`) |
| Track Assigned Date | `appbase_TrackAssignedDate` | Date only | |
| Amount Demanded | `appbase_AmountDemanded` | Currency | Sets the civil case class and the filing fee |
| Next Event Date | `appbase_NextEventDate` | Date only | The next hearing or deadline. Every open case should have one, and a case with none is on the inactive list (`req.inactive`). A flow keeps it current. |

### Columns Court Case Management adds to Decision

A judgment is a decision of type Judgment or Default Decision. These columns hold what a court's judgment needs after it is signed (`req.entry`, `req.enforce`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Entered Date | `appbase_EnteredDate` | Date only | When the clerk entered the judgment. It counts toward disposition from this date. |
| Notice Of Entry Date | `appbase_NoticeOfEntryDate` | Date only | The time for post-judgment motions runs from it |
| Enforcement Stayed Until | `appbase_EnforcementStayedUntil` | Date only | No writ issues before it, such as during the small claims appeal period |
| Expiration Date | `appbase_ExpirationDate` | Date only | When the judgment can no longer be enforced unless renewed |
| Renewed Date | `appbase_RenewedDate` | Date only | A renewal extends the expiration date |

### Service

`appbase_CourtService`, user-owned, under the case. One attempt to serve papers on a party, and its proof (`req.proof`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Party Served | `appbase_PartyServed` | Lookup to Case Party | Required |
| Person Served | `appbase_PersonServed` | Text | Who the papers were left with, when not the party |
| Service Method | `appbase_ServiceMethod` | New choice | Personal, Substituted, Mail, Mail With Acknowledgment, Certified Mail, Posting, Publication, Electronic |
| Served Date Time | `appbase_ServedDateTime` | Date and time | |
| Server | `appbase_Server` | Lookup to Contact | The process server, sheriff's deputy or other adult who served |
| Server Registration Number | `appbase_ServerRegistrationNumber` | Text | |
| Proof Filing | `appbase_ProofFiling` | Lookup to Filing | The filed proof of service |
| Proof Filed Date | `appbase_ProofFiledDate` | Date only | |
| Response Deadline | `appbase_ResponseDeadline` | Lookup to Deadline | Computed from the date and method of service |
| Service Status | `appbase_ServiceStatus` | New choice | Attempted, Served, Not Served, Quashed |

### Default Request

`appbase_CourtDefaultRequest`, user-owned, under the case. A plaintiff's request for a default, and the clerk's check before it is entered (`req.default`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Defaulting Party | `appbase_DefaultingParty` | Lookup to Case Party | Required |
| Requesting Party | `appbase_RequestingParty` | Lookup to Case Party | |
| Request Filing | `appbase_RequestFiling` | Lookup to Filing | |
| Requested Date | `appbase_RequestedDate` | Date only | |
| Service | `appbase_Service` | Lookup to Service | The service the default relies on |
| Military Status | `appbase_MilitaryStatus` | New choice | Not On Active Duty, On Active Duty, Unknown |
| Military Status Checked Date | `appbase_MilitaryStatusCheckedDate` | Date only | The date of the Defense Department's status report |
| Military Affidavit Date | `appbase_MilitaryAffidavitDate` | Date only | Required before a default can be entered |
| Default Ruling | `appbase_DefaultRuling` | New choice | Entered, Returned, Denied, Set Aside |
| Ruled By | `appbase_RuledBy` | Lookup to User | The clerk or judge who acted |
| Ruling Date | `appbase_RulingDate` | Date only | |
| Return Reason | `appbase_ReturnReason` | Multiple lines of text | Required when returned |

### Disposition

`appbase_CourtDisposition`, user-owned, under the case. The end of one claim, such as a complaint, cross-complaint or petition, as to one party (`req.disposition`). A case counts as disposed when every claim is.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Claim | `appbase_Claim` | Lookup to Filing | The complaint, cross-complaint or petition |
| Party | `appbase_Party` | Lookup to Case Party | The party it disposes of |
| Disposition Type | `appbase_DispositionType` | Foundation's `appbase_adjudicationdispositiontype` | Decided On The Merits, Default, Dismissed, Settled, Stricken and so on |
| In Favor Of | `appbase_InFavorOf` | Lookup to Case Party | Who prevailed, when decided on the merits or by default |
| With Prejudice | `appbase_WithPrejudice` | Core's `appbase_yesno` | For a dismissal |
| Disposed Date | `appbase_DisposedDate` | Date only | Required |
| Case Order | `appbase_CaseOrder` | Lookup to Case Order | The order that disposed of it, such as a dismissal |
| Judgment | `appbase_Judgment` | Lookup to Decision | The judgment that disposed of it |
| Replaces Disposition | `appbase_ReplacesDisposition` | Lookup to Disposition | When a disposition is set aside or changed |

### Judgment Award

`appbase_CourtJudgmentAward`, user-owned, under the decision. One thing a judgment awards: who owes whom money, possession or another thing (`req.award`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Judgment | `appbase_Judgment` | Lookup to Decision | Required |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | For views and the judgment index |
| Creditor | `appbase_Creditor` | Lookup to Case Party | Required |
| Debtor | `appbase_Debtor` | Lookup to Case Party | Required |
| Award Type | `appbase_AwardType` | New choice | Money, Possession Of Real Property, Possession Of Personal Property, Injunction, Other |
| Amount | `appbase_Amount` | Currency | The principal |
| Costs | `appbase_Costs` | Currency | |
| Terms | `appbase_Terms` | Multiple lines of text | For a nonmonetary award |
| Installment Amount | `appbase_InstallmentAmount` | Currency | When the court allows payment in installments |
| Installment Frequency | `appbase_InstallmentFrequency` | Core's `appbase_schedulefrequency` | |
| Award Status | `appbase_AwardStatus` | New choice | Unpaid, Partially Satisfied, Satisfied, Vacated |
| Satisfied Date | `appbase_SatisfiedDate` | Date only | |
| Vacated Date | `appbase_VacatedDate` | Date only | |

### Writ

`appbase_CourtWrit`, user-owned, under the case. A writ to enforce an award, and the levying officer's return (`req.enforce`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Judgment Award | `appbase_JudgmentAward` | Lookup to Judgment Award | Required |
| Writ Type | `appbase_WritType` | New choice | Execution, Possession Of Real Property, Possession Of Personal Property, Earnings Withholding, Other |
| Requested Date | `appbase_RequestedDate` | Date only | |
| Issued Date | `appbase_IssuedDate` | Date only | |
| Amount | `appbase_Amount` | Currency | No more than the amount still owed |
| Levying Officer | `appbase_LevyingOfficer` | Lookup to Account | The sheriff's or marshal's office |
| Returned Date | `appbase_ReturnedDate` | Date only | |
| Amount Collected | `appbase_AmountCollected` | Currency | |
| Exemption Claimed Date | `appbase_ExemptionClaimedDate` | Date only | A debtor's claim of exemption holds the return for a hearing |
| Exemption Hearing | `appbase_ExemptionHearing` | Lookup to Hearing | |
| Exemption Ruling | `appbase_ExemptionRuling` | Foundation's `appbase_adjudicationresult` | Granted, Granted In Part or Denied |
| Writ Status | `appbase_WritStatus` | New choice | Requested, Issued, Returned Satisfied, Returned Unsatisfied, Recalled, Expired |

## Choices

Every value list is proposed. Each choice is global in its solution, named with the solution's subject so it can't collide with another module's.

**Adjudication foundation:**

| Choice | Used by | Values |
| --- | --- | --- |
| `appbase_adjudicationdeadlinetype` | Deadline | Response, Service, Disclosure, Filing, Hearing Preparation, Report, Compliance, Post Judgment Motion, Appeal, Other |
| `appbase_adjudicationdeadlinestatus` | Deadline | Open, Met, Missed, Extended, Vacated |

**Court Case Management:**

| Choice | Used by | Values |
| --- | --- | --- |
| `appbase_courtcasetrack` | Case | Streamlined, General, Complex |
| `appbase_courtservicemethod` | Service | Personal, Substituted, Mail, Mail With Acknowledgment, Certified Mail, Posting, Publication, Electronic |
| `appbase_courtservicestatus` | Service | Attempted, Served, Not Served, Quashed |
| `appbase_courtmilitarystatus` | Default Request | Not On Active Duty, On Active Duty, Unknown |
| `appbase_courtdefaultruling` | Default Request | Entered, Returned, Denied, Set Aside |
| `appbase_courtawardtype` | Judgment Award | Money, Possession Of Real Property, Possession Of Personal Property, Injunction, Other |
| `appbase_courtawardstatus` | Judgment Award | Unpaid, Partially Satisfied, Satisfied, Vacated |
| `appbase_courtwrittype` | Writ | Execution, Possession Of Real Property, Possession Of Personal Property, Earnings Withholding, Other |
| `appbase_courtwritstatus` | Writ | Requested, Issued, Returned Satisfied, Returned Unsatisfied, Recalled, Expired |

**Reused:** Core's `appbase_yesno`, `appbase_priority` and `appbase_schedulefrequency`, and the foundation's `appbase_adjudicationdispositiontype` and `appbase_adjudicationresult`.

## Around the tables

- **Flows.** One computes the response deadline when a service is recorded as served, from the method and the case type's response period. Another keeps the case's Next Event Date current from its hearings and open deadlines. A third sets the case's disposition type and date when its last claim is disposed of. All use Core's Dataverse connection reference. Docket entries written by flows, such as Service Recorded and Judgment Entered, are a candidate for later, as for Appeals.
- **Security roles.** Court Case Management ships two roles for its own tables, which people hold alongside a foundation role, as with Appeals: **Court - Clerk**, for service, default requests, dispositions, awards and writs, with the Adjudication - Docket Clerk role; and **Court - Supervisor**, for every court record across the business unit, with Adjudication - Supervisor. Judges hold Adjudication - Adjudicator and read the court tables through the case team. The exact privileges come with the build. The foundation's roles get privileges on Deadline.
- **The app.** A Court Case Management app shows the foundation's tables next to the module's own, with a **Court Case** form on Adjudication Case that adds service, defaults, deadlines, dispositions and the judgment's awards and writs, and views for the caseflow manager: cases with no next event, served cases with no response by the deadline, and matters under submission.
- **Sample data.** The library's example: Johnson's small claims case against Chen over a damaged fence, served by a process server, answered, tried on June 3 with an interpreter, and decided on June 10 with an award of $1,800 and $75 in costs, which Johnson collects with a writ. A second case shows a default with the military status check. The foundation's own small claims sample stays as it is.

## Build order

1. Add the foundation's new choice values, the Deadline table and the new columns in APP BASE - FOUNDATION, with Deadline on the foundation's forms, views and roles. Install the new version as managed in APP BASE - DOMAINS.
2. Create Court Case Management in APP BASE - DOMAINS: the columns it adds to the case and the decision, its five tables, choices, flows, roles, the app and sample data.
3. Write the module's `DESIGN.md` from this proposal, update the foundation's, rerun the crosswalk, and update the changelogs, the backlog and the docs site.

## Later rounds

- **Second round, family and probate:** protection orders sent to the state registry, mediation with safety screening and mediator assignment, conditions an order sets, fiduciary reports and bonds, and party roles for family and probate cases, such as protected party, decedent, ward and fiduciary.
- **Third round, access and the record:** interpreter and accommodation requests, appearances, access restrictions and sealing, internal notes, standing recusals, case groups and appointed counsel.
- **Shared patterns:** fees and fee waivers first, then letters, retention, AI suggestions and quality reviews, as Shared features or Core records that every domain can use.
