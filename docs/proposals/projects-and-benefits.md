# Design: Projects and portfolios, and Benefits enrollment

[Backlog](../backlog.md) · [The remaining domains](remaining-domains.md) · [Capital projects](places-and-public-comment.md#capital-projects) · [Fees and Debts columns](fees-and-debts-columns.md) · [Rule for people](people.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day.** Nothing here is built. Both domains were [set to wait](remaining-domains.md#decisions). They move up because each already has a module that no design has looked at. *Added December 31, 2026:* the columns for [projects](projects-columns.md) and [benefits](benefits-enrollment-columns.md) are approved.

## In short

- **Both modules have the wrong tables in places.** Project Tracking is strong on daily tasks and weak on what auditors ask about. HR Benefits has 17 tables, and none of them says who is covered.
- **Project estimates should be shared.** Projects, Capital Projects and Disaster Recovery all need them, so one table in Core replaces the one planned for Capital Projects.
- **Project Tracking becomes Projects and Portfolios,** with 13 tables in three rounds.
- **HR Benefits becomes Benefits Enrollment,** with 13 tables in two rounds. Eight of today's 17 go away, and four are new.
- **Neither is urgent.** Many agencies already do enrollment in their HR system.

## Projects and portfolios

### What goes wrong

- **The first estimate disappears.** Vermont's auditor looked at six technology projects. Four cost more than first planned, and five ran late. The state's yearly reports [measured "on target" against revised estimates](https://legislature.vermont.gov/Documents/2026/Workgroups/Senate%20Institutions/Bills/H.458/Witness%20Documents/H.458~Tim%20Ashe~IT%20Project%20Oversight~3-28-2025.pdf), so lawmakers couldn't tell. New York City's builders have [the same problem](places-and-public-comment.md#capital-projects).
- **Nobody can say why costs grew.** Maryland's technology department [couldn't explain increases](https://dls.maryland.gov/pubs/prod/NoPblTabPDF/DoIT24.pdf) of $1.03 billion on two projects between 2018 and 2022.
- **Status reports aren't checked.** Arizona's oversight office [didn't consistently receive or document its review](https://www.azauditor.gov/sites/default/files/23-104_Report.pdf) of reports for 15 of 20 projects. It didn't check what the finished projects achieved, either.
- **Staff time is left out.** Michigan's reports to its legislature [don't count other agencies' payroll costs](https://audgen.michigan.gov/wp-content/uploads/2026/04/r171051024-918736.pdf) on technology projects. The department disagrees that they should.
- **Milestones stay vague.** This month Vermont [dropped the rest of an $80 million project](https://wcax.com/2026/12/17/vermont-ditches-80-million-it-project/) after spending about $18.5 million. An audit had found gaps in its deliverables, milestones and time frames.

**What the rules ask for:** in Washington, an agency sends [a business case with first and ongoing costs](https://app.leg.wa.gov/RCW/default.aspx?cite=43.105.255) before it commits to a major technology project, and gets an answer in 30 days. The state's rules have to require [distinct phases that funding can depend on](https://app.leg.wa.gov/RCW/default.aspx?cite=43.105.245), and the state can stop a project.

### Core: one table for estimates

**Initiative Estimate** holds what a project was expected to cost, and when it was expected to finish, on one day.

| What it holds | Why |
| --- | --- |
| The initiative | Core's [Organization Initiative](places-and-public-comment.md#a-project-cores-organization-initiative) is the shared project |
| Cost, ongoing yearly cost, finish date | What was expected that day |
| Kind: First, Approved Change or Forecast | The first one is what auditors compare with |
| Why it changed, and who approved it | What Maryland couldn't say |

**An estimate is never overwritten.** Reports show the first one beside the latest.

**It meets the test for sharing.** Three designs need it: this one, Capital Projects and Disaster Recovery, whose Project Change records a cost overrun or more time. The gain is one list of every project that has grown, whichever module runs it. Capital Projects' own Project Estimate goes away.

**Status reports stay in this module.** No other approved design has the same record for a project.

### The module: Projects and Portfolios

It needs only Core.

| Round | Table | What it holds | Today |
| --- | --- | --- | --- |
| 1 | Project | The initiative, the kind, the manager, the vendor, the scope and the documents | Kept, with fewer columns |
| 1 | Project Phase | One phase, the money released for it, and the decision to go on, change or stop | New |
| 1 | Project Milestone | One result due by a date, how you'd know it's done, and who accepted it | Kept |
| 1 | Project Report | One period: health, cost so far, what changed, what's stuck, who wrote it and **who reviewed it** | New |
| 1 | Project Change Request | What would change, the effect on cost and time, and the decision | Kept |
| 1 | Project Benefit | One thing the project should improve, how it's measured, the starting number, the target and what happened | New |
| 2 | Project Request | The need, the options, the cost and the decision | Kept |
| 2 | Project Criterion, Request Score | What requests are judged on, and one judge's score on each | New |
| 3 | Work Item, Work Item Type, Iteration | Daily tasks and short work periods | Kept |
| 3 | Project Assignment | Who's on the project, in what role, and for how many hours | Kept |

**What goes away:** Project Backlog, because work not yet scheduled is a view. Project Role, because a choice is enough.

**What comes from Core:** risks are Risk Items. Hours are [Time Entries](time-and-travel.md#core-hours-worked), charged to a code for the initiative, so staff time can count toward the cost. The budget, dates and parent on Project repeat what the initiative has, so they go.

**A portfolio isn't a table.** It's an initiative with projects under it. The yearly choice of what to fund is a view of requests by score.

**Why oversight comes first.** Many teams already have a tool for tasks. The gaps auditors found are in estimates, reports and results.

### Rules to build in

1. **The person who writes a report can't mark it reviewed.**
2. **An approved change adds an estimate.** It never edits the last one.
3. **A phase can't start** until someone decides on the one before it.
4. **Closing a project asks for its results,** and sets a date to look again if it's too early to tell.

### Tested against what states use

| Who | What they want | This design |
| --- | --- | --- |
| [Michigan, 2026](https://www.highergov.com/sl/contract-opportunity/mi-enterprise-project-portfolio-management-63367016/) (summary) | Requests, choosing, approvals, money, risks, status reports, and how busy people are | Mostly. It shows planned hours and doesn't balance them across projects. |
| [Virginia's March 2026 report](https://www.vita.virginia.gov/media/vitavirginiagov/it-governance/quarterly-it-project-status-reports/pdf/COV-March-2026-ITProjectStatusReport.pdf) | Phase, risk category, health, large changes, the current estimate and comments for each project | Meets it, and adds the first estimate |
| [Oregon](https://www.oregon.gov/eis/project-portfolio-performance/Pages/ppm-tool.aspx) | One system that agencies must report to, and can also use to run projects | Meets it |

## Benefits enrollment

### What the rules say

| Topic | The rule |
| --- | --- |
| New employees | Federal staff have [60 days](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol2/xml/CFR-2025-title5-vol2-sec890-301.xml) to enroll. Washington's have [31](https://app.leg.wa.gov/WAC/default.aspx?cite=182-08-197), and then the state picks a plan for them. |
| A change in the family | Federal staff can change plans from 31 days before to 60 days after. |
| Paying before tax | A change during the year has to [fit what happened](https://www.govinfo.gov/content/pkg/CFR-2025-title26-vol2/xml/CFR-2025-title26-vol2-sec1-125-4.xml), such as a marriage or a birth. |
| Someone stops qualifying | In Washington, the employee has to say so within [60 days of the end of that month](https://app.leg.wa.gov/WAC/default.aspx?cite=182-12-262). |
| Losing coverage | A state or local employer has [30 days](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap6A-subchapXX-sec300bb-6.htm) to tell the plan about events such as a death or a job ending. The plan then has 14 days to tell the family they can keep paying for coverage. |

### What goes wrong

- **Coverage goes on after people stop paying.** In December 2025, [Maryland's auditors](https://dls.maryland.gov/pubs/prod/NoPblTabPDF/OPSB25.pdf) found 7,574 people with about $5 million in unpaid premiums. The state was still paying for 5,800 of them.
- **Nobody hears about a death.** In [Nebraska](https://auditors.nebraska.gov/APA_Reports/2026/SA65-04152026-April_15_2026_State_Employee_Health_Insurance_Program_Letter.pdf), the contractor wasn't told that a retiree had died in 2019. The state paid $45,442 in claims over three years that it shouldn't have.
- **A job ends and coverage doesn't.** Another person there left in June 2024. Claims were still paid 14 months later.
- **Changes get lost on the way to the insurer.** [San Francisco](https://sfhss.org/sites/default/files/2026-05/Appendix%20A_PSoft%20Phase%20II%20Implementation%20Scope%20of%20Services.pdf) wants a vendor to stop records from being dropped when an enrollment is voided and redone.

### What today's module gets wrong

- **It can't say who's covered.** It counts how many dependents a plan allows, and it has no record of a dependent.
- **It keeps beneficiaries' Social Security numbers** in an ordinary text column.
- **It takes in medical claims.** Insurers and the companies that run the plans do that. An employer shouldn't hold them here.
- **One change sits in three tables:** Enrollment, Election and Life Event Change.

### The module: Benefits Enrollment

It needs the Workforce foundation. The tables keep the HR Benefit prefix, because Public Benefits has tables with similar names.

| Round | Table | What it holds | Today |
| --- | --- | --- | --- |
| 1 | HR Benefit Plan, Option, Coverage Level | What's offered, the insurer, the contract and the payroll code | Kept |
| 1 | HR Benefit Rate | What the employee and the agency each pay, from a date | Kept |
| 1 | HR Benefit Eligibility Rule | Who can enroll, and how long they wait | Kept |
| 1 | HR Benefit Enrollment Period | Open enrollment, its dates, and what happens if someone doesn't choose | Kept |
| 1 | HR Benefit Life Event | What happened, when, the last day to act, and whether proof was checked | Kept |
| 1 | HR Benefit Enrollment | One person's choice or refusal of one plan, from when to when, why, and the one it replaced | Kept |
| 1 | HR Benefit Dependent | One family member: the relationship, the proof, who checked it, and when they stop qualifying | New |
| 1 | HR Benefit Covered Dependent | One dependent on one enrollment, from when to when | New |
| 1 | HR Benefit Beneficiary | Who gets a life insurance payment, and what share | Kept |
| 2 | HR Benefit Carrier Update | One change to send to an insurer or payroll: when it went, and whether it was accepted | New |
| 2 | HR Benefit Continuation Offer | The offer to keep paying for coverage: the event, each notice date, the answer and the last day | New |

**What goes away:** Claim, Cost Allocation, Deduction Code, Election, Life Event Change, Plan Document, Provider and Waiting Period. The insurer is an Account, its contract is an Agreement, and a plan's papers are Core's Documents.

**A dependent isn't a contact by default.** The [rule for people](people.md) fits well here. A dependent has facts of its own, so it gets its own table, with the name typed in. That keeps most children out of the contact list. A spouse who's offered continued coverage gets a contact, because they have rights of their own.

**Unpaid premiums become debts.** Fees and Debts needs one more Debt Type, Unpaid Premium. A denied enrollment is Core's Decision Appeal.

**Coverage ends on a signal.** The foundation's personnel action says when someone is hired, leaves or changes hours. Nothing sends a signal when a retiree dies, so the module needs a yearly check, and a way to record a reported death.

**Only benefits staff can read these records,** and a supervisor can't.

### Rules to build in

1. **Nobody is covered until the proof is checked,** unless the plan's rules allow time to send it.
2. **A dependent's coverage ends on its own** on the day they stop qualifying, such as a birthday. The employee gets a notice first.
3. **Every start, change and end creates a Carrier Update.** One that isn't accepted stays on a list.
4. **A Separation action starts the continuation dates.**
5. **Two missed premiums, or whatever the plan says, start the steps to end coverage.**

### Tested against what agencies ask for

| Who | What they want | This design |
| --- | --- | --- |
| [San Francisco, 2026](https://sfhss.org/sites/default/files/2026-05/Appendix%20A_PSoft%20Phase%20II%20Implementation%20Scope%20of%20Services.pdf) | Life events handled automatically, unpaid premiums and refunds, documents and approvals, insurer files | Mostly. Building each insurer's file is separate work. |
| [Williamson County, Texas](https://ebids.wilco.org/files/bid951/Exhibit%20C%20RFP%20Web%20Based%20Enrollment%20Requirements%20fillable.pdf) | Enroll online at any hour, alerts, plan history, checks on dependents, health questions for extra life insurance | Mostly. Employees need a portal, and only the result of the health questions would be kept. |
| [East Bay Regional Park District, California](https://www.ebparks.org/sites/default/files/EBRPD-ERP-RFP-Appendix-A-Requirements.docx) | Benefits inside one system for payroll, HR and finance | A real limit. An agency buying one of those wouldn't need this module. |

**What the public would need online:** nothing for projects beyond a list of major ones and their status. For benefits, employees, retirees and family members would enroll, add dependents, send proof and pay. Most of them don't have a license for the apps, so this module is hard to use without a portal.

## What else changes

| Where | Change |
| --- | --- |
| Core | Gains Initiative Estimate |
| Capital Projects | Uses it, and goes from seven tables to six |
| Fees and Debts | Gains Unpaid Premium in Debt Type |
| Step 10 of the build order | Builds Initiative Estimate, with Capital Projects |
| New step 19 | Projects and Portfolios, first round |
| New step 20 | Benefits Enrollment, after the portal exists |
| The library | Two new domains, and an estimate in Capital projects |

**Event Management stays as it is** for now, with no domain.

## Decisions

The maintainer agreed to all nine as recommended on December 30, 2026.

1. **Add Initiative Estimate to Core,** in place of Capital Projects' own table. *Approved.*
2. **Rework Project Tracking as Projects and Portfolios,** with 13 tables in three rounds. *Approved.*
3. **Build oversight first,** and daily tasks last. *Approved.*
4. **Don't add a portfolio table.** Use a parent initiative. *Approved.*
5. **Rework HR Benefits as Benefits Enrollment,** with 13 tables in two rounds. *Approved.*
6. **Record each dependent and who's covered,** with a contact only when one is needed. *Approved.*
7. **Stop holding medical claims,** and drop beneficiaries' Social Security numbers. *Approved.*
8. **Add Unpaid Premium to Debt Type** in Fees and Debts. *Approved.*
9. **Build both late,** as steps 19 and 20. *Approved.*

## What hasn't been checked

- **Full requests for either system.** Michigan's is a summary on another site. San Francisco's and the park district's ask for work on, or a purchase of, a larger system. I didn't date Williamson County's.
- **Social Security numbers for dependents.** Insurers may need them. If so, they'd go in one protected column on Dependent, and I'd bring that with the columns. *Settled December 31, 2026:* there's [one hidden column](benefits-enrollment-columns.md#hr-benefit-dependent), for plans that have to report them.
- **Medical privacy rules.** I didn't read them. An employer's enrollment records may be treated differently from the plan's.
- **The law on continued coverage** past its notice dates, such as how long it lasts and what it can cost.
- **Whether agencies would enroll people here.** It's worth asking one before building step 20.
