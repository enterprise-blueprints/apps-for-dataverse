# Public sector domains: the full list

[Backlog](backlog.md) · [Patterns across domains](patterns.md) · [Domain alignment](proposals/domain-alignment.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

**Approved by the maintainer December 29, 2026.** Supplies and stockrooms joined the list on December 30, and Claims against the government folded into Legal matters. This is one list for both projects: the library and these modules. It's a backlog, not a commitment: nothing gets designed or built because it's on the list. The library's backlog has the same domains under "Domains to add". Change both when a domain is added, dropped or renamed.

The levels, priorities and suggested homes are judgments, not findings, and can change. None of the new domains has been researched or tested against a procurement yet.

**In short:** 21 domains we have and 54 to add, for 75 in all. Of the 54, 11 are priority 1, 23 are priority 2 and 20 are priority 3. Five of the 54 would be in the library only. *Changed December 30, 2026:* the library's Personnel vetting, Ethics, Permits and Inspections domains are written, so it has 25, and 50 are left to add. *Changed January 1, 2027:* Volunteer programs joined the list, so 55 to add in all, with 21 at priority 3. Later that day, Risk and insurance joined at priority 2, and Recreation programs moved up to 2. That makes 56 to add: 11 at priority 1, 25 at priority 2 and 20 at priority 3. *Changed January 2, 2027:* Human rights commissions joined at priority 3, so 57 to add, with 21 at priority 3.

## How to read it

**A domain is an area of work with its own people, records and rules.** That's the library's own test: a variation becomes a domain when its work, people or records differ enough. Work that fails the test is listed under [Part of another domain](#part-of-another-domain).

| Column | What it means |
| --- | --- |
| Level | Who does the work: federal, state, local (counties, cities, districts), or all three. |
| Home | **Both** means a library domain and a module. **Library** means describe the work, but don't plan an app, because agencies usually buy a specialized system for it. |
| Priority | **1** is next in line: several levels of government do it, it's mostly cases, requests and approvals, and it fills a clear gap or gives an existing module a domain. **2** is worth having. **3** is on the list so it isn't forgotten. |

## Domains we have

All 21 are in the library. "Module" says where the app stands.

| Area | Domain | Level | Module |
| --- | --- | --- | --- |
| Workforce | Position management and classification | All | Positions |
| | Hiring | All | Hiring |
| | Personnel administration | All | Personnel |
| | Learning and development | All | Learning |
| | Performance management | All | None yet |
| | Separations and reductions in force | All | None yet |
| | Retirement | All, but written for federal | None yet |
| | EEO complaints | All, but written for federal | EEO |
| | Workplace misconduct and discipline | All | Misconduct |
| Financial | Budget formulation and execution | All | Financial Management, to be split |
| | Acquisition | All | Financial Management, to be split |
| | Contract administration | All | Financial Management, to be split |
| | Grants management (awarding them) | All | None yet |
| Oversight | Inspector General investigations | All | Investigations |
| | Audits, inspections and evaluations | All | None yet |
| Adjudication | Appeals | All | Appeals |
| | Court case management | State, local | Court Case Management |
| Public services | Contact center | All | Contact Center |
| | Public benefits | All | Programs and Services, to be replaced |
| | Public records requests | All | None yet |
| | Civil rights complaints and compliance | Federal, state | None yet |

## Domains to add

The ones that weren't designed by December 30, 2026 are [sketched and compared](proposals/remaining-domains.md), with an approved order for designing them.

### Regulatory (new area)

The biggest gap. Neither project covers how government licenses, permits, inspects and enforces, and all levels do it.

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Professional and business licensing | A person or business applies, proves they qualify, and is licensed, renewed, disciplined or refused | State, local | Core's credential types and assignments, which record a license someone holds but not the application or discipline | Both | 1 |
| Permits and plan review | Someone asks to build, operate or use something at a place; reviewers check plans and set conditions | All | Nothing | Both | 1 |
| Inspections and compliance enforcement | Inspectors check a regulated site, cite violations, follow the corrections and set penalties | All | Core's compliance requirements. Operational Excellence has inspections, but of the agency's own work, with no regulated party, violation or penalty. | Both | 1 |
| Rulemaking and public comment | An agency proposes a rule, takes comments, answers them and publishes the final rule | Federal, state | Core's legal authorities and amendments | Both | 2 |
| Consumer complaints and protection | The public complains about a business; the agency mediates, refers or investigates | All | Civil rights has a similar shape | Both | 2 |
| Human rights commissions | People complain that an employer, a landlord or a business discriminated; the commission mediates, investigates, holds a hearing and shares cases with the EEOC and HUD | State, local | Civil rights and EEO have a similar shape | Undecided | 3 |
| Planning and zoning | Zoning changes, variances and land use cases go through staff review and a public hearing | Local | Nothing | Both | 2 |
| Environmental and historic review | An agency studies a project's effects before approving it, with public input | Federal, state | Nothing | Both | 3 |

### Administration and governance

Most of these give an existing module a domain, so the app side has a head start.

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Executive correspondence and tasking | Letters and assignments to leaders are logged, assigned, drafted, cleared and answered on time | All | Executive Coordination, which has the tasking but no correspondence | Both | 1 |
| Boards, commissions and public meetings | Members are appointed and serve terms; meetings are noticed, held, voted on and recorded | All | Member Organizations | Both | 1 |
| Legal matters | The agency's lawyers handle advice requests, lawsuits, subpoenas and settlements | All | Nothing | Both | 1 |
| Policy and directives | Internal policies are drafted, cleared, issued, reviewed on schedule and retired | All | Core's legal authorities | Both | 2 |
| Strategic planning and performance reporting | Goals, measures and progress reviews, reported to leaders and the public | All | Core's organization initiatives | Both | 2 |
| System authorization and security compliance | Each system is assessed, authorized, monitored and has its weaknesses fixed | All | IT Service Management's accreditations and POA&Ms | Both | 2 |
| Legislative affairs | Tracking bills, preparing testimony and answering legislators' requests | All | Nothing | Both | 3 |
| IT services | Requests, access, the service catalog and the technology inventory | All | IT Service Management | Both | 3 |
| Projects and portfolios | Choosing, planning and tracking an agency's projects | All | Project Tracking | Both | 3 |

### Workforce

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Labor relations and grievances | Bargaining, contracts, grievances, arbitration and unfair labor practice charges | All | Nothing since Dispute Resolution was removed | Both | 1 |
| Personnel vetting | Background investigations, eligibility decisions, continuous vetting and reportable events | All | Personnel Security | Both | 1 |
| Benefits enrollment | Plans, open season, life events, enrollments and beneficiaries | All | HR Benefits | Both | 2 |
| Time and attendance | Schedules, hours, leave and overtime, approved and sent to payroll | All | Time, Travel & Expenses | Both | 2 |
| Workplace safety and workers' compensation | Hazards, injuries to the agency's own staff, claims and return to work | All | Nothing | Both | 2 |

### Oversight

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Ethics and financial disclosure | Yearly disclosure reports, reviews, advice, outside work requests, gifts and recusals | All | Core's conflict declaration | Both | 1 |
| Internal controls, risk and audit response | The agency's side of an audit: its risks, control tests, corrective actions and answers to auditors | All | Operational Excellence's findings and recommendations, and Core's risk items and compliance requirements | Both | 2 |
| Privacy program | Privacy assessments, notices, and breaches from report to notification | All | Core's personal information and privacy consent records | Both | 3 |
| Campaign finance and lobbying disclosure | Candidates and lobbyists register and file reports; staff review, publish and fine | All | Nothing | Both | 3 |

### Financial

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Grants received | The other side of Grants: finding, applying for, spending and reporting on another government's money | State, local | Financial Management's funding sources | Both | 2 |
| Travel and expenses | Trip requests, approvals, expense reports and reimbursement | All | Time, Travel & Expenses | Both | 2 |
| Interagency agreements | One agency does work or buys for another: terms, funding, billing and closeout | All | Core's Agreement | Both | 2 |
| Risk and insurance | The agency's own insurance: policies, insured property, what each loss cost, telling insurers, getting money back, and checking others' proof of insurance. *Added January 1, 2027,* with an approved [design](proposals/risk-and-insurance.md). | All, but written for state and local | Nothing | Both | 2 |
| Loans and business incentives | Applications, underwriting or eligibility, terms, compliance and default, for loans, guarantees and tax incentives | All | Would draw on Grants | Both | 3 |

### Property and infrastructure (new area)

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Agency property | Equipment is received, assigned, inventoried, moved, lost, and disposed of | All | Asset Management | Both | 1 |
| Real property and space | Buildings, land, leases, space requests and disposal | All | Core's locations | Both | 2 |
| Facilities maintenance | Maintenance requests, work orders and preventive work | All | Asset Management's service records | Both | 2 |
| Capital projects | Public works from plan and funding through construction, changes and acceptance | All | Project Tracking | Both | 2 |
| Fleet | Vehicles, assignments, use, maintenance and replacement | All | Asset Management | Both | 3 |
| Supplies and stockrooms | Things counted by quantity: stock levels, reorder points, parts issued to a job, and counts | All | Nothing | Both | 3 |
| Public land and resource leases | Grazing, timber, mineral, farm and concession leases on public land: applications, bids, terms, payments and checks | Federal, state | Would draw on Real property | Both | 3 |

### Safety and emergency management (new area)

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Emergency management and continuity | Plans, exercises, activations, resource requests, after action reviews and continuity of operations | All | Operational Excellence, and Core's after action reports | Both | 1 |
| Disaster assistance and recovery | Damage assessment, aid to people and governments, and repayment of costs | All | Would draw on Public benefits and Grants | Both | 2 |
| Victim services and compensation | Crime victims' rights, notices, services and claims for losses | State, local | Would draw on Public benefits | Both | 2 |
| Facility security and visitors | Badges, visitors, guard posts and security incidents | All | Personnel Security's access credentials | Both | 3 |
| Community supervision | Probation and parole: conditions, check-ins, violations and discharge | State, local | Nothing | Library | 3 |

### Human services and health (new area)

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Service coordination | A person is assessed, gets a service plan, is referred to providers and is followed up | State, local | Programs and Services' participation tables | Both | 2 |
| Adult protective services | Reports of abuse or neglect of older or vulnerable adults, investigation and protective services | State, local | Investigations has a similar shape | Both | 2 |
| Employment services and vocational rehabilitation | Job seekers get an assessment, an employment plan, training and placement | State, local | Learning, in part | Both | 2 |
| Housing and homelessness services | Outreach, waiting lists, placements, inspections and stays | State, local | Public benefits covers the eligibility decision | Both | 3 |
| Child welfare | Reports, investigations, family plans, foster care and adoption | State, local | Nothing | Library | 3 |
| Public health investigations | Disease reports, contact tracing and outbreaks | State, local, federal | Nothing | Library | 3 |

### Adjudication

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Criminal case processing | Charges, arraignment, bail, pleas, trial and sentence, from the court's side | State, local | Adjudication foundation. Already planned. | Both | 2 |
| Jury management | Summoning, excusing, seating and paying jurors | State, local | Adjudication foundation. Already planned. | Both | 3 |
| Court financials | Fines, fees, restitution, payment plans and money held for others | State, local | Adjudication foundation. Already planned. | Both | 3 |
| Prosecution and public defense | The two sides' own files: charging, disclosure, assignment and caseload | State, local | Legal matters, once it exists | Library | 3 |

### Public services

| Domain | What it covers | Level | Starts from | Home | Priority |
| --- | --- | --- | --- | --- | --- |
| Community service requests (311) | A resident reports a pothole or missed pickup; a crew fixes it and the resident hears back | Local | Contact Center, for the contact | Both | 2 |
| Recreation programs and reservations | Classes, camps, facility bookings, fees and waiting lists. *Moved up from priority 3 on January 1, 2027,* after looking at [what agencies are buying](proposals/what-agencies-are-buying.md#booking-places). Its [design](proposals/recreation.md) is approved. | Local, state | Event Management | Both | 2 |
| Volunteer programs | Volunteers and unpaid interns apply, are checked, are placed and log hours. *Added January 1, 2027,* with a [first sketch](proposals/everyday-apps.md#volunteers-and-interns). | All | Nothing | Both | 3 |
| Vital records | Birth, death and marriage records, corrections and certified copies | State, local | Nothing | Library | 3 |

## Part of another domain

These came up in the outside lists, but they fit inside a domain or a shared feature.

| Work | Where it goes |
| --- | --- |
| Civil service exams and eligible lists | Hiring, as its state and local variation |
| Onboarding; workforce planning | Hiring; Positions, with skills in the Workforce foundation. The [workforce planning design](proposals/workforce-planning.md) is approved. |
| Unemployment insurance, food assistance, Medicaid eligibility, veterans' benefits, student aid | Public benefits, as variations |
| Administrative hearings, such as license or tax appeals | Appeals |
| Claims against the government | Legal matters, which already has a [claim and a settlement](proposals/correspondence-and-legal-matters.md#legal-matters) |
| Bid protests; vendor performance and closeout | Acquisition; Contract administration |
| Code enforcement, environmental cleanup orders, and food, farm, fire and workplace safety inspections | Inspections and compliance enforcement, as variations |
| Child care, health facility, alcohol, cannabis, gaming, hunting and fishing licenses | Professional and business licensing, as variations |
| Permits for events on public property | Permits and plan review, as a [variation](proposals/regulatory.md#a-variation-event-permits) |
| Complaints about police conduct | Investigations and Misconduct, as a variation |
| Language access; answering the public | Contact center |
| Press questions and publishing | Communications, an [everyday app](proposals/everyday-apps.md#communications) |
| Records management; debts and fees; conflicts of interest; public releases | Shared features and Core, as [already decided](proposals/domain-alignment.md#3-shared-patterns) |
| Events; shift schedules; knowledge articles; process automation | Tools that several domains use, not domains |
| Lost and found | A kind of request in Request Tracker, an [everyday app](proposals/everyday-apps.md#requests) |
| AI governance | On hold, with AI Assistance |

## Left out

Governments do all of this, but it runs mostly on specialized systems, machinery or clinical and classroom work, not on cases and approvals. Domains above can still connect to it.

| Area | What we'd still cover around it |
| --- | --- |
| Accounting, treasury, public debt and payroll | Budget, Acquisition and Time and attendance send to them |
| Tax administration and property assessment | Tax appeals, in Appeals |
| Voter registration and running elections. Voting systems are [tested and certified](https://www.eac.gov/voting-equipment/system-certification-process) to national guidelines, and many states rely on that program. | Campaign finance and lobbying disclosure |
| Police records and dispatch, fire and ambulance response | Emergency management, and Misconduct |
| Prisons and jails | Community supervision, in the library |
| Schools, colleges and libraries | Grants, Hiring and Civil rights serve them as they do any agency |
| Police officers' paid work for private clients | Nothing planned. *Added January 1, 2027.* |
| Hospitals, clinics and paying Medicaid claims | Licensing and Inspections, for the facilities |
| Water, power, waste, transit, roads, airports and ports | Permits, Facilities maintenance and Capital projects |
| Driver's licenses and vehicle registration | Appeals of a suspension |
| Child support enforcement; land and deed records | Nothing planned |
| Research, statistics, patents and weather | Grants, for research funding |
| Defense operations, intelligence, diplomacy, immigration, space and the mail | Their back offices use the same domains as everyone else |

Child welfare is in the list as a library domain only, partly because [federal rules](https://www.law.cornell.edu/cfr/text/45/1355.52) set what a state's comprehensive child welfare system has to do.

## How the apps line up today

Checked December 29, 2026 against the tables in all 24 domain modules, plus Core, the foundations and the Shared features. For the 21 domains we have, the fit comes from the [backlog](backlog.md#domains). For the new ones it's a judgment from table and column names, since there's no library domain to compare with yet.

| Fit | Domains we have | Domains to add |
| --- | --- | --- |
| **Strong:** most of the main records have a table | **6:** Investigations, Appeals, Court case management, EEO complaints, Misconduct, Contract administration | **9:** Agency property; Boards, commissions and public meetings; Personnel vetting; Benefits enrollment; Time and attendance; Travel and expenses; System authorization; IT services; Projects and portfolios |
| **Partial:** some do | **7:** Positions, Hiring, Personnel, Learning, Budget, Acquisition, Audits | **9:** Executive correspondence and tasking, Emergency management, Internal controls, Service coordination, Facilities maintenance, Fleet, Capital projects, Criminal case processing, Recreation programs |
| **Thin:** a table or two to start from | **5:** Contact center, Public benefits, Civil rights, Retirement, Separations | **15:** Professional and business licensing, Inspections, Ethics, Rulemaking, Policy and directives, Strategic planning, Privacy, Grants received, Interagency agreements, Real property, Employment services, Community service requests, Facility security, Jury management, Court financials |
| **None** | **3:** Performance, Public records, Grants | **21:** the rest, including Permits and plan review, Legal matters, and Labor relations and grievances |

**Of the 11 priority 1 domains,** three are strong (Agency property, Boards and Personnel vetting), two are partial (Executive correspondence and Emergency management), three are thin (Licensing, Inspections and Ethics) and three have nothing (Permits, Legal matters and Labor relations).

**From the other side,** 12 of the 24 modules serve a domain we have, 9 would serve one of the new ones, and 3 serve none. The 9 have tables and an app, but no flows and no security roles, so a strong fit means the records are there, not that the app is finished.

### Modules without a domain today

| Module | Suggested domain |
| --- | --- |
| Asset Management | Agency property, and later Fleet and Facilities maintenance |
| Executive Coordination | Executive correspondence and tasking |
| Member Organizations | Boards, commissions and public meetings |
| Personnel Security | Personnel vetting. It would move from `oversight/` to `workforce/`, beside Hiring. |
| Operational Excellence | Emergency management and continuity, with its findings going to Internal controls |
| HR Benefits | Benefits enrollment |
| Time, Travel & Expenses | Splits into Time and attendance, and Travel and expenses, as [designed](proposals/time-and-travel.md) |
| IT Service Management | Splits into System authorization, and IT services |
| Project Tracking | Projects and portfolios, and a start for Capital projects |
| Programs and Services | Replaced by Public Benefits and the [Human Services foundation](proposals/human-services.md), and retired once both are built. |
| Event Management | No domain. Kept as an [everyday app](proposals/everyday-apps.md#events). |
| Request Tracker | No domain. Kept and improved as an [everyday app](proposals/everyday-apps.md#requests). |
| Gamification | No domain. The maintainer decided on December 29, 2026 to keep it for now. |

## How it was checked

The list was compared with four others:

1. **[Federal Business Reference Model 3.1](https://obamawhitehouse.archives.gov/sites/default/files/omb/assets/egov_docs/brm_v3-1_taxonomy_20130615.pdf)** (2013): 10 mission sectors, 40 business functions and 228 services. It names permits and licensing, inspections and auditing, correspondence management, public comment tracking, legislative relations and continuity of operations as services of their own.
2. **[Census Bureau classification manual](https://www2.census.gov/govs/pubs/classification/2006_classification_manual.pdf)** (2006): the functions that state and local governments spend money on. One of them, "Protective Inspection and Regulation", is the new Regulatory area.
3. **[Federal Integrated Business Framework](https://ussm.gsa.gov/fibf/)**: the back office functions that federal agencies share, including labor relations, real property, travel and regulation management. Mail operations is the one we leave out.
4. **The maintainer's earlier list of 112 government workloads,** which has more state and local work than the other three. Many of its entries are steps or capabilities, such as eligibility determination, so they fold into domains here.

The comparison was by reading, not by a line by line crosswalk, so a small gap could remain.

## Decisions

The maintainer agreed to all five as recommended on December 29, 2026.

1. **The list stands,** including what's [left out](#left-out).
2. **Four areas are added:** Regulatory, Property and infrastructure, Safety and emergency management, and Human services and health. The `operations/` folder will empty out, with its modules moving to `administrative/` and the new areas. The folders move when building starts again, not now.
3. **Licensing and permits are two domains.** A license is about a person or business being qualified. A permit is about an activity at a place. They'd share a Regulatory foundation for the regulated party, site, inspection and violation.
4. **The library can have domains with no planned app:** the five marked Library.
5. **The 11 priority 1 domains are the right ones.**

## Order of work

[Patterns across domains](patterns.md#whats-next) has the steps for each area.

1. **The rest of Workforce,** with Labor relations and Personnel vetting added.
2. **Regulatory.** It's the biggest gap, it brings in state and local work, and its shapes (applications, conditions, violations, penalties) will test the candidate patterns early.
3. **Financial.**
4. **Oversight,** with Ethics added.
5. **Public services.**
6. **Administration, Property and Emergency management,** starting with the priority 1 domains.
7. **Everything else,** by priority.
