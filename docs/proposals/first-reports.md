# Design: The first Power BI reports

[Backlog](../backlog.md) · [Positions, Hiring and Vetting columns](positions-hiring-vetting-columns.md) · [Workforce planning](workforce-planning.md) · [Data from other systems](data-from-other-systems.md) · [Strategic planning](strategic-planning.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** **The maintainer approved every [decision](#decisions) the same day.** Nothing here is built. These are sketches with made-up numbers, for Positions and Hiring. No other module has a report designed.

## In short

- **Two reports, one for each module.** Positions shows what's empty and how hiring compares with the plan. Hiring shows how long it takes and where the time goes.
- **Lists in the app stay where they are.** A report is for totals, trends and comparing offices.
- **The report has no names in it.** It counts, and the app shows people to whoever may see them.
- **Every page says what it left out.** One agency's hiring numbers missed 20 of 66 hires, and nobody reading them could tell.
- **Each number has one written meaning.** Agencies argue about these numbers because they start and stop the clock on different days.
- **Sketching found four missing columns.** They're cheap to add now.

## What goes wrong

**Hires get left out.** In 2026, an [inspector general](https://www.oversight.gov/sites/default/files/documents/reports/2026-08/OIG-26-01.pdf) checked how Congress's own auditors measure hiring. Their number skipped 20 of 66 hires in key jobs. Sixteen were missing because nobody had typed a start date.

**The clock starts on the wrong day.** The same review found that staff recorded when the first meeting ended, and the clock was supposed to start when it began. Two documents also gave different targets: 98 or 101 days in one, and 107 or 111 in the other.

**Everyone measures something else:**

| Who | What they count |
| --- | --- |
| [Federal guidance](https://www.opm.gov/chcoc/latest-memos/guidance-on-time-to-hire-under-the-merit-hiring-plan.pdf) | Calendar days from a confirmed need to the first day at work. The target is 80. Its three steps add up to 82. |
| [Oregon](https://www.oregon.gov/das/strategy/Documents/2026_3_31_Expectations_Final.pdf) | Days to fill a position. The target is 50, and it averaged 52 in late 2025. |
| [Houston](https://houstontx.gov/controller/audit/reports/2027/2027-04_HR_Hiring_Process_Audit_Report-110226.pdf) | Business days from the request to the decision to hire, so not the first day. The target is 45, and it reached 42 in early 2026. |
| The [Securities and Exchange Commission](https://www.sec.gov/files/sec-oig-aud-fml-2025-01.pdf) | Its own steps, which left out part of the process. Its inspector general said they couldn't be compared with government-wide numbers. |

**One average hides the cause.** Houston got from 94 business days to 42. Its auditors traced about 40 of the days saved to two steps: waiting for an interview, and deciding afterward. A report that shows only the total can't tell anyone that.

## A list or a report?

| Question | Where the answer goes |
| --- | --- |
| What do I need to do today? | A list in the app |
| Where's my hire? | The record, in the app |
| How many are empty, by office? | A chart in the app, or the report |
| Is it getting better? | The report |
| Which step is slow? | The report |
| Did we do what we planned? | The report |
| What do I send to the governor or Congress? | The report, and then Core's [Required Report](core-columns.md#required-report) |

## The Positions report

**For** the personnel director, the budget office and the committee that approves hiring.

![A sketch of the Positions report with made-up numbers. 412 positions: 358 filled, 41 vacant and 13 frozen, with 17 vacant for more than six months. Inspections has the highest vacancy rate, 16.7%. Hires reached 28 of 35 planned in the first quarter, and 31 of 30 in the second.](images/report-positions.svg)

| Page | What it shows | Round |
| --- | --- | --- |
| Positions now | Filled, vacant and frozen, by office, job and grade. How long each has been empty. | 1 |
| Over time | The vacancy rate for each month, and how many people left and why | 1 |
| Against the plan | Hires planned and made, by quarter and office, with the reason for each difference | With the [staffing plan](workforce-planning.md#the-staffing-plan-first-round) |
| The years ahead | People today, likely departures, and the gap | With the [forecast](workforce-planning.md#the-forecast-second-round) |
| What's missing | Positions with no established date, and ones that look both filled and vacant | 1 |

## The Hiring report

**For** the personnel director and the offices that hire.

![A sketch of the Hiring report with made-up numbers. 59 hires this year, averaging 74 days against a target of 80. 34 of 53 met the target, and 6 were left out because a date is missing. Interviewing and choosing takes longest, at 18 days. The average fell from 96 days to 72 over six quarters.](images/report-hiring.svg)

| Page | What it shows | Round |
| --- | --- | --- |
| Time to hire | The average and the middle value, by step, office and job | 1 |
| Open now | Vacancies by step, and the ones past their target | 1 |
| How hiring ends | Certificates used and returned with nobody chosen, offers declined and why, vacancies canceled | 1 |
| How applicants were tested | The share of hires tested with more than a questionnaire | 1 |
| What's missing | Hires with no approval date, no offer date or no first day | 1 |

## What each number means

**Positions:**

| Number | Meaning |
| --- | --- |
| Positions | Established on or before the day, and not abolished by then |
| Filled | Someone has a primary assignment that day. Acting and detailed people don't count, because the job still needs someone. |
| Frozen | Position Status is Frozen. Shown apart, and only for today. |
| Vacant | Not filled and not frozen |
| Vacancy rate | Vacant, divided by all positions, frozen ones included |
| Days vacant | From the day after the last assignment ended, or from the established date |
| People who left | Personnel actions in the Separation category, split into retirement and everything else |
| Hired from outside | Personnel actions in the Appointment category. A promotion or reassignment counts as inside. |

**Hiring.** Each step ends where the next begins, so they add up to the total:

| Step | Starts | Ends |
| --- | --- | --- |
| Get ready | The [hiring request](positions-hiring-vetting-columns.md#hiring-request) is approved | The vacancy opens |
| Open to applicants | The vacancy opens | It closes |
| Rate and refer | It closes | The certificate is issued |
| Interview and choose | The certificate is issued | The selection is made |
| Make the offer | The selection is made | The tentative offer is accepted |
| Vetting and first day | The tentative offer is accepted | The assignment starts |

**Time to hire is calendar days from the approved request to the first day at work.** An agency that counts business days can switch, and the report then skips Core's [holidays](public-records-columns.md#step-1-core). It always says which one it used.

**How long a job sat empty is a different number,** and usually a bigger one. Nobody may have asked to fill it for months.

**A vacancy that stays open until filled has no closing date.** Its second and third steps show as one.

## Who can see it

Power BI can read Dataverse in [two ways](https://learn.microsoft.com/en-us/power-bi/guidance/powerbi-modeling-guidance-for-power-platform):

| | A copy made on a schedule | Live, as the person reading |
| --- | --- | --- |
| Speed | Fast | Microsoft says it can be slow |
| How current | Up to eight times a day with the usual license | Now |
| Who sees what | **Everyone with the report sees all of it** | Dataverse decides, for each person |
| Totals | The same for everyone | **Different for each person** |

**The last row decides it.** Only the people handling a vacancy can open its applications. Read live, the report would count just the ones you can open, and it would look complete. A director could report the wrong number to the legislature and never know.

**So use the copy, and keep it harmless:**

- **No names.** Not of applicants, employees or managers.
- **Nothing hidden.** No preference claims, accommodation notes, scores or pay.
- **A link back to the app.** Someone who needs the record opens it there, and Dataverse checks their access.
- **The account that makes the copy** has a role that can't read those columns.
- **Nothing by race, sex, age or disability.** Those reports belong to EEO, under its own rules.

**A count can still give someone away.** "One hire in the Legal office" is a person everyone knows. Share the report with the people who already see those records, and not with the whole agency.

## Where the files go

**Each report belongs to one module,** in a `reports` folder beside its `src`. It reads that module, its foundation and Core. Positions' report can't read Hiring, for the same reason the modules can't.

**A report can't travel inside a solution.** Microsoft used to offer that, and [retired it in July 2024](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-power-bi-powerapps-integration-using). What's left is a [dashboard that points to a report](https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/create-edit-powerbi-embedded-page) someone has already published, with a setting for each environment. So an agency publishes the report itself, and then turns on the dashboard.

**Never commit a report with data in it.** An ordinary Power BI file keeps the data it last loaded, and this repository is public. Power BI can also save a report as a folder of text files, which is easier to review. We'd use that, built on sample data only. I know both of these from general knowledge, and haven't checked them against Microsoft's pages.

## What the sketches found missing

| Table | New column | Type | Why |
| --- | --- | --- | --- |
| [Hiring Vacancy](positions-hiring-vetting-columns.md#hiring-vacancy) | Target Days | Whole number | One target, on the record, in place of two documents that disagree. It starts from a setting. |
| Hiring Vacancy | Canceled Date | Date | There's a reason for canceling, and no date |
| Core's Job Series | Is Mission Critical | Yes or no | Federal agencies report these jobs apart |
| The foundation's Job Classification | Is Mission Critical | Yes or no | The same, for states and cities |

*Added later that day:* all four are on the [columns page](positions-hiring-vetting-columns.md) for step 3.

**Four things don't need a column:**

- **When a position was released for filling.** The position holds only the latest date, and the foundation's flow [will clear it](positions-and-hiring.md#the-handoff) once someone is hired. The [Vacancy Review](positions-hiring-vetting-columns.md#vacancy-review) keeps its own decision date, and that's the same day.
- **The first day at work.** It's when the person's assignment to that position starts. The selection names both.
- **Past vacancy rates.** Dates on positions and assignments give them for any day. Only frozen positions are lost, and they count as vacant in past months.
- **Outside or inside.** The application already says whether someone is a current employee.

## Tested against real cases

| What they need | These reports |
| --- | --- |
| **The inspector general's review:** all hires, one start date, one target | Yes. The ones it can't count are listed. |
| **Federal time to hire:** the whole time, and its three steps | Yes. Our first five steps are their first two. |
| **Oregon:** the vacancy rate, and positions empty for six months or more | Yes |
| **Houston:** which step is slow, by department | Yes |
| **Honolulu's** [council](https://www8.honolulu.gov/oca/wp-content/uploads/sites/39/2024/03/DHR_Audit_Final_Report.pdf): how many are empty, for how long, and which are being filled | Yes for the first two. Hiring's report has the third. |
| **The federal plan:** hires against the forecast, each quarter | Yes, once the staffing plan is built |
| The share hired from shared lists of candidates | No. That waits for a later round of Hiring. |
| People early in their careers | Partly. The vacancy says when it was for students and graduates. |
| **Texas:** turnover by length of service | No, until [Employment Record](data-from-other-systems.md#employment-record-the-missing-link) is built |
| How satisfied managers are with who they hired | No |

## Decisions

Every decision is approved.

1. **Keep today's work in the app's lists, and use reports for totals and trends.** *Approved.*
2. **Build one report for each module,** under the same layering rule. *Approved.* The cost is that nobody gets vacancies and hiring on one page.
3. **Use a scheduled copy with no names or hidden facts.** *Approved.* Reading live would give each person a different total.
4. **Use these meanings,** with calendar days from the approved request to the first day. *Approved.* An agency can change the days, and not the steps.
5. **Show what was left out on every page.** *Approved.*
6. **Add the four columns.** *Approved.*
7. **Keep report files with their module, without data.** *Approved.*
8. **Build both reports right after step 3,** on sample data. *Approved.* You'd need Power BI, and I'd need your help to publish one.

## What hasn't been checked

- **Nothing was built in Power BI.** The pictures come from a [script](../../.scripts/docs/report_sketches.py).
- **Hidden columns when Power BI reads them.** Microsoft's page on [column security](https://learn.microsoft.com/en-us/power-platform/admin/field-level-security) says it covers every request for data, and doesn't mention Power BI. That's why the copy's account shouldn't have them at all.
- **Government clouds.** I couldn't confirm that a dashboard in Power Apps can show a Power BI report in all of them. One outside firm [says it can't](https://www.directionsonmicrosoft.com/?p=110792), and I saw that only in a search result.
- **Cost.** Readers need a Power BI license too, and I didn't compare prices.
- **The retirement notice.** I read it in search results, which were from 2024. Microsoft's old pages now lead to the dashboard instead.
- **Large agencies.** Microsoft calls anything over 20,000 rows large, and a big agency gets more applications than that in a year.
- **What directors really ask for.** The questions come from audits and rules, and not from talking to one.
