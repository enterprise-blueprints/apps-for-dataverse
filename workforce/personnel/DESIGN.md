# Personnel: design notes

[Design conventions](../../docs/design-conventions.md) · [Workforce foundation](../../foundation/workforce/DESIGN.md) · [Proposal](../../docs/proposals/workforce-foundation.md)

Personnel is where the HR office processes personnel actions and keeps the employee records that go with them. It's the library's Personnel domain. The personnel action is in the [Workforce foundation](../../foundation/workforce/DESIGN.md), because seven HR domains request actions; this module's app is where specialists prepare, approve and process them.

## Tables

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_PersonnelAccommodationRequest` | Accommodation Request | A request for a reasonable accommodation: the need, the documentation, the decision, the accommodation and whether it works |
| `appbase_PersonnelTeleworkAgreement` | Telework Agreement | An employee's telework request and agreement: the schedule, location, equipment, safety checklist and signatures |
| `appbase_PersonnelLeaveDonation` | Leave Donation | Leave one employee gives another under a leave transfer program, with both balances before and after |
| `appbase_PersonnelServiceMilestone` | Service Milestone | A date in an employee's service, such as the end of probation or a service anniversary, and its recognition |

Each person in these records is a Contact: the employee, the supervisor, the donor and the recipient. Approved By and Recorded By are users, since they record what staff did in the app. Leave donations use the foundation's Leave Type, which Time, Travel & Expenses' time off shares.

Accommodation requests hold medical information. The HR Specialist role sees them across the business unit; a role for a reasonable accommodation coordinator, and column security on the medical columns, are candidates for the crosswalk round.

## App and role

The Personnel app shows personnel actions, assignments, accommodation requests, telework agreements, leave donations, service milestones and action types, with Core's Action Items.

| Role | Access |
| --- | --- |
| Personnel - HR Specialist | Everything on the four tables across the business unit. Pair it with Workforce - HR Specialist for personnel actions. |

## Later rounds

The library's incentive awards, within-grade increases and the personnel record come in later rounds, which the [crosswalk](../../docs/crosswalks/personnel.md) sets out, each requesting personnel actions through the foundation.
