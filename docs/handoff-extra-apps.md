# Handoff: the extra apps

[Main handoff](handoff.md) · [Backlog](backlog.md) · [Everyday apps](proposals/everyday-apps.md) · [What agencies are buying](proposals/what-agencies-are-buying.md) · [Build order](proposals/patterns-and-build-order.md#a-build-order) · [Design conventions](design-conventions.md)

On January 1, 2027, the maintainer asked which general department apps an agency could use beyond the public sector domains. This page says what came of it, for a later session that builds them. The [main handoff](handoff.md) covers everything else.

## Where things stand

- **The design is finished,** and the maintainer approved every decision.
- **Nothing here is built.** Small tests ran on made-up tables in a sandbox.
- **Building waits for the library.** *Changed January 2, 2027:* the [approved plan](handoff.md#what-to-do-next) finishes the library first. These apps then get their structure and their functionality along with the other modules.
- **Releases and pushing** still need the maintainer's go-ahead.

## The apps

| App | What it does | Size | Needs first | Pages |
| --- | --- | --- | --- | --- |
| **Request Tracker,** reworked | Any office takes in requests and shows where they stand | 4 tables, 71 columns, 2 rounds | Nothing, except Review Request (step 4) for another office's opinion | [Design](proposals/everyday-apps.md#requests), [columns](proposals/request-tracker-columns.md) |
| **Partner Relationships,** new | Which organizations we work with, and who looks after each | 5 tables, 2 rounds | Core only | [Design](proposals/everyday-apps.md#partners), [columns](proposals/partners-and-communications-columns.md), [test](proposals/partner-access-test.md) |
| **Communications,** new | Press questions, and everything we plan to publish | 5 tables, 2 rounds | Review Request (step 4) | [Design](proposals/everyday-apps.md#communications), [columns](proposals/partners-and-communications-columns.md) |
| **Event Management,** reworked | Plan an event and show what it cost | 9 tables, 153 columns | Fees and Debts (step 2), Review Request (step 4) | [Design](proposals/everyday-apps.md#events), [columns](proposals/event-management-columns.md) |
| **Place Booking,** in Core | Who has a place, and when | 1 table, 18 columns | It's part of step 6 | [Columns](proposals/place-booking-columns.md), [test](proposals/place-booking-test.md) |
| **Data from other systems,** in the Workforce foundation and Process Automation | Load people, positions and leave from payroll, and settle what doesn't match | 4 tables, 82 columns | It starts step 7 | [Design](proposals/data-from-other-systems.md), [columns](proposals/data-load-columns.md), [test](proposals/data-load-test.md) |
| **Workforce planning,** in Positions and the Workforce foundation | The staffing plan, the forecast and skills | 9 tables, 140 columns, 3 rounds | It ends step 7. The first round could follow step 3. | [Design](proposals/workforce-planning.md), [columns](proposals/workforce-planning-columns.md) |
| **First reports** | Power BI for Positions and Hiring | 2 reports, 4 columns | Step 3 | [Design](proposals/first-reports.md) |
| **Risk and Insurance,** new | Policies, losses, and getting money back | 11 tables, 195 columns, 3 rounds | Core's Agency Loss goes in step 9. The module is step 21. | [Design](proposals/risk-and-insurance.md), [columns](proposals/risk-and-insurance-columns.md) |
| **Recreation,** new | Classes, rentals, passes and waiting lists | 17 tables, 283 columns, 3 rounds | Step 22: Place Booking, Fees and Debts, and a public website | [Design](proposals/recreation.md), [columns](proposals/recreation-columns.md) |

**Two ideas don't get an app.** Staff ideas start as a kind of request in Request Tracker. Volunteer programs is a domain at priority 3, with a [first sketch](proposals/everyday-apps.md#volunteers-and-interns), and nobody has designed it yet.

## What to build first

This is the order once app work starts again.

1. **Request Tracker's first round.** It's two tables that already exist, it needs nothing from the build order, and nearly any office could try it. Let one office use it before building the second round.
2. **Partner Relationships' first round.** It needs only Core, and the riskiest part, who can see what, is tested.
3. **The rest in their steps.** The everyday apps fit between steps, and none goes ahead of one unless an agency asks.

**These four rules apply to them:**

- **Everyday apps go in `administrative/` and stay out of the library.** Request Tracker moves there from `operations/`. Risk and Insurance, Recreation and workforce planning are domain work, so [the library goes first](proposals/patterns-and-build-order.md#for-each-domain-the-library-goes-first).
- **Use the [`change-a-module`](../.claude/skills/change-a-module/SKILL.md) skill,** and add each change to the module's changelog.
- **Keep the change to `administrative/` separate.** Moving Request Tracker's folder touches scripts and links in the docs.
- **Write the sample data again** for Request Tracker and Event Management, because their choices change.

## What they change in other steps

Someone building these steps needs to know, even if they never build the extra apps:

| Step | Change |
| --- | --- |
| 3 | [Hiring Vacancy](proposals/positions-hiring-vetting-columns.md#hiring-vacancy) gains Target Days and Canceled Date. Job Series and Job Classification gain Is Mission Critical. |
| 3 | In Staffing Plan, a yes or no, [goes away](proposals/workforce-planning-columns.md#changes-to-other-tables). Leave it out, and add the link when the plan is built. |
| 6 | Core gains Place Booking, and Permits' event permits use it |
| 7 | [Leave Balance's key](proposals/time-and-travel-columns.md#leave-balance) is the Employment Record, the leave type and the pay period |
| 7 | Service Milestone [loses Retirement Eligibility](proposals/personnel-and-learning-columns.md#service-milestone), and Core's Proficiency Level [gains Not Yet](proposals/workforce-planning-columns.md#person-skill) |
| 7 | [Training Completion](proposals/personnel-and-learning-columns.md#training-completion) gains two columns for practice on the job |
| 9 | Core gains Agency Loss, which Legal Matters and Fleet write to |

## What the tests showed

| Test | What works | What's left |
| --- | --- | --- |
| [Place bookings](proposals/place-booking-test.md) | Finding clashes, and giving 5 places to 20 people at once | The flow itself. `spot_flow_test.py start one`, then `rush 20`. |
| [Partner access](proposals/partner-access-test.md) | Everyone sees the relationship, and only the office reads its notes | Emails that arrive through Outlook, and attached files |
| [Payroll load](proposals/data-load-test.md) | A dataflow matches people and leave types by their codes, and a repeat adds nothing | A dataflow that compares first |

**Two of these wait for a Dataverse connection,** and only the maintainer can sign in to make one. Everything up to that point is ready.

### Picking up the compare-first test

The [design for data loads](proposals/data-load-columns.md#how-a-load-runs) depends on this one, so run it before building step 7. It has five questions:

- Does the dataflow save only the rows that differ?
- Does it accept an empty lookup, for a number nobody has?
- Can it fill in a hidden column?
- Does a key made of three lookups work?
- Does it hold everything back when the file looks too short?

From `.scripts/dataverse`:

1. Run `python -X utf8 load_test.py compare` to put the starting rows back.
2. Run `python -X utf8 load_test.py query`. It prints three queries: Run, Differences and Balances.
3. In Power Apps, open **Dataflows** in APP BASE - ACCESS TEST and edit "Load Test - Compare First". It was never published, so paste the queries in again if it's empty.
4. The maintainer clicks **Configure connection** and signs in.
5. Match each query to its table: Run to LD Run, Differences to LD Difference, and Balances to LD Balance. Choose the columns by hand, because the automatic matching guesses wrong. Set it to refresh manually, and publish.
6. Run `load_test.py look`. Expect one run, and three differences: two offices, and one with no person. Expect five balances.
7. Refresh it again. Nothing should be added, and the balances shouldn't be marked as changed.
8. Run `load_test.py expected 50` and refresh once more. Change an office first, so there's something to hold back.

**None of those queries has run yet,** so expect to fix them.

### Left in the sandbox

Everything is made up, and it's all in APP BASE - ACCESS TEST:

- **Tables** whose names start with `appbase_ld`, `appbase_pb` and `appbase_pt`, with a few rows in the first group
- **Dataflows** "Load Test - Balances", which runs only when someone starts it, and "Load Test - Compare First", which isn't published
- **A flow** "Spot Test - Give Out Spots", turned off, and a connection reference with no connection
- **Roles** "Load Test - Loader" and "Partner Test - Staff"

Keep them until both tests have run.

## Questions still open

| Question | Who can answer | Needed before |
| --- | --- | --- |
| What a personnel or payroll system really sends. No agency has shown us a file. | An agency's personnel office | Step 7 |
| Whether using retirement dates in a forecast raises age discrimination questions | A lawyer | The forecast |
| Whether staff unions must agree to rating skills | A labor relations office | The skills round |
| Whether advisory committee law covers a partner the agency asks for advice regularly | A lawyer | Partner Relationships' second round |
| Whether the 2012 and 2016 rules on conference spending still apply, and whether an agency may take a sponsor's money | A federal agency's finance office or lawyer | Event Management |
| What an accessibility check has to cover before publishing | A specialist | Communications |
| Whether the coverage columns match a real policy | An insurance broker | Step 21 |

**Nobody at an agency has reviewed any of this.** Request Tracker is the easiest one to ask about.

## Optional design work

None of this holds up building:

- **File layouts** an agency could send for people, positions and leave, with made-up examples. A real file would be better.
- **Volunteer programs,** once the portal and the Workforce foundation's Vetting Request exist.
- **Reports for other modules,** following the [first two](proposals/first-reports.md).
