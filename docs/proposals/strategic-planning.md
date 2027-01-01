# Design: Strategic planning and performance reporting

[Backlog](../backlog.md) · [Performance](performance.md) · [Internal controls](internal-controls.md) · [Financial](financial.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 30, 2026, for the backlog.** **The maintainer approved its recommendations on December 30, 2026.** Nothing here is built. The domain is new to the library, and no module covers it. Core has organization initiatives, which are closer to projects. This page also answers a question that the Performance and Internal controls designs left open: what a goal is. *Added December 31, 2026:* the [columns](strategic-planning-columns.md) are approved.

**Strategic planning** is how an agency says what it wants to achieve, picks numbers that show whether it's getting there, and reports the results. It's about the agency. Rating an employee's work is [Performance](performance.md).

## In short

- **A goal is a result the agency wants, by a date, with a person's name beside it.** It becomes one table in Core, because staff goals, risks, projects and programs all need to point to the same list.
- **Three things that get mixed up stay apart:** the goal, the number that measures it, and the work done to reach it.
- **Strategic Planning is a new module of 10 tables, in three rounds.** It needs only Core.
- **The clearest failures are about the numbers.** Results can't be recalculated, definitions aren't followed, and nobody checks.
- **Missing a target needs a reason and a plan,** with a name and a date.

## What the rules say

| Topic | Federal | States |
| --- | --- | --- |
| Write a plan | A [strategic plan](https://www.law.cornell.edu/uscode/text/5/306) by early February of the year after a president's term starts. Its goals run at least [four years](https://www.whitehouse.gov/wp-content/uploads/2025/08/s230.pdf). | [Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=43.88.090) agencies define a mission, measurable goals, and strategies with timelines |
| Set targets | A [yearly performance plan](https://www.law.cornell.edu/uscode/text/31/1115) with a level to reach, measures, milestones, and an official responsible for each goal | Washington wants objectives for each major activity in the budget |
| Pick a few priorities | [Two to four](https://www.whitehouse.gov/wp-content/uploads/2025/08/s250.pdf) two-year priority goals in the largest agencies | Not covered in what I read |
| Review progress | [Every quarter](https://www.law.cornell.edu/uscode/text/31/1121) for priority goals. [Every year](https://www.whitehouse.gov/wp-content/uploads/2025/08/s260.pdf) for the whole plan, under a 2024 law. | Washington requires continuous self-assessment |
| Report results | Each year, with [five earlier years](https://www.whitehouse.gov/wp-content/uploads/2025/08/s240.pdf) of results, and why any goal was missed | [Texas](https://sao.texas.gov/Reports/Main/23-314.pdf) wants an explanation when a result is 5 percent or more off its target |
| Prove the numbers | Say where the data comes from, how it's checked and what its limits are | Texas auditors certify a measure only if it's within 5 percent of what they calculate, and the controls behind it work |

**The federal words are a trap.** The [guidance](https://www.whitehouse.gov/wp-content/uploads/2025/08/s200.pdf) uses "goal" for five different things. A strategic goal and a strategic objective are results the agency wants. A *performance goal* is a measure, a target and a time period. So it belongs with the measures, not in the list of goals.

**Cities mostly follow their own policies.** I found no general law for them, only council rules and budget policies.

## What goes wrong

**The numbers can't be recalculated.** In January 2025, Texas' auditor tested five measures at the [Facilities Commission](https://sao.texas.gov/Reports/Main/25-015.pdf) and couldn't certify any. Four didn't follow their own written definitions, and there were no approved procedures.

**Nobody uses them.** [San Diego's auditor](https://www.sandiego.gov/sites/default/files/2025-10/26-03-performance-audit-of-the-city-s-key-performance-indicators.pdf) reported in October 2025 that 9 of 27 departments that answered a survey routinely used their measures for decisions. Among council offices it was one of seven. The auditor blamed doubts about the numbers, which the city checks only when a measure is new.

**Nobody says why a target was missed.** San Diego's policy requires a reason. Eight of the 27 departments that owed one didn't fully give it.

**Targets mean different things.** Some San Diego departments set targets they expect to hit, and others set ones they hope for. The city met 48 percent, and the auditor said it's unclear what anyone should conclude from that.

**Measures count activity.** [New Mexico's legislative analysts](https://www.nmlegis.gov/handouts/LHHS%20061626%20Item%203%20Performance%20Measures%20&%20Reporting.pdf) give the example of counting prevention seminars, which says nothing about whether they prevented anything. An audit of London, Ontario, found the same in that city's plan, and measures shared by several departments with no clear owner.

**Systems get started and dropped.** [Oregon's Metro](https://oregonmetro.gov/performance-measures-audit) had created several sets of goals and measures that weren't kept up. Its budgets had no measures for four years, though its own policy required them.

### A state that does it

New Mexico's Legislative Finance Committee publishes report cards on key agencies every quarter. Three things are worth copying:

- **Each measure gets a color,** by rules everyone can read: green for on track, yellow for a slight miss, red for a miss.
- **Each card asks three questions about the fix:** is there an action plan, does it have dates, and is someone responsible? The [child welfare agency's](https://www.nmlegis.gov/Entity/LFC/Documents/Agency_Report_Cards/04%20690%20FY26%20Q4_CYFD_Final.pdf) card for the last quarter of fiscal year 2026 answers yes, no and no.
- **Missing numbers are reported as missing.** The [health agency](https://www.nmlegis.gov/handouts/LHHS%20111226%20Item%205%20Report%20Cards.pdf) couldn't report several measures after it changed claims systems, and its card says so.

## What agencies ask for

| Who | What they want |
| --- | --- |
| [Winston-Salem, North Carolina, 2022](https://cityofws.org/DocumentCenter/View/23976/RFP---Enterprise-Performance-Management-System?bidId=) | Goals, initiatives and tasks. Someone approves numbers typed by hand, and changes to objectives and measures leave a trail. Trends, reminders, and a separate public view. |
| [Lake Forest, California, 2026](https://rfpgo.ai/leads/strategic-planning-software-yluay5) (summary) | A seven-year plan across all departments, reports that roll up from initiatives to goals, and public dashboards in several languages |
| [St. Johns County, Florida, 2024](https://www.floridabids.net/government-agencies/st-johns/st.-johns-county-of-808147/13468208-strategic-planning-and-performance-management-software.html) (summary) | Goals, measures, milestones and scorecards, with the county's other plans kept in the same place |
| [Virginia Beach, 2026](https://contractradar.io/posts/3b7ad96d-46b3-47bc-a808-2f4d645ea365) (summary) | One place for initiatives, goals, measures, projects and reports to leaders |
| [Danville, Virginia, 2026](https://danville-va.gov/DocumentCenter/View/39492/RFP-25-26-077-Citywide-Planning-7-17-2026?bidId=) | A first citywide plan, department plans, and tracking that staff can keep up, in Microsoft 365 where practical. The city has no tracking system today. |

I worked from Winston-Salem's own request and Danville's written answers to bidders. The other three are short summaries on bid sites.

**Danville is the agency to design for.** It has no system and wants one its own staff can maintain. That argues for a small first round.

## What the library should cover

People: the agency head, the planning or performance officer, the goal's leader, the person who reports a measure, the person who checks it, the budget analyst, and the public.

| Process | Steps |
| --- | --- |
| Write the plan | Look at what's changing, ask people outside, draft goals, adopt and publish it |
| Choose measures | Pick what shows the result, define how it's worked out, name who reports it, set a starting point and a target |
| Report results | Enter the number, check it, approve it, explain a miss |
| Review progress | Judge each goal, decide what to change, assign the follow-up |
| Check the measures | Recalculate a few, compare with what was reported, fix the method |
| Publish | Freeze the figures, write the report, post it |

**What stays out:**

- **Rating employees,** in [Performance](performance.md).
- **Running projects,** in Projects and portfolios.
- **Deciding the budget,** in [Budget](financial.md).
- **Resident surveys.** A survey's result can be a measure, but running one is a different job.
- **The federal evidence plan,** which lists research questions and evaluations. It could be a later round for federal agencies.

## What a goal is

| Word | Means | Example | Where it lives |
| --- | --- | --- | --- |
| Goal | A result the agency wants | Fewer people hurt on city streets | Core's new Goal |
| Measure | A number that shows whether it's happening | Serious crashes a year | The new module |
| Target | How much, by when | 40 or fewer in 2027 | The new module |
| Initiative | Work with a start and an end that should help | Rebuild ten intersections | Core's Organization Initiative |
| Program | Work that goes on year after year | Traffic engineering | Core's Program |

### Core: one new table

*Changed December 30, 2026:* its name is now [Strategic Goal](core-review.md#three-names-clash), because Dataverse has a table called Goal.

**Goal holds:**

- the goal in a few words, and a fuller statement
- its kind: goal, objective or priority goal
- the goal above it, so objectives sit under goals
- the person who leads it, and the office
- when it starts and ends, and its status
- the goal it carries on from, when a new plan keeps an old one
- whether the public can see it

**It passes [both tests](patterns-and-build-order.md#how-i-decided).** Three domains would point to it directly: Strategic planning, Performance and Internal controls. Projects and budgets would reach it through Core's initiatives and programs. The gain is one list. Ask "who's working on this goal, what threatens it, and is it moving?" and the links can answer.

| Where | Today | What would change |
| --- | --- | --- |
| [Performance](performance.md) | A performance element names its goal as text | A lookup to Goal |
| [Internal controls](internal-controls.md) | What a risk threatens is text | A lookup from Core's Risk Item |
| Projects | A project points to an initiative | Nothing. It reaches the goal through the initiative. |
| Core's Organization Initiative | No goal | A many-to-many link to Goal, since one effort can serve several |
| Core's Program | A text box called Strategic Goals, and a lookup to an initiative | A many-to-many link to Goal. The text box goes. |

**A new plan gets new goals.** Last year's ratings and risks keep pointing to the goal as it was, and "carries on from" joins the old one to the new one.

**An agency can use goals without the module.** It types them into Core, and the links work.

### Goals that stay where they are

- **A grant's Award Goal** is what the grantee promised. It stays in [Grants](financial.md).
- **A course's learning objective** and **an emergency's objectives** for one stretch of a response share the word and nothing else.

## Strategic Planning, in three rounds

The module goes in `administrative/`, next to Executive Coordination.

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Strategic Plan | One plan: whose it is, the years it covers, its mission, its status, and who adopted it. The module adds a lookup from Goal to its plan. |
| 1 | Performance Measure | One number to follow: its goal, its program, its kind, its unit, whether up or down is good, who reports it, how often, and who it's reported to |
| 1 | Measure Definition | How the number is worked out, from a date: what counts, the formula, the source and the known limits. A change adds a new one. |
| 1 | Measure Target | The level to reach in one period, the starting point, and whether it's expected or a stretch. A change adds a new one, with the reason and who approved it. |
| 1 | Measure Result | One number for one period: the definition used, the parts it came from, who entered it, who approved it, and why it missed |
| 1 | Goal Update | The leader's own account for one period: what got done, what's next, and what help they need |
| 2 | Goal Review | Leadership's judgment of one goal on a date: how likely it is, what's in the way, and what was decided |
| 2 | Measure Check | One test of a reported number: the recalculated value, the difference, whether the definition was followed, and the verdict |
| 3 | Performance Report | One published report: the period, who approved it, and the document |
| 3 | Report Figure | One number exactly as it was published. *Renamed December 31, 2026,* to Performance Report Figure. |

**Reused, not rebuilt:**

- **Milestones and follow-up** are Core's Action Items, each with a lookup to its goal.
- **Quarters and years** are Core's Fiscal Periods.
- **Adopting the plan** is Core's Formal Decision.
- **Comments on a draft from other offices** are Core's [Review Requests](correspondence-and-legal-matters.md#core-one-table-for-asking-another-office).
- **Fixing a measure that failed its check** is Core's [Corrective Action](internal-controls.md#core-one-record-for-fixing-what-was-found).

**Why not put measures in Core too?** Only this module and Budget would use them, so they don't pass the test. A measure points to Core's Program, and a report can set it beside the program's money without either module needing the other.

**A leader's update and leadership's review are two records.** The person running the work and the people judging it can disagree, and the review is where that shows.

**Who sees it:** everyone in the agency sees goals, targets and approved results. A result waiting for approval is seen by the person who entered it, the approver and the planning office. *Changed December 31, 2026:* [all staff can see it](strategic-planning-columns.md#where-this-differs-from-the-design), marked as not approved. Reviews are for leaders until someone decides to publish them.

## Rules to build in

1. **No measure without a definition, an owner and a source.** San Diego and Texas show what happens otherwise.
2. **The person who enters a number can't approve it.**
3. **Work the result out from its parts** when it's a rate, so anyone can check it.
4. **Set the color by rule.** The agency sets how far off is yellow or red. A person can change a color only with a reason, and both show.
5. **A miss needs a reason, and then a plan** with a name and a date. Ask for it when the result goes in, not at the end of the year.
6. **Never write over a target or a published number.** A correction is a new record that says what changed.
7. **Late is a status, and so is "can't be reported".** Neither one is a zero, and neither is left blank.
8. **Mark the break in a trend** when a definition changes.
9. **Say whether a target is expected or a stretch,** and never add the two together in one score.
10. **Warn when a goal has no measure of results,** only counts of activity.
11. **Warn when nobody has updated a goal** for two periods. That's how Metro's systems faded.
12. **Keep deadlines and limits as data:** the due dates, Texas' 5 percent, and how many years a report shows.

**The license question comes up again.** Many people would enter one number a quarter. The [Internal controls design](internal-controls.md#rules-to-build-in) needs to test an emailed form for the same reason, and one test would answer both. *Changed December 30, 2026:* [Staff Question](staff-without-a-license.md#one-shared-table-staff-question) answers this, once its test passes.

## What the module wouldn't do

- **Collect the numbers from other systems by itself.** Results are typed in or imported. A link to a source system is a later step for each agency.
- **Prove that the work caused the result.** It shows both, side by side.
- **Forecast,** or run statistics.
- **Score employees** from agency results.
- **Give the public a website.** Winston-Salem and Lake Forest both want public dashboards. That goes on the [list for portals](../backlog.md#portals).

## What it does to the patterns and the build order

- **"What a goal is" is settled:** Goal, in Core.
- **"The leader's word and someone else's check"** gets another case, with results, updates and reviews.
- **Build Goal before Performance and Internal Controls,** so neither starts with a text box that has to be replaced.
- **Add step 14: Strategic Planning.** Its first round needs only Core, so it could go any time after Goal is built.

## Library changes

| Change | Why |
| --- | --- |
| Add the domain, as outlined above | It doesn't exist |
| Add a shared goal, and use it in Performance management | Performance has a requirement to tie standard elements to goals, and no goal to tie them to |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put Goal in Core,** as a tree with a leader and dates. *Approved.*
2. **Treat a federal performance goal as a measure with a target,** not as a goal. *Approved.*
3. **Keep Organization Initiative as the work, and link it and Program to goals.** Program's Strategic Goals text box goes. *Approved.*
4. **Point performance elements and risks at Goal** instead of text. *Approved.* This changes two approved designs, and settles [decision 6](performance.md) of the Performance design.
5. **Keep measures in the module.** *Approved.* The other choice is Core, if you expect more modules to report results.
6. **Build Strategic Planning as a new module** in `administrative/`, with 10 tables. *Approved.*
7. **Start with the plan, measures, results and updates,** then reviews and checks, then published reports. *Approved.*
8. **Leave grant goals, learning objectives and emergency objectives where they are.** *Approved.*
9. **Leave out the federal evidence plan and resident surveys** for now. *Approved.*
10. **Add Strategic Planning as step 14,** and build Goal before Performance and Internal Controls. *Approved.*

## What hasn't been checked

- **Full requests from 2026.** Lake Forest's and Virginia Beach's documents weren't open to me, so I have only summaries.
- **London's audit** came from a copy on a private website, so I haven't linked it. Its auditors rated the findings above as low priority.
- **How well federal agencies do this now.** The Government Accountability Office reported on it in 2026, but its site wouldn't let me read the report.
- **Budgets built around results.** Washington and New Mexico tie measures to budget requests. I didn't read their forms, and Budget's design may need more than a link through the program.
- **Whether one goal per measure is enough.** Some agencies may count one measure under two goals.
- **Milestones as Action Items.** Federal milestones get published, and an Action Item may need a mark for that. Nothing was tried in Dataverse.
