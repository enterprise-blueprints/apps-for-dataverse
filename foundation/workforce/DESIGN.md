# Workforce Foundation: design notes

[Design conventions](../../docs/design-conventions.md) · [Proposal](../../docs/proposals/workforce-foundation.md) · [Domain alignment](../../docs/proposals/domain-alignment.md)

Notes for anyone implementing or extending this solution. The Workforce foundation holds the records that the human resources domain modules share: the position, who holds it, and the personnel action that changes an employee's appointment, position or pay. It's a [foundation solution](../../docs/design-conventions.md#foundation-solutions), so it depends only on Core, and domain modules build on it:

- [Positions](../../workforce/positions/DESIGN.md) adds the description of each position's duties. Position requests, classification actions and desk audits come in its crosswalk round.
- [Personnel](../../workforce/personnel/DESIGN.md) processes personnel actions and adds accommodation requests, telework agreements, leave donations and service milestones.
- [Hiring](../../workforce/hiring) links requisitions to positions and requests the appointment when a candidate accepts an offer.
- [Misconduct](../../workforce/misconduct/DESIGN.md) requests the personnel action when a disciplinary action is decided.
- [EEO](../../workforce/eeo/DESIGN.md) requests the personnel action when relief changes an employee's position or pay.
- Performance, Retirement and Separations request actions the same way when they're built.

The foundation ships tables, forms, views, flows and security roles, but no app. Each domain module's app shows the foundation's tables next to its own.

## Tables

The tables are named by subject, so their names say what they are wherever they appear. Every table has `appbase_Name`, an owner and Dataverse's own status.

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_Position` | Position | A set of duties the agency has established for one person, whether or not someone holds it. Position Number is its alternate key. |
| `appbase_PositionAssignment` | Position Assignment | One person holding one position for a period, and the actions that started and ended it |
| `appbase_PersonnelAction` | Personnel Action | A change to an employee's appointment, position or pay, from the request to filing and reporting, with the from and to values |
| `appbase_PersonnelActionType` | Personnel Action Type | A kind of action, with its nature of action code, category and what it does to an assignment. Organization-owned reference data. |
| `appbase_JobClassification` | Job Classification | A job class with its code and level, for agencies that classify by class rather than by series and grade. Organization-owned reference data. |

Positions use Core's reference data for the rest: Organization Unit, Job Series, Pay Grade, Grade-Rank, Personnel Type, Location, Clearance Level, Program and Legal Authority.

### Choices that show where a record is

| Table | Column | Values |
| --- | --- | --- |
| Position | Position Status | Proposed, Approved, Vacant, Filled, Frozen, Declined, Abolished |
| Position Assignment | Assignment Status | Pending Start, Active, Ended |
| Personnel Action | Action Status | Requested, Prepared, Returned, Approved, Processed, Cancelled |

A processed action has been notified, filed and reported; its Notified On, Filed On and Reported On dates say when.

### Leave Type

Leave Type (Annual Leave, Sick Leave and the rest) is here because two domain modules share it: Personnel's leave donations and Time, Travel & Expenses' time off.

## People

Every person is a Contact. A position assignment's Employee and a personnel action's Employee are contacts. Requested By, Prepared By and Approved By on the action are users, since they record what staff did in the app.

## Handoffs

Domain modules never write assignments or positions. They create a personnel action with an Action Source, and add a lookup on the action to their own record, as Hiring's Selection Decision does. The foundation's flows do the rest:

- **Workforce - Fill In an Action's Current Position.** When an action is created without a From Position, it copies the employee's primary active assignment into the From columns, and the type's default legal authority when the action has none.
- **Workforce - Apply a Processed Personnel Action.** When an action becomes Processed, it applies its type's Assignment Effect on the effective date. Starts Assignment creates a primary assignment to the To Position and marks it Filled. Ends Assignment ends the primary assignment and marks its position Vacant. Moves Assignment does both. Changes Assignment updates the assignment's FTE. Corrections and cancellations are left to the specialist.

Both flows are saved off. The maintainer picks a connection for Core's Dataverse connection reference and turns them on after import.

## Security roles

| Role | Access |
| --- | --- |
| Workforce - HR Specialist | Everything on positions, assignments and personnel actions across the business unit; creates and changes action types and job classifications for the organization |
| Workforce - Supervisor | Reads positions and assignments across the business unit; requests personnel actions, and reads and changes the ones they own; reads action types and job classifications |

Salary columns are open to anyone who can read the action. Column security on From Salary and To Salary is the alternative if only HR specialists should see pay.

## Later rounds

- Each HR domain module's crosswalk round adds its own records and lookups on the personnel action.
- The Financial foundation's funding records, when Budget is built, for positions' funding.
