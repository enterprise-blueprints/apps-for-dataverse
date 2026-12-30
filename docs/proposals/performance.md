# Design: Performance

[Backlog](../backlog.md) · [Patterns across domains](../patterns.md) · [Personnel and Learning design](personnel-and-learning.md) · [Misconduct](../../workforce/misconduct/DESIGN.md) · [Workforce foundation](workforce-foundation.md) · [Library domain](https://enterprise-blueprints.github.io/#performance)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Decision 6 is still open. Nothing here is built. It says what each side should become, and the build waits until the rest of the domains are designed.

Performance covers the yearly cycle between an employee and a supervisor: the plan, the reviews through the year, the rating, and what happens when the work isn't good enough. No module has any tables for it, so there's no crosswalk to generate. This page compares the library's domain with the modules around it instead.

It builds on the recommendations in the [Personnel and Learning design](personnel-and-learning.md), which the maintainer is using as working assumptions.

## In short

- **The final rating goes in the Workforce foundation.** Personnel and Separations both decide things from it. The appraisal behind it stays private in Performance.
- **Removing someone for poor performance uses the same record as discipline.** Misconduct already has that record and its four supporting tables. They should move to the foundation, before Misconduct's first release.
- **Rating scales are data, not a fixed list.** Agencies use different numbers of levels with different names.
- **Learning's audience record moves to the foundation too,** because Performance needs the same thing.
- **The library is missing the cycle itself.** It also keeps one rating per element, though its own rules have several people rating at different times.

## The foundation

### Performance Rating and Rating Level (new)

This settles the question the last design left open: where does the rating of record live?

| Who needs it | For what | In the library today |
| --- | --- | --- |
| Personnel | Step increases, awards and incentives | `ratingOfRecord`, copied into three records |
| Separations | The last three ratings, for the order of a layoff | `ratings`, a list on the retention register |
| Performance | Issuing it | `summaryLevel` on the appraisal |

**Performance Rating** is one final rating of one person: the employee, the period, the level, its kind (annual, probationary or other), the date it was issued, where it came from, and the rating it replaces if it was changed. It holds no comments and no element scores. Those stay on the appraisal, where fewer people can see them.

A record of its own also covers two cases that a link to an appraisal can't:

- An employee arrives with ratings from another agency.
- An agency installs Personnel without Performance and enters ratings by hand.

**Rating Level** is reference data: the level's name, its number, its scale, and whether it counts as acceptable. A step increase can then ask "is this acceptable?" without knowing what the agency calls its levels.

Step Increase, Award and Incentive each get a lookup to the rating they rest on.

### Adverse Action (moved from Misconduct)

The library describes a performance-based removal and a disciplinary action as separate records. Set side by side, they're the same process:

| Step | Performance-based removal | Misconduct's tables today |
| --- | --- | --- |
| An official proposes it | `proposedBy`, `proposedAt`, `effectiveNoEarlierThan` | Disciplinary Action: Proposing Official, Proposed Date, Effective Date |
| It rests on specific grounds | `instances`, `elements` | Disciplinary Charge |
| The employee sees the evidence | Not recorded | Material Relied On |
| The employee answers | `answer`, `answerDueAt`, `representative`, `medicalIssue` | Disciplinary Reply, and Reply Due Date |
| A different official decides | `decidingOfficial`, `decision`, `decidedAt` | Deciding Official, Decided Penalty, Decided Date |
| The employee challenges it | `appealRights`, `appealResult` | Appeal Rights, and Discipline Appeal |

**States often don't separate them at all.** [California's list of causes for discipline](https://codes.findlaw.com/ca/government-code/gov-sect-19572/) puts incompetency and inefficiency next to dishonesty and insubordination. One process handles them all.

So the five tables move to the Workforce foundation, under names that suit both uses:

| Today, in Misconduct | In the foundation |
| --- | --- |
| Disciplinary Action | Adverse Action, with a basis: conduct, performance or both |
| Disciplinary Charge | Adverse Action Ground |
| Disciplinary Material | Adverse Action Material |
| Disciplinary Reply | Adverse Action Reply |
| Disciplinary Appeal | Workforce Appeal, which also covers [appeals of other decisions](separations-and-retirement.md#workforce-appeal-wider-than-performances-design). *Changed December 29, 2026:* it's Core's [Decision Appeal](public-services.md#decision-appeal). |

Each module adds its own lookups. Misconduct adds its corrective action decision, and its allegation on a ground. Performance adds its improvement opportunity, and its element on a ground. Those lookups stay hidden from people who don't work the case, as Misconduct's are now. The access team moves with the tables, and so does the employee relations role, which becomes Workforce - Employee Relations Specialist.

**Why now:** neither Misconduct nor the foundation has been released, so moving the tables breaks nobody. After a release it means new tables and a data move.

### Workforce Audience (moved from Learning's design)

The last design gave Learning a record for who a requirement or path covers. Performance needs the same thing twice: an appraisal program covers some employees and not others, and a standard element suits certain organizations, occupations and grades.

One table in the foundation serves both. Each row names one group: everyone, an organization unit and those below it, a position, a job series or class, a grade, supervisors, or people who aren't employees. Learning and Performance each add lookups from it to their own records.

### What this costs

The foundation would grow from 5 tables to 14, counting the service agreement. Every Workforce module brings the whole foundation with it, so an agency that installs only Hiring gets tables it won't use. That's a fair price for not keeping three versions of a rating and two of a removal, but it's a reason to be slow to add more. The [Separations and Retirement design](separations-and-retirement.md#the-foundation) adds two, for 16.

## Performance, first round: the yearly cycle

| Record | What it holds |
| --- | --- |
| Appraisal Program | The rules for a group of employees: the rating scale, the least time someone must work under a plan before they're rated, and how long they have to ask for a change |
| Appraisal Cycle | One period of a program, with the due dates for plans, reviews and ratings. Can set different dates for one organization. |
| Appraisal | One employee's appraisal in one position: its kind, its period, the supervisor, the reviewing official, when the plan was issued and acknowledged, what the employee says they achieved, and its status. Uses the library's six states. |
| Performance Element | One thing the employee is rated on: its kind, its standard and the [goal](strategic-planning.md#core-one-new-table) it supports |
| Element Rating | One rating of one element: who gave it, when, the level, the reason, and whether it's a rating before a change or the final one |
| Progress Review | One conversation during the year, with the employee's comments and acknowledgment |
| Performance Note | An accomplishment, feedback, a shortfall or input from someone else, about one element. Shows when the employee saw it and how they answered. |

**Issuing the rating is the handoff.** When an appraisal is issued, a flow creates the foundation's Performance Rating. Personnel and Separations read that and never need to know Performance is installed.

**The appraisal has its own dates.** A cycle fills them in, but they can differ for one person. That covers someone who joins late, and states where the period starts from the employee's own date.

**Access is narrow.** An appraisal is shared with the supervisor and reviewing official through an access team, and moves when either one changes. The roles are Performance - Supervisor, Performance - Reviewing Official and Performance - Program Specialist. Employees see their own through a self-service app, which is [already in the backlog](../backlog.md#open-items) for Personnel.

## Second round: consistency and poor performance

| Record | What it holds |
| --- | --- |
| Standard Element | An approved element that supervisors can copy into plans |
| Unit Rating Review | A reviewing official's look at a whole unit's ratings before any are issued. Each appraisal records the level first proposed, and why it was sent back. |
| Rating Change Request | The employee's request, their reasons and the decision |
| Improvement Opportunity | A set time to bring the work up to standard: the notice, the dates, any extension and its reason, and the help promised |
| Improvement Element | One element in the opportunity, with the standard to reach and its own result |

Check-ins during an opportunity are performance notes that point to it.

**An opportunity that fails leads to an adverse action.** The specialist creates one in the foundation with performance as its basis, and each ground names the element and the instance. From there it runs as discipline does, and ends in a personnel action.

**Supervisor training stays in Learning.** The library's own rule says Learning assigns and tracks it, so Performance needs no table. Misconduct's anti-harassment training can work the same way.

## State and local agencies

| Where | Federal | State and local | What the design does |
| --- | --- | --- | --- |
| When the period runs | One cycle for the whole program | Sometimes each employee's own. [South Carolina](https://www.admin.sc.gov/sites/admin/files/Documents/StateHR/EPMS_Information_Summary.pdf) sets a review date for each person, and lets an agency choose one shared date instead. | The appraisal has its own dates, and the cycle is optional. |
| Rating scale | Up to five levels | Varies. [Wisconsin](https://dpm.wi.gov/Hand%20Book%20Chapters/WHRH_Ch_462.pdf) uses four. | Rating Level is reference data. |
| Probation | A separate certification | Often an evaluation. [Ohio](https://codes.ohio.gov/ohio-administrative-code/rule-123:1-29-01) rates twice during probation, and the last one says whether to keep the employee. | The appraisal and the rating have a kind, so a probationary one can support Personnel's probation decision. |
| Removal | Its own process for performance, with an opportunity to improve first | Often the same process as discipline | One adverse action, and the opportunity to improve is optional. |

The library tested this domain against Delaware and the Illinois State Treasurer. Both asked for reviews at times other than the end of the year, such as after a new hire or a promotion.

## Library changes

| Domain | Change | Why |
| --- | --- | --- |
| Performance | Add the appraisal program and its cycle | `req.reminders` has the specialist open a cycle, set its dates and vary them for one organization. No record holds any of that. `program` and `pattern` are fields on each appraisal. |
| Performance | Give each element more than one rating, with who gave it and when | `req.ratebeforechange` has a departing supervisor rate each element, and `req.rate` has the new one weigh it. The element has one `level`, and the earlier ones share a `levels` field on the progress review. |
| Performance | Name the position on an appraisal | `req.ratebeforechange` says an employee with two positions has an appraisal for each. The record names no position, and its relationship says there's one for each period. |
| Performance | Give an opportunity to improve a result for each element, and its check-ins | `req.assistance` ends with "a recorded result for each element". The record has one `result` and lists the rest in single fields. |
| Performance | Record why each rating was sent back in a unit review | `req.unitreview` needs a reason for each one. The record has one `sentBack` field for the unit. |
| Performance, Misconduct | Share one adverse action | They're the same process, and only Misconduct's records the material relied on. |
| Performance, Personnel, Separations | Share one rating record | Three domains copy it in different shapes. |
| Performance, Misconduct | Drop the supervisor training and training completion records, and use Learning's assignment | Performance's rule says Learning assigns and tracks the training. Misconduct's says completions come from the learning system. |
| Performance | Allow a period that starts from the employee's own date, and more than one kind of appraisal | South Carolina and Ohio need them, and both state tests asked for them. |

## Decisions

Every decision is approved except 6, which is undecided. The columns still go to the maintainer for review before anything is built.

1. **Put the final rating in the Workforce foundation,** with its levels as reference data. *Approved.*
2. **Move Misconduct's five disciplinary tables to the foundation** and use them for performance too. *Approved, before Misconduct is first released.*
3. **Call the shared record Adverse Action.** *Approved.* HR offices know the term, though strictly it doesn't cover a reprimand. "Proposed Action" is plainer, but reads oddly once the action is decided.
4. **Put the audience record in the foundation** instead of Learning. *Approved.*
5. **Keep every rating of an element,** not only the last. *Approved.*
6. **Decide what a goal is.** An element supports a goal, and Core has only organization initiatives, which are closer to projects. *Settled December 30, 2026:* a goal is a record in [Core](strategic-planning.md#core-one-new-table), and an element looks it up.
7. **Decide whether requests to reconsider share a record.** A rating change, a denied step increase and a waiver of what's owed all have much the same fields. *Approved: no.* Separations and Retirement turned out to have none, so each stays where it is.
