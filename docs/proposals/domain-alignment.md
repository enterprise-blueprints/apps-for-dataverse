# Proposal: Aligning the library's domains with the modules

[Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

**Proposed and approved December 28, 2026.** The maintainer approved all seven decisions as written. Steps 1 to 3 of the order of work are done. The [Workforce foundation](workforce-foundation.md) and [EEO and Misconduct](eeo-and-misconduct.md) have proposals of their own. For step 1, the conventions are in the [design conventions](../design-conventions.md#handoffs-between-domains), the folders moved, and the five solutions are removed. Event Management moved to `administrative/`, since it matches no library domain.

Three domain modules are now built from the library: Investigations, Appeals and Court Case Management. Every other library domain has a module decided for it in the [backlog](../backlog.md#domains). Before building more, this proposal looks at the whole map, not one domain at a time. It asks where the records that domains hand to each other should live, where the library's shared patterns go, how the repository's business areas line up with the library's topics, and what happens to the modules that serve no domain.

It compares the library's 21 domains, its 12 shared patterns and the 65 places where one domain's process leads into another's (`leadsTo` in each domain's file) with the 34 solutions in this repository.

## In short

- **Handoffs decide the foundations.** A domain module can't point at another domain module, so whatever one domain hands another has to live in a layer both can see. Of the 65 handoffs, 23 stay inside one business area and 42 cross into another. The busiest targets are the personnel action, which 7 HR domains lead into, and the appeal, which 7 domains in three areas lead into.
- **The Workforce foundation needs the personnel action, not only the position.** Today it's planned for positions and grades.
- **Oversight needs a foundation too.** Audits and Investigations share recommendations, recoveries, records requests, time charged to a case and the semiannual report. Today Investigations holds four of them, and neither module records time yet.
- **Most shared patterns belong below the domains,** in Core or in a few new Shared features, so each domain doesn't carry its own copy. Records searches alone reach 19 domains, and public contact reaches 9.
- **The repository's business areas should follow the library's topics,** with one foundation per area where its domains share records.
- **Five empty or broken solutions can go,** five legacy modules retire when their replacements are built, and the rest either become library domains or stay as they are, unaligned.

## 1. Handoffs between domains

The library records each place where a step in one domain leads into a step in another, such as Hiring's selection leading into Personnel's "prepare the action". Since domain modules never depend on each other, each handoff needs a record both sides can see, or it happens without a shared record, through a flow, a message or a referral number.

| Handoff target | Domains that lead into it | Areas | Where the shared record goes |
| --- | --- | --- | --- |
| Personnel: prepare, correct or settle a personnel action | Hiring, Positions, Performance, Misconduct, Retirement, Separations, EEO | Human resources | **Workforce foundation:** the personnel action |
| Appeals: file an appeal | Benefit claims, EEO, Misconduct, Performance, Personnel, Positions, Separations | Benefits, Human resources | None. The appeal arrives as a filing that names the decision appealed, as Appeals' program reference already does. |
| Public records: search an office's records | All 19 other federal domains | Every area | **Shared feature:** the records search, with its hold |
| Contact center: pass on a contact | Claims, Public records, Grants, Appeals, Contracts, Retirement, Hiring, Civil rights, Separations | Every area | **Shared feature:** the contact and its handoff |
| Investigations: log a complaint from another office | Audits, Contracts, Contact center, Benefit claims | Oversight, Financial, Contact, Benefits | Within Oversight, the foundation. From other areas, a referral by flow or message, as Investigations' agency referrals already work. |
| Investigations and Audits: risk assessment and the semiannual report | Each other | Oversight | **Oversight foundation:** recommendation, recovery, semiannual report |
| Hiring, Learning, Separations, Retirement: start a hire, assign training, start a separation, ask for counseling | Personnel, Positions, Performance, Misconduct, Separations | Human resources | **Workforce foundation.** The receiving module watches the personnel action or the position, rather than the sender creating the receiver's record. |
| Misconduct: log a report, choose a corrective action | Investigations, EEO | Oversight, Human resources | A referral by flow or message. EEO's relief leads into Misconduct through the Workforce foundation's personnel action where discipline follows. |
| Contracts: nominate the COR, disallow a cost; Acquisition: a new purchase request | Acquisition, Audits, Contracts | Financial, Oversight | **Financial foundation:** the contract, as decided. A disallowed cost becomes a debt (below). |
| Grants: change an award, decide an audit finding | Civil rights, Audits | Rights, Oversight | A referral, plus the shared debt where costs are disallowed. |

Two conventions follow from this, and would go into the [design conventions](../design-conventions.md):

1. **The receiving module watches a shared record; the sending module never writes the receiver's tables.** Hiring records a selection and creates a personnel action in the Workforce foundation. Personnel works the action, and Learning assigns new-hire training when the action is an appointment. No module needs to know the others are installed.
2. **A shared record in Core or a Shared feature points at a domain's case through a lookup the domain module adds.** The records search, for example, lives in a Shared feature, and Investigations adds an Investigation lookup to it. The conventions already let a domain module add a column to a foundation table. This extends that to Core and Shared feature tables, as Contact already works.

## 2. Foundations, one per business area that needs one

| Foundation | Status | Domains on it | Records it holds |
| --- | --- | --- | --- |
| Adjudication | Built | Appeals, Court Case Management, and later Criminal Case Processing, Jury Management and Court Financials | Case, parties, filings, docket, calendar, hearings, motions, orders, decisions and the rest, as built |
| Workforce | Planned | Hiring, Learning, Personnel, Positions, Performance, Retirement, Separations, EEO, Misconduct | Position (with its classification and grade, which point to Core's Grade-Rank, Pay Grade and Job Series), and **the personnel action**, which is new to the plan. Perhaps the employee's service record later, if Retirement and Separations both need it. |
| Financial | Planned | Budget, Acquisition, Contract Administration, Grants | Contract, purchase request, allotment, financial posting, eligibility check and signing authority. *Changed December 29, 2026:* the [Financial design](financial.md#core-three-records) puts the funding source and financial classification in Core. |
| **Oversight** | **New** | Investigations, Audits | Recommendation, recovery, records request, the semiannual report, and time charged to a case. Investigations has the first four today (`InvestigationRecommendation`, `InvestigationRecoveryRecord`, `InvestigationRecordsRequest` and `InvestigationSemiannualReport`), and the library's Audits domain needs the same records. They'd move down, which is a breaking change for Investigations, with no installs to protect. Both library domains have a time entry, which neither module has yet. Time, Travel & Expenses has employees' time entries, which mean something different. *Changed December 29, 2026:* the [Oversight design](oversight.md#the-oversight-foundation) has 12 tables, including an Oversight File for each investigation or audit. |

The other library domains, Contact center, Public records, Benefit claims and Civil rights, each sit alone in their area and need no foundation.

The library makes Position a shared record (`record.position`) because Budget uses it as well as Hiring and Positions. Budget is in the Financial area, so it would depend on the Workforce foundation for positions. The layering rules allow that, since a domain module may depend on any foundation. The alternative is putting Position in Core, which would make it part of every installation. **Recommendation:** keep Position in the Workforce foundation, and let Budget depend on it.

## 3. Shared patterns

The library's shared patterns are records that nearly every domain uses. Today the repository has only one of them as a shared table, Core's Action Item for tasks. Adjudication and Investigations each have their own conflict declaration.

| Pattern | Domains using it | In the repository today | Proposal |
| --- | --- | --- | --- |
| Staff tasks | 15 | Core's Action Item | Keep. Check its fields (owner, due date, state, reminder) in the field cleanup. |
| Letters (message) | 19 | Adjudication's Delivery; nothing shared | Use Dataverse's own Letter and Email activities, with Core's Content Template for the template. No new table. |
| AI assistance (suggestion) | 21 | Nothing | **AI Assistance** Shared feature: a Suggestion activity that can regard any record, with the agent, its version, the basis, the reviewer and the decision. |
| Records retention | 21 | Nothing | **Records Management** Shared feature: retention schedules, a retention record per closed file, and holds. Investigations' backlog item for retention waits on this. |
| Records searches and holds | 20 | Nothing | In Records Management. |
| Public release | 8 | Nothing | In Records Management, since a release is an approved public copy of a record. |
| Public contact | 9 | Contact Center's `ExternalInteraction` tables | **Public Contact** Shared feature: the contact and its handoff to a program, moved down from Contact Center. Contact Center keeps queues, callbacks, identity checks, forecasts and schedules. *Changed December 29, 2026:* [three tables](public-services.md#public-contact). |
| Conflicts of interest | 10 | Adjudication and Investigations each have one | Core: one conflict declaration that any case can use. The two existing tables merge into it later. |
| Quality review | 5 | Nothing | Core, beside tasks. *Changed December 29, 2026:* it holds only [samples of finished work](public-services.md#quality-review). |
| Fees and waivers | 3 | Nothing | **Fees and Debts** Shared feature. *Changed December 29, 2026:* [six tables](public-services.md#fees-and-debts). |
| Debts owed to the agency | 6 | Nothing | In Fees and Debts. Audits' disallowed costs, Grants' and Contracts' disallowances, Benefit claims' overpayments and Learning's service agreement debts all end here. |
| Caseload | 0 (a view, not a record) | Views in each module | Keep as views and dashboards in each module. |

That makes four new Shared features (AI Assistance, Records Management, Public Contact, Fees and Debts) and two new Core tables (conflict declaration and quality review). The design conventions say Shared features don't hold domain records. These don't: each serves every domain the same way.

## 4. Business areas follow the library's topics

The library groups its domains into topics. The repository groups modules into business area folders, which were set before the library existed. They don't line up:

| Library topic | Library domains | Repository folder today | Proposed area folder |
| --- | --- | --- | --- |
| Human resources | Hiring, Learning, Personnel, Positions, Performance, Retirement, Separations, EEO, Misconduct | `workforce/` | `workforce/` (no change) |
| Oversight and integrity | Investigations, Audits | `compliance-security/` | `oversight/` |
| Administrative review, State courts | Appeals, Court case management | `government/` | `adjudication/` |
| Acquisition, Financial management, Financial assistance | Acquisition, Contracts, Budget, Grants | `financial/` | `financial/` (no change) |
| Customer experience, Public access, Benefits, Rights and protections | Contact center, Public records, Benefit claims, Civil rights | `external-engagement/`, nothing yet | `public-services/` |
| None | Modules without a domain | `administrative/`, `operations/` | Unchanged |

With this, each area has at most one foundation, named for the area (Workforce, Oversight, Adjudication, Financial), and an agency can see from the folder which foundation a module needs. Moving folders changes paths in the scripts, the docs site, the crosswalk settings and the release notes, so it's best done in one commit, before the next modules are built. The dev environments don't change.

## 5. Modules without a domain

| Group | Modules | Proposal |
| --- | --- | --- |
| Empty or broken | Civic Engagement, Gov Core, Facilities Management (empty placeholders), Data Integration (an empty Shared feature), Legislative Operations (an app over Contact Center's tables, the one module that breaks the layering rule) | Remove all five. This closes two open items in the backlog. |
| Retire when replaced | Dispute Resolution (by EEO, Misconduct and Civil Rights), HR Administration (by Positions and Personnel), Financial Management (by Budget, Acquisition and Contract Administration), Programs and Services (by Public Benefits), Request Tracker (by Public Records) | Already decided. Each one goes when the last of its replacements is built. |
| Could become library domains | IT Service Management (IT operations and system authorization, with accreditations and POA&Ms), Asset Management (agency property), Personnel Security (personnel vetting), HR Benefits (benefits enrollment), Time, Travel & Expenses (time and attendance, travel) | Propose these domains to the library, one at a time, when the core domains are built. Until then, leave the modules as they are. |
| Unclear fit | Executive Coordination, Event Management, Project Tracking, Operational Excellence, Member Organizations, Gamification | Leave as they are, unaligned, and decide later. *Changed December 29, 2026:* Audits is [built from the library](oversight.md#decisions), not from Operational Excellence's tables. |

## 6. Order of work

The Workforce foundation unlocks 9 of the library's 21 domains, and most handoffs inside one area are between HR domains. A suggested order:

*Changed December 29, 2026:* steps 5 to 7 are replaced by the approved [build order](patterns-and-build-order.md#a-build-order), which puts Public Records first.

1. **Conventions and folders.** Add the two handoff conventions, move the area folders and remove the five empty or broken solutions.
2. **Workforce foundation,** with Position and the personnel action, then split HR Administration into Positions and Personnel.
3. **EEO and Misconduct,** split from Dispute Resolution, on the Workforce foundation.
4. **Records Management and AI Assistance,** which every domain uses. *Records Management is built. AI Assistance is on hold; see its [proposal](records-management-and-ai-assistance.md).* Investigations' retention and search items follow.
5. **Oversight foundation,** moving Investigations' shared records down, then Audits.
6. **Financial foundation** and the split of Financial Management, then Grants.
7. **The rest:** Public Contact and Fees and Debts as their first users need them, then Public Records, Contact Center, Public Benefits, Civil Rights, Retirement, Separations, Performance and Learning's rework.

Court Case Management's fourth round, assignment and appointment, can fit anywhere in this order, since the Adjudication foundation is already built.

## 7. Library changes

- Make the personnel action a shared record, as Position is, since seven domains lead into it.
- Mark recommendation and recovery as records Audits and Investigations share. This adds to the existing proposal to give the library Investigations' recommendations and recoveries.
- Consider one topic, such as Adjudication or Courts and review, for Appeals and Court case management, which share their case records.

## Decisions for the maintainer

1. Add the personnel action to the Workforce foundation.
2. Create an Oversight foundation, move Investigations' recommendations, recoveries, records requests and semiannual report into it, and add time charged to a case there when Audits is built.
3. Put the shared patterns where section 3 proposes: four new Shared features and two new Core tables. Or pick a different split, such as fewer, larger Shared features.
4. Adopt the two handoff conventions.
5. Rename `compliance-security/` to `oversight/` and `government/` to `adjudication/`, and add a `public-services/` area.
6. Remove Civic Engagement, Gov Core, Facilities Management, Data Integration and Legislative Operations.
7. Follow the order of work in section 6, starting with the Workforce foundation.

Each new table, column and choice still comes to the maintainer as its own proposal before it's built.
