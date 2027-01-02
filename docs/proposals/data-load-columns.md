# Columns: Employment Record and data loads

[Backlog](../backlog.md) · [Data from other systems](data-from-other-systems.md) · [The load test](data-load-test.md) · [Time and travel columns](time-and-travel-columns.md) · [Personnel and Learning columns](personnel-and-learning-columns.md) · [Rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** The maintainer approved the [design](data-from-other-systems.md#decisions) and the [test's three decisions](data-load-test.md#decisions) the same day. This page has four new tables with 73 columns, nine more columns on tables we already have, and seven new choices. The maintainer approved its [decisions](#decisions) too. Nothing here is built.

## In short

- **Employment Record never shows the employee number in its name.** A lookup shows a record's name to people who can't open it.
- **It holds five dates, and only ones our apps use.** The federal government keeps five *service* dates alone for each person. We'd load one.
- **There's a third shared table that the design didn't have: Data File.** The design gives each file its own schedule, its own limit and its own team, and those need a home.
- **A private value goes in one hidden column.** Without it, a flow couldn't make the change.
- **A file that's too long stops the load too,** and not only a short one.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **Key** means the load finds the row by it.

## Workforce foundation

### Employment Record

One row is one employee number at this agency. **The personnel office's team owns it,** and nobody else can open it, apart from the load's own account and our flows.

**Name:** a number of its own. Never the employee number.

| Column | Type | Notes |
| --- | --- | --- |
| Employment Record Number, R | Text, numbered automatically | |
| Employee Number, R, P | Text, key | Locked after it's saved |
| Person, R, P | Lookup to Contact | |
| Employment Type | Core's choice | Full Time, Part Time, Temporary and so on |
| Hire Date | Date | The latest one. Blank until a load brings it. |
| First Hire Date | Date | Copied from the first Hire Date, and locked. The personnel office can fix it. |
| Service Date | Date | What years of service are counted from |
| Earliest Retirement Date | Date, hidden column | For adding up, and never a list of names |
| Last Day Date | Date | |
| Employment Record Status, R | New choice | Not Started, Employed, Left. Worked out from the dates. |
| Matched By, R, P | Lookup to User | Who said this number is this person |
| Matched Date, R | Date | |
| Last Loaded Date | Date | Worked out. When a load last changed this row. |

**When someone comes back with the same number,** their row reopens. Hire Date gets the new date, Last Day Date is cleared, and First Hire Date stays. [Maryland's personnel system](https://dbm.maryland.gov/sps/Documents/Edit%20Service%20Dates%20QG.pdf) does the same: a rehire overwrites the hire date and leaves the original alone. A return always waits for a person to say yes.

**There's no "on leave".** It would tell everyone in the personnel office that someone is away, and why is often medical. Payroll knows.

**There's no reason for leaving.** The [personnel action](workforce-foundation.md#personnel-action-appbase_personnelaction) has it.

#### The dates we leave out

The [federal reporting guide](https://www.opm.gov/policy-data-oversight/data-analysis-documentation/data-policy-guidance/hr-reporting/ghrr.pdf) of October 2026 has five service dates: for leave, retirement, layoffs, the savings plan and special retirement. Maryland's guide has separate ones for length of service and for leave. One person's dates don't have to match.

**Each app would need a reason to have one:**

| Date | Who needs it here | Loaded? |
| --- | --- | --- |
| Length of service | [Service Milestone](personnel-and-learning-columns.md#service-milestone), and turnover by length of service in the [reports](first-reports.md) | Yes, as Service Date |
| Leave | Nobody. Payroll works out how fast leave builds up. | No |
| Retirement | Nobody yet. Retirement adds up each period of service itself. | No |
| Layoffs | [Placement Priority](personnel-and-learning-columns.md#placement-priority) has a Seniority Date that someone types | No |
| Savings plan, special retirement | Nobody | No |

Adding one later is easy. Taking a private date back out isn't.

**The federal guide identifies people by Social Security number.** I searched it for an employee number and found none. So a federal agency needs its own system's number in the file, and shouldn't send us the file it sends the government.

### Two settings

Each is an environment variable, which is a value an agency sets once when it installs the app.

| Setting | Values | Starts as |
| --- | --- | --- |
| Assignments Kept In | Here, or Personnel System | Here |
| Positions Kept In | Here, or Personnel System | Here |

"Here" is how the flows work today, so nothing changes for an agency that ignores them. An environment variable can't limit what someone types. A flow that reads any other word stops with an error and changes nothing.

### What other foundation tables gain

| Table | New columns | Why |
| --- | --- | --- |
| Position | Last Loaded Date. Position Number becomes a key. | The form locks a loaded row, and says when a load last changed it |
| Position Assignment | Last Loaded Date | The same |
| [Personnel Action](workforce-foundation.md#personnel-action-appbase_personnelaction) | Sent To Personnel System Date, Personnel System Number, Personnel System Problem | The design says everything we send gets an answer. Timesheet has these three already, and the action has only the day it was filed. |

Personnel System Problem is long text, and it's what they said was wrong. Personnel System Number is text, and it's their number for the action.

**Last Loaded Date isn't the last time we checked.** A load skips rows that didn't change. Data File says when the last good load ran, and the form should show both.

## Process Automation

### Data File

New, and not in the design. One row is one kind of file, such as "Leave balances from payroll". **The agency owns it,** and everyone who uses a module that loads data can read it. Nothing in it is private.

**Name:** a title.

| Column | Type | Notes |
| --- | --- | --- |
| File Code, R | Text, key | Letters, digits and dashes only, such as `LEAVE-BALANCES` |
| Source Module, R | Text | The module it feeds |
| Data File Direction, R | New choice | Coming In, Going Out |
| Other System Name, R | Text | Such as "Payroll" |
| Other System Contact Person, P | Lookup to Contact | Who to tell when something's wrong there |
| File Contents, R | Long text | What's in it, and what has to be taken out first |
| Layout Link | Link | |
| Data Load Method | New choice | Straight In, Compare First. Required for a file coming in. |
| Safe Facts | Long text | One on each line. A flow may change these without asking. |
| Settled By Team, R | Lookup to Team | It owns the loads and the differences |
| Schedule Frequency, R | Core's choice | |
| Next Expected Date | Date | Worked out. A view lists the ones that are late. |
| Expected Row Count | Whole number | From the last good load. A person can change it to let a different file through. |
| Row Count Limit Percent | Whole number | Starts at 10 |
| Answer Due Days | Whole number | For a file going out |
| Last Good Load Date | Date | Worked out |
| Sort Order | Whole number | Codes first, then positions, people, assignments and balances |
| Is Active, R | Yes or no | |

**Why a table?** The design promises a list of loads that should have run and didn't. A Data Load row exists only after a load runs, so it can't say what's missing.

### Data Load

One row is one run of one file. **The team on its Data File owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Load Number, R | Text, numbered automatically | |
| Load Key, R | Text, key | The file's code and when the run started, such as `LEAVE-BALANCES-20310503-0600` |
| Data File, R | Lookup | |
| File Name | Text | |
| Data Date, R | Date | The day the file describes |
| Started Date Time, R | Date and time | |
| Finished Date Time | Date and time | |
| Row Count, R | Whole number | How many rows the file had |
| Expected Row Count | Whole number | Copied from the Data File |
| New Row Count, Changed Row Count, Refused Row Count | Whole number | Worked out |
| Same Row Count | Whole number | Worked out. What's left after the other three. |
| Missing Row Count | Whole number | Worked out. Rows we have that the file doesn't. |
| Open Difference Count | Whole number | Worked out |
| Data Load Status, R | New choice | Running, Stopped, Done, Done With Problems, Failed |
| Problem Details | Long text | |
| Answered Date | Date | For a file going out |
| Checked By, P | Lookup to User | Required to restart one that stopped |
| Checked Date | Date | |
| Check Notes | Long text | |

**"Done With Problems" matters.** One bad row made a whole dataflow run say ["Failed"](data-load-test.md#the-dataflow) in the test, when the other five were saved. Here, Failed means nothing was saved.

**For a file going out,** Refused Row Count is how many rows the other system turned down. Each record also says why, in its own columns.

### Data Difference

One row is one fact that didn't match. **The team on its Data File owns it,** and nobody else can open it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Difference Number, R | Text, numbered automatically | |
| Difference Key, R, P | Text, key | The file, the row and the fact, such as `PEOPLE-104233-LAST-DAY` |
| Data File, R | Lookup | |
| Data Load | Lookup | The last one that had it. Blank once that load is deleted. |
| Data Difference Kind, R | New choice | Nobody To Match, Bad Value, Missing From The File, Different From Ours |
| File Row Code, R, P | Text | What the file calls the row, such as the employee number |
| Fact Name | Text | Such as "Last Day" |
| Our Value, Their Value | Text | Blank when the fact is private |
| Is Private, R | Yes or no | |
| Private Value | Text, hidden column | What they say |
| Row Details, P | Long text | Only for Nobody To Match: the name, work email and office from the file |
| First Seen Date, R; Last Seen Date, R | Date | |
| Data Difference Status, R | New choice | Open, Waiting For Them, Allowed, Settled |
| Data Difference Decision | New choice | Change Ours, They Fix Theirs, Match To A Person, Allow It For Now, It Went Away |
| Decision Reason | Long text | Required to allow one |
| Decided By, P | Lookup to User | Blank when a flow did it |
| Decision Date | Date | |
| Allowed Until Date | Date | Required to allow one |
| Reported Date | Date | When we told the other system's office |

**The same difference tomorrow is the same row.** The key makes that true, and Last Seen Date moves. So a list shows how long something has been wrong, and the Library of Congress's 1,303 differences would be 1,303 rows and not that many every day.

**It reopens by itself** when someone settled it and the next file still has it, or when Allowed Until Date passes. **It closes by itself** when the next good load doesn't have it.

**About the private value.** The approved rule says a difference never shows one. But a flow has to know a new retirement date to save it. So the row says the two sides differ, their value sits in the hidden column, and ours is a click away on the record itself. Only the personnel office and our flows can read the hidden column.

#### What the Workforce foundation adds to it

| Column | Type | Notes |
| --- | --- | --- |
| Employment Record | Lookup | |
| Position | Lookup | |
| Position Assignment | Lookup | |
| Suggested Person, P | Lookup to Contact | A flow fills it in from the work email. Someone has to say yes. |

Other modules add their own lookup when they have something that can differ.

## Columns on approved tables

| Table | Change |
| --- | --- |
| [Leave Balance](time-and-travel-columns.md#leave-balance) | Gains Employment Record and Pay Period, both required. Its key is those two and the leave type. *Approved with the test.* |
| [Pay Period](time-and-travel-columns.md#pay-period), [Leave Type](personnel-and-learning-columns.md#leave-type), [Bargaining Unit](personnel-and-learning-columns.md#bargaining-unit), [Time Code](core-columns.md#time-code) | The code each one already has becomes its key |

## How a load runs

1. **The query reads the file and our own table,** and compares them. It also checks the number of rows against Expected Row Count.
2. **It writes one Data Load row,** and then the rows that changed or the differences. If the count is outside the limit, it writes only the Data Load row.
3. **A flow starts when the dataflow finishes.** Microsoft has a [trigger](https://learn.microsoft.com/en-us/connectors/dataflows/) for that. It says whether the run worked and when, and gives no counts. The flow reads those from the dataflow's history, which the test found in Dataverse.
4. **The flow fills in the counts,** hands the rows to the right team, and closes differences that went away.
5. **It makes the safe changes.** Everything else waits for a person.

**What's safe to start with:** Last Day Date, Service Date, Earliest Retirement Date, and a move to an office we already know. Filling in a blank is always safe. A new number, a return and a missing row never are.

**A new person takes two loads.** The first finds a number nobody has. Someone matches it to a contact, or makes one, and a flow creates the Employment Record. The next load sees the blanks and fills them in.

**Some government clouds can't use that trigger.** Its page says the only special cloud it supports is the US government's community cloud. Anywhere else, a flow on a schedule looks for new Data Load rows.

## Tested against real cases

| What they need | These columns |
| --- | --- |
| **The library:** the field, both values, when it was found, who settled it, and an exception with a reason and an end date | Yes, all of them |
| **Maryland:** the hire date and the original, kept apart | Yes |
| A service date that counts earlier time, adjusted by hand | Yes, when the personnel system sends it. Nobody adjusts it here. |
| **The federal reporting office:** a row count within 5% of the last file, either way | Yes. The limit starts at 10, and an agency can set 5. |
| **Library of Congress:** see how old each difference is | Yes |
| **University of Houston:** raises that never arrived | Yes. A personnel action that was sent and has no number back stays on a list. |
| **Houston:** former employees still marked active | Partly. Employment Record says Left, and someone still has to turn the account off. |

## Decisions

Every decision is approved.

1. **Add Data File, a third shared table.** *Approved.* The design approved two. Without this one, the schedule, the limit, the safe facts and the team would be buried in each flow.
2. **Give Employment Record a number of its own for a name.** *Approved.* The cost is that staff see the employee number only in a view's columns or on the form.
3. **Load one service date, and leave out the others** until an app needs one. *Approved.*
4. **Keep "on leave" and the reason for leaving out.** *Approved.*
5. **Put a private value in one hidden column on Data Difference.** *Approved.* The other way is to load private facts straight in with nobody checking.
6. **Stop on a file that's too long, as well as too short.** *Approved.* A file sent twice in one would otherwise go through. An agency that hires many people at once raises the limit that week.
7. **Add three columns to Personnel Action** for the personnel system's answer. *Approved.*
8. **Use two environment variables for who keeps positions and assignments,** starting as Here. *Approved.*
9. **Let a flow make the safe changes listed above,** and fill in any blank. *Approved.* An agency can empty the list, and then a person approves every one.

## What hasn't been checked

- **A dataflow that compares before it writes.** The test [didn't get to it](data-load-test.md#whats-left), and every step above depends on it. I'd try that before building. It needs a Dataverse connection that only the maintainer can approve. [How to run it](../handoff-extra-apps.md#picking-up-the-compare-first-test) has the steps.
- **A key made of three lookups.** The test used two lookups and a text code.
- **A lookup left blank.** When nobody has the number, the difference has no Employment Record to point to. I don't know if a dataflow accepts that or refuses the row.
- **Whether a dataflow can write a hidden column.**
- **A real file.** No agency has shown us one.
