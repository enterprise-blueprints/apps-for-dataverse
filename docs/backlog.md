# Backlog

[Project README](../README.md) · [Design conventions](design-conventions.md) · [Investigations crosswalk](crosswalks/investigations.md) · [Building and changing modules](building.md) · [Versions and releases](releasing.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

Apps for Dataverse is a public sector reference: working Dataverse apps for the domains in the [Enterprise Blueprints](https://enterprise-blueprints.github.io/) library. This list tracks open work. The first section lists what to do next, in a suggested order. The second holds known gaps and loose ends. The third collects field-level fixes for a later cleanup pass. The next two map the library's domains to this repository's modules, and the last lists changes to propose on the library side.

Work happens at the table level first: which records each module has, compared with its library domain. Fixes to individual fields, such as a missing column, a lookup that points to the wrong table or wording that varies between modules, wait for the cleanup pass, so they're fixed consistently across modules rather than one at a time.

## Next

The maintainer picks from this list. When an item is finished, remove it here and update the sections below.

1. **Add the rest of the missing Inspector General records to Investigations.** The [crosswalk's decisions](crosswalks/investigations.md#decisions-this-crosswalk-raises) are all built and released in Investigations 2.0.0.0: complainants and identity disclosures, the intake and case lifecycles, and split agency and prosecutive referrals. Reprisal complaints, security roles and the case team followed in 2.1.0.0, and the records for running an investigation and for oversight, such as subpoenas, case reviews, assignments, semiannual reports and peer reviews, are built in 3.0.0.0. The rest of the crosswalk's [In the library, not in the module](crosswalks/investigations.md#in-the-library-not-in-the-module), records retention and search and analytics, waits until the domains and modules are aligned. New tables and choice values go to the maintainer for review before they're built.
2. **Crosswalk each domain module, one at a time, starting with Adjudication.** For each domain, run `python .scripts/crosswalk.py` to generate the comparison (see [Crosswalks](building.md#crosswalks)), confirm its matches, write up what it means and the decisions it raises, then build what the maintainer approves before moving to the next domain. Adjudication fits its domain strongly and is already renamed; EEO and Misconduct, which split from Dispute Resolution, are good next candidates.
3. **Offer the library what the app adds.** The evidence chain of custody, structured allegations and findings, recommendations and recoveries are candidates for the library's investigations domain. Record them in the library's backlog.
4. **Build an install package for each domain module.** Use `pac package` to bundle each domain module with the main Core, the area solutions it needs and any Shared features, so an agency installs it in one step. See [Installation](design-conventions.md#installation).
5. **Bind the library's Power Platform implementations to modules.** Each domain's `impl.power-platform` lists a product for each component. Where a module delivers a component, the binding can name it.

## Open items

| Item | Where | What would close it |
| --- | --- | --- |
| The "Knowledge Management - List SharePoint Content" flow, which the KM Catalog app uses to list an item's artifacts folder, is off in APP BASE - SHARED and APP BASE - APPS because its SharePoint connection reference has no connection. It moved from Process Automation to Knowledge Management and now uses Core's `appbase_SharePoint` reference. | Knowledge Management, Core | Set a connection on `appbase_SharePoint` in each environment and turn the flow on. |
| The knowledge graph page in `genpages/knowledge-graph.jsx` isn't part of any solution, so importing Knowledge Management doesn't bring it. | Knowledge Management | Add it to the solution, or document how to add it by hand. |
| The deployment scripts in `.scripts` need a local `.config/deployments.json` and a `pac` auth profile named after the tenant. The template still uses the old environment names. | `.config/deployments-template.json`, `.config/README.md` | Update the template to the APP BASE environments and document the auth profile setup. |
| Data Integration is an empty solution, and Civic Engagement, Gov Core and Facilities Management are empty placeholders. | Shared, Government, Operations | Give each one a domain to serve, or remove it. |
| Legislative Operations is a model-driven app over Contact Center's tables (formerly External Interaction), with no tables of its own, so it depends on another domain module. It's the only module that breaks the [layering rule](design-conventions.md#small-modules-in-layers). Its `Solution.xml` still names `appbase_externalinteraction` as a dependency. It isn't installed in the dev environments. | Government | Move the app into Contact Center, or drop it. |
| Member Organizations and Knowledge Management have no sample data. | Administrative, Shared | Add sample data when their domains are settled. |
| Several modules' sample data points to contacts that aren't in any data file, so those lookups load empty. | Personnel Security, Programs and Services, Request Tracker, Time, Travel & Expenses | Add the missing contacts to Core's sample data, or clear the references. |
| Nine modules' descriptions still describe them as serving commercial or cross-industry organizations, though this is a public sector reference. | `BUILD.md` in Investigations, Programs and Services, Financial Management, IT Service Management, Operational Excellence, Gamification, HR Benefits, Hiring, and Time, Travel & Expenses | Rewrite each description for public sector agencies, ideally once its domain mapping is settled. |
| HR Administration has its own Grade Rank, Pay Grade, Rank and Job Classification Series tables, while Core has Grade-Rank, Pay Grade and Job Series. | HR Administration, Core | Merge them when HR Administration splits, into Core or Core Workforce. |
| Learning (formerly Training and Certification) includes higher education tables, such as academic programs and terms, that a public sector learning domain may not need. | Learning | Keep the tables that serve agency learning and move or drop the rest. |
| APP BASE - APPS still has Programs and Services, unmanaged, though its Program table and Program Type choice moved to Core. Core 1.4.0.1, installed there as managed, now owns them. | APP BASE - APPS | When Public Benefits replaces Programs and Services, delete Programs and Services' remaining parts in APPS. |
| Sample intakes have no Related Investigation, so nothing links an intake to the case opened from it. The sample agency referrals were matched to intakes by topic. | Investigations sample data | Set Related Investigation on the intakes that became cases. |
| Only Core and Investigations ship security roles. | All other modules | Add roles to each module as it's worked on, following the [security roles convention](design-conventions.md#security-roles). |
| The semiannual report's counts are entered by hand, and Investigation Party can't mark a senior government employee, which the senior employee counts need. | Investigations | Add a flow or report that draws the counts from the cases for the period, and a senior employee flag on Investigation Party. |
| Peer reviewers can't yet be limited to the cases in their sample. | Investigations | Add a Peer Reviewer role and a flow that shares each Peer Review Case's investigation with the reviewers. |
| The agents on an investigation aren't copied to the access teams of its complainants, so they have to be added by hand on each complainant. | Investigations | Add a flow or plug-in that keeps the complainant teams in step with the case, or decide that adding by hand is enough. |
| Reprisal Complaint's deadlines are entered by hand, nothing requires Extension Agreed Date when there's an extension, and nothing stops a reprisal complaint from being referred to the agency. | Investigations | Add a flow that fills in the deadlines for the law in Legal Authority, starting with 41 U.S.C. 4712, and a business rule for the extension. |
| `ui-tools` still accepts `gov-data.zip` as a fallback, though every module now uses `data.zip`. | `ui-tools/backend/routers/deployment.py`, `ui-tools/scripts/Import-Data.ps1` | Remove the fallback. |

## Field cleanup

Field-level fixes, held for a later pass across all modules. Add to this list as crosswalks and design notes find them.

| Item | Where | What would close it |
| --- | --- | --- |
| Lookups that name who acted point to contacts in some places and users in others. In Investigations, nine point to contacts, such as Received By and Screened By on an intake. | Investigations, and likely other modules | Apply the [user exception](design-conventions.md#the-exception-users-acting-in-the-app) consistently: staff acting in the app point to users. See [Investigations' design notes](../compliance-security/investigations/DESIGN.md#people). |
| Renamed modules keep their old names inside: Hiring's app is still `appbase_HRRecruiting`, Contact Center's tables are still `appbase_ExternalInteraction*`, and so on. | Hiring, Learning, Contact Center, Adjudication | Rename the apps, site maps and tables, or keep the old names and record why. Renaming a table means a new table and a data move, so this may only be worth it for apps and site maps. |
| The KM Catalog app still calls its flow by the old data source name, `ProcessAutomation-ListSharePointContent`. The link works, because the app finds the flow by its ID. | Knowledge Management | Refresh the data source in Power Apps Studio so the app uses the new name. |
| Program, now in the main Core, came over from Programs and Services as it was. Its Program Type choice includes commercial values (Customer, Subscription and Vendor Program). Annual Budget and Funding Source belong to the Budget domain and Core Financial; Funding Source is free text. Strategic Goals overlaps the Organization Initiative lookup, and Is Public overlaps Visibility. | Core | Rework Program Type for public sector programs, and decide whether Annual Budget, Funding Source, Strategic Goals and Is Public stay. |
| A few display names don't follow the [naming convention](design-conventions.md#column-types), such as "Method of Contact" and "Unit of Issue", which would be "Method Of Contact" and "Unit Of Issue". | Several modules | Rename the display names, or relax the convention for short words. |
| Long text columns named Notes (52 of them), and rich text used for short explanations, don't follow the [long text convention](design-conventions.md#column-types). | Most modules | Rename Notes to Details where it holds working notes, and check the seven rich text columns. |
| The library separates the analyst's proposed disposition from the supervisor's decision. Investigation Intake has only Disposition. | Investigations | Add a Proposed Disposition column, or decide that Screening Notes is enough. |
| Tables that match a library entity are missing some of its fields. | Each crosswalk's "Differences" column, starting with [Investigations](crosswalks/investigations.md#records-that-match) | Add the fields the domain needs, such as a litigation hold on an investigation or the warning given in an interview. |

## Domains

The library has twenty core federal domains. Fit says how many of a domain's records a module already has, comparing the module's tables with the domain's entities. The comparison leaves out the records nearly every domain shares, such as tasks, messages, conflict declarations, public releases, retention and records searches. Every domain now has a decided module, and each row says why.

| Library domain | Module | Fit | Notes | Crosswalk |
| --- | --- | --- | --- | --- |
| [Inspector General investigations](https://enterprise-blueprints.github.io/#investigations) | Investigations | Strong | | [Done](crosswalks/investigations.md) |
| [Board of Appeals](https://enterprise-blueprints.github.io/#appeals) | Adjudication, formerly Court Case Management | Strong | *Decided:* one module for boards of appeals, administrative law judges and state and local courts, told apart by a forum type. It's also where court case management for judges and their staff grows. Case, party, filing, docket, hearing, decision, order and representation match. If court-only features grow large, such as juries or sentencing, split them out and move the shared case records to a Core area solution. | |
| [Federal EEO complaints](https://enterprise-blueprints.github.io/#eeo) | EEO, split from Dispute Resolution | Strong | *Decided:* Dispute Resolution splits into EEO and Misconduct, which follow similar steps under different law. Intake, investigation, mediation, determination, appeal and relief match. | |
| [Workplace misconduct and discipline](https://enterprise-blueprints.github.io/#misconduct) | Misconduct, split from Dispute Resolution | Strong | *Decided,* as above. Report, inquiry, statements, corrective action and appeal match. HR Administration's disciplinary action also fits. | |
| [Federal hiring](https://enterprise-blueprints.github.io/#hiring) | Hiring, formerly HR Recruiting | Strong | *Decided.* Requisition, posting, application, evaluation, interview, selection, offer and pre-hire checks match. | |
| [Federal learning and development](https://enterprise-blueprints.github.io/#learning) | Learning, formerly Training and Certification | Strong | *Decided.* Course, learning path, session, completion and mandatory requirements match. | |
| [Federal contract administration](https://enterprise-blueprints.github.io/#contracts) | Contract Administration, split from Financial Management | Strong | *Decided:* Financial Management splits into Budget, Acquisition and Contract Administration, with the records they share, such as contracts, funding sources and financial classifications, in a Core Financial solution. Contract, modification, deliverable, line and milestone match. | |
| [Budget formulation and execution](https://enterprise-blueprints.github.io/#budget) | Budget, split from Financial Management | Partial | *Decided,* as above. Budget, line items, funding sources and commitments match. | |
| [Federal acquisition](https://enterprise-blueprints.github.io/#acquisition) | Acquisition, split from Financial Management | Partial | *Decided,* as above. Purchase request, procurement package and purchase order match. | |
| [Federal position management and classification](https://enterprise-blueprints.github.io/#positions) | Positions, split from HR Administration | Partial | *Decided:* HR Administration splits into Positions and Personnel. Position, classifications and grades move to Core Workforce, where Hiring can use them too. Position description, classification, series and grade match. | |
| [Federal personnel administration](https://enterprise-blueprints.github.io/#personnel) | Personnel, split from HR Administration | Partial | *Decided,* as above. Accommodation, telework, leave donation and personnel actions match. | |
| [Federal contact center](https://enterprise-blueprints.github.io/#contact) | Contact Center, formerly External Interaction | Partial | *Decided.* Contact, topic and queue match. Knowledge Management becomes a Shared feature, so Contact Center and other modules can use its articles. Shift Scheduling fits agent schedules and forecasts. | |
| [Inspector General audits, inspections and evaluations](https://enterprise-blueprints.github.io/#audits) | Audits, a new module | Partial | *Decided:* a module of its own. Operational Excellence's inspection, finding and recommendation are a starting point, and Investigations' recommendations and recoveries show a pattern. Operational Excellence stays as it is, without a domain. | |
| [Civil rights complaints and compliance](https://enterprise-blueprints.github.io/#civilrights) | Civil Rights, a new module | Weak | *Decided:* a module of its own, because these complaints come from the public, about organizations the agency funds. Dispute Resolution's case, allegation, mediation and resolution are a starting point. | |
| [Federal retirement](https://enterprise-blueprints.github.io/#retirement) | Retirement, a new module | Weak | *Decided:* a module of its own, on Core Workforce. The domain is casework (counseling, service credit and deposits, the application and its trip to the retirement system), which HR Benefits doesn't cover. Its coverage review records the enrollment history it checked, entered by a counselor or brought in from payroll, rather than looking up HR Benefits' enrollments. Counselors are users, under the [user exception](design-conventions.md#the-exception-users-acting-in-the-app). A case can end in a personnel action without depending on Separations. | |
| [Federal separations and reductions in force](https://enterprise-blueprints.github.io/#separations) | Separations, a new module | Weak | *Decided:* a module of its own, later, on Core Workforce. Only HR Administration's employment actions match today. | |
| [Federal benefit claims](https://enterprise-blueprints.github.io/#claims) | Public Benefits, a new module | Weak | *Decided:* one module for applications and claims, told apart by a filing type such as application, claim or renewal. Federal programs take claims for entitlements; state and local programs, such as food assistance, Medicaid, unemployment and housing assistance, take applications and determine eligibility. Both follow intake, eligibility, evidence, determination, notice, award and appeal. Built from the library's entities, it replaces Programs and Services, whose participation, result and eligibility rule tables are a rough match. It keeps their good ideas: eligibility rules, and a result's benefit period and appeal fields. Grants stays separate, because organizations apply for grants through a different process. | |
| [Public records requests](https://enterprise-blueprints.github.io/#foia) | Public Records Requests, a new module | None | *Decided:* a module of its own. Request Tracker is too thin to start from. | |
| [Grants management](https://enterprise-blueprints.github.io/#grants) | Grants, a new module | None | *Decided:* a module of its own, likely on Core Financial for funding sources and financial classifications. | |
| [Federal performance management](https://enterprise-blueprints.github.io/#performance) | Performance, a new module | None | *Decided:* a module of its own, on Core Workforce. | |

The records nearly every domain shares (task, message, suggestion, conflict declaration, public release, contact, retention and records search) are candidates for Core or Shared, so each domain module doesn't carry its own copy. The library already treats several of them as shared patterns.

## Modules without a domain

These modules don't match a library domain yet. Some may serve another domain as a component, some may suggest new domains, and some may not belong in a public sector reference.

| Module | Notes |
| --- | --- |
| Asset Management | Could suggest an agency property management domain. |
| IT Service Management | Could suggest an agency IT operations domain. |
| Project Tracking | |
| Personnel Security | Could suggest a personnel vetting domain, near Hiring and Personnel administration. |
| Event Management | |
| Executive Coordination | Close to executive correspondence and tasking. |
| Programs and Services | *Decided:* replaced by Public Benefits, and retired once that module is built. It was a generic framework for any program, so it fit no domain well. Its Program table moved to the main Core in Core 1.3.0.0. |
| Operational Excellence | Its inspections, findings and improvement work could suggest a readiness or continuous improvement domain. The Audits module will start from some of its tables. |
| Request Tracker | Too thin to serve public records requests or any other domain. |
| Member Organizations | No sample data yet. |
| Knowledge Management | *Decided and done:* moved to `shared/knowledge-management` as a Shared feature that Contact Center, Learning, IT Service Management and others can use. The flow its KM Catalog app uses moved in from Process Automation, so it depends only on Core. |
| Shift Scheduling | Fits the contact center's agent schedules and forecasts. Not installed in the dev environments. |
| Gamification | |
| HR Benefits | Benefits administration: plans, enrollment periods, enrollments, life events and beneficiaries. Could suggest a benefits enrollment domain. Only its benefit elections overlap with Retirement, and they mean a different thing there. |
| Time, Travel & Expenses | Its time entries could serve the time entry records in Investigations and Audits. As a domain module, it can't be referenced by them, so time entries may need to move to Shared. |
| Process Automation, Data Integration | Shared features, not domain modules. |

## Library changes

Changes to propose in the library, so its domains and the modules stay matched. Record them in the library's backlog when it's ready for them.

| Change | Why |
| --- | --- |
| Rename the Board of Appeals domain to Adjudication, and cover boards of appeals, administrative law judges and state and local courts, with a forum type on the case. | The Adjudication module serves all three. Courts add records boards don't use, such as court sessions and calendars. |
| Add the records the Adjudication module has and the Board of Appeals domain lacks: court sessions (calendar blocks that hearings are scheduled into), a docket of numbered entries marked public or not, a party's compliance with an order, and a representative's bar number, state and pro hac vice admission. | Courts and hearing offices work from calendars and a register of actions. See the [Adjudication crosswalk](crosswalks/adjudication.md#in-the-module-not-in-the-library). |
| Add the records the Investigations module has and the library lacks: evidence chain of custody, structured allegations and findings, recommendations and recoveries. | See item 3 under [Next](#next). |
| Make the Retirement domain work for state and local retirement systems as well as OPM. Turn the OPM-only records (OPM request, OPM error, Individual Retirement Record) into a general submission to a retirement system, with OPM as one example. | State and local employees retire through state retirement systems, not OPM, and this is a public sector reference. |
| Widen the Benefit claims domain to cover applications and state and local eligibility programs, with a filing type on the claim. Consider renaming it Public Benefits. | The Public Benefits module serves both, and most state and local benefit work starts with an application, not a claim. |
| Treat Program as a shared record across domains, as the library does for contacts and retention. | Budget has a program entity, Appeals needs to name the program whose decision is appealed (its program reference is a lookup into that program's own system, not a program), and Public Benefits and Grants need it too. |
| Consider new domains for modules without one, such as agency property management, IT operations, personnel vetting and benefits enrollment. | See [Modules without a domain](#modules-without-a-domain). |
