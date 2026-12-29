# Proposal: Store date-only columns as dates

[Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Building and changing modules](../building.md) · [Versions and releases](../releasing.md)

**Proposed, approved and done December 29, 2026.** The [trial](#what-the-trial-showed) switched the Workforce foundation's 12 columns, and after reviewing it the maintainer approved the other 786. All 798 columns are now Date Only, and [every stored date kept its value](#the-result). The sections before the trial's results describe the columns as they were.

A date-only column, such as Filed Date, shows only a date on screen, but in nearly every module it stores a date and a time. Dataverse shifts that time into each person's time zone before showing it. When a flow or the sample data writes February 24, Dataverse stores midnight UTC, and someone in Central time sees February 23. This proposal changes those columns to Dataverse's Date Only behavior, which stores no time, so everyone sees the same date.

## In short

- **798 columns change,** on 233 tables in 27 solutions. The number excludes the `test` solution.
- **The error matters most for deadlines.** The EEO and Misconduct flows calculate legal deadlines, and each one shows a day early to anyone in a US time zone.
- **Little else has to change.** No view filters these columns by hours, and there are no calculated columns, rollup columns, business rules or classic workflows on them. Flows that are on need turning off and on again after the switch.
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
- The pages don't say whether installing an upgrade converts stored values. The trial showed that it doesn't.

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

Midnight in any US state falls between 04:00 and 10:00 UTC on the same date, so keeping the UTC date is right for every row above. Converting by a US time zone would look like the natural choice, but it moves back a day any date typed in a zone further east. In the trial, converting by Central time turned an Eastern July 24 into July 23. The conversion skips dates already stored at 00:00, whichever zone it uses.

The rule in Dataverse's terms is `SpecificTimeZone` with time zone code 92, which is UTC. It's wrong for dates typed east of UTC, such as in Guam, where midnight falls on the previous UTC date. An agency there would need its own time zone instead, and any dates its flows wrote would need checking.

## What else is affected

| Part | Effect |
| --- | --- |
| Forms and views | None expected. Date Only rejects filters that count hours or minutes, and no view uses one on these columns. |
| Flow triggers | None expected. Run history shows triggers already send `2027-04-12`, with no time. |
| Flow steps that list or get rows | These send `2027-09-01T00:00:00Z` today and would send `2027-09-01`. The date expressions should accept both, and the trial's flow checks confirm it for the tested flows. |
| Flows that write dates | A flow that's on fails until it's turned off and on again. After that, nothing changes: each writes `yyyy-MM-dd` or copies another date-only column. One flow copies a date into a column with a time, [covered below](#what-this-doesnt-fix). |
| Scripts that call the Web API | Dates come back as `2027-04-12`, and Dataverse refuses a write that includes a time. The repository's scripts already write plain dates. |
| Sample data | None. The files store times such as `T05:00:00Z`, and `pac data import` loads them with the right date. |

## What the trial showed

The trial had two parts: a throwaway table in APP BASE - FOUNDATION, since deleted, and the Workforce foundation's 12 columns, switched in FOUNDATION and upgraded in APP BASE - DOMAINS.

- **All 69 stored Workforce dates in DOMAINS stayed the same.** On the throwaway table, all 11 test dates kept the right date, from 00:00 to 23:59 UTC and including February 29 and December 31.
- **An upgrade changes the columns but doesn't convert the dates.** Unconverted dates look right on screen, but a filter for an exact date misses them: it found 1 of 6 on the throwaway table. So each installation has to run the conversion after it upgrades.
- **Flows that are on break until they're turned off and on again.** Power Automate's Dataverse connector keeps the old column type and adds a time to each date it writes, and Dataverse refuses it: "Cannot convert the literal '2027-01-11T00:00:00Z' to the expected type 'Edm.Date'". Three flows failed this way, and still failed 10 minutes after the upgrade. Turning each off and on fixed it.
- **For a minute or so after the upgrade, Dataverse returned some dates as empty.** They weren't lost, and came back by themselves.
- **The conversion isn't in the Web API.** `convert_dates.py` calls Dataverse's older SOAP service, and compares the dates with the ones it saved first.

After the flows were turned off and on, all of these checks passed:

- the 12 Workforce foundation flow checks and the 37 Misconduct and EEO ones
- the 34 Workforce role checks
- a sample start date of February 24, 2026, which showed as February 23 to a Central time user before the switch and now shows as February 24

## The result

- **Every stored date matches the copy saved before its switch.** That's all 7,435 in APP BASE - DOMAINS, and the few in the other three environments.
- **All 277 views that use one of the columns open without an error.**
- **The same 49 flow checks pass,** along with the role checks for Core, the foundations, Misconduct, EEO, Appeals, Court Case Management and Investigations.
- **Shift Scheduling's 4 columns are changed only in its source,** and it builds. Check them when it's next installed.
- **Tables are shared across layers.** The environment's list of a module's columns also shows what Core or a foundation put on the same table, so `convert_dates.py` reads each module's own source instead.

## Order of work

1. **Trial on a throwaway table.** Done.
2. **Trial on the Workforce foundation.** Done, and reviewed by the maintainer.

The rest followed after the review, all on December 29, 2026:

3. **Change the tools and the rule.** `date()` in `schema.py` creates Date Only columns, and `datetime()`, which builds on it, stays User Local. The [design conventions](../design-conventions.md#column-types) say so. The trial's script, `.scripts/dataverse/convert_dates.py`, has a step that turns the flows off and on.
4. **Core,** then its upgrades in FEATURES, FOUNDATION and DOMAINS.
5. **The Adjudication foundation,** its upgrade in DOMAINS, and Shift Scheduling's source files.
6. **The 23 domain modules** in DOMAINS, a few at a time. Run one conversion job at a time, and import nothing while one runs, as Microsoft advises.
7. **For each solution:** save its dates, switch the columns, convert the dates in every environment that has it, and turn the flows that are on off and on again. Then rerun its checks, sync the source, update the changelog and commit.

The script saves the dates to a file outside the repository, so a wrong conversion can be put right.

## Releases and upgrades

Each changed solution gets a **Changed** entry, which raises Minor under the [version rules](../releasing.md#versions). The entry says that the switch can't be undone, and that after upgrading, an administrator has to run the conversion and turn the flows off and on again.

The modules have no known installations outside the APP BASE environments. That's the main reason to do this now: later, each agency would have to convert its own records.

## What this doesn't fix

**Nine flows take a date from a moment in time, and they use the UTC date.** After 7 p.m. Eastern in winter, or 8 p.m. in summer, that's already tomorrow. An action requested on Tuesday evening is dated Wednesday.

- **Seven use the current time:** Request the Personnel Action for Discipline, Request the Personnel Action for Relief, Request the Appointment, End Access Restrictions on Their Scheduled End Date, List Who's Expected at a New Hearing, and the two that update a case's next event date.
- **Two use the time papers were served:** Copy the Service Date to a Protection Order and Set the Response Deadline When Papers Are Served. An evening service would start the response period a day late.

**One flow puts a date into a column with a time.** Appeals' Create Action Items for Instructions copies an instruction's Due Date to the action item's due date and time. That's midnight UTC, so the action item is still due the evening before for US users.

A flow has no user whose time zone it could use, so the fix for all ten is probably a setting in Core that holds the agency's time zone. That's new schema, so it has [its own proposal](time-zone-setting.md). Eight of the ten flows are still off, so it fits with fixing those.

## Alternatives

- **Leave the columns alone.** Dates from flows and sample data stay a day early for US users.
- **Have flows and sample data write local midnight.** This needs a time zone setting for each environment and care in every new flow. People in two time zones could still see different dates.
- **Change to Time Zone Independent.** Everyone would see the same date, but the column would still store a time that means nothing. This can't be undone either.
