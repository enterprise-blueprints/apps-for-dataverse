# Columns: Strategic Planning

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Strategic planning design](strategic-planning.md) · [Core's columns](core-columns.md) · [Internal Controls columns](internal-controls-columns.md) · [Staff without a license](staff-without-a-license.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 14 in the build order: all three rounds of Strategic Planning. That's 10 tables and 182 columns, with 19 new choices. The goals themselves are Core's [Strategic Goal](core-columns.md#strategic-goal), which is already approved.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** All ten tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **The row for a number exists before the number does.** A flow makes it when the period ends, with a due date. That's the only way to see what's missing.
- **Each result keeps the two numbers it came from,** and the definition it used. Then anyone can work it out again.
- **A measure can count toward more than one goal.** One is its main goal, and a link holds the others. That settles a question the design left open.
- **Everyone on staff can see a result that isn't approved yet.** It's marked, and no report counts it. Hiding it would take more than it's worth.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

No module covers this today, so nothing moves. A user or team owns every table here. Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

## First round: plans, measures and results

Six tables. It needs only Core, with Strategic Goal built.

### Strategic Plan

**The planning officer owns it.** One row is one plan, for the whole agency or one part of it.

**Name:** a title, such as "2026 to 2030 strategic plan".

| Column | Type | Notes |
| --- | --- | --- |
| Strategic Plan Type, R | New choice | Whole Agency, One Office, One Topic |
| Parent Strategic Plan | Lookup | The agency's plan, for an office's |
| Organization Unit, R | Lookup | Whose plan it is |
| Start Date, End Date, R | Date | |
| Mission Statement | Long text | |
| Outside Factors | Long text | What the agency can't control that could get in the way |
| Who Was Asked | Long text | And what changed because of it |
| Legal Authority | Lookup | The law that asks for a plan |
| Strategic Plan Status, R | New choice | Draft, Out For Comment, Adopted, Replaced, Ended |
| Adopted Date | Date | |
| Formal Decision | Lookup | How it was adopted |
| Document | Lookup to Core's Document | |
| Public URL | Link | |
| Is Public | Yes or no | |
| Replaces Strategic Plan | Lookup | |
| Next Review Date | Date | |

**A yearly plan isn't another row.** What changes each year is the targets, and each target has its own period.

### Performance Measure

**The person who answers for the number owns it.** That's one person, even when several offices add to it.

**Name:** a title, such as "Serious crashes each year".

| Column | Type | Notes |
| --- | --- | --- |
| Measure Number | Text | The budget office's code, if it has one |
| Strategic Goal | Lookup | The main one. This or Program is filled in. |
| Program | Lookup | For a measure of ongoing work |
| Performance Measure Type, R | New choice | Outcome, Output, Efficiency, Quality, Customer Service, Input, Background. Background has no target. |
| Why It Matters, R | Long text | How it shows the goal is being reached |
| Measure Unit, R | New choice | Number, Percent, Rate, Days, Hours, Dollars, Score |
| Unit Words | Text | Such as "for every 100,000 people" |
| Good Direction, R | New choice | Higher, Lower, In A Range, Neither |
| Part Of Measure | Lookup to Performance Measure | For one district's or office's share |
| Year Total Method, R | New choice | Add The Periods, Use The Last One, Work It Out Again, Only Once A Year |
| Report Frequency, R | Core's Schedule Frequency | |
| Days To Report, R | Whole number | How long after a period ends |
| Organization Unit, R | Lookup | |
| Reporter Person, R, P | Lookup to Contact | They enter the number, and may not have a license |
| Result Approver, R, P | Lookup to User | Never the reporter |
| Yellow Within Percent, R | Decimal | A miss this small is yellow. A bigger one is red. |
| Explain At Percent, R | Decimal | A result this far off needs a reason, even when it's better than the target |
| Reported To, R | New choice, several allowed | Staff Only, Public, Governing Body, Legislature, Budget Office, Federal Agency, Funder |
| Is Key Measure | Yes or no | |
| Legal Authority | Lookup | The law that requires it |
| Start Date, R | Date | |
| End Date | Date | |
| End Reason | Long text | Required when it ends |
| Replaces Performance Measure | Lookup | |
| Performance Measure Status, R | New choice | Draft, Active, Ended |

**A many-to-many link** to Strategic Goal holds the other goals it counts toward. Reports count a measure once, under its main goal.

**It can't become active** without a definition and a reporter.

### Measure Definition

**The measure's owner has it too.** One row is one way of working out the number, from a date. **It locks when it's approved.**

**Name:** parts. The measure's name and the start date.

| Column | Type | Notes |
| --- | --- | --- |
| Performance Measure, R | Lookup | |
| What Counts, R | Long text | |
| What Doesn't Count | Long text | |
| Calculation Steps, R | Long text | |
| Top Number Means | Text | Such as "requests answered in five days" |
| Bottom Number Means | Text | Such as "all requests". Empty when it's a plain count. |
| Multiply By | Decimal | 100 for a percent |
| Data Source, R | Long text | Which system, list or report, and how to pull it |
| Known Limits, R | Long text | "None known" is an answer |
| Data Delay | Text | Such as "two quarters behind" |
| How It's Checked, R | Long text | Before the number is sent |
| Breaks The Trend, R | Yes or no | Whether older results still compare |
| Change Reason | Long text | Required after the first one |
| Start Date, R | Date | |
| End Date | Date | Worked out from the next one |
| The approval | Four columns | |

### Measure Target

**The measure's owner has it.** One row is the level to reach in one period. **It locks when it's approved,** and a change is a new row.

**Name:** parts. The measure's name and the period.

| Column | Type | Notes |
| --- | --- | --- |
| Performance Measure, R | Lookup | |
| Fiscal Period, R | Lookup | |
| Target Number, R | Decimal | |
| Target High Number | Decimal | For a range |
| Target Kind, R | New choice | Expected, Stretch |
| Starting Number | Decimal | Where things stood |
| Starting Fiscal Period | Lookup to Core's Fiscal Period | When that was |
| How It Was Set, R | Long text | Including the money it assumes |
| Comparison Number | Decimal | What others get |
| Comparison Source | Text | Required with the number |
| Replaces Measure Target | Lookup | |
| Change Reason | Long text | Required when it replaces one |
| Is Current | Yes or no | Worked out |
| The approval | Four columns | |

### Measure Result

**The measure's owner has it until it's ready, then the approver does.** One row is one number for one period. A flow makes the row when the period ends. **It locks when it's approved.**

**Name:** parts. The measure's name and the period.

| Column | Type | Notes |
| --- | --- | --- |
| Performance Measure, R | Lookup | |
| Fiscal Period, R | Lookup | |
| Due Date, R | Date | Worked out from Days To Report |
| Measure Definition, R | Lookup | Worked out. The one in force that period. |
| Measure Target | Lookup | Worked out. Empty for a background measure. |
| Top Number, Bottom Number | Decimal | Required when the definition names them |
| Result Number | Decimal | Worked out when there are parts, and typed in when there aren't |
| Year To Date Number | Decimal | Worked out |
| Is Preliminary, R | Yes or no | The final number will come later |
| Percent Off Target | Decimal | Worked out |
| Worked Out Rating | New choice | Green, Yellow, Red, No Target, No Number |
| Changed Rating | The same choice | Both ratings show |
| Rating Change Reason | Long text | Required with a change |
| Rating Changed By, P | Lookup to User | |
| Result Comments | Long text | What the number means |
| Miss Reason | Long text | Required past Explain At Percent |
| Has Dated Plan | Yes or no | Worked out. It looks for an Action Item with an owner and a date. |
| No Number Reason | New choice | Not Ready Yet, System Problem, Nobody Collected It, Too Few To Show, Other |
| No Number Explanation | Long text | |
| Number Expected Date | Date | |
| Entered By Person, P | Lookup to Contact | |
| Entered Date | Date | |
| Staff Question | Lookup to Process Automation's Staff Question | How they were asked, if by email |
| Document | Lookup to Core's Document | The list or report behind the number |
| Corrects Measure Result | Lookup | |
| Correction Reason | Long text | Required when it corrects one |
| Is Current | Yes or no | Worked out |
| Measure Result Status, R | New choice | Due, Late, Waiting For Approval, Sent Back, Approved, Can't Be Reported |
| The approval | Four columns | |

**A plan to fix a miss** is Core's Action Item. Its Regarding column points to the result, so it needs no new lookup.

### Goal Update

**The goal's leader owns it.** One row is their own account of one period. A flow makes it, so a missing one shows.

**Name:** parts. The goal's name and the period.

| Column | Type | Notes |
| --- | --- | --- |
| Strategic Goal, R | Lookup | |
| Fiscal Period, R | Lookup | |
| Due Date, R | Date | |
| What Got Done | Long text | Required to send it |
| What's Next | Long text | Required to send it |
| Help Needed | Long text | |
| Goal Outlook | New choice | On Track, Slipping, Off Track, Reached. Required to send it. |
| Goal Update Status, R | New choice | Due, Late, Sent |
| Sent Date | Date | |
| Sent By, P | Lookup to User | |

## Second round: reviews and checks

Two tables.

### Goal Review

**The planning office's team owns it.** Only leaders and that office can read it. It's leadership's judgment of one goal on one date.

**Name:** parts. The goal's name and the review date.

| Column | Type | Notes |
| --- | --- | --- |
| Strategic Goal, R | Lookup | |
| Goal Review Kind, R | New choice | Quarterly, Yearly, Special |
| Fiscal Period | Lookup | |
| Reviewed Date, R | Date | |
| Led By, R, P | Lookup to User | |
| Goal Update | Lookup | What the goal's leader said |
| Goal Outlook | The same choice as on Goal Update | Required to finish |
| What The Evidence Shows | Long text | |
| Evidence Is Enough | Yes or no | |
| What's In The Way | Long text | |
| Decision Made | Long text | Required to finish. "No change" is an answer. |
| Public Summary | Long text | What a report can use |
| Next Review Date | Date | |
| Goal Review Status, R | New choice | Planned, Finished, Canceled |

The follow-up is Core's Action Items.

### Measure Check

**The person checking owns it.** They can't be the reporter, the approver or the measure's owner.

**Name:** parts. The measure's name and the check date.

| Column | Type | Notes |
| --- | --- | --- |
| Performance Measure, R | Lookup | |
| Measure Result, R | Lookup | The one being tested |
| Checked By, P | Lookup to User | |
| Checker Account, P | Lookup to Account | For an outside auditor. One of the two is filled in. |
| Check Date, R | Date | |
| Reported Number, R | Decimal | Copied |
| Recalculated Number | Decimal | Empty when it can't be worked out |
| Difference Percent | Decimal | Worked out |
| Allowed Difference Percent, R | Decimal | 5 in Texas |
| Followed The Definition | Yes or no | Required to finish |
| Proof Was Kept | Yes or no | Required to finish |
| Steps Are Written Down | Yes or no | Required to finish |
| Sample Size, Sample Errors | Whole number | |
| Measure Check Verdict | New choice | Certified, Certified With Concerns, Wrong, Couldn't Be Checked |
| Check Notes | Long text | |
| Document | Lookup to Core's Document | |

**A failed check starts a Corrective Action,** which gains a lookup back to it.

## Third round: what was published

Two tables.

### Performance Report

**The person putting it together owns it.** One row is one published report.

**Name:** a title, such as "2027 performance report".

| Column | Type | Notes |
| --- | --- | --- |
| Performance Report Kind, R | New choice | Yearly, Quarterly, Budget, Special |
| Organization Unit, R | Lookup | |
| Strategic Plan | Lookup | |
| Fiscal Period, R | Lookup | |
| Past Periods Shown, R | Whole number | Five earlier years for a federal agency |
| Required Report | Lookup to Core's Required Report | So it's on the agency's calendar |
| Report Summary | Long text | |
| Figures Copied Date Time | Date and time | After this, its numbers don't change |
| The approval | Four columns | |
| Document | Lookup to Core's Document | |
| Published Date | Date | |
| Public URL | Link | |
| Corrects Performance Report | Lookup | |
| Correction Notice | Long text | What readers are told |
| Performance Report Status, R | New choice | Draft, Waiting For Approval, Published, Corrected |

### Performance Report Figure

**The report's owner has it.** One row is one measure in one period, exactly as published. **It locks when the report is published.**

**Name:** parts. The measure's name as published and the period.

| Column | Type | Notes |
| --- | --- | --- |
| Performance Report, R | Lookup | |
| Performance Measure, R | Lookup | |
| Measure Result | Lookup | |
| Fiscal Period, R | Lookup | |
| Published Measure Name, R | Text | |
| Published Goal Name | Text | |
| Published Number | Text | Text, so "not available" and "fewer than 10" fit |
| Published Target | Text | |
| Published Rating | The rating choice | |
| Published Explanation | Long text | Why it missed, or why there's no number |
| Trend Note | Text | Such as "counted differently before 2026" |
| Sort Order | Whole number | |

## Links and columns these add

| Table | Gains |
| --- | --- |
| Strategic Goal, in Core | Strategic Plan, from this module. How We'll Get There, a long text in Core itself. |
| Action Item, in Core | Is Public, for a milestone that gets published |
| Corrective Action, in Core | Measure Check, from round 2 |

That's 4 columns. **How We'll Get There and Is Public change approved Core tables.** The [federal law](https://www.law.cornell.edu/uscode/text/5/306) and [Washington's](https://app.leg.wa.gov/RCW/default.aspx?cite=43.88.090) both ask how each goal will be reached, and nothing held the answer.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Federal strategic plans](https://www.law.cornell.edu/uscode/text/5/306):** a mission, goals, and how the agency will reach them | Yes. How We'll Get There was added by this test. |
| Outside factors, and whose views were asked for | Yes. Both were added by this test. |
| The program evaluations behind the goals | No. The design leaves out the federal evidence plan. |
| **[Federal yearly plans](https://www.law.cornell.edu/uscode/text/31/1115):** a target for each year, milestones and a named leader | Yes |
| A balanced set of measures: results, efficiency, output and customer service | Partly. It records each kind. Someone has to judge the balance. |
| For each number, how it's checked, its source, its limits, and how the agency makes up for them | Yes, in the definition. Making up for a limit goes in How It's Checked. |
| A goal that can't be measured, described in words instead | Partly. Goal Update and Goal Review hold words, and nothing marks it as approved by the White House budget office. |
| The biggest management problems, each with an official and measures | Yes, as goals of their own |
| **[Federal yearly reports](https://www.whitehouse.gov/wp-content/uploads/2025/08/s240.pdf):** five earlier years, and why a target was missed | Yes |
| **[Federal reviews](https://www.whitehouse.gov/wp-content/uploads/2025/08/s260.pdf):** the likelihood of success, the risks, and whether there's enough evidence | Yes. Evidence Is Enough was added by this test. |
| **[Texas](https://sao.texas.gov/Reports/Main/23-314.pdf):** an explanation when a result is 5 percent or more off, either way | Yes. Explain At Percent was added by this test. |
| Four verdicts when a measure is audited | Yes |
| **[New Mexico](https://www.nmlegis.gov/handouts/LHHS%20061626%20Item%203%20Performance%20Measures%20&%20Reporting.pdf):** quarterly numbers within 30 days, and a color | Yes |
| Some measures that only explain, with no target | Yes, as Background. Added by this test. |
| **[Idaho](https://dfm.idaho.gov/?p=574):** how each target was set | Yes. How It Was Set was added by this test. |
| A statement from the director that the numbers were checked | Yes, as the report's approval |
| **[Louisiana's form for each measure](https://www.doa.la.gov/media/oe4ayhbd/performance_indicator_documentation_sheet.pdf):** its kind, why it was chosen, its source, formula, limits and a responsible person | Yes. Why It Matters and Data Delay were added by this test. |
| Whether it can be split by region | Yes, with Part Of Measure. Added by this test. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Texas Facilities Commission](https://sao.texas.gov/Reports/Main/25-015.pdf): definitions not followed, and no approved procedures | Partly. Each result names its definition, and a check asks both questions. It can't make anyone follow one. |
| The data behind the numbers was incomplete | Partly. Each result can hold the list it came from. |
| [San Diego](https://www.sandiego.gov/sites/default/files/2025-10/26-03-performance-audit-of-the-city-s-key-performance-indicators.pdf): missed targets with no reason given | Yes. It won't go for approval without one. |
| Hoped-for and expected targets mixed together | Yes, with Target Kind |
| No way to compare with other cities | Yes, with Comparison Number. Added by this test. |
| [New Mexico's report cards](https://www.nmlegis.gov/Entity/LFC/Documents/Agency_Report_Cards/04%20690%20FY26%20Q4_CYFD_Final.pdf): is there a plan, with dates, and someone responsible? | Yes, with Has Dated Plan |
| [Winston-Salem](https://cityofws.org/DocumentCenter/View/23976/RFP---Enterprise-Performance-Management-System?bidId=): approval for numbers typed by hand | Yes |
| A trail when a goal or a measure changes | Yes, in the change history and the locked rows |
| Measures linked to strategies, programs, departments, initiatives and funding | Partly. Initiatives go through the goal, and funding goes through the program. |
| Weights on measures | No. A weighted score hides what's wrong, and the design avoids one. |
| Maps of results | No |
| Statistics and forecasts | No. The design leaves them out. |
| [Danville, Virginia](https://danville-va.gov/DocumentCenter/View/39492/RFP-25-26-077-Citywide-Planning-7-17-2026?bidId=): action plans for 16 departments under one city plan | Yes, with Parent Strategic Plan. Added by this test. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Everyone on staff can see a result waiting for approval | The design hid it. In Dataverse, access comes from a role, an owner or sharing, and not from a status. Views would leave these rows out, and the status is always on the record. |
| A measure can count toward several goals | The design wasn't sure one was enough. Winston-Salem asks for this. |
| Report Figure is now Performance Report Figure | Oversight has an Office Report Figure, so the short name doesn't say which report |
| The program can stand in for the goal | Washington wants measures for each major activity in the budget, whether or not a goal names it |
| Published numbers are text | A published report can say "not available", and that has to be kept too |

## Library changes

The domain isn't in the library yet. Its outline gains four things:

| Process | Add |
| --- | --- |
| Write the plan | A department's plan under the agency's |
| Choose measures | How the year's total is worked out, and how the target was set |
| Report results | What happens when there's no number |
| Check the measures | The four verdicts, and keeping the proof |

## Decisions

Every decision is approved.

1. **Build the first round,** six tables, with these columns. *Approved.*
2. **Build the second round,** two tables. *Approved.*
3. **Build the third round,** two tables. *Approved.*
4. **Let all staff see results that aren't approved yet,** clearly marked. *Approved.* This changes the approved design. The other choice is to let only the planning office, the reporter and the approver read the table, and have everyone else see numbers in published reports.
5. **Let a measure count toward several goals,** with one main goal. *Approved.*
6. **Make the rows for results and updates ahead of time,** so a missing one shows as late. *Approved.* It means rows with nothing in them.
7. **Rename Report Figure to Performance Report Figure.** *Approved.*
8. **Add the 4 columns to Core's tables.** *Approved.* This changes approved Core columns.
9. **Add the 19 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** The flow that makes a row for every measure and period is the part to test first.
- **Emailed questions.** The [test](staff-without-a-license.md#a-test-for-you-to-approve-later) hasn't run. Many people who report one number a quarter won't have a license.
- **The names.** Seven tables put their names together from other records, and that hasn't been tried.
- **Fiscal periods.** A measure that follows the school year or the federal year needs its own periods in Core. I didn't check how the two kinds look side by side.
- **Small numbers.** A count of three can identify someone. "Too Few To Show" holds the number back from reports, but staff could still see the parts.
- **Forms, views, charts, roles and flows.** Those come with the build.
