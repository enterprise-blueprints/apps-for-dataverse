# Proposal: Store date-only columns as dates

[Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Building and changing modules](../building.md) · [Versions and releases](../releasing.md)

**Proposed December 29, 2026. Waiting for the maintainer's decisions.** No column has been changed.

A date-only column, such as Filed Date, shows only a date on screen, but in nearly every module it stores a date and a time. Dataverse shifts that time into each person's time zone before showing it. When a flow or the sample data writes February 24, Dataverse stores midnight UTC, and someone in Central time sees February 23. This proposal changes those columns to Dataverse's Date Only behavior, which stores no time, so everyone sees the same date.

## In short

- **798 columns change,** on 237 tables in 27 solutions. The number excludes the `test` solution.
- **The error matters most for deadlines.** The EEO and Misconduct flows calculate legal deadlines, and each one shows a day early to anyone in a US time zone.
- **Little else has to change.** No view filters these columns by hours, and there are no calculated columns, rollup columns, business rules or classic workflows on them. The flows already receive these dates without a time.
- **Stored dates can be converted with one rule:** keep the UTC date. It gives the right date for all 7,435 values in APP BASE - DOMAINS.
- **It can't be undone.** Dataverse doesn't let a Date Only column change back.
- **It's cheapest before the next releases,** since most modules would otherwise release twice.

## Questions for the maintainer

1. **Change all 798 columns to Date Only?** Recommended. The [alternatives](#alternatives) keep the fault or work around it.
2. **Leave the 12 Time Zone Independent columns as they are?** Recommended. They already show everyone the same date. Dataverse can't change them to Date Only, so the only way is to delete and recreate them. They're listed [below](#columns-that-stay-as-they-are).
3. **Try it on the Workforce foundation first, then stop for review?** Recommended. It has only 12 of the columns, yet it covers every step: it's unmanaged in one environment and managed in another, and it has sample data and tested flows.
4. **Do this before the next releases?** Recommended.
5. **Fix how flows work out "today" in a separate round?** Recommended. It's a [related fault](#what-this-doesnt-fix) that this change doesn't fix, and the fix needs a new setting in Core.

## What Dataverse does

These points come from Microsoft's pages for [makers](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/behavior-format-date-time-field) and [developers](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/behavior-format-date-time-attribute), read December 29, 2026.

| Behavior | What it stores | What people see |
| --- | --- | --- |
| User Local, the default when a script or the API doesn't set one | A UTC date and time | The date and time in their own time zone |
| Date Only | A date | The same date everywhere |
| Time Zone Independent | A date and time, with no time zone | The same date and time everywhere |

- User Local can change to either of the others, once. Nothing changes back.
- A managed column can be changed only by its publisher, through an upgrade of the solution that added it.
- Changing the behavior doesn't change stored values. A separate system job, `ConvertDateAndTimeBehavior`, does that. It needs a system administrator. It runs no flows or plug-ins and leaves Modified On alone, but it is audited.
- The pages don't say whether installing an upgrade converts stored values. The trial has to answer that.

## What's in the repository

| Layer | Solutions | Columns to change |
| --- | --- | --- |
| Core | Core | 35 |
| Features | Shift Scheduling | 4 |
| Foundation | Adjudication (33), Workforce (12) | 45 |
| Domains | 23 modules, from Positions (2) to Investigations (83) | 714 |

Contact Center, Knowledge Management and Process Automation have none to change. Shift Scheduling isn't installed in any of the four environments, so its change is made in its source files and checked at its next import.

The columns are this way because `date()` in `.scripts/dataverse/schema.py` sets User Local. New columns get the fault until that changes.

### Columns that stay as they are

| Solution | Table | Columns |
| --- | --- | --- |
| Core | Legal Authority | Effective Date, Expiration Date |
| Knowledge Management | KM Item | Highlight From Date, Highlight To Date |
| Asset Management | Asset | In Service Date, Last Inventory Date, Purchased Date |
| Asset Management | Asset Assignment | Actual Return Date, Assignment Date, Expected Return Date |
| Request Tracker | Request | Request Date |
| Contact Center | External Interaction | Follow Up Date |

## Converting the stored dates

The time stored with a date shows how it got there. These are all the values in the affected columns in APP BASE - DOMAINS:

| Stored time (UTC) | Values | Where that time comes from |
| --- | --- | --- |
| 05:00 or 06:00 | 6,168 | Midnight in a US time zone, mostly Central |
| 00:00 | 1,139 | A date written without a time |
| 07:00 or 08:00 | 125 | Midnight in a US time zone, mostly Pacific |
| 23:59 | 3 | The end of a day |

Midnight in any US state falls between 04:00 and 10:00 UTC on the same date, so keeping the UTC date is right for every row above. Converting by a US time zone, or by the zone of each record's creator, would look like the natural choice. It would move the 1,139 dates written without a time back a day.

The rule in Dataverse's terms is `SpecificTimeZone` with time zone code 92, which is UTC. It's wrong for dates typed east of UTC, such as in Guam, where midnight falls on the previous UTC date. An agency there would need its own time zone instead, and any dates its flows wrote would need checking.

## What else is affected

| Part | Effect |
| --- | --- |
| Forms and views | None expected. Date Only rejects filters that count hours or minutes, and no view uses one on these columns. |
| Flow triggers | None expected. Run history shows triggers already send `2027-04-12`, with no time. |
| Flow steps that list or get rows | These send `2027-09-01T00:00:00Z` today and would send `2027-09-01`. The date expressions should accept both, and the trial's flow checks confirm it for the tested flows. |
| Flows that write dates | None expected. Each writes `yyyy-MM-dd` or copies another date-only column. One flow copies a date into a column with a time, [covered below](#what-this-doesnt-fix). |
| Scripts that call the Web API | Dates come back as `2027-04-12`, and a write that includes a time may be refused. The test scripts and `check_roles.py` need a look. |
| Sample data | The files store times such as `T05:00:00Z`. The trial shows whether the import accepts them. If not, a script rewrites them as dates. |

## Order of work

1. **Trial on a throwaway table** in APP BASE - FOUNDATION, deleted afterwards. It holds one value for each stored time above. It confirms the conversion rule, how the source files record Date Only, and what the sample data import accepts.
2. **Trial on the Workforce foundation.** Change and convert its 12 columns in FOUNDATION, then upgrade the managed copy in DOMAINS and see what happens to the stored dates. Compare every date before and after, check them as a Central time user, and rerun the 12 foundation flow checks and the 37 Misconduct and EEO ones. **Stop here for the maintainer's review.**
3. **Change the tools and the rule.** `date()` in `schema.py` creates Date Only columns, and `datetime()`, which builds on it, stays User Local. The [design conventions](../design-conventions.md#column-types) say so. A new script, `convert_dates.py`, changes a solution's columns, runs the conversion and compares the dates before and after.
4. **Core,** then its upgrades in FEATURES, FOUNDATION and DOMAINS.
5. **The Adjudication foundation,** its upgrade in DOMAINS, and Shift Scheduling's source files.
6. **The 23 domain modules** in DOMAINS, a few at a time. Run one conversion job at a time, and import nothing while one runs, as Microsoft advises.
7. **For each module:** sync the source, update the sample data and changelog, and commit.

Before each solution, the script saves its dates to a file outside the repository, so a wrong conversion can be put right.

## Releases and upgrades

Each changed solution gets a **Changed** entry, which raises Minor under the [version rules](../releasing.md#versions). The entry says that an upgrade can't be undone. If the trial shows that upgrades don't convert stored dates, it also says how to run the conversion.

The modules have no known installations outside the APP BASE environments. That's the main reason to do this now: later, each agency would have to convert its own records.

## What this doesn't fix

**Nine flows take a date from a moment in time, and they use the UTC date.** After 7 p.m. Eastern in winter, or 8 p.m. in summer, that's already tomorrow. An action requested on Tuesday evening is dated Wednesday.

- **Seven use the current time:** Request the Personnel Action for Discipline, Request the Personnel Action for Relief, Request the Appointment, End Access Restrictions on Their Scheduled End Date, List Who's Expected at a New Hearing, and the two that update a case's next event date.
- **Two use the time papers were served:** Copy the Service Date to a Protection Order and Set the Response Deadline When Papers Are Served. An evening service would start the response period a day late.

**One flow puts a date into a column with a time.** Appeals' Create Action Items for Instructions copies an instruction's Due Date to the action item's due date and time. That's midnight UTC, so the action item is still due the evening before for US users.

A flow has no user whose time zone it could use, so the fix for all ten is probably a setting in Core that holds the agency's time zone. That's new schema, so it would come as its own proposal. Eight of the ten flows are still off, so it fits with fixing those.

## Alternatives

- **Leave the columns alone.** Dates from flows and sample data stay a day early for US users.
- **Have flows and sample data write local midnight.** This needs a time zone setting for each environment and care in every new flow. People in two time zones could still see different dates.
- **Change to Time Zone Independent.** Everyone would see the same date, but the column would still store a time that means nothing. This can't be undone either.
