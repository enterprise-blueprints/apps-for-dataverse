# Workforce Foundation: design notes

[Design conventions](../../docs/design-conventions.md) · [Proposal](../../docs/proposals/workforce-foundation.md) · [Domain alignment](../../docs/proposals/domain-alignment.md)

Notes for anyone implementing or extending this solution. The Workforce foundation holds the records that the human resources domain modules share: the position, who holds it, the personnel action that changes an employee's appointment, position or pay, and the adverse action that disciplines or removes an employee. It's a [foundation solution](../../docs/design-conventions.md#foundation-solutions), so it depends only on Core, and domain modules build on it:

- [Positions](../../workforce/positions/DESIGN.md) adds the description of each position's duties. Position requests, classification actions and desk audits come in its crosswalk round.
- [Personnel](../../workforce/personnel/DESIGN.md) processes personnel actions and adds accommodation requests, telework agreements, leave donations and service milestones.
- [Hiring](../../workforce/hiring) links requisitions to positions and requests the appointment when a candidate accepts an offer.
- [Misconduct](../../workforce/misconduct/DESIGN.md) links an adverse action to the corrective action decision it came from, and its grounds to the allegations.
- [EEO](../../workforce/eeo/DESIGN.md) requests the personnel action when relief changes an employee's position or pay.
- Performance will use the same adverse action when an employee's work doesn't improve. Retirement and Separations request personnel actions when they're built.

The foundation ships tables, forms, views, flows and security roles, but no app. Each domain module's app shows the foundation's tables next to its own.

## Tables

The tables are named by subject, so their names say what they are wherever they appear. Every table has `appbase_Name`, an owner and Dataverse's own status.

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_Position` | Position | A set of duties the agency has established for one person, whether or not someone holds it. Position Number is its alternate key. |
| `appbase_PositionAssignment` | Position Assignment | One person holding one position for a period, and the actions that started and ended it |
| `appbase_PersonnelAction` | Personnel Action | A change to an employee's appointment, position or pay, from the request to filing and reporting, with the from and to values |
| `appbase_PersonnelActionType` | Personnel Action Type | A kind of action, with its nature of action code, category and what it does to an assignment. Organization-owned reference data. |
| `appbase_AdverseAction` | Adverse Action | Discipline or a performance-based action proposed and decided against an employee, with the action's file. Moved from Misconduct, because Performance needs it too. |
| `appbase_AdverseActionGround` | Adverse Action Ground | One reason for the action, with the facts behind it and whether the deciding official sustained it |
| `appbase_AdverseActionMaterial` | Adverse Action Material | A document the action relies on, and when the employee was given it |
| `appbase_AdverseActionReply` | Adverse Action Reply | The employee's written or oral reply to a proposed action |
| `appbase_JobClassification` | Job Classification | A job class with its code and level, for agencies that classify by class rather than by series and grade. Organization-owned reference data. |

An appeal or grievance of an adverse action is Core's Decision Appeal. The foundation adds its Adverse Action and Result Reason, and an Adverse Action Appeal form that shows them.

### What their names show

A personnel action, and an adverse action's grounds, material and replies, number themselves. A position assignment shows its position's number and its start date. None shows the employee's name, because a name can be seen by people who can't open the record. Lists and lookups show the employee beside the number to anyone who can.

Positions use Core's reference data for the rest: Organization Unit, Job Series, Pay Grade, Grade-Rank, Personnel Type, Location, Clearance Level, Program and Legal Authority.

### Choices that show where a record is

| Table | Column | Values |
| --- | --- | --- |
| Position | Position Status | Proposed, Approved, Vacant, Filled, Frozen, Declined, Abolished |
| Position Assignment | Assignment Status | Pending Start, Active, Ended |
| Personnel Action | Action Status | Requested, Prepared, Returned, Approved, Processed, Cancelled |
| Adverse Action | Adverse Action Status | Proposed, Answered, Decided, Appealed, Withdrawn, Closed |

A processed action has been notified, filed and reported; its Notified On, Filed On and Reported On dates say when.

### Leave Type

Leave Type (Annual Leave, Sick Leave and the rest) is here because two domain modules share it: Personnel's leave donations and Time, Travel & Expenses' time off.

## People

Every person is a Contact. A position assignment's Employee and a personnel action's Employee are contacts. Requested By, Prepared By and Approved By on the action are users, since they record what staff did in the app.

## Handoffs

Domain modules never write assignments or positions. They create a personnel action with an Action Source, and add a lookup on the action to their own record, as Hiring's Selection Decision does. The foundation's flows do the rest:

- **Workforce - Fill In an Action's Current Position.** When an action is created without a From Position, it copies the employee's primary active assignment into the From columns, and the type's default legal authority when the action has none.
- **Workforce - Apply a Processed Personnel Action.** When an action becomes Processed, it applies its type's Assignment Effect on the effective date. Starts Assignment creates a primary assignment to the To Position and marks it Filled. Ends Assignment ends the primary assignment and marks its position Vacant. Moves Assignment does both. Changes Assignment updates the assignment's FTE. Starts Temporary Assignment adds a second assignment that isn't primary and leaves both positions' statuses alone, so the employee's own position doesn't look open. Ends Temporary Assignment ends it, or the one in From Position when there are several. Corrections and cancellations are left to the specialist.

- **Workforce - Request the Personnel Action for an Adverse Action.** When an adverse action is decided and has a personnel action type and an effective date, it requests the personnel action. A reprimand has no type, so it requests nothing.

All the foundation's flows are saved off. The maintainer picks a connection for Core's Dataverse connection reference and turns them on after import.

## Adverse actions

An adverse action is open to employee relations, and to the officials who propose, decide and concur in it.

- **Each action has a team.** Workforce - Keep an Adverse Action's Team makes an access team named after the action's number, shares the action with it, and keeps its members to the owner and the officials named on the action. An official gets in when their user account is linked to their contact. The grounds, material and replies follow the action.
- **Appeals are shared with the same team** by Workforce - Share an Appeal With Its Action's Team. An appeal is in Core, and it can't follow a record in a higher layer by itself. Without the flows, only an appeal's owner sees it.
- **To let someone else in,** share the action with them, and its appeals. Staff don't edit the teams, because the right to do that isn't limited to these teams.
- **Three rules run inside the save.** The action's number is always its name. The first Reply Due Date is kept when it's extended. The official who proposed an action can't decide it.
- **The links to an action are secured columns,** on Personnel Action and Decision Appeal. Add everyone who works adverse actions, and the account the flows run as unless it's a system administrator, to the **Workforce - Adverse Action Links** field security profile. Someone without it can't add an action at all, because its number is secured too.

## Security roles

| Role | Access |
| --- | --- |
| Workforce - HR Specialist | Everything on positions, assignments and personnel actions across the business unit; creates and changes action types and job classifications for the organization |
| Workforce - Employee Relations Specialist | Everything on adverse actions, grounds, material and replies across the business unit. Sees the appeals they own, and those of actions whose team they're on. |
| Workforce - Supervisor | Reads positions and assignments across the business unit; requests personnel actions, and reads and changes the ones they own; reads action types and job classifications |

Salary columns are open to anyone who can read the action. Column security on From Salary and To Salary is the alternative if only HR specialists should see pay.

## Later rounds

- Each HR domain module's crosswalk round adds its own records and lookups on the personnel action.
- An adverse action's Bargaining Unit, when Labor Relations adds the Bargaining Unit table.
- The Financial foundation's funding records, when Budget is built, for positions' funding.
