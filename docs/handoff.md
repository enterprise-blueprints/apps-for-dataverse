# Handoff

[Goal, approach and progress](overview.md) · [Tracker](tracker.md) · [Backlog](backlog.md) · [Building and changing modules](building.md) · [Versions and releases](releasing.md) · [Design conventions](design-conventions.md)

Where the work stands on January 2, 2027, for whoever picks it up next. The [extra apps](handoff-extra-apps.md), such as Request Tracker and workforce planning, have a page of their own. Read the [overview](overview.md) first if the project is new to you. The [backlog](backlog.md) stays the list of open work, so update this page or remove it once it's out of date.

## Where things stand

- **The design is done** for every domain chosen for now. The [build order](proposals/patterns-and-build-order.md#a-build-order) lists all 22 steps, with each one's design, columns, tests and library pages.
- **Of what's been designed since December 29, 2026, only [step 1](#when-building-starts) is built,** without its cloud flows. The rest waits for [the library](#what-to-do-next).
- **Built earlier:** Core, four shared features, two foundations and 24 domain modules. Seven of those modules were built or rebuilt to match the library: [Investigations](crosswalks/investigations.md), [Appeals](../adjudication/appeals/DESIGN.md), [Court Case Management](../adjudication/court-case-management/DESIGN.md), [Positions](../workforce/positions/DESIGN.md), [Personnel](../workforce/personnel/DESIGN.md), [Misconduct](../workforce/misconduct/DESIGN.md) and [EEO](../workforce/eeo/DESIGN.md).
- **Checked:** the role checks for Core, Workforce, Misconduct, EEO, Investigations, Appeals, Court Case Management and Records Management all passed in December 2026, and again on January 1, 2027 for the modules whose names changed. So did the flows that start a closed case's retention, in all four connected solutions.
- **Everything is on `main`** in both projects. No work waits on another branch.

## What to do next

**The maintainer approved a plan in six phases on January 2, 2027.** The library comes first, then the apps in layers. The [tracker](tracker.md) shows the phases and how far each domain and app has got.

**Phase 1 is under way.** The library's 29 published domains now follow the [review of every column](proposals/column-review.md). On January 2 the library also took the records and links the apps already had, such as allegations and findings, records holds, a numbered docket and a shared personnel action. That suggests a few [new columns](backlog.md#next) for the Investigations app, which wait for the maintainer's review. What's left is to settle the other open items in [its backlog](https://github.com/enterprise-blueprints/enterprise-blueprints.github.io/blob/main/docs/backlog.md).

**Phase 2 follows:** write the 28 designed domains, test each against real requests for software, and bring what that changes in the apps' columns to the maintainer. Start with the seven that complete areas already begun: Grants Received, Interagency Agreements, Rulemaking, Planning and Zoning, Boards, Time and Attendance, and Travel and Expenses. Property comes next.

**No new app work starts until the library is done,** and that includes [step 1's cloud flows](#when-building-starts). Publishing library changes, pushing, releasing and running a test in Dataverse each still need their own go-ahead.

## When building starts

**Step 1 started on January 1, 2027.** The maintainer chose to put the tables, columns, forms and views in place first and come back to the cloud flows afterward. Small rules that fill in a name or a number go with their table. Four parts are built:

- **Core:** [Holiday, Decision Appeal, and the link from a user to their own contact](proposals/public-records-columns.md#step-1-core).
- **The Workforce foundation:** [Adverse Action](../foundation/workforce/DESIGN.md#adverse-actions) with its grounds, material and replies, and the fix for temporary assignments.
- **Misconduct:** its discipline uses those tables and Core's Decision Appeal, and its own five tables are gone.
- **Names:** tables in Core, Records Management, Knowledge Management, the Adjudication foundation, Court Case Management, Appeals, Positions, Investigations, EEO and Misconduct number themselves or take their name from a rule, following the [names page](proposals/name-columns.md). Shift Scheduling's numbers are in its source only, because it isn't installed anywhere, and one of its rules is still to write.

**These flows are left,** and approved. *Changed January 2, 2027:* they wait for the [functionality phase](proposals/patterns-and-build-order.md#the-six-phases). Until they're built, don't release these modules or put real data in them:

- **Stop putting people's names in names.** [Six flows](proposals/name-columns.md) still do: one each in the Workforce foundation, Misconduct, Hiring and the Adjudication foundation, and two in Court Case Management.
- **Rename a limited case's parties right away.** Today a party keeps the person's name until someone saves one of the party's own columns that the name comes from, such as its role. The [foundation's design](../foundation/adjudication/DESIGN.md) says why.
- **Add each new owner to the case's team.** Today, someone who's given a case [can't open the records already in it](proposals/access-test.md#a-new-owner-cant-open-whats-already-in-the-case). This affects Investigations, Misconduct, EEO and the Adjudication foundation.

**When app work starts again,** build Fees and Debts and Public Records all the way through, then follow the build order for the structure of everything else. Use the `change-a-module` skill for the steps.

**Before releasing Personnel Security again,** give it security roles, because it has none.

## Open questions

These wait for the maintainer, an agency or an expert. None of them blocks step 1.

| Question | Who can answer | Needed before |
| --- | --- | --- |
| How people get access to [Oversight's shared records](proposals/oversight.md#who-sees-the-shared-records), and whether an office serving many agencies uses Dataverse's business units | The maintainer. The [access test](proposals/access-test.md) answered most of it. | Step 4 |
| Whether Ethics should serve a statewide ethics commission | The maintainer | Step 4 |
| How amounts arrive from an agency's finance system, and how it knows who a payment is for | An agency's finance office | Step 5 |
| Which facts an agency's personnel and payroll systems can send. The [design](proposals/data-from-other-systems.md) is approved, and no agency has shown us a file. | An agency's personnel office | Step 7 |
| Who can see a grievance | The maintainer, and a labor relations office | Step 7 |
| Whether Civil Rights should serve a state human rights commission | The maintainer | Step 8 |
| What vetting should say about classified details | A security office | Step 3 |
| How medical privacy law applies to an agency that insures itself, and to health programs in Human Services | A lawyer | Steps 16 and 18 |
| What race, ethnicity, gender and disability details to collect, decided once for every domain | The maintainer, and a lawyer | Step 8 |
| How one person acts for another on a public website | The maintainer | The Regulatory portal |
| Whether any agency would enroll people here | An agency's benefits office | Step 20 |
| Whether to rename the library's Federal benefit claims, now that it covers state and city programs | The maintainer | Nothing |
| The [time zone setting](proposals/time-zone-setting.md) for flows, on hold | The maintainer | Nothing |

## Not tested yet

**On screen:**

- Every form and list changed for [step 1](#when-building-starts), such as the new number and Short Title columns. Scripts checked the data behind them, and nobody has looked at them.
- The Records tabs and public release lists in Investigations, Appeals, Court Case Management, EEO and Misconduct.
- The Records Management app. Its flows, roles, views and sample data are tested through the Web API, but nobody has looked through its forms.
- Seven smaller tabs in the EEO and Misconduct apps, and both apps as someone with only one of their roles. The [backlog](backlog.md#open-items) lists the tabs.

**In the designs,** the build order says [what to try before each step](proposals/patterns-and-build-order.md#what-to-try-first). The sandbox from the three tests, APP BASE - ACCESS TEST, is still there for this, with two made-up people.

## By hand: turning on the flows

On in APP BASE - DOMAINS, and tested: the flows of the Workforce foundation (2), Misconduct (6), EEO (5), Investigations (2), the Adjudication foundation (6), Appeals (1), Court Case Management (9), Hiring (1) and Records Management (6). One is still off: Knowledge Management's List SharePoint Content, which needs a SharePoint connection that someone has to sign in to make.

- **Case numbers need profiles.** People can't start an investigation, an intake, an EEO complaint or request, or a misconduct report without the module's field security profile: Investigations - Case Numbers, EEO - Case Links or Misconduct - Case Links.
- **EEO's and Misconduct's flows need their profiles.** Unless the account they run as is a system administrator, add it to EEO - Case Links and Misconduct - Case Links first. [Hidden links to cases](../workforce/eeo/DESIGN.md#hidden-links-to-cases) says why.
- **In the other environments,** neither connection reference has a connection. Pick one there before turning on a flow.
- **Turn on the Workforce foundation's flows first,** before Hiring's, Misconduct's or EEO's. Those three request personnel actions that the foundation's flows then handle. [Cloud flows](building.md#cloud-flows) says how to turn flows on and read their runs.

## Releasing

`python .scripts/release.py status` lists what's waiting, and `check <module>` says what blocks one. [Versions and releases](releasing.md) has the steps. Release in this order, because a solution can only require released versions:

1. **Core.** The solutions below require a newer Core than the released one. Records Management, which needs only Core, comes right after it, because the Adjudication foundation, Investigations, EEO and Misconduct now require it.
2. **The Adjudication and Workforce foundations.** Neither has been released.
3. **The modules on them:** Appeals and Court Case Management, then Positions, Personnel, Hiring, Time, Travel & Expenses, Misconduct and EEO.

Other solutions with unreleased changes show up in `status`. Look through the apps before releasing the modules that have them.

## Later

Court Case Management's [fourth round](proposals/court-case-management-third-round.md#later-rounds), assignment and appointment, and the [second round](proposals/eeo-and-misconduct.md#second-round) of EEO and Misconduct. The [time zone setting](proposals/time-zone-setting.md) for flows is on hold.

## Loose ends

- Three examples in `ui-tools` still name Dispute Resolution: two in `backend/services/simulation_hydrator.py` and one in `QUICK_CREATE_IMPLEMENTATION.md`.
- Wage, safety and general grievances, which Dispute Resolution also took, have no module. The [Labor relations design](proposals/labor-relations.md) covers them.
- EEO is built for a federal rule that applies to matters started on or after April 8, 2027. [Its design notes](../workforce/eeo/DESIGN.md) say how it handles earlier ones. Check the rule again before that date.

## Working notes

- **Nothing here has users to protect yet.** Tables and columns can be reworked, renamed or dropped to get the design right, in the modules or in the library. Mark removals **Breaking:** in the changelog all the same.
- **Ground new features in real requirements,** such as those the library draws from agencies' requests for information, and not only in its list of records.
- **The crosswalk script reads the library's data from `../enterprise-blueprints.github.io/data`,** a checkout of the public library beside this one, on its `main` branch. Court case management moved there on December 29, 2026, so the private `public-sector-blueprints` checkout is no longer needed. To use another copy, pass `--library` or set `BLUEPRINTS_DATA`.
- **`.config/environments.json` and `.config/test-identity.json` are local files** that git ignores. A new checkout needs both before the Dataverse scripts and role checks work; see [Before you start](building.md#before-you-start) and [Testing roles](building.md#testing-roles).
