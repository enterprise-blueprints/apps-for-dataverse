# Columns: Time and Attendance, and Travel and Expenses

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Time and travel design](time-and-travel.md) · [Core's columns](core-columns.md) · [Personnel and Learning columns](personnel-and-learning-columns.md) · [Fees and Debts columns](fees-and-debts-columns.md) · [Modeling people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** The maintainer approved its [decisions](#decisions) the same day. Nothing here is built. It covers the two modules that replace Time, Travel & Expenses, each in two rounds. That's 14 tables and 300 columns, with 14 new choices. Hours themselves are in Core's [Time Entry](core-columns.md#time-entry), whose columns are already approved.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** All 14 tables are here, and none is new.
- **People certify their whole timesheet, and someone else approves it.** The app refuses a person's own approval, and doesn't only warn.
- **A timesheet lists its own problems.** In Nevada, auditors found pay or leave errors on 23% of one prison's timesheets. The approver has to see the problems, and explain any that stay.
- **Someone can enter hours for another person without borrowing their login.** The timesheet says who did it.
- **A trip's dates and its event's dates are separate columns,** so extra days show before anyone approves.
- **The expense tables get smaller.** An expense report goes from 37 columns to 31, and an expense item from 43 to 29. A travel request stays at 49, with about half of them new.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means it's in Time, Travel & Expenses today, sometimes under another name, and its values move. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **The approval** means [the usual four columns](property-columns.md#in-short).

Each table starts with who owns it and [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

**What each module needs:** Time and Attendance needs the Workforce foundation. Travel and Expenses needs Core, and Fees and Debts. Neither needs the other.

## Time and Attendance: first round

### Pay Period

It's Time Period today, with 12 columns. **The agency owns it.**

**Name:** a title, such as "January 1 to 15, 2027".

| Column | Type | Notes |
| --- | --- | --- |
| Period Code, R, M | Text | Payroll's own |
| Period Start Date, Period End Date, R, M | Date | |
| Timesheets Due Date, R, M | Date | |
| Approvals Due Date, R | Date | |
| Pay Date | Date | |
| Fiscal Period | Lookup to Core's Fiscal Period | It replaces three typed numbers |
| Pay Period Status, R, M | New choice | Coming Up, Open, Closed |
| Closed By, P, M | Lookup to User | |
| Closed Date, M | Date | After this, a change needs a correction |

### Timesheet

New. **The person whose hours they are owns it.** An approver can open the ones they approve. Roles settle how, when it's built.

**Name:** parts. The pay period and a number. It never shows whose it is.

| Column | Type | Notes |
| --- | --- | --- |
| Timesheet Number, R | Text, numbered automatically | |
| Person, R, P | Lookup to Contact | |
| Pay Period, R | Lookup | One each, apart from corrections |
| Organization Unit, R | Lookup | |
| Approver, R, P | Lookup to User | From the work schedule. Someone can name a stand-in. |
| Regular Hours, Overtime Hours, Time Off Earned Hours, Leave Hours, Holiday Hours, On Call Hours | Decimal | Worked out from the time entries |
| Total Hours | Decimal | Worked out |
| Expected Hours | Decimal | Copied from the work schedule |
| Problem Count | Whole number | Worked out |
| Problems Found | Long text | Worked out. [The list](#what-a-timesheet-checks) is below. |
| Problems Explained | Long text | Required to approve while a problem is left |
| Entered By Someone Else, R | Yes or no | |
| Entered By, P | Lookup to User | |
| Why Someone Else | Long text | Such as sick leave, or no computer in the field |
| Certified By, P | Lookup to User | Only the person, unless the line above says why |
| Certified Date Time | Date and time | |
| The approval | Four columns | Never the person, and never whoever entered it |
| Sent Back Reason | Long text | |
| Is Late | Yes or no | Worked out |
| Corrects Timesheet | Lookup to Timesheet | |
| Correction Reason | Long text | Required on a correction |
| Sent To Payroll Date | Date | |
| Payroll Reference Number | Text | |
| Payroll Problem | Long text | What payroll sent back |
| Timesheet Status, R | New choice | Open, Certified, Sent Back, Approved, Sent To Payroll, Replaced |

#### What a timesheet checks

A flow runs these when someone certifies it:

- Two entries overlap, such as overtime inside a regular shift.
- The hours don't add up to what's expected.
- Overtime has no approved request.
- Leave has no approved request, or is more than the balance.
- Overtime comes in whole blocks with no start and end time.
- An entry uses a time code that wasn't open that day.

**These are warnings, and not pay rules.** They don't work out what anyone is owed. Overtime that nobody approved still has to be paid under federal law, so a missing request never blocks the timesheet.

**Two things are refused outright:** approving your own, and changing one after it's approved. A person's user account [links to their contact](people.md#the-link), so a server rule can compare the two.

### Time Off Request

It has 17 columns today. **The person who asked owns it.**

**Name:** a number. It never shows the kind of leave.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, R | Text, numbered automatically | |
| Person, R, P, M | Lookup to Contact | |
| Leave Type, R, M | Lookup to Leave Type | A choice today |
| Start Date, R, M; End Date, R, M | Date | |
| Start Time, End Time | Text | For part of a day, such as 1:00 pm. Dataverse has no column type for a time without a date. |
| Hours Asked For, R, M | Decimal | |
| Requested Date, R, M | Date | |
| Asked After It Started | Yes or no | Worked out |
| Why It Wasn't Asked First | Long text | Required when it's late. "Sick" is enough. |
| Notes, M | Long text | The form says to leave medical details out |
| May Be Family Leave, R | Yes or no | It tells Personnel to look |
| Hours Left | Decimal | The last balance, copied when it's sent |
| Approver, R, P | Lookup to User | |
| The approval, M | Four columns | |
| Hours Approved, M | Decimal | |
| Hours Taken, M | Decimal | Worked out from time entries |
| Time Off Request Status, R | New choice | Waiting, Approved, No, Canceled, Taken |
| Document, M | Lookup to Core's Document | Never a medical one. Those go to Personnel. |

### Overtime Request

It's Overtime Entry today, with 14 columns. **Whoever asked owns it.** One row is one person's extra hours, before the work.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, R | Text, numbered automatically | |
| Person, R, P, M | Lookup to Contact | |
| Requested By, R, P | Lookup to User | Often the supervisor |
| Organization Unit, M | Lookup | |
| Work Start Date, R, M; Work End Date, R | Date | |
| Expected Hours, R | Decimal | |
| Overtime Reason, R | New choice | Emergency, Nobody Else To Cover, Deadline, Event, Court, Other |
| Reason Details, R, M | Long text | |
| Time Code, M | Lookup to Core's Time Code | It carries the emergency or the project |
| Paid Back As, R | New choice | Pay, Time Off, Some Of Each |
| Time Off Agreed Date | Date | Required for Time Off. It has to come before the work. |
| Asked After The Work | Yes or no | Worked out |
| Why It Wasn't Asked First | Long text | Required when it's late |
| Approver, R, P | Lookup to User | |
| The approval, M | Four columns | |
| Hours Worked, M | Decimal | Worked out from time entries |
| Overtime Request Status, R | New choice | Waiting, Approved, No, Canceled, Done |

## Time and Attendance: second round

### Work Schedule

New. **The supervisor's team owns it,** and the person can read it. A change is a new row with its own dates.

**Name:** parts. The pattern and its start date.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Position Assignment | Lookup | |
| Work Pattern, R | New choice | Five Days, Four Longer Days, Nine Days In Two Weeks, Shifts, Part Time, Other |
| Usual Days, R | Text | |
| Usual Start Time, Usual End Time | Text | |
| Unpaid Meal Minutes | Whole number | |
| Hours Each Pay Period, R | Decimal | |
| Can Earn Overtime, R | Yes or no | |
| Overtime Counted Over, R | New choice | One Week, 14 Days, 28 Days, Other, Not Counted |
| Count Starts On | Text | Such as Sunday at midnight |
| Hours Before Overtime | Decimal | 40 for most, and up to 212 in 28 days for firefighters |
| Most Time Off Earned | Decimal | The limit on hours owed instead of overtime pay |
| Time Off Agreement | Lookup to Core's Document | |
| Approver, R, P | Lookup to User | |
| Backup Approver, P | Lookup to User | |
| Start Date, R; End Date | Date | |

### Leave Balance

New. **The timekeeping team owns it,** and the person can read it. Payroll's numbers, loaded after each pay period. Nobody types one.

**Name:** parts. The leave type and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Employment Record, R | Lookup to the Workforce foundation's table | *Added January 1, 2027.* The load finds the person by their employee number |
| Pay Period, R | Lookup to Pay Period | *Added January 1, 2027* |
| Person, R, P | Lookup to Contact | Worked out from the Employment Record |
| Leave Type, R | Lookup to Leave Type | Time off earned for overtime is one |
| Balance Date, R | Date | |
| Hours Left, R | Decimal | |
| Hours Earned, Hours Used | Decimal | Since the last one |
| Hours Paid Out | Decimal | |
| Amount Paid Out | Money, hidden column | |
| Paid Out Date | Date | |
| Hours About To Expire | Decimal | |
| Use By Date | Date | |
| Loaded Date, R | Date | |

**The load finds a row by three things:** the Employment Record, the leave type and the pay period. A dataflow [can't match on a date](data-load-test.md#the-dataflow).

### What Time and Attendance adds to Time Entry

| Column | Type | Notes |
| --- | --- | --- |
| Timesheet | Lookup | |
| Leave Type | Lookup, hidden column | Required for leave. Only the person, the approver and timekeepers see it. |
| Is Family Leave | Yes or no, hidden column | Personnel sets it, and the person can't |
| Time Off Request | Lookup | It counts the hours taken |
| Overtime Request | Lookup | It counts the hours worked |

These five aren't in the count above. The design had the first three.

**A hidden column has a catch.** Dataverse hides it from a group of people, and not for one row at a time. So a person who can read only their own entries sees their own leave. A supervisor who can read everyone's entries sees everyone's.

## Travel and Expenses: first round

### Travel Purpose

It has six columns today. **The agency owns it.**

**Name:** a title, such as "Training".

| Column | Type | Notes |
| --- | --- | --- |
| Purpose Code, M | Text | |
| Description, M | Long text | |
| Needs Approval First, R, M | Yes or no | |
| Needs An Event Schedule, R | Yes or no | |
| Needs Proof Of Attendance, R | Yes or no | |
| Days To Claim, R | Whole number | After the trip ends |
| Default Approver, P, M | Lookup to User | |
| Is Active, R | Yes or no | |

### Travel Rate

New. **The agency owns it.** One row is the most that's paid for one thing, in one place, between two dates. Changing a rate means adding a row, so past trips keep theirs.

**Name:** parts. The kind, the place and the start date.

| Column | Type | Notes |
| --- | --- | --- |
| Travel Rate Kind, R | New choice | Lodging, Meals For A Day, A Mile In A Car, Other |
| Country | Lookup to Core's Country | |
| State Or Province | Lookup to Core's State or Province | |
| County, City | Text | Empty means the whole state |
| Rate Amount, R | Money | |
| Breakfast Amount, Lunch Amount, Dinner Amount | Money | Taken off when someone else provides the meal |
| First And Last Day Percent | Decimal | |
| Effective Start Date, R; Effective End Date | Date | A season gets its own row |
| Rate Source, R | Text | Such as the federal rate table |
| Legal Authority | Lookup to Core's Legal Authority | |

**The closest place wins:** the city, then the county, the state and the country.

### Expense Category

It has 15 columns today. **The agency owns it.**

**Name:** a title, such as "Airport parking".

| Column | Type | Notes |
| --- | --- | --- |
| Category Code, M | Text | |
| Expense Category Type, R, M | Choice, kept as it is | |
| Parent Expense Category, M | Lookup to Expense Category | |
| Description, M | Long text | |
| Is Allowed, R | Yes or no | No, for alcohol in most agencies |
| Travel Rate Kind | The choice above | The rate it's checked against |
| Always Needs A Receipt, R, M | Yes or no | Lodging does |
| Receipt Needed Over, M | Money | |
| Most Per Day, M; Most Per Trip, M | Money | |
| Needs A Reason, R, M | Yes or no | |
| Financial Classification, M | Lookup | Typed text today |
| Is Active, R | Yes or no | |

### Travel Request

It has 49 columns today. **The traveler owns it,** or the office that books for them. Someone else can fill it in.

**Name:** a number, used on everything about the trip.

| Column | Type | Notes |
| --- | --- | --- |
| Travel Request Number, R, M | Text, numbered automatically | |
| Traveler, R, P, M | Lookup to Contact | Staff, a board member or a volunteer |
| Requested By, R, P, M | Lookup to User | |
| Organization Unit, R, M | Lookup | |
| Travel Purpose, R, M | Lookup | |
| Business Reason, R, M | Long text | |
| Destination City, R, M | Text | |
| Destination State Or Province, M | Lookup | |
| Destination Country, R, M | Lookup | |
| Departure Date, R, M; Return Date, R, M | Date | |
| Event Name | Text | |
| Event Start Date, Event End Date | Date | |
| Event Schedule | Lookup to Core's Document | |
| Days Beyond The Event | Whole number | Worked out |
| Personal Days, R | Whole number | |
| Leave Asked For | Yes or no | Required with personal days |
| Someone Else Is Coming, R | Yes or no | A spouse or friend pays their own way |
| Transportation Method, M | Choice, kept as it is | |
| Estimated Transportation, Estimated Lodging, Estimated Meals, M | Money | |
| Estimated Event Fee, Estimated Other, M | Money | Only the second exists today |
| Estimated Total, M | Money | Worked out |
| Lodging Rate, Meal Rate | Money | Worked out for the place and dates, and locked when it's approved |
| Cheaper Choices Considered | Long text | |
| Exceptions Asked For | Long text | Such as a better seat, a rental car or lodging over the rate |
| Paid By Others Account, P | Lookup to Account | When a host pays for some of it |
| Paid By Others Amount | Money | |
| Conflict Checked By, P | Lookup to User | Required when someone else pays |
| Conflict Checked Date | Date | |
| Funding Source, M | Lookup | Typed text today |
| Organization Initiative, M | Lookup | |
| Emergency | Lookup to Core's Emergency | |
| Approver, R, P | Lookup to User | |
| The approval, M | Four columns | |
| Replaces Travel Request | Lookup to Travel Request | When the plans change a lot |
| Claim Due Date | Date | Worked out from the purpose |
| Actual Total, M | Money | Worked out from every cost, however it was paid |
| Trip Report, M | Long text | |
| Proof Of Attendance | Lookup to Core's Document | |
| Cancel Reason, M | Long text | |
| Travel Request Status, R, M | New choice | Draft, Waiting, Approved, No, Canceled, Finished |

**The extra days are the point.** [College Station's auditor](https://www.cstx.gov/media/ceshyzt1/24-01-travel-expense-reporting-and-reimbursement-process-audit-report.pdf) found cases where one person approved the trip and another approved the vacation. That made the whole absence hard to see.

### Expense Report

It has 37 columns today. **The person claiming it owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Expense Report Number, R, M | Text, numbered automatically | |
| Person, R, P, M | Lookup to Contact | |
| Filled In By, R, P | Lookup to User | |
| Travel Request, M | Lookup | Empty when there was no trip |
| Organization Unit, R, M | Lookup | |
| Purpose, R, M | Long text | |
| Start Date, M; End Date, M | Date | |
| Sent Date, M | Date | |
| Is Late | Yes or no | Worked out from the claim's due date |
| Late Reason | Long text | |
| Statement Signed Date Time | Date and time | The person says it's true, and that nobody else paid |
| Total Cost, M | Money | Worked out. So are the next five. |
| Paid By The Agency | Money | By card, or billed straight to it |
| Paid By The Person, M | Money | |
| Refused Amount | Money | |
| Advance Used, M | Money | |
| Owed To The Person, M | Money | Below zero means they owe the agency |
| Taxable Amount | Money | What payroll has to report |
| Needs A Closer Look | Yes or no | Worked out from the agency's own signs |
| Closer Look Reasons | Long text | Worked out |
| Checked By, P, M | Lookup to User | Someone other than the approver |
| Checked Date, M | Date | |
| Check Notes, M | Long text | |
| Approver, R, P | Lookup to User | |
| The approval, M | Four columns | Never the person |
| Told About Refusal Date | Date | With the reason, and how to object |
| Expense Report Status, R, M | New choice | Draft, Waiting, Sent Back, Checked, Approved, Paid, Nothing Owed |

**Core's Disbursement pays it.** So the payment date, method and reference leave this table, as approved.

### Expense Item

It has 43 columns today. **The same person owns it as the report.**

**Name:** parts. The category and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Expense Report, R, M | Lookup | |
| Expense Category, R, M | Lookup | |
| Expense Date, R, M | Date | |
| Description, M | Long text | |
| Seller Name, M | Text | |
| City, M | Text | |
| State Or Province, Country, M | Lookups | |
| Total Amount, R, M | Money | |
| Paid With, R, M | New choice | Own Money, Agency Card, Billed To The Agency, Cash Advance |
| Foreign Amount, M | Decimal | |
| Foreign Currency Code, M | Text | |
| Exchange Rate, M | Decimal | |
| Miles, M | Decimal | |
| From Place, To Place | Text | So someone can check the miles |
| People Covered, M | Whole number | |
| Who Was Covered, P, M | Text | |
| Meals Taken Off | Money | For meals the event provided |
| Travel Rate | Lookup | The one in effect that day |
| Most Allowed | Money | Worked out |
| Over The Rate | Money | Worked out |
| Over The Rate Reason | Long text | Required when it is |
| Receipt, M | Lookup to Core's Document | |
| No Receipt Reason | Long text | Required when one's missing |
| May Be A Duplicate | Yes or no | Worked out: the same seller, date and amount |
| Approved Amount, M | Money | |
| Refused Reason, M | Long text | |
| Funding Source | Lookup | Only when it differs from the trip's |

**Every cost goes on the report,** including the ones on an agency card. College Station paid an employee back for airfare that the city's own card had already bought. The receipt said so.

## Travel and Expenses: second round

### Travel Segment

It has 33 columns today. **The same person owns it as the request.** One row is one flight, stay or drive.

**Name:** parts. The kind, the place and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Travel Request, R, M | Lookup | |
| Travel Segment Type, R, M | Choice, kept as it is | |
| Sort Order, M | Whole number | |
| From Place, M; To Place, R, M | Text | |
| Start Date Time, R, M; End Date Time, M | Date and time | |
| Carrier Or Hotel Account, P, M | Lookup to Account | Three lookups today |
| Flight Number, M | Text | |
| Confirmation Number, M | Text | |
| Booked By, P, M | Lookup to User | |
| Booked Date, M | Date | |
| Estimated Cost, M; Actual Cost, M | Money | |
| Paid With | The choice above | |
| Unused Ticket Credit | Money | When a flight's canceled |
| Credit Use By Date | Date | |
| Credit Used On | Lookup to Travel Segment | |
| Travel Segment Status, R, M | New choice | Planned, Booked, Done, Canceled |

### Travel Advance

New. **The finance office's team owns it.** The traveler can read it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Advance Number, R | Text, numbered automatically | |
| Person, R, P | Lookup to Contact | |
| Travel Request, R | Lookup | |
| Amount Asked For, R | Money | |
| Reason, R | Long text | |
| Has Another One Overdue | Yes or no | Worked out. Washington's local agencies can't give a new one until it's settled. |
| Approver, R, P | Lookup to User | |
| The approval | Four columns | |
| Amount Given | Money | |
| Given Date | Date | |
| Account For By Date | Date | Worked out from the trip's end |
| Amount Used | Money | Worked out from the expense reports |
| Amount Returned | Money | |
| Returned Date | Date | |
| Amount Left | Money | Worked out |
| Debt | Lookup to Fees and Debts' Debt | Made when it isn't accounted for in time |
| Travel Advance Status, R | New choice | Waiting, Approved, Given, Accounted For, Overdue, Now A Debt, No, Canceled |

## What goes away

| Today | What happens |
| --- | --- |
| Time Code and Time Entry | They move to Core, as approved |
| Time Off Entry: seven columns | Leave is a time entry |
| Time Commitment: 22 columns | It goes, as approved |
| Overtime rate and total pay | Payroll has them |
| Contact details during leave, and an emergency contact | They go. The person's own record has them. |
| Cost center, typed in four tables | The funding source and Financial Classification |
| Billing columns on Expense Item | They go. Nothing here sends a bill for travel. |
| Reviewed By and its notes, on the travel request | The approval. An expense report keeps its check. |
| The origin, as four columns | A segment's From Place |
| Stages that say Processing or Under Review | One status for each table |

## Links and columns these add

| Table | Gains | Why |
| --- | --- | --- |
| Time Entry, in Core | [The five above](#what-time-and-attendance-adds-to-time-entry) | |
| Funding Confirmation, in Core | Travel Request | The money is there before the trip |
| Disbursement, in Core | Expense Report, Travel Advance | |

That's eight columns.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Federal wage records](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol3/xml/CFR-2025-title29-vol3-sec516-2.xml):** hours each day and each week, and when the week starts | Yes, for hours. The day a person's count starts was added by this test. Pay records stay with payroll. |
| **[Time off instead of overtime](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol3/xml/CFR-2025-title29-vol3-sec553-50.xml):** hours earned, used and paid out, and the agreement | Yes. Paid-out hours and the agreement were added by this test. |
| **[An agreement before the work](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol3/xml/CFR-2025-title29-vol3-sec553-23.xml)** | Yes. Added by this test. |
| **[Family leave](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol3/xml/CFR-2025-title29-vol3-sec825-500.xml):** its dates, and its hours when it's less than a day | Yes. The notices stay in Personnel. |
| **[Pay charged to grants](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-430.xml):** all of a person's paid work, checked after the work | Yes. A share based on sampling isn't covered. |
| **[Federal travel](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-2-1.xml):** approval before the trip | Yes |
| [Special approval](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-2-5.xml) for 16 things, such as a rental car | Partly. They're described in words. |
| [A claim](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-52-2.xml) that lists each cost, and any leave taken by day | Mostly. Personal days are a count, and not a list. |
| [A check](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-71-201.xml) that receipts are there and amounts are right | Yes |
| [Refusing part of a claim](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec301-71-206.xml): pay the rest, say why, and explain how to object | Yes. Added by this test. Core's [Decision Appeal](public-records-columns.md#decision-appeal) could hold the objection. |
| [A host paying for travel](https://www.govinfo.gov/content/pkg/CFR-2025-title41-vol4/xml/CFR-2025-title41-vol4-sec304-5-1.xml): approved first, with no conflict | Yes. Added by this test. |
| **[Tax rules](https://www.govinfo.gov/content/pkg/CFR-2025-title26-vol2/xml/CFR-2025-title26-vol2-sec1-62-2.xml):** money that isn't accounted for in a reasonable time can count as pay | Yes, as an amount. Added by this test. Finance works it out. |
| **[Washington's local agencies](https://app.leg.wa.gov/RCW/default.aspx?cite=42.24.150):** account for an advance within 15 days, or owe 10% interest | Yes. The debt holds the interest. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Nevada](https://budget.nv.gov/uploadedFiles/budgetnvgov/content/IAudits/About/AuditRpts/DIA%2026-440-1%20NDOC%20Administrative%20Review%20Report.pdf): overtime that overlaps a shift, and notes that don't match the codes | Mostly. It checks the overlap. Nobody types a shift in a note. |
| Extra pay for evening and night shifts, often wrong | No. Payroll works that out. |
| [Prince William County](https://www.pwcva.gov/assets/2026-03/PWC%2003172026%20FINAL%20Employee%20Timekeeping.pdf): timekeepers could approve their own time | Yes |
| Overtime approved with no hours or reason | Yes. Both are required. |
| Leave asked for and approved afterward | Yes. Added by this test. |
| [New Orleans](https://www.wafb.com/2026/04/29/inspector-general-finds-nopd-overtime-policy-violations-says-spending-doubled-since-2022/?outputType=amp): shared logins, and overtime in four-hour blocks | Yes. Entering for someone else was added by this test. |
| [Rhode Island](https://omb.ri.gov/sites/g/files/xkgbur751/files/documents/audits/HR-Payroll-Report-Final.pdf): 46 of 78 timesheets missing a signature | Yes |
| [Florida](https://www.myfloridacfo.com/docs-sf/accounting-and-auditing-libraries/audits/payroll-post-audits/2025-qar-07-outstanding-timesheets---final.pdf): timesheets from 2024 that nobody had approved by the time of the check | Yes. They stay on the approver's list after the due date. |
| [College Station](https://www.cstx.gov/media/ceshyzt1/24-01-travel-expense-reporting-and-reimbursement-process-audit-report.pdf): the trip was longer than the event | Yes. Added by this test. |
| Paying someone back for a cost on the city's card | Yes |
| Flight credits that went to an employee's own account | Yes. Added by this test. |
| Signs that a report needs a closer look | Yes. Added by this test. |
| [New York State's guide](https://osc.ny.gov/local-government/publications/travel-conference-expense/auditing-travelconference-claims): proof that the person attended | Yes. Added by this test. |
| Sales tax on hotel bills | No |
| [UNC Charlotte, 2023](https://www.bidnetdirect.com/north-carolina/solicitations/closed-bids/statewide/Time-Expense-Management-Platform/22774427671): others can fill it in, one number for the trip, and rates by place | Yes |
| [Mississippi State](https://procurement.msstate.edu/procurement/bids/RFP_25-26.pdf): card charges that load by themselves, and receipts read by phone | No |
| [Yolo County, 2026](https://public.destinyhosted.com/yolocdocs/2026/BOS/20260324_3929/16501_Exhibit_B_-_RFP.pdf) | Unknown. Its detailed requirements are in an attachment I haven't read. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Time Entry gains five columns, and not three | Requests need to count the hours that came from them |
| A timesheet lists its own problems | Nevada's auditors found errors on 2,600 |
| Many columns on the travel tables go, or are worked out | They repeat Core or each other |
| A trip can be paid for by someone else | Federal staff need approval first, and Ethics asks about it |

## Library changes

Neither domain is in the library yet. Their outlines gain six things:

| Domain | Add |
| --- | --- |
| Time and attendance | A list of problems the approver has to settle |
| Time and attendance | Entering hours for someone else, under your own name |
| Time and attendance | An agreement before overtime is paid back as time off |
| Travel and expenses | The trip's dates next to the event's |
| Travel and expenses | Who else paid for the trip, checked for a conflict |
| Travel and expenses | Credits from canceled flights |

## Decisions

Every decision is approved.

1. **Build Time and Attendance's first round,** four tables, with these columns. *Approved.*
2. **Build its second round,** two tables. *Approved.*
3. **Refuse a person's own approval,** with a server rule. *Approved.* It only works once each user is linked to their contact.
4. **Let someone enter hours for another person,** under their own name and with a reason. *Approved.*
5. **Warn about problems, and don't block for them.** *Approved.* Blocking could hold up someone's pay.
6. **Hide the kind of leave, and whether it's family leave,** on Time Entry. *Approved.*
7. **Build Travel and Expenses' first round,** six tables. *Approved.*
8. **Build its second round,** two tables. *Approved.*
9. **Put every trip cost on the report,** even what the agency's card paid. *Approved.* It's more typing until card charges can load by themselves.
10. **Have someone other than the approver check an expense report.** *Approved.* A small office may only have one person for both, so this could be a setting.
11. **Add the eight columns to Core's tables.** *Approved.*
12. **Add the 14 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.** Test the rule on a person's own approval first. It compares a contact with a user's contact.
- **Names made from other columns.** Six tables here use them.
- **How an approver gets to see a timesheet.** Sharing is one way, and a role for the whole office is another.
- **How many rows this makes.** 1,000 people entering five days a week make about 260,000 entries a year.
- **Union rules.** Many set their own overtime, shift and call-back pay.
- **Shift workers.** The [Shift Scheduling](../../features/shift-scheduling/BUILD.md) feature has its own tables, and nothing here reads them.
- **Travel abroad.** Some staff need a security briefing first. That belongs to personnel vetting.
- **Moving old rows.** I haven't written the steps.
- **Forms, views, roles and flows.** Those come with the build.
