# Backlog

[Project README](../README.md) · [Design conventions](design-conventions.md) · [Investigations crosswalk](crosswalks/investigations.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

Apps for Dataverse is a public sector reference: working Dataverse apps for the domains in the [Enterprise Blueprints](https://enterprise-blueprints.github.io/) library. This list tracks open work. The first section lists what to do next, in a suggested order. The second holds known gaps and loose ends. The third collects field-level fixes for a later cleanup pass. The last two map the library's domains to this repository's modules.

Work happens at the table level first: which records each module has, compared with its library domain. Fixes to individual fields, such as a missing column, a lookup that points to the wrong table or wording that varies between modules, wait for the cleanup pass, so they're fixed consistently across modules rather than one at a time.

## Next

The maintainer picks from this list. When an item is finished, remove it here and update the sections below.

1. **Decide the domain-to-module mapping.** The table under [Domains](#domains) shows how well each module fits each domain. Financial Management, HR Administration and Dispute Resolution splits are decided, and records shared within a business area go in area solutions in the Core layer. Still open: whether Court Case Management, HR Recruiting, Training and Certification, External Interaction and Operational Excellence each become their domain's module, what to do about Retirement, and the four domains with no module.
2. **Decide the open questions in the Investigations crosswalk.** These are how complainants' identities are protected, how the case lifecycle lines up with the library's, and how referrals are structured. People are settled: every person is a contact. See [Decisions this crosswalk raises](crosswalks/investigations.md#decisions-this-crosswalk-raises).
3. **Add the missing Inspector General records to Investigations,** in the groups the crosswalk suggests, starting with complainant protection.
4. **Offer the library what the app adds.** The evidence chain of custody, structured allegations and findings, recommendations and recoveries are candidates for the library's investigations domain. Record them in the library's backlog.
5. **Script the crosswalk and a dependency check.** Generate the entity comparison from the library's `data/*.json` and the solutions' `src/Entities`, so each domain's crosswalk starts from the same facts and can be rerun when either side changes. Add a check that no solution depends on one beside or above it in the [layers](design-conventions.md#small-modules-in-layers), to run after each export.
6. **Build an install package for each domain module.** Use `pac package` to bundle each domain module with the main Core, the area solutions it needs and any Shared features, so an agency installs it in one step. See [Installation](design-conventions.md#installation).
7. **Bind the library's Power Platform implementations to modules.** Each domain's `impl.power-platform` lists a product for each component. Where a module delivers a component, the binding can name it.

## Open items

| Item | Where | What would close it |
| --- | --- | --- |
| The "List SharePoint Content" flow is off in APP BASE - SHARED and APP BASE - APPS because its SharePoint connection reference has no connection. | Process Automation | Set a connection on `appbase_sharedsharepointonline_9fb4f` in SHARED and turn the flow on, or decide the flow isn't needed. |
| Core includes a SharePoint connection reference, `appbase_SharePoint`, that nothing in Core uses. | Core | Remove it, or record what it's for. |
| The knowledge graph page in `genpages/knowledge-graph.jsx` isn't part of any solution, so importing Knowledge Management doesn't bring it. | Knowledge Management | Add it to the solution, or document how to add it by hand. |
| The deployment scripts in `.scripts` need a local `.config/deployments.json` and a `pac` auth profile named after the tenant. The template still uses the old environment names. | `.config/deployments-template.json`, `.config/README.md` | Update the template to the APP BASE environments and document the auth profile setup. |
| Data Integration is an empty solution, and Civic Engagement, Gov Core and Facilities Management are empty placeholders. | Shared, Government, Operations | Give each one a domain to serve, or remove it. |
| Legislative Operations is a model-driven app over External Interaction's tables, with no tables of its own, so it depends on another domain module. It's the only module that breaks the [layering rule](design-conventions.md#small-modules-in-layers). It isn't installed in the dev environments. | Government | Move the app into External Interaction, or drop it. |
| Member Organizations and Knowledge Management have no sample data. | Administrative, Workforce | Add sample data when their domains are settled. |
| Several modules' sample data points to contacts that aren't in any data file, so those lookups load empty. | Personnel Security, Programs and Services, Request Tracker, Time, Travel & Expenses | Add the missing contacts to Core's sample data, or clear the references. |
| Nine modules' descriptions still describe them as serving commercial or cross-industry organizations, though this is a public sector reference. | `BUILD.md` in Investigations, Programs and Services, Financial Management, IT Service Management, Operational Excellence, Gamification, HR Benefits, HR Recruiting, and Time, Travel & Expenses | Rewrite each description for public sector agencies, ideally once its domain mapping is settled. |
| HR Administration has its own Grade Rank, Pay Grade, Rank and Job Classification Series tables, while Core has Grade-Rank, Pay Grade and Job Series. | HR Administration, Core | Merge them when HR Administration splits, into Core or Core Workforce. |
| `ui-tools` still accepts `gov-data.zip` as a fallback, though every module now uses `data.zip`. | `ui-tools/backend/routers/deployment.py`, `ui-tools/scripts/Import-Data.ps1` | Remove the fallback. |

## Field cleanup

Field-level fixes, held for a later pass across all modules. Add to this list as crosswalks and design notes find them.

| Item | Where | What would close it |
| --- | --- | --- |
| Lookups that name who acted point to contacts in some places and users in others. In Investigations, nine point to contacts, such as Received By and Screened By on an intake. | Investigations, and likely other modules | Apply the [user exception](design-conventions.md#the-exception-users-acting-in-the-app) consistently: staff acting in the app point to users. See [Investigations' design notes](../compliance-security/investigations/DESIGN.md#people). |
| Tables that match a library entity are missing some of its fields. | Each crosswalk's "Differences" column, starting with [Investigations](crosswalks/investigations.md#records-that-match) | Add the fields the domain needs, such as a litigation hold on an investigation or the warning given in an interview. |

## Domains

The library has twenty core federal domains. Fit says how many of a domain's records a module already has, comparing the module's tables with the domain's entities. The comparison leaves out the records nearly every domain shares, such as tasks, messages, conflict declarations, public releases, retention and records searches. The mapping is still being decided. Decided rows say so.

| Library domain | Module | Fit | Notes | Crosswalk |
| --- | --- | --- | --- | --- |
| [Inspector General investigations](https://enterprise-blueprints.github.io/#investigations) | Investigations | Strong | | [Done](crosswalks/investigations.md) |
| [Board of Appeals](https://enterprise-blueprints.github.io/#appeals) | Court Case Management | Strong | Case, party, filing, docket, hearing, decision, order and representation all match. | |
| [Federal EEO complaints](https://enterprise-blueprints.github.io/#eeo) | EEO, split from Dispute Resolution | Strong | *Decided:* Dispute Resolution splits into EEO and Misconduct, which follow similar steps under different law. Intake, investigation, mediation, determination, appeal and relief match. | |
| [Workplace misconduct and discipline](https://enterprise-blueprints.github.io/#misconduct) | Misconduct, split from Dispute Resolution | Strong | *Decided,* as above. Report, inquiry, statements, corrective action and appeal match. HR Administration's disciplinary action also fits. | |
| [Federal hiring](https://enterprise-blueprints.github.io/#hiring) | HR Recruiting | Strong | Requisition, posting, application, evaluation, interview, selection, offer and pre-hire checks match. | |
| [Federal learning and development](https://enterprise-blueprints.github.io/#learning) | Training and Certification | Strong | Course, learning path, session, completion and mandatory requirements match. | |
| [Federal contract administration](https://enterprise-blueprints.github.io/#contracts) | Contract Administration, split from Financial Management | Strong | *Decided:* Financial Management splits into Budget, Acquisition and Contract Administration, with the records they share, such as contracts, funding sources and financial classifications, in a Core Financial solution. Contract, modification, deliverable, line and milestone match. | |
| [Budget formulation and execution](https://enterprise-blueprints.github.io/#budget) | Budget, split from Financial Management | Partial | *Decided,* as above. Budget, line items, funding sources and commitments match. | |
| [Federal acquisition](https://enterprise-blueprints.github.io/#acquisition) | Acquisition, split from Financial Management | Partial | *Decided,* as above. Purchase request, procurement package and purchase order match. | |
| [Federal position management and classification](https://enterprise-blueprints.github.io/#positions) | Positions, split from HR Administration | Partial | *Decided:* HR Administration splits into Positions and Personnel. Position, classifications and grades move to Core Workforce, where Hiring can use them too. Position description, classification, series and grade match. | |
| [Federal personnel administration](https://enterprise-blueprints.github.io/#personnel) | Personnel, split from HR Administration | Partial | *Decided,* as above. Accommodation, telework, leave donation and personnel actions match. | |
| [Federal contact center](https://enterprise-blueprints.github.io/#contact) | External Interaction | Partial | Contact, topic and queue match. Knowledge Management fits its knowledge articles, and Shift Scheduling its agent schedules and forecasts. | |
| [Inspector General audits, inspections and evaluations](https://enterprise-blueprints.github.io/#audits) | Operational Excellence | Partial | Inspection, finding and recommendation match. Investigations also has recommendations and recoveries. | |
| [Civil rights complaints and compliance](https://enterprise-blueprints.github.io/#civilrights) | Civil Rights, a new module | Weak | *Decided:* a module of its own, because these complaints come from the public, about organizations the agency funds. Dispute Resolution's case, allegation, mediation and resolution are a starting point. | |
| [Federal retirement](https://enterprise-blueprints.github.io/#retirement) | HR Benefits | Weak | Only benefit elections match. | |
| [Federal separations and reductions in force](https://enterprise-blueprints.github.io/#separations) | Separations, a new module | Weak | *Decided:* a module of its own, later, on Core Workforce. Only HR Administration's employment actions match today. | |
| [Federal benefit claims](https://enterprise-blueprints.github.io/#claims) | None | | Programs and Services has eligibility and results, but not claims. | |
| [Public records requests](https://enterprise-blueprints.github.io/#foia) | None | | Request Tracker is too thin to serve. | |
| [Grants management](https://enterprise-blueprints.github.io/#grants) | None | | | |
| [Federal performance management](https://enterprise-blueprints.github.io/#performance) | None | | | |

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
| Member Organizations | No sample data yet. |
| Knowledge Management | Fits the contact center's knowledge articles. |
| Shift Scheduling | Fits the contact center's agent schedules and forecasts. Not installed in the dev environments. |
| Gamification | |
| Time, Travel & Expenses | Its time entries could serve the time entry records in Investigations and Audits. As a domain module, it can't be referenced by them, so time entries may need to move to Shared. |
| Process Automation, Data Integration | Shared platform solutions, not domain modules. |
