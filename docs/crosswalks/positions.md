# Crosswalk: Federal position management and classification

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#positions) · [Module](../../workforce/positions)

**December 30, 2026** · Library domain `us.federal.positions`, release 0.19.0-draft.1 · Module `appbase_positions` 1.0.0.0

This crosswalk compares the data model in the library's Federal position management and classification domain with the tables in the Positions module. The [generated comparison](#appendix-generated-comparison) at the end lists the facts; the sections above it record what they mean and what to do about them.

Of the domain's 18 own records, 4 have a table. The position itself and its description match closely. Everything about asking for, funding, classifying and reviewing positions is missing.

## Records that match

"Fit" says how closely the table covers the library's record. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Table | Fit | Differences |
| --- | --- | --- | --- |
| Organization | Organization Unit, in Core | Partial | Has the parent unit and a manager. Which position heads the unit, its level, and the approval that created or ended it aren't there. |
| Position | Position, in the Workforce foundation | Close | Pay plan, risk level and the request that created it aren't there. The module adds the clearance. *Changed December 31, 2026:* the library now has the bargaining unit too, and the reason a job has none. |
| Position description | Position Description | Close | Has the library's whole lifecycle. The supervisor's certification, the standards used and the description it replaces have no columns. |
| Employee | Contact | Close | |
| Position assignment | Position Assignment, in the Workforce foundation | Close | Both keep who held a position and when. The library adds why it ended. |

## In the library, not in the module

Nothing here is approved or built. The rounds are suggestions.

| Library entity | What it is | Suggested round |
| --- | --- | --- |
| Position request, Position request item | A request to create, change, move or abolish positions, with an item for each | First |
| Funding confirmation | Confirmation that the money and the headcount are there | First |
| Vacancy review | The decision to refill, change or give up a vacant position | First |
| Classification action, Classification evaluation | A request to classify a job, and the reasoning behind its series and grade | First |
| Desk audit, Accuracy review | A check of whether the description still fits the work | Second |
| Decision appeal | An employee's challenge to a classification | Second |
| Risk designation | The position's risk and sensitivity, and why | Second |
| Staffing plan, Plan line, Quarterly report | The year's plan for positions, and progress against it | Third |
| Structure review | The effect of a reorganization on layers and spans of control | Third |
| Bargaining unit | The union that speaks for a group of jobs, and whether the unit has rights now | [Approved](../proposals/personnel-and-learning-columns.md#bargaining-unit) for the Workforce foundation, not built. Position holds the unit as text today. |
| Duty statement | Standard wording for duties, with the factor levels it supports | Third |
| Position difference | Where the position register and the personnel system disagree | Third |
| Retention, Records search | How long files are kept, and searches of them | Connect them to [Records Management](../../features/records-management/DESIGN.md), as Investigations, Adjudication, EEO and Misconduct already are. |
| Task, Message | Staff tasks and letters | Core's Action Item, and Dataverse's Email and Letter activities. |
| Suggestion | An AI agent's suggestion | On hold. Microsoft Agent 365 governs the agents, and no module has one of its own yet. |

## In the module, not in the library

*Changed December 30, 2026:* the library now has the position assignment and the Frozen status, so they've left this list.

- **Job Classification** is a reusable class of job that positions point to. State and local governments classify this way. The library keeps the class as a field on the position and its evaluation.

## Decisions this crosswalk raises

The [Positions and Hiring design](../proposals/positions-and-hiring.md) takes these further. Nothing is built until the maintainer has seen the patterns across every domain.

New tables and columns come to the maintainer as a proposal before they're built.

1. **Build the position request, with its funding confirmation and vacancy review, first.** Hiring's own request would then start from an approved position request, handed over through the Workforce foundation. *Recommended: yes.*
2. **Say which request does what.** A position request asks for a job to exist. Hiring's workforce request asks to fill one. *Recommended: take "new position" out of Hiring's request once this is built.*
3. **Support both ways of classifying:** federal series and grade, and a state's or city's job class. *Recommended: yes. Keep Job Classification, and let an evaluation end in either one.*
4. **Put risk designation on its own record,** not in columns on Position, because it has a basis, a date and a person who decided. *Recommended: yes, in the second round.*

## Not compared yet

- The library's requirements and their acceptance criteria.
- Choice values beyond the status fields.
- The library's components and how the module's forms, views and app map to them.

<!-- crosswalk:begin -->

## Appendix: generated comparison

Generated by `.scripts/crosswalk.py` from library domain `us.federal.positions` release 0.19.0-draft.1 and module `appbase_positions` 1.0.0.0. Don't edit this part: confirm or correct a match in [positions.json](positions.json) and run `python .scripts/crosswalk.py positions` again.

The library describes 31 entities, 13 of them from its shared patterns, with 2 lifecycles and 29 requirements. The module has 1 table. 7 entities have a matching table: 7 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Organization | Organization Unit (Core) | confirmed | name → Name; parentId → Parent Organization Unit; effectiveAt → (no column, confirmed); abolishedAt → (no column, confirmed) | headPositionId, level, approvedAt, requestId |
| Position description | Position Description | confirmed | positionId → Position; version → Version Number ~; duties → Primary Duties ~; supervisorCertifiedAt → (no column, confirmed); classifierCertifiedAt → Approval Date; status → Description Status ~ | standard, introduction, standards, replacesId |
| Employee | Person (Core) | confirmed | – | name, contact |
| Position assignment | Position Assignment (Workforce Foundation) | confirmed | positionId → Position; employeeId → Employee; startsAt → Start Date; endsAt → End Date; fte → Full Time Equivalent | endReason |

### Shared records

These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Position | Position (Workforce Foundation) | confirmed | positionNumber → Position Number; organization → Organization Unit; title → Name; series → Job Series; payPlan → (no column, confirmed); grade → Pay Grade; jobClass → Job Classification; status → Position Status; supervisorPositionId → Reports To Position; supervisory → Supervisory; fundingId → Funding Code; fte → Full Time Equivalent; location → Location; establishedAt → Established Date; abolishedAt → Abolished Date; careerLadder → Career Ladder Grade ~; descriptionId → (no column, confirmed); releasedAt → Released For Filling Date; bargainingUnitId → Bargaining Unit; noUnitReason → (no column, confirmed) | organizationId, requestId, interdisciplinarySeries |
| Personnel action | Personnel Action (Workforce Foundation) | confirmed | actionId → (no column, confirmed); employee → Employee; source → Action Source; natureOfAction → Action Type; authority → Legal Authority; effectiveAt → Effective Date; requestedBy → Requested By; requestedAt → Requested On; approvedBy → Approved By; approvedAt → Approved On; status → Action Status | – |
| Task | Action Item (Core) | confirmed | dueAt → Due Date | actionId, requestId, vacancyId, kind, ownerId, state, remindedAt, completedAt |

No table: Bargaining unit (Shared record); Funding confirmation (Shared record); Decision appeal (Shared record); Message (Letters); Suggestion (AI assistance); Retention (Records retention); Records schedule item (Shared record); Records hold (Shared record); Held record (Shared record); Records search (Records searches and holds).

### Library entities with no table

"Confirmed" means the .json file records that the module has no table for it; the others have no table the script could suggest.

| Library entity | Fields | Note |
| --- | --- | --- |
| Position request | kind, organizationId, work, justification, inPlan, requestedBy, submittedAt, decision, reason, decidedAt, route, effectiveAt, withdrawnAt, opmNotifiedAt | confirmed |
| Position request item | requestId, positionId, action, currentOrganization, currentSupervisor, currentGrade, currentFte, newTitle, newOrganizationId, newSupervisorPositionId, newSeries, newJobClass, newGrade, newFte, effectiveAt, decision | confirmed |
| Structure review | requestId, spanBefore, spanAfter, layers, similarPositions, findings, reviewedBy, reviewedAt, averageSpanBefore, averageSpanAfter, positionsMoved | confirmed |
| Staffing plan | fiscalYear, version, fteCeiling, payBudget, approvedBy, approvedAt, status, targetReasons | confirmed |
| Plan line | planId, organizationId, quarter, positionId, action, source, priority, fte, cost, sharedCertificate, assessment, filledAt | confirmed |
| Vacancy review | positionId, assignmentId, vacatedAt, decision, requestId, decidedBy, decidedAt, boardDecision, boardReason, boardDecidedAt, exception, opmNotifiedAt | confirmed |
| Position difference | positionId, field, registerValue, personnelValue, foundAt, resolvedBy, resolvedAt, exceptionReason, exceptionUntil | confirmed |
| Quarterly report | planId, quarter, hires, forecastHires, fteUsed, fteCeiling, differences, sentAt, earlyCareerHires, sharedCertificateHires, assessedHires | confirmed |
| Classification action | positionId, kind, requestedBy, receivedAt, foundCompleteAt, certifiedAt, decisionAppealId | confirmed |
| Duty statement | series, text, factorLevels, approvedBy | confirmed |
| Classification evaluation | descriptionId, paySystem, standard, series, jobClass, title, grade, factors, points, controllingDuties, flsaStatus, classifiedBy, classifiedAt, reviewedBy, reviewedAt, reviewResult | confirmed |
| Risk designation | positionId, riskLevel, sensitivity, basis, designatedBy, designatedAt, drugTesting | confirmed |
| Accuracy review | descriptionId, reviewedBy, reviewedAt, result | confirmed |
| Desk audit | positionId, descriptionId, questionnaire, supervisorComments, auditedAt, interviews, findings, result | confirmed |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Organization Unit (Core) | Abbreviation, Description, Effective End Date, Effective Start Date, Location, Manager, Organization, Organization Unit Type, Unit Code |
| Position (Workforce Foundation) | Description, Employment Type, Grade Rank, Management, Personnel Type, Position Designation, Program, Required Clearance Level, Requires Clearance |
| Personnel Action (Workforce Foundation) | Action Number, Adverse Action, Corrects Action, Filed On, From Employment Type, From FTE, From Location, From Organization Unit, From Pay Grade, From Position, From Salary, From Salary (Base), From Step, Justification, Notified On, Prepared By, Prepared On, Remarks, Reported On, Return Reason, To Employment Type, To FTE, To Location, To Organization Unit, To Pay Grade, To Position, To Salary, To Salary (Base), To Step |
| Position Description | Approved By, Description, Effective Date, Key Responsibilities, Physical Requirements, Preferred Qualifications, Purpose, Required Qualifications, Supervisory Responsibilities, Supporting Document, Working Conditions |
| Person (Core) | Custom Page State, Interpreter Needed, Preferred Language |
| Position Assignment (Workforce Foundation) | Agreement, Assignment Status, Assignment Type, Competitive, Ended By Action, Not To Exceed Date, Primary, Reimbursable, Started By Action |
| Action Item (Core) | (Deprecated) Process Stage, (Deprecated) Traversed Path, Activity Additional Parameters, Activity Type, Actual Duration, Actual End, Actual Start, BCC, Category, CC, Customers, Date Delivery Last Attempted, Date Sent, Delay activity processing until, Delivery Priority, Description, Exchange Item ID, Exchange WebLink, From, Is Billed, Is Private, Is Regular Activity, Is Workflow Created, Last On Hold Time, Last SLA applied, Left Voice Mail, On Hold Time (Minutes), Optional Attendees, Organizer, Outsource Vendors, Parent Action Item, Priority, Process, Recurring Instance Type, Regarding, Required Attendees, Resources, Scheduled Duration, Sender's Mailbox, Series Id, SLA, Social Channel, Sort Date, Start Date, To, Virtual Regarding ID, Virtual Regarding Type |

### Module tables with no library entity

None.

### Relationships

Of the library's 4 relationships between two matched entities, the module has 4 as lookups, 0 as lookups the other way round, and lacks 0.

### Lifecycles

**Position**: Proposed, Approved, Vacant, Filled, Frozen, Declined, Abolished.

- Position, Position Status: has Proposed, Approved, Vacant, Filled, Frozen, Declined, Abolished.

**Position description**: Draft, Submitted, Classified, Official, Under review, Replaced.

- Position Description, Description Status: has Draft, Submitted, Classified, Official, Under review, Replaced.

<!-- crosswalk:end -->
