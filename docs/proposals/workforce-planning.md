# Design: Workforce planning

[Backlog](../backlog.md) · [Positions and Hiring](positions-and-hiring.md) · [Personnel and Learning](personnel-and-learning.md) · [Data from other systems](data-from-other-systems.md) · [First reports](first-reports.md) · [Positions crosswalk](../crosswalks/positions.md) · [Build order](patterns-and-build-order.md)

**Written January 1, 2027.** The maintainer [asked for this design](what-agencies-are-buying.md#decisions) the same day. **The maintainer approved every [decision](#decisions) the same day.** Nothing here is built. It names tables. Their [columns](workforce-planning-columns.md) are approved too, and they change three things here, marked below.

**Workforce planning** answers three questions. Which jobs will we fill this year? How many people will we need in a few years, and how many will still be here? Do they have the right skills?

## In short

- **No new module.** Six tables go in Positions, and three about skills go in the Workforce foundation, because Learning needs them too.
- **Three rounds:** the year's staffing plan, then the longer forecast, then skills.
- **The plan has to be checked all year.** Each request for a position, and each decision to fill a vacancy, points to the line of the plan it uses.
- **Nobody types how many people were hired.** That comes from personnel actions.
- **A forecast is about a group, never a person.** It says four people in a job could retire, and not which four.
- **One approved column changes.** Position Request has a yes or no for "in the staffing plan", and it becomes a link.

## What the rules ask for

| Who | What they ask for |
| --- | --- |
| Federal agencies, by [executive order](https://www.govinfo.gov/content/pkg/DCPD-202501016/html/DCPD-202501016.htm) | A staffing plan each fiscal year, an update each quarter, and a committee of senior officials that approves each position created or filled |
| The personnel office's [guidance for 2027](https://www.opm.gov/chcoc/latest-memos/guidance-on-annual-staffing-plans.pdf) | A forecast of hires by quarter and by part of the agency. It splits them into outside and inside, critical jobs, technology jobs and people early in their careers. It also sets three targets, and asks for a reason and quarterly milestones when an agency will miss one. |
| A [proposed federal rule](https://public-inspection.federalregister.gov/2026-13441.pdf), July 2026 | The same plan and updates as a regulation, aimed at skill gaps and succession. The guidance from later that month says it isn't final. |
| [Texas](https://texas.public.law/statutes/tex._gov't_code_section_2056.0021) | A workforce plan that covers critical staffing and training needs, and how experienced people pass on what they know |
| Texas's [planning guide](https://sao.texas.gov/Reports/Main/17-708.pdf) | Look at who you have, work out who you'll need, compare the two, and choose what to do |
| [Oregon](https://www.oregon.gov/das/strategy/Documents/2026_3_31_Expectations_Final.pdf) | A succession plan every year, which names the critical jobs with little backup |

**The federal list will change.** Its targets for 2027 are 60%, 33% and 100%, and they come from one memo. So the design holds targets as rows an agency can change, and doesn't build them in.

## What goes wrong

**Agencies cut or hire without a plan.** In 2026, [Congress's auditors](https://files.gao.gov/reports/GAO-26-108427/index.html) found that FEMA reduced its staff without looking at who it had, who it would need, or the gap. More than 4,300 people left in fiscal 2025, about 17% of its workforce.

**The plan doesn't steer anything.** The library describes a plan built once a year for a deadline, and then ignored when people hire.

**Nobody knows how many jobs are empty.** [Honolulu's auditors](https://www8.honolulu.gov/oca/wp-content/uploads/sites/39/2024/03/DHR_Audit_Final_Report.pdf) wanted to study the city's 2,458 vacancies. They tested 24 forms first. Depending on the column, 67% to 96% of the entries were missing or wrong, so they gave up on the rest. The city also had no formal way to abolish old positions, which may have skewed its vacancy rate.

**Retirements come as a surprise.** [California's auditor](https://information.auditor.ca.gov/reports/summary/2015-608) found in 2015 that three departments weren't measuring whether their planning worked. It told them to track retirements among leaders and technical staff.

## The staffing plan: first round

Four tables, in Positions.

| Table | What it holds |
| --- | --- |
| Staffing Plan | One version of one year's plan, for the agency or a part of it: the most full-time equivalents allowed, the pay budget, the targets and why any will be missed, who approved it, and the version it replaces |
| Staffing Plan Line | One planned change: fill, add or abolish. It has the office, the quarter, the job, how many, the cost, the reason it matters, and whether the person should come from outside. |
| Staffing Progress | One office and one quarter: what was planned, what happened, and why they differ. *Changed later that day:* it's saved ten working days after the quarter ends, and counts its last day. |
| Staffing Target | *Added later that day.* One target for one plan, what the agency expects to reach, and why it will miss |

**How it works:**

1. Each manager adds lines for their office.
2. The position specialist combines them, and the budget analyst checks the cost. Core's [Funding Confirmation](core-columns.md#funding-confirmation) gains a link to the plan.
3. The committee approves the version, and it locks.
4. During the year, a [Position Request](positions-hiring-vetting-columns.md#position-request) or [Vacancy Review](positions-hiring-vetting-columns.md#vacancy-review) points to its line. One with no line needs a reason before anyone can approve it.
5. When a quarter ends, a flow saves one row for each office. The office explains any difference.
6. Core's [Required Report](core-columns.md#required-report) tracks sending it to whoever asked.

**A line can cover several jobs.** "Ten inspectors in the second quarter" is one line with a count, because the positions may not exist yet. Requests use up the count.

**Part of a year counts as part.** Someone who starts in July, in a year that began in October, counts for a quarter of a full-time equivalent.

**Why save each quarter?** Positions and people change every day. Without a saved row, nobody can say later what March looked like.

**How it counts a hire.** A processed [personnel action](workforce-foundation.md#personnel-action-appbase_personnelaction) is in the foundation, so Positions can read it without Hiring. An appointment comes from outside, and a promotion or reassignment comes from inside. Moving someone from inside fills one job and empties another, and the plan shows both.

**Two federal targets need facts that only Hiring has:** whether the person came from a shared list of candidates, and how applicants were tested. Positions can't read Hiring. Hiring's own [report](first-reports.md) can count how applicants were tested, and someone types that share into the quarter's row. Shared lists wait for a later round of Hiring.

## The forecast: second round

Two tables, in Positions.

| Table | What it holds |
| --- | --- |
| Workforce Forecast | One kind of job, in one office, for one future year: people today, expected retirements, other people leaving, planned hires, how many that leaves, how many the work needs, and the gap |
| Succession Review | One hard-to-replace job in one year: how critical it is, why, how many people could step in, what's being done, and last year's answer |

**The sum is simple.** People today, minus the ones likely to leave, plus planned hires. [A Commerce Department guide](https://www.commerce.gov/sites/default/files/2026-10/DOC_Workforce_Profile_Guide.pdf) uses the same one.

**How many the work needs** can come from the work itself. The federal [template](https://content.govdelivery.com/attachments/USOPM/2025/11/18/file_attachments/3466025/Agency%20Name%20Staffing%20Plan%2011-18-2025.docx) has an example: 80 help desk tickets a day at 30 minutes each is 200 hours a week, or five people. So a forecast can hold the amount of work, the time each piece takes, and the hours one person has. Someone can also type the number and say where it came from.

**Retirements need one date for each person:** the earliest day they could retire. It comes from the personnel system, in the [Employment Record](data-from-other-systems.md#employment-record-the-missing-link) that a companion design adds. Texas's [health agencies](https://hr.sao.texas.gov/Workforce/Plans/2026/529-plan-2026.pdf) reported in 2026 that 11% of staff could retire now, and 23% within five years.

**Being able to retire isn't a plan to retire.** The forecast applies a share that the agency sets from its own past, such as "one in four eligible people leaves each year".

**A succession review doesn't name who's next.** It counts how many people could step in. In a merit system everyone gets a fair chance at the job, and a name in a file looks like a decision already made. [Oregon](https://www.oregon.gov/das/strategy/Documents/2026_3_31_Expectations_Final.pdf) tracks this by job too. In 2025 its agencies added 82 critical positions and resolved 80.

## Skills: third round

Three tables, in the Workforce foundation. Core already has the list of skills, called [Competency](../design-conventions.md).

| Table | What it holds |
| --- | --- |
| Job Skill | One skill that a kind of job needs, and how well. It uses the foundation's [Workforce Audience](personnel-and-learning-columns.md#workforce-audience) to say which jobs. |
| Person Skill | How well one person has one skill, on one date: their own answer, and their supervisor's |
| Skill Gap | One skill that one kind of job is short of, in one year: how many people, how much it matters, what will close it, and last year's gap |

**Why the foundation?** Learning closes gaps with training, and Positions closes them with hiring. Neither can read the other, so what they share goes below both. Learning keeps its yearly needs assessment and its training programs, and points to the gap.

**This is what the Nuclear Regulatory Commission does.** Its staff [rate their skills for their job every year](what-agencies-are-buying.md#workforce-planning), and managers see the gaps.

**A skill level isn't a performance rating.** If people think it affects their pay, they'll stop being honest. So nothing in Performance, Misconduct or Separations links to Person Skill, and only the person, their supervisor and the learning office can read it. Everyone else sees counts.

**Work to close a gap is an ordinary task.** Core's Action Item gains a link to the gap and one to the forecast.

## Rules to build in

1. **An approved version is locked.** A change is a new version, which keeps the old one.
2. **A plan over its limit can't be approved.**
3. **Nobody types a count the records already have.**
4. **Small groups stay hidden.** A forecast for fewer than ten people shows no retirement number. Texas's plan also leaves out jobs with fewer than ten people.
5. **No list of who could retire.** The date is for adding up, and only the personnel office can open it.
6. **Nobody asks a person when they'll retire,** or uses the date in a decision about them.

## What stays out

- **Contractors.** The federal template asks for their numbers and cost by office. Those facts belong to Contract Administration, and someone adds them to the report by hand.
- **Age, sex, race and disability.** Texas's guide suggests the first three. [What to collect](../handoff.md#open-questions) is an open question for every domain, and a lawyer should help answer it.
- **Predicting who will quit.** Some products score each person. This one counts groups.
- **Salaries.** A line's cost is an estimate from the pay grade.
- **The reorganization review,** which is a later round of Positions.

## Tested against real cases

| What they need | This design |
| --- | --- |
| **Federal guidance:** hires by quarter and part of the agency, outside and inside, critical, technology and early career | Yes |
| Three targets, with a reason and milestones for a miss | Partly. The reasons are on the plan, and milestones are tasks. Two of the counts come from Hiring by hand. |
| Updates each quarter that explain big differences | Yes |
| The committee approves each position created or filled | Yes |
| **The federal template:** from today's staff to next year's, with departures by kind | Yes, except departures from buyouts, which need their own kind |
| Contractors, their cost, and contracts by category | No |
| How each number was worked out | Yes |
| **Texas's guide:** who you have, who you'll need, the gap, and what to do | Yes |
| **Texas's health agencies:** turnover, vacancies, days empty and who can retire, for each group of jobs | Yes, in a [report](first-reports.md) |
| Average salary for each group | No. Payroll has it. |
| **FEMA:** look at the gap before cutting | It can show the gap. It can't make anyone look. |
| **Oregon:** critical jobs, and progress since last year | Yes |
| **Nuclear Regulatory Commission:** a forecast five years ahead | Yes |
| Skills rated every year, with gaps for managers | Yes |

## What it changes in approved designs

| Where | Change |
| --- | --- |
| [Position Request](positions-hiring-vetting-columns.md#position-request) | In Staffing Plan goes away. *Changed later that day:* the link to the plan's line, or a reason when there isn't one, goes on each [Position Request Item](positions-hiring-vetting-columns.md#position-request-item). |
| [Vacancy Review](positions-hiring-vetting-columns.md#vacancy-review) | Gains the same two columns |
| Core's Job Series, and the foundation's Job Classification | Gain Is Mission Critical. [Reports](first-reports.md#what-the-sketches-found-missing) need it too. |
| Core's Funding Confirmation and Action Item | Gain links that Positions and the foundation add |
| [Learning](personnel-and-learning.md)'s third round | Skill gaps move to the foundation |

## What the library should change

The library's [Positions](https://enterprise-blueprints.github.io/#positions) domain already has the plan, its lines and the quarterly report. [Learning](https://enterprise-blueprints.github.io/#learning) has the skill gap. Neither has the forecast, the succession review, what a job needs, or what a person can do. Its test against a federal procurement left skill gaps and succession out on purpose, because they need a list of skills for each job.

## Decisions

Every decision is approved.

1. **Put planning in Positions and skills in the Workforce foundation,** with no new module. *Approved.* An agency that wants planning alone has to install Positions, and it can't plan without a list of positions anyway.
2. **Use the eight tables, in three rounds.** *Approved.* *Changed later that day:* Staffing Target makes nine.
3. **Replace "In Staffing Plan" with a link to the line,** on requests and vacancy reviews. *Approved.* Neither is built, so it costs nothing now.
4. **Save a row for each office every quarter.** *Approved.*
5. **Keep forecasts to groups of ten or more.** *Approved.* Small agencies will see blanks, and they can add offices together.
6. **Count who could step in, and don't name them.** *Approved.*
7. **Keep skill levels apart from performance,** and closed to everyone but the person, their supervisor and the learning office. *Approved.*
8. **Build all three rounds at the end of step 7.** *Approved.* The first round could follow step 3 if an agency needs it sooner. The second needs the Employment Record, and the third needs Learning.

## What hasn't been checked

- **The law on retirement dates.** Using them in a forecast may raise age discrimination questions. A lawyer should look.
- **Unions.** Rating skills may have to be bargained first.
- **A procurement for planning alone.** My search found none from a state, county or federal agency. The cases here are rules, audits and real plans.
- **Three sources in full.** I read Texas's guide, its health agencies' plan and Honolulu's audit by searching for the parts I needed. I read a summary of the later parts of FEMA's.
- **Commerce's guide.** I saw its formula in a search result and didn't open it.
- **Whether anyone fills in skills every year.** The commission does. Most agencies may not keep it up.
- **Nothing was tried in Dataverse.**
