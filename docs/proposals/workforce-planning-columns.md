# Columns: Workforce planning

[Backlog](../backlog.md) · [Workforce planning design](workforce-planning.md) · [Positions, Hiring and Vetting columns](positions-hiring-vetting-columns.md) · [Personnel and Learning columns](personnel-and-learning-columns.md) · [Data load columns](data-load-columns.md) · [First reports](first-reports.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** The maintainer approved the [design](workforce-planning.md#decisions) the same day. This page has its tables and columns: nine tables with 140 columns, 11 more columns on tables we already approved, and five new choices. Its [decisions](#decisions) wait for the maintainer, and nothing here is built.

## In short

- **There's one more table than the design has: Staffing Target.** The design says targets are rows an agency can change, and gave them no table.
- **The link to the plan goes on each position asked for,** not on the whole request. One request can cover several lines of the plan.
- **A new version of the plan takes the links with it.** Otherwise the count of jobs used would start again at zero every quarter.
- **The quarter's numbers are saved ten working days after it ends.** Paperwork for the last week is often late.
- **Hiding small groups takes more than a blank.** If the sum still shows, anyone can work out the number that's missing.

**How to read it:** **R** means required. **P** means a person. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes.

## Positions: the staffing plan

The first round.

### Staffing Plan

One row is one version of one year's plan. **The position office's team owns it.**

**Name:** a title, such as "Staffing plan 2031, version 2".

| Column | Type | Notes |
| --- | --- | --- |
| Fiscal Period, R | Lookup to Core's Fiscal Period | The year |
| Organization Unit, R | Lookup to Organization Unit | The agency, or the part of it this plan covers |
| Version Number, R | Whole number | Worked out |
| Previous Version | Lookup to Staffing Plan | |
| Change Reason | Long text | Required from version 2 on |
| Is Current, R | Yes or no | Worked out. The latest approved version. |
| Full Time Equivalent Limit | Decimal | The most the agency may have |
| Starting Full Time Equivalent | Decimal | People on the year's first day |
| Expected Retirement Count | Whole number | |
| Expected Other Departure Count | Whole number | |
| Planned Full Time Equivalent | Decimal | Worked out from the lines |
| Pay Budget Amount | Currency | |
| Planned Cost Amount | Currency | Worked out from the lines |
| Method Notes, R | Long text | How the numbers were worked out |
| Approving Group | Text | Such as the committee's name |
| The approval | Four columns | |

**Approving it locks it,** along with its lines and targets. The approver sees a warning when the plan is over its limit, and a [server rule](../design-conventions.md#rules-and-worked-out-values) refuses the approval.

**It has no status of its own.** The approval and Is Current say everything.

### Staffing Plan Line

One row is one planned change. **The office's manager owns it until the plan is submitted,** and then the position office's team does.

**Name:** a number. The lookup view shows the office, the quarter and the job.

| Column | Type | Notes |
| --- | --- | --- |
| Staffing Plan, R | Lookup | |
| Previous Line | Lookup to Staffing Plan Line | The same line in the version before |
| Organization Unit, R | Lookup to Organization Unit | |
| Fiscal Period, R | Lookup to Core's Fiscal Period | The quarter |
| Staffing Change Kind, R | New choice | Fill, Add, Abolish |
| Position | Lookup to Position | When it's known |
| Job Series | Lookup to Job Series | This or the next one is required |
| Job Classification | Lookup to Job Classification | For state and local agencies |
| Pay Grade | Lookup to Pay Grade | |
| Position Designation | Core's choice | Career, Temporary, Term and so on |
| Planned Count, R | Whole number | |
| Full Time Equivalent Each, R | Decimal | Starts at 1 |
| Full Time Equivalent This Year | Decimal | A flow suggests it from the count and the quarter. Staff can change it. |
| Estimated Cost Amount | Currency | From the pay grade, not a person's salary |
| Hire From | New choice, Staffing Hire Source | Outside, Inside, Either |
| Is Mission Critical | Yes or no | Copied from the job |
| Is Technology Job | Yes or no | |
| Is Early Career | Yes or no | |
| Line Reason, R | Long text | Why it matters |
| Decision Status, R | Core's Item Decision Status | The committee can turn down one line and approve the rest |
| Decision Reason | Long text | |
| Used Count | Whole number | Worked out. Approved requests and reviews that point here. |

**A flow can only suggest the year's share.** Ten people who start in the fourth quarter count as 2.5. Abolishing an empty job changes nothing, and abolishing a filled one does, so a person has to look.

**What happens when a new version is approved:** the flow moves every link from the old line to the line that replaced it, and the old line keeps its last Used Count. A line with links can't be left out of a new version. It can be set to the number already used.

### Staffing Target

New, and not in the design. One row is one target for one plan. **The position office's team owns it.**

**Name:** a title.

| Column | Type | Notes |
| --- | --- | --- |
| Staffing Plan, R | Lookup | |
| Target Description, R | Long text | What's counted, and out of what |
| Legal Authority | Lookup to Core's Legal Authority | The rule that set it |
| Target Percent, R | Decimal | |
| Expected Percent | Decimal | What the plan should reach |
| Miss Reason | Long text | Required when Expected Percent is lower than Target Percent |
| Result Percent | Decimal | |
| Result Source | Text | Where the result came from, such as Hiring's report |
| Result Date | Date | |
| Sort Order | Whole number | |

**Staff type the result.** Positions can't read Hiring, so it can't work out how applicants were tested. The steps to fix a miss are Action Items.

### Staffing Progress

One row is one office and one quarter. **The office's manager owns it,** because they have to explain the difference.

**Name:** a number. The plan, the office and the quarter together are a key, so a flow that runs twice can't save two.

| Column | Type | Notes |
| --- | --- | --- |
| Staffing Plan, R | Lookup | |
| Organization Unit, R | Lookup to Organization Unit | |
| Fiscal Period, R | Lookup to Core's Fiscal Period | The quarter |
| Counted Date, R | Date | The quarter's last day |
| Position Count | Whole number | |
| Filled Count | Whole number | |
| Frozen Count | Whole number | As of the day it's saved |
| Vacant Count | Whole number | |
| Full Time Equivalent Filled | Decimal | |
| Planned Hire Count | Whole number | Fill and Add lines |
| Planned Outside Hire Count | Whole number | |
| Outside Hire Count | Whole number | |
| Inside Hire Count | Whole number | |
| Planned Abolish Count | Whole number | |
| Abolished Count | Whole number | |
| Retirement Count | Whole number | |
| Other Departure Count | Whole number | |
| Difference Reason | Long text | |
| Explained By, P | Lookup to User | |
| Explained Date | Date | |

**Every count is worked out,** using the meanings on the [reports page](first-reports.md#what-each-number-means).

**Why wait ten working days?** The design saves the row on the quarter's last day. But a hire on that day may not be processed for a week, and the row never changes afterward. Positions and assignments have dates, so the flow can still count that last day. Only Frozen Count can't look back.

**The office gets the row after that,** and someone explains it when the plan and the result differ. The counts stay locked.

## Positions: the forecast

The second round.

### Workforce Forecast

One row is one kind of job, in one office, for one future year. **The position office's team owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Organization Unit, R | Lookup to Organization Unit | |
| Includes Units Below, R | Yes or no | |
| Job Series | Lookup to Job Series | This or the next one is required |
| Job Classification | Lookup to Job Classification | |
| Fiscal Period, R | Lookup to Core's Fiscal Period | The year being forecast |
| Year Before | Lookup to Workforce Forecast | The same group, one year earlier |
| Counted Date, R | Date | When the numbers below were worked out |
| Starting People Count | Whole number | Worked out. People today, or what Year Before ends with. |
| Can Retire Count | Whole number | Worked out. Blank for a small group. |
| Retiring Percent | Decimal | The share of them who leave in a year, from the agency's own past |
| Other Leaving Percent | Decimal | From the agency's own past |
| Expected Departure Count | Decimal | Worked out. One number for both. |
| Planned Hire Count | Whole number | From the plan, or typed for later years |
| Expected People Count | Decimal | Worked out |
| Staffing Need Method, R | New choice | From The Work, Set By A Rule, Judgment |
| Weekly Work Amount | Decimal | Such as 400 tickets |
| Work Unit Name | Text | Such as "ticket" |
| Hours For Each | Decimal | |
| Weekly Hours Per Person | Decimal | |
| Needed People Count, R | Decimal | Worked out when the method is From The Work |
| Need Details | Long text | Where the numbers came from |
| Gap Count | Decimal | Worked out. Needed, less expected. |
| Gap Plan | Long text | What we'll do about it |
| Finalized Date | Date | Locks the row |

**The federal example works:** 400 tickets a week, at half an hour each, is 200 hours. At 40 hours a person, that's five people.

**How small groups stay hidden:**

- **Under ten people,** Can Retire Count is blank, and the departures use one share for the whole agency. If they used the group's own number, anyone could work backward to it.
- **When everyone in a group could retire,** the count is blank too, whatever its size.
- **One gap is left.** If a division has 24 people and two of its three offices have rows, subtraction gives the third. The flow leaves the count blank on an office's row when the offices beside it would give away a small one.

### Succession Review

One row is one hard-to-replace job in one year. **The head of the office owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Organization Unit, R | Lookup to Organization Unit | |
| Job Series | Lookup to Job Series | |
| Job Classification | Lookup to Job Classification | |
| Position | Lookup to Position | Only when one position is the critical one |
| Fiscal Period, R | Lookup to Core's Fiscal Period | The year |
| Criticality Level, R | Core's Simple Degree | How much would stop without it |
| Replacement Difficulty, R | Core's Simple Degree | |
| Critical Reason, R | Long text | About the work, never about the person in it |
| Ready Now Count | Whole number | How many people could step in today |
| Ready Later Count | Whole number | Within two years |
| Knowledge Sharing Plan | Long text | How what people know gets written down or passed on |
| Planning Result | New choice | New, Worse, Same, Better, Resolved. Compared with last year. |
| Previous Review | Lookup to Succession Review | |
| Reviewed By, P | Lookup to User | |
| Review Date | Date | |
| Next Review Date | Date | |

**The form says not to name anyone,** neither the person who might leave nor the people who could step in.

**When Position is filled in, everyone knows who's in the job.** So a review like that stays with the office and the personnel office.

## Workforce foundation: skills

The third round.

### Job Skill

One row is one skill that a kind of job needs. **The agency owns the list.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Competency, R | Lookup to Core's Competency | |
| Needed Level, R | Core's Proficiency Level | |
| Obligation Level, R | Core's choice | Required, Recommended and so on |
| Start Date, End Date | Date | |
| Skill Notes | Long text | |

**Which jobs need it** comes from [Workforce Audience](personnel-and-learning-columns.md#workforce-audience), which gains a link to Job Skill. One skill can cover several groups.

### Person Skill

One row is one person, one skill and one year. **The supervisor owns it,** and a flow hands it over when the supervisor changes. The learning office reads them all, and the person reads their own.

**Name:** a number. The person, the skill and the year together are a key.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Competency, R | Lookup to Core's Competency | |
| Fiscal Period, R | Lookup to Core's Fiscal Period | The year |
| Own Level | Core's Proficiency Level | |
| Own Level Date | Date | |
| Supervisor Level | Core's Proficiency Level | |
| Supervisor Level Date | Date | |
| Rated By, P | Lookup to User | |

**There's no place for notes.** Comments would turn this into a performance review.

**Core's Proficiency Level needs one more value, Not Yet.** It starts at Beginner today, so nobody can say they don't have a skill. Hiring's built tables use the same choice, and one more value doesn't change their rows.

### Skill Gap

One row is one skill that one kind of job is short of, in one year. **The learning office's team owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Competency, R | Lookup to Core's Competency | |
| Organization Unit | Lookup to Organization Unit | Blank means the whole agency |
| Job Series | Lookup to Job Series | |
| Job Classification | Lookup to Job Classification | |
| Fiscal Period, R | Lookup to Core's Fiscal Period | The year |
| People In Group Count | Whole number | Worked out |
| Needed People Count, R | Whole number | |
| Skilled People Count | Whole number | Worked out. People at the needed level, by their supervisor's answer. |
| Not Rated Count | Whole number | Worked out |
| Gap Count | Whole number | Worked out. Needed, less skilled. |
| Gap Importance, R | Core's Simple Degree | |
| Skill Gap Remedy | New choice | Training, Hiring, Both, Outside Help, Change The Work |
| Remedy Details | Long text | |
| Planning Result | The new choice above | |
| Previous Gap | Lookup to Skill Gap | |

**Not Rated Count keeps it honest.** A group where nobody answered would otherwise look like a group with no skills.

**A gap in a group of fewer than ten stays with the learning office.** In a team of two, the count says who can't do the job. Anyone else sees it only as part of a bigger group.

## Changes to other tables

| Table | Change |
| --- | --- |
| [Position Request](positions-hiring-vetting-columns.md#position-request) | In Staffing Plan goes away |
| [Position Request Item](positions-hiring-vetting-columns.md#position-request-item) | Gains Staffing Plan Line, and Outside Plan Reason. One of the two is required before anyone can approve it. |
| [Vacancy Review](positions-hiring-vetting-columns.md#vacancy-review) | Gains the same two |
| Core's [Funding Confirmation](core-columns.md#funding-confirmation) and [Required Report](core-columns.md#required-report) | Each gains Staffing Plan, from Positions |
| Core's Action Item | Gains Staffing Target, Workforce Forecast and Succession Review from Positions, and Skill Gap from the foundation |
| Workforce Audience | Gains Job Skill |
| Core's Proficiency Level | Gains Not Yet |

**Why the item and not the request?** The approved design put the link on Position Request. A reorganization can ask for an inspector, a clerk and an abolished job in one request, and those are three lines. Five identical jobs are five items that share one.

**Two people can use up a line at the same moment.** Used Count is worked out after the save, so a line can go one over. The approver sees it in a view, and it isn't worth blocking.

**Already approved, and now on their own pages:** [four columns that the reports need](first-reports.md#what-the-sketches-found-missing). They go in step 3, ahead of all this.

## Who can see what

| Table | Who reads it |
| --- | --- |
| Staffing Plan, Line, Target, Progress | Everyone with a Positions role for their own office. The position office reads all. |
| Workforce Forecast | The position office and the heads of offices |
| Succession Review | The office that owns it, and the position office |
| Job Skill | Everyone |
| Person Skill | The person, their supervisor and the learning office |
| Skill Gap | The learning office. Everyone with a Learning or Positions role, for groups of ten or more. |

**The flow that counts retirements** is the only thing here that reads the hidden date on [Employment Record](data-load-columns.md#employment-record).

## Tested against real cases

| What they need | These columns |
| --- | --- |
| **Federal guidance:** hires by quarter and office, outside and inside, critical, technology, early career | Yes, all on the line |
| Three targets, with a reason for a miss | Yes, each one a row |
| **The federal template:** this year's staff to next year's | Yes, except that buyouts aren't counted apart |
| How each number was worked out | Yes, Method Notes and Need Details |
| **Texas's guide:** who you have, who you'll need, the gap, and what to do | Yes |
| How experienced people pass on what they know | Yes, Knowledge Sharing Plan |
| **Oregon:** critical jobs, and what changed since last year | Yes |
| **Nuclear Regulatory Commission:** five years ahead | Yes, five rows linked by Year Before |
| Skills rated every year | Yes |
| **Honolulu:** a vacancy list nobody could trust | Partly. The counts come from the records, so they're only as good as the positions list. |

## Decisions

These wait for the maintainer.

1. **Add Staffing Target, a ninth table.** I recommend it. The other way is three fixed sets of columns on the plan, for a memo that will change.
2. **Put the link to the plan on Position Request Item,** not on the request. I recommend it.
3. **Move the links when a new version is approved.** I recommend it. The cost is that an old version's lines show only their last count, and not the requests behind it.
4. **Save the quarter ten working days after it ends.** I recommend it. This changes the approved design, which said the last day.
5. **Hide a small group's share as well as its count.** I recommend it. Small offices get a rougher forecast.
6. **Leave comments off Person Skill.** I recommend it.
7. **Add Not Yet to Core's Proficiency Level.** I recommend it.
8. **Keep a small group's skill gap with the learning office.** I recommend it.
9. **Add the new choices:** Staffing Change Kind, Staffing Hire Source and Staffing Need Method in Positions, and Planning Result and Skill Gap Remedy in the foundation. I recommend it.
10. **Take Retirement Eligibility off [Service Milestone](personnel-and-learning-columns.md#service-milestone)'s types.** I recommend it. With it, the personnel office has a list of who could retire, which the design says nobody should have. An approved change would even fill that date in from Employment Record. The cost is that nobody gets a reminder to send someone their retirement papers early.

## What hasn't been checked

- **Nothing was tried in Dataverse.** I'd try two things first: moving the links to a new version, and the rule about offices that sit side by side.
- **How long paperwork really takes.** Ten working days is a guess. It should be a setting.
- **The law on retirement dates,** and **whether a union has to agree** to rating skills. Both are in the [design](workforce-planning.md#what-hasnt-been-checked).
- **Whether staff without a license can rate their own skills.** They'd need a form, and that [test](staff-without-a-license.md) hasn't run.
- **Forms, views, roles and flows.** Those come with the build.
