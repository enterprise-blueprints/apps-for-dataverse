# Design: Data from personnel and payroll systems

[Backlog](../backlog.md) · [Workforce foundation](workforce-foundation.md) · [Time and travel](time-and-travel-columns.md) · [Workforce planning](workforce-planning.md) · [First reports](first-reports.md) · [Rule for people](people.md) · [Dataverse notes](../dataverse-notes.md) · [Build order](patterns-and-build-order.md)

**Written January 1, 2027.** **The maintainer approved every [decision](#decisions) the same day.** Nothing here is built. A [test](data-load-test.md) worked, and its three decisions are approved too. This page names tables. Their [columns](data-load-columns.md) are approved, and add a third shared table, Data File.

Almost every Workforce design says that some facts come from a personnel or payroll system. None of them says how the facts get here. This page answers that once, for all of them.

## In short

- **One system owns each fact.** The other one keeps a copy and never changes it.
- **Most agencies already have an official personnel system,** and our apps work beside it. An agency chooses who owns positions and assignments.
- **One new table in the Workforce foundation: Employment Record.** It holds the employee number, which is the only safe way to match a payroll row to a person. We had nowhere to put it.
- **Two new shared tables in Process Automation:** one row for each load, and one for each thing that didn't match.
- **A load never deletes anything,** and it stops when the file looks too short.
- **Whatever we send out, we bring the answer back.** The Library of Congress has a one-way link to payroll, and its differences would cost an estimated $726,162 to fix.
- **We publish file layouts, not ready-made connections.** Every agency's system is different.

## What goes wrong

**A link that only goes one way.** The Library of Congress sends hours from its [timekeeping system](https://www.oversight.gov/sites/default/files/documents/reports/2026-04/2024-SP-102-GovTA-Evaluation-Final-Report.pdf) to payroll, and payroll can't send corrections back. By February 2025 there were 1,303 differences in leave balances. The library estimates 10 hours to check and fix each one.

**A mistake in the transfer that nobody sees.** At the [University of Houston System](https://fmx.cpa.texas.gov/fm/audit/ar24-4q/UHS-(07-02-24)_508c.pdf), the state's auditors found six people in their sample whose raises or promotions were missing or wrong in the state's system. The university blamed a programming error in the transfer.

**People who left still have accounts.** [Houston's auditors](https://houstontx.gov/controller/audit/reports/2027/2027-04_HR_Hiring_Process_Audit_Report-110226.pdf) found 72 former employees still marked active in one part of the city's hiring system. It connects only partly to the city's personnel system.

**Copying by hand.** [Honolulu](https://www8.honolulu.gov/oca/wp-content/uploads/sites/39/2024/03/DHR_Audit_Final_Report.pdf) ran hiring from four separate databases, and staff moved the data between them.

**So a good link does four things.** It matches on a number, counts what it moved, shows what didn't fit, and gets an answer.

## Who owns each fact

| Fact | Usual owner | Direction | Where it goes here |
| --- | --- | --- | --- |
| Employee number, hire date, service date, earliest retirement date, last day | Personnel system | In | **Employment Record** |
| Pay periods, and the codes for leave, unions and hours | Payroll | In | The lists in [Time and Attendance](time-and-travel-columns.md#pay-period), the foundation and Core |
| Leave balances | Payroll | In | [Leave Balance](time-and-travel-columns.md#leave-balance) |
| Final pay | Payroll | In | Retirement's [Final Pay Record](performance-separations-retirement-labor-columns.md#final-pay-record) |
| Positions | **The agency chooses** | Either | Position |
| Who holds which position | **The agency chooses** | Either | Position Assignment |
| A personnel action and its approval | Our app | Out, and an answer back | Personnel Action |
| Approved hours | Our app | Out, and an answer back | [Timesheet](time-and-travel-columns.md#timesheet) |
| Benefit choices | Our app | Out, and an answer back | [HR Benefit Carrier Update](benefits-enrollment-columns.md#hr-benefit-carrier-update) |
| Social Security number, bank account, home address, tax choices | Payroll | **Never** | Nowhere |

**The list of things we never load matters most.** If a file has them, the person who makes the file takes them out first.

### Who owns assignments

**Two of our own flows would fight with a load.** The foundation has a flow that gives someone their new position when a [personnel action is processed](workforce-foundation.md#flows). If the personnel system sends the same change, both would write it, and the person would hold the job twice.

So the foundation gets one setting:

| Setting | Who changes the assignment | What a processed action does |
| --- | --- | --- |
| **Here** | Our flow | Gives the person the job, as designed |
| **Personnel system** | The load | Nothing. When the load brings the change, a flow marks the action as filed. |

Positions have the same setting. It can differ from the one for assignments, because some agencies plan positions here and record people elsewhere.

## Employment Record: the missing link

**A payroll file says "employee 104233", and we have nowhere to look that up.** The [rule for people](people.md#when-a-table-of-our-own-is-right) saw this coming. It said an employee number doesn't belong on Contact, where everyone can read it, and left the answer for later.

**Employment Record** is one person's time with the agency. It points to the contact and holds the number, the dates and the kind of employee. *Changed later that day,* after the [test](data-load-test.md#decisions): there's one record for each employee number. Someone who comes back with the same number reopens theirs, with a new hire date.

It passes the rule's three tests: it describes a period and not a person, it has facts of its own, and it copies nothing from the contact.

**Why not a hidden column on Contact?** Dataverse matches rows on a [key](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/define-alternate-keys-entity), and a hidden column can't be part of one. A table that only the personnel office can open gives us both the key and the privacy.

**Tables that get loaded point to it.** A dataflow finds a row through [that table's own key](https://learn.microsoft.com/en-us/power-query/dataflows/get-best-of-standard-dataflows), and it can't follow a second link from there. So Leave Balance needs a lookup to the Employment Record. A flow then fills in the person.

**A new person:**

1. The file has a number we don't know.
2. A flow looks for a contact with the same work email, and suggests it.
3. Someone in the personnel office says yes, or makes a new contact. **Nobody gets matched by name alone.**

**When someone leaves,** their last day arrives in the file. Separations can start from it, and so can turning off their account.

## Two shared tables

They go in Process Automation, which modules can already depend on.

| Table | One row is | What it holds |
| --- | --- | --- |
| Data Load | One run of one file | Where it came from, the day it describes, how many rows arrived, and how many were new, changed, the same or refused. Who checked it. |
| Data Difference | One thing that didn't match | The kind: nobody to match, a bad value, missing from the file, or different from ours. Which row, what each side says, who settles it, and what they decided. |

**Each module adds its own link to Data Difference,** the way every shared table works here. A difference about a position opens that position.

**They pass the test for sharing.** Positions, Time and Attendance, Benefits Enrollment and Retirement need the same columns. One office can also see every failed load in one list. The library has this for positions only, as Position Difference.

**A difference never shows a private value.** If the two sides disagree about something hidden, the row only says that they differ.

**Some differences are allowed.** An acting manager may be right here and missing from payroll. So a difference can be accepted until a set date, with a reason.

## Two ways in

| | Straight in | Compare first |
| --- | --- | --- |
| Use it for | Lists of codes, pay periods and leave balances | People, positions and assignments |
| Why | Only payroll changes them, and a wrong one is fixed by the next file | One bad row can empty a position or start a separation |
| How | The load writes the rows that changed, matched on the table's key | The load writes each difference. A flow makes the safe changes, and a person settles the rest. |

**What's safe to change without asking** is a short list, such as a new last day or a new office that we already know. Everything else waits for a person.

**The order matters:** codes first, then positions, then people, then assignments, then balances.

### Tools

| Tool | Good for | Limits Microsoft gives |
| --- | --- | --- |
| [Dataflow](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-and-use-dataflows) | A file or database on a schedule. **Start here.** | At most every 30 minutes. It can't fill a lookup that points to more than one kind of table. |
| [Import wizard](https://learn.microsoft.com/en-us/power-platform/admin/import-data-all-record-types) | The first load, or a small agency by hand | About 20,000 rows, and 8 MB for a file |
| [Code that calls Dataverse](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-upsert-insert-update-record) | Very large files, or changes that can't wait | Someone has to write it and look after it |

**All three use the same tables and keys,** so an agency can change tools later.

**A dataflow's own word for how it went isn't enough.** One bad row makes the run say "Failed", though [the rest are saved](data-load-test.md#the-dataflow). So Data Load keeps the counts.

**A dataflow can't set who owns a row.** Microsoft [leaves the owner out](https://learn.microsoft.com/en-us/power-query/dataflows/get-best-of-standard-dataflows). So a flow sets it after a load.

## Rules to build in

1. **Match on a number.** Never on a name.
2. **Every load makes a Data Load row,** even when nothing changed. A list shows the ones that should have run and didn't.
3. **A load never deletes.** A dataflow has a setting that removes rows missing from the file, and it stays off. A missing person becomes a difference.
4. **A short file stops the load.** If a file has 10% fewer rows than the last one, nothing changes until someone says it's right. Each file has its own number, and 10% is where it starts.
5. **Loading the same file twice adds nothing.** The key makes that true. It would still [mark every row as changed](data-load-test.md#what-we-found), so a load writes only the rows that are different.
6. **Copies are locked.** People can't edit what another system owns. The form says where the fact comes from and when it last arrived.
7. **Anything sent out waits for an answer.** It has the date it was sent, the other system's number, and what it said was wrong. Timesheet already has all three. A list shows what's still waiting after a few days.
8. **A load has its own account,** with a role that opens only the tables it fills.
9. **Key values avoid [ten characters](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/define-alternate-keys-entity)** that Microsoft says break lookups by key. Five of them [did](data-load-test.md#what-we-found): `/`, `&`, `\`, `?` and `+`.
10. **Old loads get deleted.** A load with nothing open goes after 90 days. A settled difference stays as long as the record it's about.

## What we give an agency

**A layout for each file, and a made-up example.** The layout says which columns the file has, what goes in each, and which one is the key. The agency's own staff make the file, or point a dataflow at their database.

**Not a ready-made dataflow.** A solution [can carry one](https://learn.microsoft.com/en-us/power-query/dataflows/dataflow-solution-awareness), but Microsoft's list of limits is long:

- Someone has to enter its sign-in details again after every import, even when nothing changed.
- It can't use the settings that change between environments.
- Updating one that belongs to someone else isn't supported.
- An account made for a program can't deploy it.

**Federal agencies may have a head start.** They already send personnel, payroll and training files to the government's personnel office in [standard layouts](https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/). Ours should follow those where they can. I know they exist, and I haven't opened them.

## What it changes in approved designs

| Where | Change |
| --- | --- |
| Workforce foundation | Employment Record, two settings, and a check in the flow that applies an action |
| [Leave Balance](time-and-travel-columns.md#leave-balance) | Gains a lookup to Employment Record. *Changed later that day:* it gains a Pay Period too. Its key is the Employment Record, the leave type and the pay period, because a dataflow [can't use a date in a key](data-load-test.md#the-dataflow). |
| Pay Period, Leave Type, Bargaining Unit and Time Code | Their codes become keys |
| [Service Milestone](personnel-and-learning-columns.md#service-milestone) | ~~The date someone can retire comes from Employment Record~~ *Changed later that day:* it loses that type, so there's [no list of who could retire](workforce-planning-columns.md#decisions) |
| [Time Entry](time-and-travel-columns.md#what-time-and-attendance-adds-to-time-entry) | Nothing. Hours go out on the timesheet. |

**The finance system could work the same way.** How [amounts arrive from it](financial.md#decisions) is still undecided, and the same two tables would serve. Financial Posting already refuses the same number twice. I'd leave that question open until a finance office answers it.

## What stays out

- **A live link to any one product.** Each has its own rules, and an agency's staff know theirs.
- **Working out pay.**
- **Showing another system's data without storing it.** Dataverse can do that with virtual tables. They [can't have keys](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/define-alternate-keys-entity), and our flows need rows that are really here.
- **Cleaning up the other system.** A difference tells someone to fix it there.

## Tested against real cases

| What they need | This design |
| --- | --- |
| **Library of Congress:** errors found when they're made, not years later | Partly. Each load compares balances, and can't stop someone from entering the wrong hours. |
| Payroll's number wins | Yes |
| Leave that payroll doesn't track, such as donated hours | Yes, as an accepted difference |
| **University of Houston:** raises missing after a transfer | Yes, if the answer comes back. An action with no answer stays on a list. |
| **Houston:** accounts that outlive the job | Partly. The last day arrives, and someone still has to act. |
| **Honolulu:** one place for vacancies | Yes |
| **The library:** positions that differ, with who settled it and any exception | Yes |
| **The Nuclear Regulatory Commission's** [notice](what-agencies-are-buying.md#a-closer-look-at-the-nuclear-regulatory-commission): connect to the official personnel systems | Yes, by file. I don't know which systems it has in mind. |

## Decisions

Every decision is approved.

1. **Give each fact one owner,** as the [table](#who-owns-each-fact) says, and never load the last row. *Approved.*
2. **Let each agency choose who owns positions and assignments,** with a setting for each. *Approved.* Without it, our flow and a load would both write the same change.
3. **Add Employment Record to the Workforce foundation.** *Approved.* It also settles the question the rule for people left open.
4. **Add Data Load and Data Difference to Process Automation.** *Approved.*
5. **Write codes and balances straight in, and compare people and positions first.** *Approved.* Comparing takes more work to build.
6. **Never delete from a load, and stop on a short file,** starting at 10%. *Approved.*
7. **Give agencies layouts and examples, not connections.** *Approved.* The cost is that each agency has to set up its own.
8. **Build Employment Record and the settings first in step 7,** and the two shared tables with the first file. *Approved.*
9. **Try one load in the test environment before building any of it.** *Approved.* I can make the tables and a made-up file. You'd have to sign in to make the dataflow.

## What hasn't been checked

- **A dataflow that writes only the differences.** The [test](data-load-test.md#whats-left) loaded balances, and this is what it has left.
- **Which account a scheduled dataflow runs as.** Microsoft's pages didn't say. Started by hand, its rows belong to the account that made it.
- **Government clouds.** I couldn't find whether Power Apps dataflows are in all of them. The page I read points to a separate list that I didn't open. The [trigger](data-load-columns.md#how-a-load-runs) that starts a flow after a dataflow isn't in all of them.
- **A real personnel or payroll file.** An agency would have to show us one.
- **How long differences have to be kept.** A records officer should say.
