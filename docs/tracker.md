# Tracker

[Goal, approach and progress](overview.md) · [Handoff](handoff.md) · [Build order](proposals/patterns-and-build-order.md#a-build-order) · [Full list of domains](domain-list.md)

Every domain and app, and how far each one has got. `.scripts/tracker.py` writes this page from [tracker.csv](tracker.csv), so edit that file and run the script.

## The plan

**Approved by the maintainer January 2, 2027.** The library comes first, then the apps in layers. The [build order](proposals/patterns-and-build-order.md#the-six-phases) says why, and [the handoff](handoff.md#what-to-do-next) says what to do next.

| Phase | Where | What | Done |
| --- | --- | --- | --- |
| 1 | Library | Match the published domains to the [column review](proposals/column-review.md) and settle open items | 29 of 29 matched. The records and links the apps had are added. Questions and tests are left. |
| 2 | Library | Write the designed domains, test them, and update their app columns | 29 of 57 written, 28 to go |
| 3 | Apps | Build Fees and Debts and Public Records all the way through, to test the shared patterns | 0 of 2 |
| 4 | Apps | Structure: tables, columns, forms, views, numbers, names, ownership and basic roles | 0 of 76, and 14 started |
| 5 | Apps | Functionality: flows, server rules, deadlines and detailed access | 0 of 76, and 10 started |
| 6 | Apps | Finish: sample data, screen checks and releases | 0 of 76, and 3 started |

21 more domains are sketched and wait until later.

## How to read it

- **Written, Tested and Matched** are about the library. Tested means compared with real requests for software. Matched means its records follow the column review.
- **Design** is done once the maintainer has approved the design and its columns.
- **Structure, Function and Released** are about the app, as the phases above describe them. They measure it against the approved design, so an older release doesn't count.
- **Started** means part of it is there. **Older module** means there's one from before the designs, to rework or split. A dash means not started.
- **Step** is its place in the build order.

## Domains

### Workforce

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Position management and classification | Done | Done | Done | Positions | Done | Started | – | – | 3 |
| Hiring | Done | Done | Done | Hiring | Done | Older module | Started | – | 3 |
| Personnel vetting | Done | Done | Done | Personnel Vetting (from Personnel Security) | Done | Older module | – | – | 3 |
| Personnel administration | Done | Done | Done | Personnel | Done | Started | – | – | 7 |
| Learning and development | Done | Done | Done | Learning | Done | Older module | – | – | 7 |
| Performance management | Done | Done | Done | Performance | Done | – | – | – | 7 |
| Separations and reductions in force | Done | Done | Done | Separations | Done | – | – | – | 7 |
| Retirement | Done | Done | Done | Retirement | Done | – | – | – | 7 |
| Labor relations and grievances | Done | – | Done | Labor Relations | Done | – | – | – | 7 |
| EEO complaints | Done | Done | Done | EEO | Done | Started | Started | – | 1 |
| Workplace misconduct and discipline | Done | Done | Done | Misconduct | Done | Started | Started | – | 1 |
| Time and attendance | – |  |  | Time and Attendance (from Time, Travel & Expenses) | Done | Older module | – | – | 7 |
| Workplace safety and workers' compensation | – |  |  | Workplace Safety | Done | – | – | – | 16 |
| Benefits enrollment | – |  |  | Benefits Enrollment (from HR Benefits) | Done | Older module | – | – | 20 |

### Financial

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Budget formulation and execution | Done | Done | Done | Budget (from Financial Management) | Done | Older module | – | – | 5 |
| Acquisition | Done | Done | Done | Acquisition (from Financial Management) | Done | Older module | – | – | 5 |
| Contract administration | Done | Done | Done | Contract Administration (from Financial Management) | Done | Older module | – | – | 5 |
| Grants management | Done | Done | Done | Grants | Done | – | – | – | 5 |
| Grants received | – |  |  | Grants Received | Done | – | – | – | 5 |
| Interagency agreements | – |  |  | Interagency Agreements | Done | – | – | – | 5 |
| Travel and expenses | – |  |  | Travel and Expenses (from Time, Travel & Expenses) | Done | Older module | – | – | 7 |
| Risk and insurance | – |  |  | Risk and Insurance | Done | – | – | – | 21 |
| Loans and business incentives | – |  |  | Planned | Sketch | – | – | – |  |

### Oversight

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Inspector General investigations | Done | Done | Done | Investigations | Done | Started | Started | Started | 4 |
| Audits, inspections and evaluations | Done | Done | Done | Audits | Done | – | – | – | 4 |
| Ethics and financial disclosure | Done | Done | Done | Ethics | Done | – | – | – | 4 |
| Internal controls, risk and audit response | – |  |  | Internal Controls | Done | – | – | – | 12 |
| Privacy program | – |  |  | Planned | Sketch | – | – | – |  |
| Campaign finance and lobbying disclosure | – |  |  | Planned | Sketch | – | – | – |  |

### Adjudication

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Appeals | Done | Done | Done | Appeals | Done | Started | Started | – | 1 |
| Court case management | Done | Done | Done | Court Case Management | Done | Started | Started | – | 1 |
| Criminal case processing | – |  |  | Planned | Sketch | – | – | – |  |
| Jury management | – |  |  | Planned | Sketch | – | – | – |  |
| Court financials | – |  |  | Planned | Sketch | – | – | – |  |
| Prosecution and public defense | – |  |  | Library only | Sketch |  |  |  |  |

### Public services

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Contact center | Done | Done | Done | Contact Center | Done | Older module | – | – | 8 |
| Public benefits | Done | Done | Done | Public Benefits (replaces Programs and Services) | Done | – | – | – | 8 |
| Public records requests | Done | Done | Done | Public Records | Done | – | – | – | 2 |
| Civil rights complaints and compliance | Done | Done | Done | Civil Rights | Done | – | – | – | 8 |
| Recreation programs and reservations | – |  |  | Recreation | Done | – | – | – | 22 |
| Community service requests (311) | – |  |  | Planned | Sketch | – | – | – |  |
| Volunteer programs | – |  |  | Planned | Sketch | – | – | – |  |
| Vital records | – |  |  | Library only | Sketch |  |  |  |  |

### Regulatory

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Professional and business licensing | Done | Done | Done | Licensing | Done | – | – | – | 6 |
| Permits and plan review | Done | Done | Done | Permits | Done | – | – | – | 6 |
| Inspections and enforcement | Done | Done | Done | Inspections | Done | – | – | – | 6 |
| Rulemaking and public comment | – |  |  | Rulemaking | Done | – | – | – | 6 |
| Planning and zoning | – |  |  | Planning and Zoning | Done | – | – | – | 6 |
| Consumer complaints and protection | – |  |  | Planned | Sketch | – | – | – |  |
| Human rights commissions | – |  |  | Undecided | Sketch | – | – | – |  |
| Environmental and historic review | – |  |  | Planned | Sketch | – | – | – |  |

### Administration and governance

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Executive correspondence and tasking | Done | – | Done | Correspondence and Tasking (from Executive Coordination) | Done | Older module | – | – | 9 |
| Legal matters | Done | Done | Done | Legal Matters | Done | – | – | – | 9 |
| Boards, commissions and public meetings | – |  |  | Boards and Commissions (from Member Organizations) | Done | Older module | – | – | 6 |
| Policy and directives | – |  |  | Policy and Directives | Done | – | – | – | 15 |
| Strategic planning and performance reporting | – |  |  | Strategic Planning | Done | – | – | – | 14 |
| System authorization and security compliance | – |  |  | System Authorization (from IT Service Management) | Done | Older module | – | – | 13 |
| IT services | – |  |  | IT Services (from IT Service Management) | Done | Older module | – | – | 17 |
| Projects and portfolios | – |  |  | Projects and Portfolios (from Project Tracking) | Done | Older module | – | – | 19 |
| Legislative affairs | – |  |  | Planned | Sketch | – | – | – |  |

### Property and infrastructure

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Agency property | – |  |  | Asset Management | Done | Older module | – | – | 10 |
| Real property and space | – |  |  | Real Property | Done | – | – | – | 10 |
| Facilities maintenance | – |  |  | Facilities Maintenance | Done | – | – | – | 10 |
| Capital projects | – |  |  | Capital Projects | Done | – | – | – | 10 |
| Fleet | – |  |  | Fleet | Done | – | – | – | 10 |
| Supplies and stockrooms | – |  |  | Planned | Sketch | – | – | – |  |
| Public land and resource leases | – |  |  | Planned | Sketch | – | – | – |  |

### Safety and emergency management

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Emergency management and continuity | – |  |  | Emergency Management | Done | – | – | – | 11 |
| Disaster assistance and recovery | – |  |  | Disaster Recovery | Done | – | – | – | 11 |
| Victim services and compensation | – |  |  | Planned | Sketch | – | – | – |  |
| Facility security and visitors | – |  |  | Planned | Sketch | – | – | – |  |
| Community supervision | – |  |  | Library only | Sketch |  |  |  |  |

### Human services and health

| Domain | Written | Tested | Matched | App | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Service coordination | – |  |  | Service Coordination | Done | – | – | – | 18 |
| Adult protective services | – |  |  | Adult Protective Services | Done | – | – | – | 18 |
| Employment services and vocational rehabilitation | – |  |  | Employment Services | Done | – | – | – | 18 |
| Housing and homelessness services | – |  |  | Housing | Done | – | – | – | 18 |
| Child welfare | – |  |  | Library only | Sketch |  |  |  |  |
| Public health investigations | – |  |  | Library only | Sketch |  |  |  |  |

## Shared layers

These hold what several modules use, so the library has no domain for them.

| Solution | Layer | Design | Structure | Function | Released | Step |
| --- | --- | --- | --- | --- | --- | --- |
| Core | Core | Done | Started | – | Started | 1 |
| Process Automation | Shared features | Done | Started | – | – |  |
| Knowledge Management | Shared features | Done | Started | Started | Started |  |
| Records Management | Shared features | Done | Started | Started | – | 9 |
| Shift Scheduling | Shared features | Done | Started | – | – |  |
| Fees and Debts | Shared features | Done | – | – | – | 2 |
| Notice and Comment | Shared features | Done | – | – | – | 6 |
| Adjudication foundation | Foundations | Done | Started | Started | – | 1 |
| Workforce foundation | Foundations | Done | Started | Started | – | 1 |
| Oversight foundation | Foundations | Done | – | – | – | 4 |
| Financial foundation | Foundations | Done | – | – | – | 5 |
| Regulatory foundation | Foundations | Done | – | – | – | 6 |
| Property foundation | Foundations | Done | – | – | – | 10 |
| Technology foundation | Foundations | Done | – | – | – | 13 |
| Human Services foundation | Foundations | Done | – | – | – | 18 |

## Everyday apps

General apps for any department, which [stay out of the library](handoff-extra-apps.md). Gamification stays as it is for now.

| App | Design | Structure | Function | Released |
| --- | --- | --- | --- | --- |
| Request Tracker | Done | Older module | – | – |
| Partner Relationships | Done | – | – | – |
| Communications | Done | – | – | – |
| Event Management | Done | Older module | – | – |

## What's in the repository today

Read from each solution's source and releases. Tables are the solution's own.

| Solution | Layer | Tables | Flows | Security roles | Last release |
| --- | --- | --- | --- | --- | --- |
| Core | Core | 41 | – | Yes | 1.5.0.0 |
| Knowledge Management | Features | 4 | 1 | – | 1.8.0.25 |
| Process Automation | Features | 7 | – | – | Never |
| Records Management | Features | 7 | 6 | Yes | Never |
| Shift Scheduling | Features | 11 | – | – | Never |
| Adjudication Foundation | Foundation | 24 | 6 | Yes | Never |
| Workforce Foundation | Foundation | 10 | 5 | Yes | Never |
| Appeals | Domain | 8 | 1 | Yes | 1.3.1.0 |
| Asset Management | Domain | 17 | – | – | 1.2.1.0 |
| Contact Center | Domain | 5 | – | – | 1.1.1.0 |
| Court Case Management | Domain | 13 | 9 | Yes | Never |
| EEO | Domain | 16 | 5 | Yes | Never |
| Event Management | Domain | 9 | – | – | 1.2.1.0 |
| Executive Coordination | Domain | 9 | – | – | 1.2.1.0 |
| Financial Management | Domain | 16 | – | – | 1.2.1.0 |
| Gamification | Domain | 6 | – | – | 1.2.1.0 |
| HR Benefits | Domain | 17 | – | – | 1.2.1.0 |
| Hiring | Domain | 14 | 1 | – | 1.2.1.0 |
| IT Service Management | Domain | 18 | – | – | 1.2.1.0 |
| Investigations | Domain | 48 | 2 | Yes | 3.0.0.0 |
| Learning | Domain | 21 | – | – | 1.2.1.0 |
| Member Organizations | Domain | 13 | – | – | 1.1.1.0 |
| Misconduct | Domain | 14 | 5 | Yes | Never |
| Operational Excellence | Domain | 11 | – | – | 1.2.1.0 |
| Personnel | Domain | 4 | – | Yes | Never |
| Personnel Security | Domain | 7 | – | – | 1.2.1.0 |
| Positions | Domain | 1 | – | Yes | Never |
| Programs and Services | Domain | 10 | – | – | 1.2.1.0 |
| Project Tracking | Domain | 10 | – | – | 1.2.1.0 |
| Request Tracker | Domain | 2 | – | – | 1.2.1.0 |
| Time Travel Expenses | Domain | 13 | – | – | 1.2.1.0 |
