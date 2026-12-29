# Proposal: A time zone setting for flows

[Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Dataverse notes](../dataverse-notes.md) · [Date-only columns](date-only-columns.md)

**Proposed December 29, 2026, and on hold.** The maintainer wants to think about it more, so nothing is built. Since then, all ten flows have been turned on and tested in APP BASE - DOMAINS. Two of them got their dates right without the setting: End Access Restrictions now runs at 11:00 UTC, and Appeals' action items are due at 22:00 UTC. That leaves eight, so questions 4 to 6 are settled, and the rest of this page describes the flows as they were.

A flow runs on UTC, not on the agency's clock. When a flow needs today's date, or the date papers were served, it takes the UTC date, and in the evening in the United States that's already tomorrow. This proposal adds one setting to Core that holds the agency's time zone, and changes ten flows to use it.

## In short

- **One new component in Core:** an environment variable called Time Zone. There are no new tables, columns or choices.
- **Ten flows change,** in the Adjudication foundation, Appeals, Court Case Management, Hiring, EEO and Misconduct.
- **The most serious faults** are a court response deadline set a day late, and access restrictions that end the evening before they should.
- **Whoever installs Core sets the time zone.** The setting has no default, so a wrong time zone can't go unnoticed.
- **It's cheapest before the next releases.** Core is released first, and these modules follow it.

## Questions for the maintainer

1. **Add the Time Zone environment variable to Core?** Recommended. The [alternatives](#alternatives) are harder to set or easier to get wrong.
2. **Ship it without a default?** Recommended. Eastern as the default would make installing easier, but an agency in another time zone could miss it and get wrong dates near midnight.
3. **Use one time zone for each environment?** Recommended for now. See [what this doesn't cover](#what-this-doesnt-cover).
4. **Make action items from Appeals instructions due at 5:00 p.m. on the due date?** Recommended. The column holds a time, so the flow has to choose one. The other choice is 11:59 p.m., which shows as the next day to anyone in a time zone further east.
5. **Move the nightly access restriction flow from 05:00 to 11:00 UTC?** Recommended. See [the nightly flow](#the-nightly-flow).
6. **Fix the other faults in the flows that are off in the same round?** Recommended. Eight of the ten flows are off and have never run. Three of those eight have other faults too, and so do five flows outside the ten.

## The setting

| Property | Value |
| --- | --- |
| Display name | Time Zone |
| Schema name | `appbase_TimeZone` |
| Type | Text |
| Default value | None |
| Description | The agency's time zone, which flows use to work out today's date. Use a Windows time zone name, such as Eastern Standard Time. These names cover daylight saving time too. |

These are the names for US agencies. I checked each one against Windows and against Dataverse's own list of time zones.

| Where | Value |
| --- | --- |
| Eastern | `Eastern Standard Time` |
| Central | `Central Standard Time` |
| Mountain | `Mountain Standard Time` |
| Arizona, except the Navajo Nation | `US Mountain Standard Time` |
| Pacific | `Pacific Standard Time` |
| Alaska | `Alaskan Standard Time` |
| Hawaii | `Hawaiian Standard Time` |
| Puerto Rico and the US Virgin Islands | `SA Western Standard Time` |
| Guam and the Northern Mariana Islands | `West Pacific Standard Time` |
| American Samoa | `UTC-11` |

An environment variable can't limit its value to a list. A misspelled name should make the flows fail with an error, not write a wrong date, and the trial checks that.

### How environment variables behave

The first four points come from Microsoft's pages on [environment variables](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables) and [using them in flows](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables-power-automate), read December 29, 2026.

- **Import asks for a value** when the variable has neither a default nor a value.
- **The value shouldn't ship in the solution.** Core would include only the definition, and each environment would keep its own value.
- **A flow keeps the old value after a change** until someone saves it or turns it off and on. Publishing a change can take up to an hour.
- **Flows can use a variable in any trigger or action.** The pages don't say whether a flow can use a variable from another solution, so the trial has to show that.
- **Ordinary users can read it but not change it.** That's how the Basic User role is set up in APP BASE - DOMAINS.

## The ten flows

"Today" below means today's date in the agency's time zone.

| Flow | On? | What's wrong in the evening | The fix |
| --- | --- | --- | --- |
| Misconduct: Request the Personnel Action for Discipline | On | Requested On is tomorrow. | Use today. |
| EEO: Request the Personnel Action for Relief | On | Requested On is tomorrow. | Use today. |
| Hiring: Request the Appointment | Off | Requested On is tomorrow. So is Effective Date when the offer has no start date. | Use today for both. |
| Adjudication: List Who's Expected at a New Hearing | Off | An interpreter request's Requested Date is tomorrow. | Use today. |
| Adjudication: End Access Restrictions on Their Scheduled End Date | Off | Restrictions end the evening before, from Central time west. | Use today, and run later. |
| Court: Set the Response Deadline When Papers Are Served | Off | Papers served in the evening count as served the next day, so the deadline is a day late. | Use the local date of service. |
| Court: Copy the Service Date to a Protection Order | Off | An order served in the evening shows the next day as its Served Date. | Use the local date of service. |
| Court: Update the Next Event Date When a Hearing Changes | Off | It skips deadlines due today, and an evening hearing gets the next day's date. | Use today and the hearing's local date. |
| Court: Update the Next Event Date When a Deadline Changes | Off | The same. | The same. |
| Appeals: Create Action Items for Instructions | Off | At any hour, the action item is due the evening before the instruction's due date. | Set it to 5:00 p.m. local time. |

"Evening" starts when the UTC date changes. That's 7 p.m. Eastern in winter and 8 p.m. in summer, and 4 p.m. and 5 p.m. Pacific, which is still within office hours. In Guam the fault runs the other way: until 10 a.m., the UTC date is yesterday.

### The expressions

`TZ` stands for `parameters('Time Zone (appbase_TimeZone)')`.

| To get | Expression |
| --- | --- |
| Today | `convertFromUtc(utcNow(), TZ, 'yyyy-MM-dd')` |
| The local date of a stored date and time | `convertFromUtc(<value>, TZ, 'yyyy-MM-dd')` |
| The start of today, to compare with a column that holds a time | `convertToUtc(convertFromUtc(utcNow(), TZ, 'yyyy-MM-dd'), TZ)` |
| 5:00 p.m. on a due date | `convertToUtc(concat(<date>, 'T17:00:00'), TZ)` |

The last one needs a check for an instruction with no due date, which should leave the action item's due date blank.

### The nightly flow

End Access Restrictions runs at 05:00 UTC. That's midnight or 1 a.m. Eastern, but 9 p.m. or 10 p.m. Pacific the day before. Because it also uses the UTC date, it ends a restriction there up to three hours before its end date begins. In Hawaii it's five hours.

Using the local date fixes the early ending. But at 05:00 UTC it's still the day before in most of the country, so the flow would end a restriction almost a day late instead. At 11:00 UTC it's between midnight and 7 a.m. everywhere in the table above except Guam, where it's 9 p.m. An agency there can change the hour.

## How to build it

1. **Add the setting to Core** and set its value in all four APP BASE environments. Check that the synced source has the definition and no value.
2. **Try it on one flow, then stop for review:** Misconduct's Request the Personnel Action for Discipline, which is on and already has tests. The [trial](#what-the-trial-has-to-show) answers what the documentation doesn't.
3. **Change the other nine flows,** and fix the other faults in the flows that are off, as the [backlog](../backlog.md#open-items) lists them.
4. **Turn those flows on in APP BASE - DOMAINS and test what each one does.**
5. **Write it down:** the install steps in the modules' docs, each changelog, the design notes, and a rule in the [design conventions](../design-conventions.md) that a flow never takes a date straight from `utcNow()` or from a stored time.

### What the trial has to show

- A flow in Misconduct can use a variable that belongs to Core, both where Core is managed and after an upgrade.
- An upgrade of Core keeps the environment's value.
- What import does when nobody gives a value, in the maker portal and with `pac`.
- What a flow does when the value is missing or misspelled.
- The dates are right in winter and in summer. Microsoft's page on these functions doesn't mention daylight saving time.

### How to test evenings at any hour

Tests don't have to wait for the evening. In `UTC-11` the local date is yesterday from 00:00 to 11:00 UTC, and in `Line Islands Standard Time` (UTC+14) it's tomorrow from 10:00 UTC to midnight. One of the two always differs from the UTC date, so a test can set that value, restart the flow, check the date, and put the value back. For service dates and hearings, a test can use a stored evening time.

## What this doesn't cover

- **Agencies with offices in more than one time zone.** All their flows use one time zone, so dates can still be wrong for an hour or more around midnight in the other offices. If an agency needs better, the next step would be a time zone on Core's Location, since hearings and cases already point to one. That's a new column, so it would be its own proposal.
- **Weekends and holidays.** The response deadline still counts calendar days. Many courts move a deadline that falls on a weekend or holiday to the next working day.
- **Screens and apps.** Forms and views already use each person's own time zone.

## Alternatives

| Alternative | Why not |
| --- | --- |
| Write a time zone into each flow | Each agency would have to edit ten flows, and edit them again after changes to the solution. |
| Read the setting from Dataverse each time a flow runs | A change would take effect without restarting flows, but every flow would need an extra step. An agency rarely changes its time zone. |
| Use the time zone of the person whose connection the flow uses | It could be an account set to UTC, and it would change when someone else takes over the connection. |
| Add a settings table to Core | It needs a table, a form and roles to hold one value. Dataverse already has environment variables for this. |
| Leave the flows as they are | Court deadlines would be wrong for papers served in the evening. |
