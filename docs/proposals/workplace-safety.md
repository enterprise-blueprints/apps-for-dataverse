# Design: Workplace safety and workers' compensation

[Backlog](../backlog.md) · [Internal controls](internal-controls.md) · [Facilities maintenance and Fleet](facilities-maintenance-and-fleet.md) · [Correspondence and Legal matters](correspondence-and-legal-matters.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 30, 2026, for the backlog.** **The maintainer approved its recommendations on December 30, 2026.** Nothing here is built. The domain is new to the library, and no module covers it. The Internal controls design left two things for this page: injuries, and the safety half of Operational Excellence's inspections. *Added December 31, 2026:* the [columns](workplace-safety-columns.md) are approved.

**Workplace safety** keeps an agency's own staff from getting hurt, and looks after them when they do. It covers unsafe conditions, accidents and close calls, the injury records the law requires, the compensation claim, and getting the person back to work. Inspecting other employers is [Inspections](regulatory.md).

## In short

- **One new record in Core: Safety Incident.** When a city truck hits a car, the driver may be hurt, the truck needs repair and the other driver files a claim. Today three designs would each type in the same crash.
- **Workplace Safety is a new module of 10 tables, in three rounds.** It needs only Core. *Changed December 31, 2026:* there are [11 now](workplace-safety-columns.md#where-this-differs-from-the-design).
- **Fixing an unsafe condition is Core's Corrective Action,** with no change.
- **It follows a claim and doesn't pay one.** Agencies use an insurer, an outside administrator or a claims system for that.
- **The person's name and medical details stay narrow.** The law says so, and people won't report otherwise.

## What the rules say

| Topic | Federal agencies | State and local |
| --- | --- | --- |
| Who sets the rules | [Their own part](https://www.law.cornell.edu/cfr/text/29/1960.25) of the federal safety rules | The state, where it has a safety plan that covers its public workers. Federal inspectors don't cover them. |
| Inspect | Every workplace [once a year](https://www.law.cornell.edu/cfr/text/29/1960.25), and more often where the risk is higher | Set by the state or the agency |
| Answer a report of danger | Inspect [within 24 hours](https://www.law.cornell.edu/cfr/text/29/1960.28) for imminent danger, three working days if it could be serious, and 20 working days otherwise. Keep the person's name private if they ask. | Varies |
| Fix it | If it will take over [30 days](https://www.law.cornell.edu/cfr/text/29/1960.30), write a plan with the reason, the dates and what protects people meanwhile. A changed plan is a new plan. | Varies |
| Report the worst | [Eight hours](https://www.law.cornell.edu/cfr/text/29/1904.39) for a death. Twenty-four for a hospital stay, an amputation or the loss of an eye. | State plans have their own rules |
| Keep the log | Each recordable case goes in [within seven days](https://www.law.cornell.edu/cfr/text/29/1904.29). A summary is [posted](https://www.law.cornell.edu/cfr/text/29/1904.32) from February 1 to April 30. Records stay [five years](https://www.law.cornell.edu/cfr/text/29/1904.33). | Many states use the same forms |
| Start a claim | The agency sends its part [within 10 working days](https://www.law.cornell.edu/cfr/text/20/10.110). Pay can continue for [up to 45 days](https://www.law.cornell.edu/uscode/text/5/8118). | [California](https://california.public.law/codes/labor_code_section_5401) gives the employee a claim form within one working day |
| Return to work | Someone who recovers within a year gets [their job back](https://www.law.cornell.edu/cfr/text/5/353.301), or one like it | State law and union contracts |
| Violence | Not covered in what I read | [California](https://california.public.law/codes/labor_code_section_6401.9) requires a plan and a log of every violent incident, with no names. Maryland is writing a rule for public workers. |

**Some cases can't show a name at all.** The federal log leaves it out for sexual assaults, mental illness, HIV, some needle injuries and a few others, and keeps a separate private list.

## What goes wrong

**Public work is more dangerous than it looks.** In [Maryland](https://labor.md.gov/labor/mosh/mosh-public-sector-safety-and-health-report-2026.pdf), local governments had 600 recordable injuries for every 10,000 full-time workers in 2024. Private employers had 220.

**Nobody asks why it happened.** [San Diego's auditor](https://www.sandiego.gov/sites/default/files/22-008_workplace_safety_workers_comp.pdf) found in 2022 that the city had no citywide rule for finding root causes, and didn't collect close calls in any organized way. Its claims ran 17 percent above similar California cities.

**The facts are collected and then can't be used.** [Riverside, California](https://www.riversideca.gov/sites/default/files/Internal_Audit/2025/WC%20Final%20Report.pdf), has one form for injuries, close calls, and damage to vehicles, equipment and property. That's the right idea. But a 2025 audit found the database behind it wasn't built to produce reports, and the safety office had no combined system for its figures.

**People don't get back to work.** In September 2026, the Inspector General for [BART](https://oig.bart.gov/files/f293bb677/Workers%27+Compensation+Audit+Report+2_Program+Oversight+and+Internal+Controls+Final.pdf), the Bay Area's transit system, found no formal return-to-work program. Steps in some union contracts hadn't been followed for years, and managers said the information was largely unavailable.

**The claim records disagree with themselves.** BART's auditors checked 3,701 claims from four years, and 367 had data that seemed to conflict. Fifty-five were marked both accepted and denied.

**One thing that worked:** Riverside's audit says the city investigated more of its recordable injuries in 2024, and had 58 fewer of them. A committee from across the city looks at each one. One year doesn't prove the cause, but it's encouraging.

## What agencies ask for

| Who | What they want |
| --- | --- |
| [San Mateo County, California, 2024](https://media.governmentnavigator.com/media/bid/1727385945_2024-09-26_2024-RFP-00264.pdf) | One log for incidents of every kind: injuries, vehicles, property and liability. Someone reviews each one and turns it into a claim if needed. |
| [East Bay water district, California, 2025](https://media.governmentnavigator.com/media/bid/1750187742_6_17_2025-Risk_Management_Information_System_%28RMIS%29_Replacement_Project.pdf) | A simple place for staff to report incidents, sorted by place, department and type, that can become claims. Workers' compensation is an option for later. |
| [Jacksonville, Florida, 2026](https://www.highergov.com/sl/contract-opportunity/fl-risk-management-information-system-62945359/) (summary) | Claims, payments, one place across the government to report incidents, and a phone app for claim adjusters |
| [Calcasieu Parish, Louisiana, 2026](https://www.highergov.com/sl/contract-opportunity/la-request-for-proposal-risk-management-in-67149107/) (summary) | Claims for injuries, vehicles, liability and property, with 3,400 old claims brought over |

**They're buying claims systems.** A risk office wants to manage and pay claims of every kind. None of the four asks mainly for safety. So this module fits beside those systems: it covers the safety work they leave out, and hands them a clean report.

**All four want incidents and claims in one system,** and the two I read in the original want an incident to be able to become a claim. That's the strongest signal here, and it shapes the next section.

## Core: one record for what happened

**Safety Incident** holds one event in which someone or something was harmed, or nearly was:

- when and where it happened, and the office
- what happened, in plain words, with no names or medical details
- what kind it was: injury, close call, violence, vehicle, property or equipment
- who reported it, and when the agency learned of it
- how bad it could have been
- its status, and who's looking after it

| Who uses it | For what |
| --- | --- |
| Workplace Safety | The injuries, the review and the claim |
| [Fleet](facilities-maintenance-and-fleet.md) | Its Vehicle Accident, which keeps the damage, the police report and the repair |
| [Legal Matters](correspondence-and-legal-matters.md) | Its Claim, when someone outside the agency was hurt or lost something |

**It passes [both tests](patterns-and-build-order.md#how-i-decided).** Three domains need the same few fields. And the gain is real: one report, instead of three offices asking the same questions. It also shows a manager that one corner has caused two injuries, a wrecked van and a lawsuit.

**This isn't Operational Excellence's incident coming back.** That table mixed outages, broken equipment and quality problems. This one is only for harm to people or property. A broken pump is a work order, and a cyberattack belongs to IT.

**An agency can start with less.** Someone can report an incident in Core before any of the three modules is installed.

## What the library should cover

People: the employee, the supervisor, the safety officer, the safety committee, the claims coordinator, the insurer or administrator, and the state or federal safety agency.

| Process | Steps |
| --- | --- |
| Report a danger | Say what's wrong, rate it, look at it in time, protect people, fix it, tell the person who reported it |
| Inspect | Plan the year, visit, record what's wrong, follow up |
| Respond to an injury | Get care, report it, call the safety agency if it's bad enough, decide whether it goes on the log |
| Find out why | Look at the scene, talk to people, find the causes, fix them |
| Keep the log | Record each case, count the days away, certify and post the yearly summary |
| Follow the claim | Give the form, file on time, answer the insurer, follow the decision |
| Bring the person back | Get the doctor's limits, offer work that fits, check in, end it |

**What stays out:**

- **Paying claims,** setting aside money for them, and recovering costs from others.
- **Safety training,** in Learning.
- **Repairs,** in Facilities Maintenance. A danger can lead to a work order there.
- **Inspecting businesses,** in [Inspections](regulatory.md).
- **Threats and harassment by coworkers,** in Misconduct. The incident goes here and the inquiry there.
- **Pay and leave while someone is out,** in Time and travel.

## Workplace Safety, in three rounds

The module goes in `workforce/`.

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Injury Case | One person hurt or made ill: the incident, their job, how serious it was, the dates away or on limited work, whether it goes on the log and why, and whether the name has to stay private |
| 1 | Hazard | One unsafe condition: where, how serious, who reported it, whether they want their name kept private, when it has to be looked at, what was found, and what protects people meanwhile |
| 1 | Yearly Injury Summary | One workplace for one year: average staff, hours worked, who certified it, and when it was posted |
| 2 | Safety Inspection | One visit: where, who, whether it was announced, and when the next one is due |
| 2 | Safety Inspection Result | One item checked and the answer. A bad one becomes a hazard. |
| 2 | Incident Review | One look at why something happened: who did it, what they looked at, and what they concluded |
| 2 | Incident Cause | One cause from an agreed list, with the evidence. An incident can have several. |
| 3 | Injury Claim | One claim: when the form was given, when it was filed, the administrator and their number, the decision and its reason, and the costs so far with the date they were true |
| 3 | Work Restriction | What the person can't do for now, from when to when, as the doctor put it. It never holds the diagnosis. *Changed December 31, 2026:* it moves to round 1, because the log counts days from it. |
| 3 | Modified Duty Offer | The work offered, the hours, the dates, and whether the person took it or why not |

**Reused, not rebuilt:**

- **Fixing a hazard or a cause** is Core's [Corrective Action](internal-controls.md#core-one-record-for-fixing-what-was-found). Its record for each change of date holds what the federal rules want when a plan changes.
- **The things to check** are Core's Compliance Requirements.
- **Deciding to live with a danger** is Core's [Risk Acceptance](system-authorization.md#core-move-risk-acceptance-there). It never applies to an imminent one.
- **The insurer or administrator** is an Account, and the injured person is a Contact. They can be a volunteer or a contractor.
- **The safety plan itself** is a directive, in [Policy and Directives](policy-and-directives.md).

**Why not use the Regulatory foundation's inspections?** They look alike, but that foundation has 17 tables about licenses, permits and violations by outsiders. An agency would install all of them to check its own workshop.

**Who sees what:**

| Record | Who |
| --- | --- |
| Safety Incident | The person who reported it, their supervisor, and the safety, fleet and legal offices |
| Hazard | Everyone at that workplace, without the name of a person who asked for privacy. *Changed December 31, 2026:* all staff, and the name is always hidden. |
| Injury Case | The safety office and the injured person. The supervisor sees the dates. |
| Injury Claim | The claims coordinator and the injured person only |
| Work Restriction | The supervisor sees the limits and the dates, and nothing about the condition |

## Rules to build in

1. **Make reporting take a minute.** Ask what, where and when. Someone else fills in the rest.
2. **Start the clock when the agency learns of it,** and show it in hours for the ones due in eight or 24.
3. **Ask the log questions one at a time,** and keep the answer and the reason. A supervisor shouldn't have to know the rule.
4. **Leave the name off when the law says so,** without anyone having to remember.
5. **Work out the days away from dates.** Don't let anyone type a total.
6. **Every serious incident gets a review,** and so does a close call that could have been serious.
7. **"Employee was careless" can't be the only cause.** Ask what made it easy to go wrong.
8. **Tell the person who reported a danger what happened,** even when the answer is no.
9. **A danger that isn't fixed always shows what protects people meanwhile.**
10. **A claim is open, accepted or denied, and only one of them.** BART shows why.
11. **Ask about modified work within days,** and ask again on a date.
12. **Watch for a drop in reports.** It can mean people are safer, or that they've stopped telling you.

**The license question again.** Anyone can get hurt or see a danger, so every employee needs a way in. This is the fourth design to need it, after Internal controls, Strategic planning and [Policy and directives](policy-and-directives.md#rules-to-build-in). A simple form with a code to scan may be enough to report, since it needs no reply. *Changed December 30, 2026:* a [form](staff-without-a-license.md#one-shared-table-staff-question) answers this, once its test passes.

## What the module wouldn't do

- **Replace a claims system,** or send claims electronically to a state.
- **Decide whether an injury is work-related.** It asks the questions and keeps the answer.
- **Track exposure to noise, dust or chemicals over a career.** Those health records have their own long retention rules.
- **Hold a doctor's report.** Keep it in the claims system.
- **Compare an agency with others.** It works out the standard rates, and the national figures come from elsewhere.

## What it does to the patterns and the build order

- **A new shared record:** what happened, in Core. It works like [Emergency](emergency-management.md#core-one-new-table), which several modules also point to.
- **Two approved designs change a little.** Fleet's Vehicle Accident and Legal Matters' Claim each look up the incident.
- **Operational Excellence is fully placed.** Its safety inspections go to Safety Inspection.
- **Build Safety Incident in Core before Fleet or Legal Matters,** so neither one has to be changed later.
- **Add step 16: Workplace Safety.** Its first round needs only Core's Safety Incident and Corrective Action.

## Library changes

| Change | Why |
| --- | --- |
| Add the domain, as outlined above | It doesn't exist |
| Add a shared safety incident | Fleet, Legal matters and this domain all start from one, and none of the three is in the library yet |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put Safety Incident in Core.** *Approved.* The other choice is one in each module, typed in again each time.
2. **Point Fleet's Vehicle Accident and Legal Matters' Claim at it.** *Approved.* This changes two approved designs.
3. **Build one module for safety and workers' compensation,** with 10 tables, in `workforce/`. *Approved.* The other choice is two modules, since fewer people may see claims. Roles for each table can handle that.
4. **Follow claims without paying them.** *Approved.*
5. **Start with injuries, hazards and the yearly summary,** then inspections and reviews, then claims and return to work. *Approved.*
6. **Use Corrective Action for every fix.** *Approved.*
7. **Keep safety inspections apart from the Regulatory foundation.** *Approved.*
8. **Hold work limits but never a diagnosis.** *Approved.*
9. **Leave out long-term exposure records.** *Approved.*
10. **Add it as step 16,** and build Safety Incident before Fleet and Legal Matters. *Approved.*

## What hasn't been checked

- **Which states protect their public workers.** The federal safety agency's site wouldn't let me read its list, and the summaries I found disagreed on the count.
- **State plan rules.** I read none in full. Reporting times and forms can differ.
- **A request for safety software.** All four requests came from risk offices buying claims systems.
- **Two more audits.** Charlotte's 2025 audit of its safety program and New Castle County's 2026 audit of claims wouldn't open.
- **New York.** I believe it requires public employers to plan for violence at work, but its site wouldn't let me read the law.
- **Whether a list of private cases can stay out of search results.** A lookup shows a record's name even to someone who can't open it, so an Injury Case needs a name that gives nothing away. Nothing was tried in Dataverse.
