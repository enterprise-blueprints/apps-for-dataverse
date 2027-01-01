# Design: Time and attendance, Travel and expenses, and money owed to someone else

[Backlog](../backlog.md) · [The remaining domains](remaining-domains.md) · [Public services](public-services.md) · [Correspondence and Legal matters](correspondence-and-legal-matters.md) · [Oversight](oversight.md) · [Shared patterns and build order](patterns-and-build-order.md) · [List of domains](../domain-list.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day.** Nothing here is built. This is the first of the four groups in [the remaining domains](remaining-domains.md#what-to-design-next). It checks the approved Fees and Debts feature against what courts do with money, then designs two domains that share one module today.

## In short

- **Fees and Debts needs one more table and two more columns before it's built.** A Payment record lets one payment cover several debts. The columns say who a debt is owed to and which debts get paid first.
- **Nothing else holds up step 2.** Public Records can go ahead right after Fees and Debts.
- **Hours worked go in Core, as two tables:** Time Entry and Time Code. Both exist today in Time, Travel & Expenses, and each module adds its own lookup to its case, matter or work order.
- **Time, Travel & Expenses splits in two.** Time and Attendance gets six tables, and Travel and Expenses gets eight.
- **The biggest gap is the timesheet.** Today each line of hours is approved by itself, and nobody certifies the whole period.
- **Neither module works out pay.** A payroll system does that. An agency with firefighters or a prison should buy a timekeeping product and send the hours here.

## Money owed to someone else

### What courts do

**One payment gets split, in an order the law sets.** The orders differ:

| Step | [Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=9.94A.760) | [California](https://california.public.law/codes/penal_code_section_1203.1d), for installments |
| --- | --- | --- |
| 1 | Victims who haven't been fully paid | Victims |
| 2 | Insurers and others who paid a victim | A state surcharge |
| 3 | The crime victims' assessment | Fines, penalties and restitution fines, each in proportion to its size |
| 4 | Costs, fines and everything else | Other costs |

California applies its order across all of a person's court orders, and not only within one case.

**Courts ask for this when they buy.** [West Virginia's courts](https://www.courtswv.gov/sites/default/pubfilesmnt/2023-10/2023-07-03_LowerCourtsIntegratedCMS-DMS-EFile%20%28002%29.pdf) asked for:

- one payment that covers several cases
- a payment split by the system or by hand
- debts that aren't owed to the court, such as restitution
- debts that several people owe together

**It isn't only courts.** When a household is overpaid food assistance, [each adult who lived there](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol4/xml/CFR-2025-title7-vol4-sec273-18.xml) is responsible for the debt.

### What changes in Fees and Debts

| Change | What it does | When |
| --- | --- | --- |
| **Payment,** a new table | Money received once: who paid, when, how much, how, the payment service's reference, and how much isn't applied yet | Before the feature is built |
| **Payment,** a lookup on Account Entry | One payment has an entry for each fee or debt it covers. A bounced check reverses them all. | Before |
| **Owed To,** on Debt | The person or business the money belongs to. Blank means the agency. | Before |
| **Payment Order,** on Fee and Debt | A number. Lower ones get paid first, and equal ones share in proportion. | Before |
| **Debt Person,** a new table | Each person who owes the same debt. There's one balance, whoever pays. | Before Public Benefits |

**Why a table for the payment.** The approved design puts each payment on one fee or debt. A person who pays $100 toward three debts would need three entries, with nothing to say they were one check. Adding the table after there are balances means rebuilding every past payment.

**A clerk can change the split.** The feature suggests one from the order, and someone confirms it.

### What stays out

- **Bail and other money a court holds** isn't owed to anyone yet. Washington's clerks have to keep trust money [in a separate fund](https://app.leg.wa.gov/RCW/default.aspx?cite=36.48.090). That belongs to Court financials.
- **Paying the victim** is a payment out, which the [next group](remaining-domains.md#payments-out) designs. Until then, the feature can say how much was collected for a victim, and not when it was sent.

## Time and attendance

### What the rules say

| Topic | The rule |
| --- | --- |
| What to keep | For staff covered by federal wage and overtime law, [hours worked each day and each week](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol3/xml/CFR-2025-title29-vol3-sec516-2.xml) |
| When overtime starts | After 40 hours in a week for most state staff [in Washington](https://app.leg.wa.gov/WAC/default.aspx?cite=357-28-255), and after 160 hours in 28 days for law enforcement. The federal limit is [212 hours in 28 days for firefighters](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol3/xml/CFR-2025-title29-vol3-sec553-230.xml), and 171 for police. |
| Time off instead of overtime pay | At least [an hour and a half for each hour](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol3/xml/CFR-2025-title29-vol3-sec553-22.xml), up to a limit |
| How leave builds up | By length of service. Washington has [nine rates](https://app.leg.wa.gov/WAC/default.aspx?cite=357-31-165). |
| Family leave | It has to be [marked as family leave](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol3/xml/CFR-2025-title29-vol3-sec825-500.xml), with its dates, and its hours when it's less than a day |
| Grant-funded staff | Records have to cover [all of a person's paid work](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-430.xml). A budget estimate alone isn't enough. |

**What this means:** the hours have the same shape everywhere. The rules that turn them into pay differ by job, state and union contract.

### What goes wrong

- **Hours get entered wrong, and nobody catches it.** [Nevada's auditors](https://budget.nv.gov/uploadedFiles/budgetnvgov/content/IAudits/About/AuditRpts/DIA%2026-440-1%20NDOC%20Administrative%20Review%20Report.pdf) checked 11,318 timesheets at one prison and found errors that changed pay or leave on 2,600 of them, or 23%. On some, overtime overlapped the person's regular shift.
- **People approve their own time.** In New Orleans, supervisors shared their logins so officers could enter and approve their own hours, according to [a news report on the city Inspector General's letter](https://www.wafb.com/2026/04/29/inspector-general-finds-nopd-overtime-policy-violations-says-spending-doubled-since-2022/?outputType=amp). Officers also entered overtime in four-hour blocks instead of real start and end times.
- **The system lets them.** [Prince William County, Virginia](https://www.pwcva.gov/assets/2026-03/PWC%2003172026%20FINAL%20Employee%20Timekeeping.pdf) found nothing to stop its timekeepers from approving their own time, though it found no case of it.
- **Approval comes late.** In the same audit, five of 17 leave entries were requested and approved after the leave.
- **Paper hides mistakes.** An older [Rhode Island audit](https://omb.ri.gov/sites/g/files/xkgbur751/files/documents/audits/HR-Payroll-Report-Final.pdf) found errors in 59 of 78 payments it checked.

### Core: hours worked

| Table | What it holds | From |
| --- | --- | --- |
| Time Code | What hours are charged to: its kind, office, funding source, initiative or emergency, and the dates it's open | Time Code |
| Time Entry | One person's hours, of one kind, on one day, for one time code. Start and end times when they matter, what was done, and the approval. | Time Entry |

**Hour Kind** says whether the hours are regular, overtime, time off earned instead of overtime, leave, holiday or on call. So one list shows everything a person was paid for, which the grant rule asks for. Today those hours sit in three tables.

**Each module adds its own lookup.** The Oversight foundation adds the Oversight File, Legal Matters adds the matter, and the Property foundation adds the work order. A module that doesn't need hours adds nothing. The approval stays on the entry, so Investigations can use it without the Time and Attendance module.

**This fits what the library already has.** Its Investigations time entry holds a case, a person, a category, an activity, a day, hours and an approver. All seven have a home here.

**Why Core and not a feature of its own.** It's two tables, and the modules that need them are in six areas. Oversight, Legal Matters and Property would each have to install the feature anyway.

**Pay rates are private.** The hourly rate and the cost are hidden columns that only a few roles can see. Leave needs care too. A case team should see hours on its own case, and not who was out sick.

### The Time and Attendance module

It sits on the Workforce foundation, which already has Leave Type.

| Round | Table | What it holds | From |
| --- | --- | --- | --- |
| 1 | Pay Period | Its dates, when timesheets are due, and whether it's closed | Time Period |
| 1 | Timesheet | One person's hours for one period: the totals, when they certified it, who approved it, when it went to payroll, and the timesheet it corrects | New |
| 1 | Time Off Request | The leave asked for, the hours, and the answer | Time Off Request |
| 1 | Overtime Request | The hours expected, the reason and the answer, before the work | Overtime Entry |
| 2 | Work Schedule | A person's regular hours, whether they can earn overtime, and the work period it's counted over | New |
| 2 | Leave Balance | Hours left of one kind of leave on one date, brought from payroll | New |

It also adds three columns to Time Entry: the timesheet, the leave type, and whether the hours count as family leave.

**Nobody approves their own timesheet.** The module has to refuse it, and not only warn.

**A correction is a new timesheet.** It points to the one it corrects, as a [personnel action](../../foundation/workforce/DESIGN.md) already does. The first one stays as payroll received it.

**Family leave stays where it was decided.** Personnel holds the case, and the hours are marked here. Personnel counts the marked hours for the person and dates, so neither module needs the other. Union time works the same way: Labor Relations holds what was approved, and a time code marks the hours.

**Two tables go away.** Time Off Entry becomes a line of leave hours. Time Commitment is a calendar of who's available, which Outlook and the [Shift Scheduling](../../features/shift-scheduling/BUILD.md) feature already cover.

### What it wouldn't do

- **Work out pay, overtime or leave earned.** Lake County, Florida has [different overtime rules](https://c.lakecountyfl.gov/ProcurementDocuments/20-0403_ExhibitA-ScopeofWork.pdf) for its firefighters, its emergency medical staff and everyone else. A payroll product already handles this.
- **Clock people in.** Nevada's auditors recommended badge readers. The entry can hold a start and end time from one.
- **Reach every employee cheaply.** Everyone fills in a timesheet, and a full license is listed at [$20 a person each month](staff-without-a-license.md). A form can't show someone their hours so far. I'd start with staff who already work in the apps, and look at a staff website for the rest.

**So who's it for?** An agency that needs hours by case, grant or project, and has simple overtime rules. Everyone else can keep the timekeeping product they have and bring its hours into Core's Time Entry. The case and grant records work either way.

## Travel and expenses

### What the rules say

| Topic | Federal | States |
| --- | --- | --- |
| Approve the trip first | [Yes, in writing](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-2-1.xml), with a few exceptions | Washington's auditor [recommends it](https://www.sao.wa.gov/sites/default/files/2024-01/Travel_and_Reimbursable_Expenses_1_11_24_updated.pdf), with a cost estimate |
| Claim it back | Within [five working days](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-52-7.xml) of the trip | After an advance, Washington's state staff have until [the 10th of the next month](https://app.leg.wa.gov/RCW/default.aspx?cite=43.03.180) |
| Receipts | For lodging, and [anything over $75](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-11-25.xml), or a reason there isn't one | Set by each agency |
| How to pay | [The government travel card](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-51-1.xml), unless exempt | Often a purchase card |
| Money in advance | Mostly for [cash expenses](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-51-200.xml) | Washington can [hold back pay](https://app.leg.wa.gov/RCW/default.aspx?cite=43.03.190) until an advance is accounted for |

**What goes wrong:** [College Station, Texas](https://www.cstx.gov/media/ceshyzt1/24-01-travel-expense-reporting-and-reimbursement-process-audit-report.pdf) found that about 18% of the expense reports it sampled had no completed approval from a director. Most came from the police, who follow a process of their own. Lodging in the sample averaged 44% above the federal rate. Its auditor wanted closer review when someone stays longer than the event or brings a spouse.

### The Travel and Expenses module

It needs Core and the Fees and Debts feature. It doesn't need the Workforce foundation, because board members and volunteers travel too.

| Round | Table | What it holds | From |
| --- | --- | --- | --- |
| 1 | Travel Request | The trip, the reason, the estimate, the approval, and any personal days | Travel Request |
| 1 | Travel Purpose | Why people travel, and what each reason requires | Travel Purpose |
| 1 | Travel Rate | The most that's paid for lodging, meals or a mile, in one place, from one date to another | New |
| 1 | Expense Report | One claim: its total, the approval and the payment | Expense Report |
| 1 | Expense Item | One cost: the date, the amount, how it was paid, the receipt or why there isn't one, and the amount over the rate | Expense Item |
| 1 | Expense Category | Kinds of cost, and when each needs a receipt | Expense Category |
| 2 | Travel Segment | One flight, stay or drive | Travel Segment |
| 2 | Travel Advance | Money given before a trip: how much, when it has to be accounted for, and what came back | New |

**Rates need dates.** Today a category holds one mileage rate, so changing it changes what past trips were checked against. The [University of North Carolina at Charlotte](https://www.bidnetdirect.com/north-carolina/solicitations/closed-bids/statewide/Time-Expense-Management-Platform/22774427671) asked for rates by city, county, state and country, using the ones in effect on the travel dates.

**An advance nobody accounts for becomes a debt.** Washington says the unpaid amount is due at once. The module opens a Debt in Fees and Debts, and Separations can see that when someone leaves.

*Changed December 30, 2026:* an expense report is paid with Core's [Disbursement](money-in-and-out.md#core-money-going-out).

**Core's records do the rest.** A Funding Confirmation says the money is there before the trip. The funding source and the emergency become lookups instead of typed text.

**What it wouldn't do:** book travel, or read card statements. Agencies use a travel agency and a card company for those.

## Tested against what agencies ask for

| Who asked | What they want | This design |
| --- | --- | --- |
| [Yolo County, California, 2026](https://public.destinyhosted.com/yolocdocs/2026/BOS/20260324_3929/16501_Exhibit_B_-_RFP.pdf), 1,900 employees | Time, schedules and absences, with labor costs charged to different pools | Meets the last part. Hours by time code do it. The rest is a timekeeping product. |
| Lake County, Florida | Overtime rules by department, for about 220 fire rescue staff among others | Doesn't meet it |
| University of North Carolina at Charlotte | Approval before the trip, someone else entering it for you, dated rates, one number for the whole trip, card matching | Meets the first four. Leaves out card matching. |
| [Mississippi State University](https://procurement.msstate.edu/procurement/bids/RFP_25-26.pdf) | Requests, reports and receipts by phone, even offline, with receipts read automatically | Meets the records. I haven't checked the phone features. |
| West Virginia's courts | One payment for several cases, debts to others, a split by rule or by hand, and debts owed together | Meets all but the last in the first build. Debt Person adds that. |

## What it changes

| Where | Change |
| --- | --- |
| Step 2, Fees and Debts | Gains Payment, Owed To and Payment Order. It no longer waits for anything here. |
| Step 4, Oversight foundation | Uses Core's Time Entry in place of Time Charge, so Core needs Time Entry and Time Code first |
| Step 7, the rest of Workforce | Adds Time and Attendance, and Travel and Expenses |
| Step 8, Public Benefits | Adds Debt Person first |
| Step 9, Legal Matters | Adds a lookup to Time Entry |
| Step 10, Property foundation | A work order's labor comes from Time Entry. Work Order Cost keeps parts, shops and rentals. |
| The library | *Written December 30, 2026:* a payment record, who a debt is owed to, and the order it's paid in. Still to do: one time entry that Investigations and Audits share. Then two new domains. |

**Nothing here needs a public website.** Paying a court debt online belongs to Court financials.

## Decisions

The maintainer agreed to all 11 as recommended on December 30, 2026.

1. **Add Payment, Owed To and Payment Order to Fees and Debts** before it's built. *Approved.*
2. **Add Debt Person before Public Benefits,** for debts that several people owe together. *Approved.*
3. **Leave bail and other money held in trust to Court financials.** *Approved.*
4. **Put Time Entry and Time Code in Core,** and let each module add its own lookup. *Approved.*
5. **Keep every kind of paid hour in Time Entry,** so Time Off Entry goes away and Overtime Entry becomes a request made beforehand. *Approved.*
6. **Add a Timesheet** that the person certifies and someone else approves. A correction is a new timesheet. *Approved.*
7. **Leave pay, overtime and leave earned to payroll.** *Approved.*
8. **Drop Time Commitment.** *Approved.*
9. **Split Time, Travel & Expenses into two modules:** Time and Attendance on the Workforce foundation, and Travel and Expenses on Core with Fees and Debts. *Approved.*
10. **Add Travel Rate and Travel Advance.** *Approved.*
11. **Start Time and Attendance with staff who already work in the apps.** *Approved.*

## What hasn't been checked

- **The columns.** They come for review before anything is built. *Added December 31, 2026:* the [columns for Time and Attendance, and Travel and Expenses](time-and-travel-columns.md) are written and wait for review.
- **Stopping people from approving their own time.** The person is a contact and the approver is a user. I haven't checked how reliably an app can tell they're the same person.
- **Yolo County's detailed rules.** Its labor cost rules are in an attachment I didn't read.
- **Placer County, California's 2026 audit** of travel advances. Its site refused my request.
- **Union contracts.** Nevada's audit gives a whole chapter to pay rules in them, and I didn't design for any.
- **Court money beyond payments.** I read two states' orders and one state's requirements. This was a check of one record, and not a design for Court financials.
