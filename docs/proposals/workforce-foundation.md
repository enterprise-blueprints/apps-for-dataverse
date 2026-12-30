# Proposal: The Workforce foundation, and splitting HR Administration

[Domain alignment](domain-alignment.md) · [Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

**Proposed and approved December 28, 2026, and built the same day.** As built, Leave Type is in the foundation too, since Personnel's leave donations and Time, Travel & Expenses' time off share it, and the ported tables' Approved By and Recorded By columns point to users. HR Administration's My HR Mobile canvas app was removed with it.

The [domain alignment](domain-alignment.md) put the records that the library's nine human resources domains share in a Workforce foundation: the position, and the personnel action that seven of those domains lead into. This proposal says what the foundation holds, column by column, and how HR Administration splits into the two domain modules the library has for its work, Positions and Personnel.

Most of it is a port. HR Administration already has a position, a position assignment, an employment action with its action types, and job classifications. They move down to the foundation under the library's names, with the columns that duplicate Core's reference data removed. What's new is a status lifecycle for positions and actions from the library, a link from each assignment to the actions that started and ended it, and two flows that keep positions and assignments in step with processed actions.

## What the library asks for

| Library record | Domains that use it | Where it goes |
| --- | --- | --- |
| Position (`record.position`, shared) | Positions, Hiring, Budget | Foundation |
| Personnel action | Personnel, and the seven domains that lead into it: Hiring, Positions, Performance, Misconduct, Retirement, Separations, EEO | Foundation |
| Employee ("each employee holds one position") | Positions | The position assignment in the foundation, since every person is a Contact |
| Organization | Positions | Core's Organization Unit, which already has a parent, effective dates and a manager |
| Series, pay plan, grade | Positions, Hiring, Budget | Core's Job Series, Pay Grade and Grade-Rank, which already exist |
| Position description, position request, classification action and the rest of Positions | Positions | The Positions module. Hiring copies the duties it needs into its posting, so the description doesn't need to be shared. |

State and local agencies usually allocate a position to a job class with its own code and level, rather than a series and grade. HR Administration's job classification covers that, so it moves to the foundation too, beside Core's Job Series.

## The foundation's tables

The solution is `appbase_workforcefoundation`, "App Base - Workforce Foundation", in `foundation/workforce`. It depends only on Core. HR Administration's tables can't move between solutions, so these are new tables, and HR Administration's are removed at the end. Since a foundation table's name should say what it is wherever it appears, the tables use the library's subjects (Position, Personnel Action, Job Classification) rather than a "Workforce" prefix.

### Position (`appbase_Position`)

A set of duties the agency has established for one person, whether or not someone holds it. Port of HR Administration's Position. User-owned, so the HR office's business unit owns its positions.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | The position's title |
| Position Number | Text, required, alternate key | Identifies the position in every system, as the library requires |
| Position Status | Choice, required | New: Proposed, Approved, Vacant, Filled, Frozen, Declined, Abolished. The library's lifecycle, plus HR Administration's Frozen. Replaces `appbase_hrpositionstatus`. |
| Organization Unit | Lookup to Organization Unit, required | Core |
| Reports To Position | Lookup to Position | |
| Job Classification | Lookup to Job Classification | For agencies that classify by job class |
| Job Series | Lookup to Job Series | Core |
| Pay Grade | Lookup to Pay Grade | Core |
| Grade Rank | Lookup to Grade-Rank | Core, for ranked positions such as police and fire |
| Career Ladder Grade | Lookup to Pay Grade | New, from the library: the highest grade the position can reach without competing |
| Supervisory, Management | Yes/No | Core's `appbase_yesno` |
| Full Time Equivalent | Decimal | |
| Employment Type | Choice | Core's `appbase_employmenttype` |
| Position Designation | Choice | Core's `appbase_positiondesignation` |
| Personnel Type | Lookup to Personnel Type | Core |
| Location | Lookup to Location | Core |
| Requires Clearance, Required Clearance Level | Yes/No, lookup to Clearance Level | Core |
| Bargaining Unit | Text | |
| Program | Lookup to Program | New. Core's Program, which the library's budget positions belong to |
| Funding Code | Text | Renamed from Budget Code. *Changed December 29, 2026:* it can become a lookup to the [funding source](financial.md#core-three-records), which moves to Core. |
| Established Date | Date | Renamed from Authorized Date |
| Released For Filling Date | Date | New, from the library. Hiring watches for positions released for filling. |
| Abolished Date | Date | Replaces Effective Start Date and Effective End Date |
| Description | Long text | |

### Position Assignment (`appbase_PositionAssignment`)

One person holding one position for a period. It's how the foundation records who holds a position, in place of the library's employee record. Port of HR Administration's Position Assignment.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | |
| Position | Lookup to Position, required | |
| Employee | Lookup to Contact, required | Renamed from Person |
| Assignment Type | Choice, required | Moved from HR Administration: Permanent, Temporary, Acting, Detail, Rotational, Interim |
| Assignment Status | Choice, required | Pending Start, Active, Ended. Simplifies HR Administration's choice, whose Completed, Terminated and Suspended become Ended, with the action that ended it saying why. |
| Start Date | Date, required | |
| End Date | Date | |
| Primary | Yes/No | |
| Full Time Equivalent | Decimal | |
| Started By Action | Lookup to Personnel Action | New |
| Ended By Action | Lookup to Personnel Action | New |

HR Administration's Organization Unit, Location, Reports To Person, Reports To Position and Description columns are dropped, since the position has them.

### Personnel Action (`appbase_PersonnelAction`)

A change to an employee's appointment, position or pay, from the request through approval to filing and reporting. Port of HR Administration's Employment Action, following the library's record and lifecycle.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | Such as "Promotion - Jordan Lee - 2027-01-11" |
| Action Number | Text | |
| Employee | Lookup to Contact, required | Renamed from Person |
| Action Type | Lookup to Personnel Action Type, required | |
| Action Source | Choice | New: Manager Request, Employee Request, Personnel Office, Hiring, Position Management, Performance Management, Workplace Misconduct, Separation, Retirement, EEO Complaint. The library's `source`. Each domain module adds a lookup to its own record when it's built, such as Hiring's selection. |
| Legal Authority | Lookup to Legal Authority | Core |
| Effective Date | Date, required | |
| Action Status | Choice, required | New: Requested, Prepared, Returned, Approved, Processed, Cancelled. The library's lifecycle, plus Cancelled for a request withdrawn before approval. Replaces both Action Status and Approval Status. |
| From Position, To Position | Lookups to Position | |
| From Organization Unit, To Organization Unit | Lookups to Organization Unit | |
| From Pay Grade, To Pay Grade | Lookups to Pay Grade | Core's, in place of HR Administration's own Pay Grade and Rank tables |
| From Step, To Step | Whole number | New |
| From Salary, To Salary | Currency | |
| From FTE, To FTE | Decimal | |
| From Location, To Location | Lookups to Location | |
| From Employment Type, To Employment Type | Choice | Core's `appbase_employmenttype` |
| Requested By, Prepared By, Approved By | Lookups to User | Staff acting in the app, under the [user exception](../design-conventions.md#the-exception-users-acting-in-the-app). HR Administration's pointed to contacts. |
| Requested On, Prepared On, Approved On | Date | |
| Notified On, Filed On, Reported On | Date | New, from the library: the employee was notified, the action was filed, and it was reported to the payroll or central personnel system |
| Corrects Action | Lookup to Personnel Action | New. A correction or cancellation points to the action it corrects. |
| Justification | Long text | |
| Return Reason | Long text | New: what the requester needs to fix |
| Remarks | Long text | New: the remarks printed on the notice |

HR Administration's Impact On Employee, Process Automation State, Processed By and Processed Date columns are dropped. Processed Date becomes Filed On.

### Personnel Action Type (`appbase_PersonnelActionType`)

The kinds of action, such as a career appointment, a promotion or a resignation. Port of HR Administration's Action Type. Organization-owned reference data.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | |
| Nature Of Action Code | Text | New, such as 702 for a promotion. State and local agencies use their own codes. |
| Action Category | Choice, required | Moved from HR Administration: Appointment, Promotion, Reassignment, Transfer, Pay Adjustment, Status Change, Separation, Return to Duty, Position Change, plus new values Award, Correction and Cancellation |
| Assignment Effect | Choice, required | New: Starts Assignment, Ends Assignment, Moves Assignment, Changes Assignment, None. Tells the flow below what a processed action does to the employee's assignment. |
| Requires Approval | Yes/No | |
| Default Legal Authority | Lookup to Legal Authority | New, copied onto each action of this type |
| Description | Long text | |

### Job Classification (`appbase_JobClassification`)

A job class, with its code, level and pay range, for agencies that classify positions by class. Port of HR Administration's Job Classification. Organization-owned reference data.

Columns as today: Name, Classification Code, Classification Level, Job Series (Core), Default Pay Grade (Core), FLSA Status (Core's `appbase_exemptionstatus`), Supervisory, Management, Bargaining Unit Eligible, Default Bargaining Unit, Requires Certification, Standard Occupational Code and Description. Is Active is dropped in favor of the record's status.

### Choices

Six choices live in the foundation, since only it uses them: Position Status, Assignment Type, Assignment Status, Personnel Action Status, Action Category and Assignment Effect. Action Source goes in the foundation too. Everything else uses Core's existing choices.

### Flows

Both flows are saved off and use Core's Dataverse connection reference, like the Adjudication foundation's.

- **Workforce - Fill In an Action's Current Position.** When a personnel action is created, it copies the employee's primary active assignment into the From columns: position, organization unit, pay grade, FTE, location and employment type. It also copies the action type's default legal authority.
- **Workforce - Apply a Processed Personnel Action.** When an action reaches Processed, it applies the action type's assignment effect on the effective date:
  - Starts Assignment: it creates an assignment to the To position, started by this action, and marks the position Filled.
  - Ends Assignment: it ends the employee's primary assignment, ended by this action, and marks the position Vacant.
  - Moves Assignment: it does both.
  - Changes Assignment: it updates the assignment's FTE.

  Corrections and cancellations are left to the specialist, since what they undo varies.

This is the handoff convention at work. Hiring, Separations and the rest create an action and never touch assignments or positions themselves, and Learning can watch for processed appointments to assign new-hire training.

### Roles

| Role | Access |
| --- | --- |
| Workforce - HR Specialist | Everything on positions, assignments and personnel actions across the business unit, and creating and changing action types and job classifications for the organization |
| Workforce - Supervisor | Reads positions and assignments across the business unit, and requests personnel actions: creates them and reads and changes the ones they own. Reads action types and job classifications. |

Core - User gives everyone read access to Core's reference data, as it does now.

## Splitting HR Administration

HR Administration's 21 tables go to the foundation, to two new domain modules, to Time, Travel & Expenses, or away. Each move is a port. The new modules' own library records, such as Positions' position request and desk audit or Personnel's incentives and within-grade increases, come later, each in its module's own crosswalk round.

| HR Administration table | Goes to | As |
| --- | --- | --- |
| Position, Position Assignment, Employment Action, Action Type, Job Classification | Workforce foundation | The tables above |
| Position Description | **Positions** (`workforce/positions`, new) | `appbase_PositionDescription`, with the library's draft-to-official status in place of its two status columns |
| Workplace Accommodation | **Personnel** (`workforce/personnel`, new) | `appbase_PersonnelAccommodationRequest`, the library's accommodation request |
| Telework Request | Personnel | `appbase_PersonnelTeleworkAgreement` |
| Leave Donation | Personnel | `appbase_PersonnelLeaveDonation` |
| Employment Milestone | Personnel | `appbase_PersonnelServiceMilestone`, for service anniversaries and the awards that go with them |
| Time Off Request, Time Off Entry, Overtime Entry | Time, Travel & Expenses | The library leaves ordinary leave and time out of Personnel, and Time, Travel & Expenses already has time entries |
| Disciplinary Action | Removed | Misconduct builds its disciplinary action from the library when it's split from Dispute Resolution |
| Employee Declaration | Removed | A general attestation record. Conflicts of interest go to Core under the alignment, and nothing else in the library needs it. |
| HR Request | Removed | A general request record that Workplace Accommodation, Telework Request and Time Off Request point to. Each one already records its own request, so their HR Request lookups are dropped as they move. |
| Governing Authority, Grade Rank, Pay Grade, Rank, Job Classification Series | Removed | One-column copies of Core's Legal Authority, Grade-Rank, Pay Grade and Job Series |

When everything has moved, HR Administration is removed from the repository and from APP BASE - DOMAINS.

The two new modules each get an app. Positions shows positions, assignments, job classifications and position descriptions. Personnel shows personnel actions, accommodation requests, telework agreements, leave donations and service milestones. Each module gets a role for its own tables, following the foundation's two.

**Hiring** changes in two ways:
- Its Workforce Request and Requisition get a Position lookup.
- When an offer is accepted, a new flow, "Hiring - Request the Appointment", creates a personnel action. The action is an appointment for the candidate's contact, from Hiring, to the requisition's position. Hiring also adds a Selection Decision lookup to the personnel action.

Hiring's own position title, series and grade columns stay for now, for requisitions without an established position. The cleanup pass can revisit them.

## Sample data

The sample data ports HR Administration's positions, assignments, actions, action types and classifications to the new tables. It adds a few nature of action codes, and the Hiring sample's accepted offer becomes an appointment action that has been processed, with its assignment.

## Breaking changes

Everything in HR Administration is removed or renamed, and the 25 legacy action types and their sample records move to new tables. Nothing is released or installed outside the dev environments, so there's nothing to upgrade.

## Decisions for the maintainer

1. Build the five foundation tables, columns and choices above.
2. Name the foundation tables by subject (`appbase_Position`, `appbase_PersonnelAction`, `appbase_JobClassification`) rather than with a "Workforce" prefix.
3. Add the two flows and the two roles.
4. Split HR Administration as the table shows. That means creating Positions and Personnel, moving time and overtime to Time, Travel & Expenses, removing the five stub tables and the three general records (Disciplinary Action, Employee Declaration and HR Request), and then removing HR Administration.
5. Add the Position lookup and the appointment flow to Hiring.
6. Leave salary columns open to anyone with access to the action. The alternative is column security on From Salary and To Salary, so only HR specialists see pay.
