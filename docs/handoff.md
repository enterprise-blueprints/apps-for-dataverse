# Handoff

[Backlog](backlog.md) · [Building and changing modules](building.md) · [Versions and releases](releasing.md) · [Design conventions](design-conventions.md)

Where the work stood on December 29, 2026, for whoever picks it up next. The [backlog](backlog.md) stays the list of open work, so update this page or remove it once it's out of date.

## Where things stand

- **Everything is on `main`.** No build work is waiting on another branch.
- **Built, following the [domain alignment](proposals/domain-alignment.md):** the [Workforce foundation](../foundation/workforce/DESIGN.md), and [Positions](../workforce/positions/DESIGN.md), [Personnel](../workforce/personnel/DESIGN.md), [Misconduct](../workforce/misconduct/DESIGN.md) and [EEO](../workforce/eeo/DESIGN.md) on top of it. This finishes steps 1 to 3 of its [order of work](proposals/domain-alignment.md#6-order-of-work). [Records Management](../features/records-management/DESIGN.md), the first half of step 4, is built too, and Investigations, the Adjudication foundation, EEO and Misconduct are connected to it.
- **Removed:** HR Administration, which Positions and Personnel replace, and Dispute Resolution, which EEO and Misconduct replace. Their source is in git history.
- **Checked:** the role checks for Core, Workforce, Misconduct, EEO, Investigations, Appeals, Court Case Management and Records Management all pass, and the flows that start a closed case's retention are tested in all four connected solutions.

## Not tested yet

- **The Records tabs and public release lists on screen,** in Investigations, Appeals, Court Case Management, EEO and Misconduct.
- **The Records Management app on screen.** Its flows, roles, views and sample data are tested through the Web API, but nobody has looked through its forms.
- **Seven smaller tabs in the EEO and Misconduct apps,** and both apps as someone with only one of their roles. The [backlog](backlog.md#open-items) lists the tabs. Everything else in the two apps has been looked through on screen in APP BASE - DOMAINS.

## By hand: turning on the flows

On in APP BASE - DOMAINS, and tested: the flows of the Workforce foundation (2), Misconduct (6), EEO (5), Investigations (2), the Adjudication foundation (6), Appeals (1), Court Case Management (9), Hiring (1) and Records Management (6). One is still off:

| Solution | Flows off | Design notes |
| --- | --- | --- |
| Knowledge Management | 1, List SharePoint Content | [Open items](backlog.md#open-items) |

- **Knowledge Management's flow** needs a SharePoint connection, which someone has to sign in to make.
- **EEO's and Misconduct's flows need their profiles.** Unless the account they run as is a system administrator, add it to EEO - Case Links and Misconduct - Case Links first. [Hidden links to cases](../workforce/eeo/DESIGN.md#hidden-links-to-cases) says why.
- **In the other environments,** neither connection reference has a connection. Pick one there before turning on a flow.
- In another environment, turn on the Workforce foundation's flows before Hiring's, Misconduct's or EEO's, because those three request personnel actions that the foundation's flows then handle. [Cloud flows](building.md#cloud-flows) says how to turn flows on and read their runs.

## Releasing

`python .scripts/release.py status` lists what's waiting, and `check <module>` says what blocks one. [Versions and releases](releasing.md) has the steps. Release in this order, because a solution can only require released versions:

1. **Core.** The solutions below require a newer Core than the released one. Records Management, which needs only Core, comes right after it, because the Adjudication foundation, Investigations, EEO and Misconduct now require it.
2. **The Adjudication and Workforce foundations.** Neither has been released.
3. **The modules on them:** Appeals and Court Case Management, then Positions, Personnel, Hiring, Time, Travel & Expenses, Misconduct and EEO.

Other solutions with unreleased changes show up in `status`. Look through the apps before releasing the modules that have them.

## What to do next

**The work is analysis and design for now, not building.** Since December 29, 2026 the maintainer wants both projects compared and designed across all their domains first, so the patterns show before anything else is built or changed. Treat it as backlog development for both.

The main goal is to align the modules and the library with each other. Improvements to one module's app wait for later rounds, in the backlog's [open items](backlog.md#open-items). The maintainer picks. This is the suggested order:

1. *Done:* the [full list of domains](domain-list.md) is approved, and in the library's backlog too. It has 54 domains to add.
2. *Done:* all 21 of the library's domains are designed, or have a first round built. The [Public services design](proposals/public-services.md) came last, and is approved. It covers Contact center, Benefit claims, Public records and Civil rights, puts one appeal record in Core for every area, and designs the Public Contact and Fees and Debts features. The [Oversight design](proposals/oversight.md) is approved. It adds Audits and Ethics, and puts a standing recusal in Core and 11 tables in an Oversight foundation, eight of them moved from Investigations. The [Financial design](proposals/financial.md) is approved. It splits Financial Management into Budget, Acquisition and Contract Administration, adds Grants, and puts three records in Core and eight in a Financial foundation. The [Regulatory design](proposals/regulatory.md) is approved. It covers Licensing, Permits and Inspections on one foundation of 17 tables, now that the appeal is in Core. All three are new to the library and have no module. Workforce is designed. [Labor relations](proposals/labor-relations.md) and [Personnel vetting](proposals/personnel-vetting.md) came last. Both are new to the library, and they add two tables to the foundation. The appeal has since moved to Core, which leaves 17. [Positions and Hiring](proposals/positions-and-hiring.md), [Personnel and Learning](proposals/personnel-and-learning.md), [Performance](proposals/performance.md) and [Separations and Retirement](proposals/separations-and-retirement.md) are designed. Together they take the Workforce foundation from 5 tables to 16. The maintainer approved their recommendations on December 29, 2026. Six questions stay open: how people get access to Oversight's shared records, and with it whether one office serving many agencies uses business units, whether Ethics should serve a statewide ethics commission, how amounts arrive from an agency's finance system, whether Civil Rights should serve a state human rights commission, who can see a grievance, and what to say about classified details in vetting. **Before releasing Misconduct or the Workforce foundation,** move [Misconduct's disciplinary tables to the foundation](proposals/performance.md#adverse-action-moved-from-misconduct), which is approved. Its appeal table goes to Core instead. **Before releasing Personnel Security again,** give it security roles, because it has none. [Patterns across domains](patterns.md#whats-next) has the areas after that, and the [candidate patterns](patterns.md#candidate-patterns) so far.
3. *Done:* the open [patterns](patterns.md#candidate-patterns) are settled, and the [build order](proposals/patterns-and-build-order.md#a-build-order) is approved.
4. **Start here.** Go on to Administration, Property and Emergency management, then the rest of the [list](domain-list.md). The [Boards, commissions and public meetings design](proposals/boards-and-commissions.md) is approved. It adds Public Body to Core, widens Formal Decision and reworks Member Organizations. The [Executive correspondence and Legal matters design](proposals/correspondence-and-legal-matters.md) is approved. It adds a Review Request to Core and a Hold Notice to Records Management, reworks Executive Coordination and adds a Legal Matters module. The [Agency property design](proposals/agency-property.md) is approved. It adds an Item Held record to Core, which tells a clearance list what someone holds, and a Property foundation. The [Facilities maintenance and Fleet design](proposals/facilities-maintenance-and-fleet.md) is approved. It puts work orders in that foundation, which grows from two tables to 12, and moves Asset Assignment into it. The [Emergency management design](proposals/emergency-management.md) is approved. It adds an Emergency record to Core and a new module for plans, continuity and response. With it, every priority 1 domain has a design. The [Internal controls design](proposals/internal-controls.md) is approved. It puts one Corrective Action record in Core, adds an Internal Controls module, and retires Operational Excellence. The [System authorization design](proposals/system-authorization.md) is approved. It puts Risk Acceptance in Core, and splits IT Service Management into a Technology foundation, a System Authorization module and what stays for IT services. The [Strategic planning design](proposals/strategic-planning.md) is approved. It puts a Goal record in Core, which performance elements and risks point to, and adds a Strategic Planning module. The [Policy and directives design](proposals/policy-and-directives.md) is approved. It keeps Core's Legal Authority as the one list of rules to cite, uses Risk Acceptance for exceptions, and adds a small module. The [Workplace safety design](proposals/workplace-safety.md) is approved. It puts a Safety Incident record in Core, which changes the Fleet and Legal matters designs, and adds a module for injuries, hazards and claims. The [IT services design](proposals/it-services.md) is approved. It reworks IT Service Management around requests, access and licenses, and moves one table from System Authorization to the Technology foundation. Five designs now need the test of whether staff without a license can report or answer something, so do that before building any of them. The [proposal for staff without a license](proposals/staff-without-a-license.md) compares the ways and plans the test. It's approved, and the test hasn't been run. The [portals proposal](proposals/portals.md) says how public websites would work. It's approved, and its test hasn't been run. It starts with Public Records, whose design now covers [what the requester sees](proposals/public-services.md#what-the-requester-sees). The maintainer also wants [portals](backlog.md#portals) as a separate kind of app, possibly in their own repository. Nothing is set up for them yet. The other 36 domains are [sketched](proposals/remaining-domains.md), with an approved order for designing 13 of them in four groups. The first group, [time and travel](proposals/time-and-travel.md), is approved. It puts hours worked in Core, splits Time, Travel & Expenses in two, and says what Fees and Debts needs before that feature is built. The second group, [grants received, interagency agreements and disaster recovery](proposals/money-in-and-out.md), is approved too. It puts one record for money going out in Core. The third, [rulemaking, zoning, real property and capital projects](proposals/places-and-public-comment.md), is approved. It moves sites to Core and shares public notices and comments.
5. Build, once the maintainer says so, in the approved order: the shared layers, then Fees and Debts and Public Records. Merging the older conflict declarations into Core's goes with the Oversight step for Investigations. For each domain, change the library first. Its own backlog lists the changes by domain, on its `main` branch. Public records' own changes are written and published, as of December 30, 2026. The shared appeal and the records that fees and debts share are written and published too.
6. Release, in the order above, whenever the maintainer wants to.

Later: Court Case Management's [fourth round](proposals/court-case-management-third-round.md#later-rounds), assignment and appointment, and the [second round](proposals/eeo-and-misconduct.md#second-round) of EEO and Misconduct. The [time zone setting](proposals/time-zone-setting.md) for flows is on hold.

## Loose ends

- Three examples in `ui-tools` still name Dispute Resolution: two in `backend/services/simulation_hydrator.py` and one in `QUICK_CREATE_IMPLEMENTATION.md`.
- Wage, safety and general grievances, which Dispute Resolution also took, have no module. The [Labor relations design](proposals/labor-relations.md) covers them.
- EEO is built for a federal rule that applies to matters started on or after April 8, 2027. [Its design notes](../workforce/eeo/DESIGN.md) say how it handles earlier ones. Check the rule again before that date.

## Working notes

- **Nothing here has users to protect yet.** Tables and columns can be reworked, renamed or dropped to get the design right, in the modules or in the library. Mark removals **Breaking:** in the changelog all the same.
- **Ground new features in real requirements,** such as those the library draws from agencies' requests for information, and not only in its list of records.
- **The crosswalk script reads the library's data from `../enterprise-blueprints.github.io/data`,** a checkout of the public library beside this one, on its `main` branch. Court case management moved there on December 29, 2026, so the private `public-sector-blueprints` checkout is no longer needed. To use another copy, pass `--library` or set `BLUEPRINTS_DATA`.
- **`.config/environments.json` and `.config/test-identity.json` are local files** that git ignores. A new checkout needs both before the Dataverse scripts and role checks work; see [Before you start](building.md#before-you-start) and [Testing roles](building.md#testing-roles).
