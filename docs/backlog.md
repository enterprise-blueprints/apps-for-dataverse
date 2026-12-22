# Backlog

[Project README](../README.md) · [Design conventions](design-conventions.md) · [Investigations crosswalk](crosswalks/investigations.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

Apps for Dataverse is a public sector reference: working Dataverse apps for the domains in the [Enterprise Blueprints](https://enterprise-blueprints.github.io/) library. This list tracks open work. The first section lists what to do next, in a suggested order. The second holds known gaps and loose ends. The third collects field-level fixes for a later cleanup pass. The last two map the library's domains to this repository's modules.

Work happens at the table level first: which records each module has, compared with its library domain. Fixes to individual fields, such as a missing column, a lookup that points to the wrong table or wording that varies between modules, wait for the cleanup pass, so they're fixed consistently across modules rather than one at a time.

## Next

The maintainer picks from this list. When an item is finished, remove it here and update the sections below.

1. **Confirm the domain-to-module mapping.** The table under [Domains](#domains) is a first draft, matched by name. Correct it before more crosswalks are written.
2. **Decide the open questions in the Investigations crosswalk.** These are how complainants' identities are protected, how the case lifecycle lines up with the library's, and how referrals are structured. People are settled: every person is a contact. See [Decisions this crosswalk raises](crosswalks/investigations.md#decisions-this-crosswalk-raises).
3. **Add the missing Inspector General records to Investigations,** in the groups the crosswalk suggests, starting with complainant protection.
4. **Offer the library what the app adds.** The evidence chain of custody, structured allegations and findings, recommendations and recoveries are candidates for the library's investigations domain. Record them in the library's backlog.
5. **Script the crosswalk.** Generate the entity comparison from the library's `data/*.json` and the solutions' `src/Entities`, so each domain's crosswalk starts from the same facts and can be rerun when either side changes.
6. **Bind the library's Power Platform implementations to modules.** Each domain's `impl.power-platform` lists a product for each component. Where a module delivers a component, the binding can name it.

## Open items

| Item | Where | What would close it |
| --- | --- | --- |
| The "List SharePoint Content" flow is off in APP BASE - SHARED and APP BASE - APPS because its SharePoint connection reference has no connection. | Process Automation | Set a connection on `appbase_sharedsharepointonline_9fb4f` in SHARED and turn the flow on, or decide the flow isn't needed. |
| Core includes a SharePoint connection reference, `appbase_SharePoint`, that nothing in Core uses. | Core | Remove it, or record what it's for. |
| The knowledge graph page in `genpages/knowledge-graph.jsx` isn't part of any solution, so importing Knowledge Management doesn't bring it. | Knowledge Management | Add it to the solution, or document how to add it by hand. |
| The deployment scripts in `.scripts` need a local `.config/deployments.json` and a `pac` auth profile named after the tenant. The template still uses the old environment names. | `.config/deployments-template.json`, `.config/README.md` | Update the template to the APP BASE environments and document the auth profile setup. |
| Data Integration is an empty solution, and Civic Engagement, Gov Core and Facilities Management are empty placeholders. | Shared, Government, Operations | Give each one a domain to serve, or remove it. |
| Legislative Operations is a model-driven app over External Interaction's tables, with no tables of its own. It isn't installed in the dev environments. | Government | Decide whether it stays a separate module. |
| Member Organizations and Knowledge Management have no sample data. | Administrative, Workforce | Add sample data when their domains are settled. |
| Several modules' sample data points to contacts that aren't in any data file, so those lookups load empty. | Personnel Security, Programs and Services, Request Tracker, Time, Travel & Expenses | Add the missing contacts to Core's sample data, or clear the references. |
| Nine modules' descriptions still describe them as serving commercial or cross-industry organizations, though this is a public sector reference. | `BUILD.md` in Investigations, Programs and Services, Financial Management, IT Service Management, Operational Excellence, Gamification, HR Benefits, HR Recruiting, and Time, Travel & Expenses | Rewrite each description for public sector agencies, ideally once its domain mapping is settled. |
| `ui-tools` still accepts `gov-data.zip` as a fallback, though every module now uses `data.zip`. | `ui-tools/backend/routers/deployment.py`, `ui-tools/scripts/Import-Data.ps1` | Remove the fallback. |

## Field cleanup

Field-level fixes, held for a later pass across all modules. Add to this list as crosswalks and design notes find them.

| Item | Where | What would close it |
| --- | --- | --- |
| Lookups that name who acted point to contacts in some places and users in others. In Investigations, nine point to contacts, such as Received By and Screened By on an intake. | Investigations, and likely other modules | Apply the [user exception](design-conventions.md#the-exception-users-acting-in-the-app) consistently: staff acting in the app point to users. See [Investigations' design notes](../compliance-security/investigations/DESIGN.md#people). |
| Tables that match a library entity are missing some of its fields. | Each crosswalk's "Differences" column, starting with [Investigations](crosswalks/investigations.md#records-that-match) | Add the fields the domain needs, such as a litigation hold on an investigation or the warning given in an interview. |

## Domains

The library has twenty core federal domains. This draft matches them to modules by name only, and it's the maintainer's to correct.

| Library domain | Module(s) | Crosswalk |
| --- | --- | --- |
| [Inspector General investigations](https://enterprise-blueprints.github.io/#investigations) | Investigations | [Done](crosswalks/investigations.md) |
| [Federal hiring](https://enterprise-blueprints.github.io/#hiring) | HR Recruiting | |
| [Federal personnel administration](https://enterprise-blueprints.github.io/#personnel) | HR Administration | |
| [Federal position management and classification](https://enterprise-blueprints.github.io/#positions) | HR Administration | |
| [Federal separations and reductions in force](https://enterprise-blueprints.github.io/#separations) | HR Administration | |
| [Federal learning and development](https://enterprise-blueprints.github.io/#learning) | Training and Certification | |
| [Federal performance management](https://enterprise-blueprints.github.io/#performance) | None yet | |
| [Federal retirement](https://enterprise-blueprints.github.io/#retirement) | HR Benefits, in part | |
| [Federal benefit claims](https://enterprise-blueprints.github.io/#claims) | Programs and Services, in part | |
| [Federal EEO complaints](https://enterprise-blueprints.github.io/#eeo) | Dispute Resolution | |
| [Workplace misconduct and discipline](https://enterprise-blueprints.github.io/#misconduct) | Dispute Resolution | |
| [Civil rights complaints and compliance](https://enterprise-blueprints.github.io/#civilrights) | Dispute Resolution | |
| [Board of Appeals](https://enterprise-blueprints.github.io/#appeals) | Court Case Management | |
| [Inspector General audits, inspections and evaluations](https://enterprise-blueprints.github.io/#audits) | Operational Excellence | |
| [Budget formulation and execution](https://enterprise-blueprints.github.io/#budget) | Financial Management | |
| [Federal acquisition](https://enterprise-blueprints.github.io/#acquisition) | Financial Management | |
| [Federal contract administration](https://enterprise-blueprints.github.io/#contracts) | Financial Management | |
| [Federal contact center](https://enterprise-blueprints.github.io/#contact) | External Interaction, Request Tracker | |
| [Grants management](https://enterprise-blueprints.github.io/#grants) | None yet | |
| [Public records requests](https://enterprise-blueprints.github.io/#foia) | None yet | |

## Modules without a domain

These modules don't match a library domain yet. Some may belong in the library's Common package as shared capabilities, some may suggest new domains, and some may not belong in a public sector reference.

| Module | Notes |
| --- | --- |
| Asset Management | Shared capability. Almost every module's sample data links to it. |
| IT Service Management | Could suggest an agency IT operations domain. |
| Project Tracking | Shared capability. |
| Personnel Security | Could suggest a personnel vetting domain, near Hiring and Personnel administration. |
| Event Management | |
| Executive Coordination | Close to executive correspondence and tasking. |
| Member Organizations | No sample data yet. |
| Knowledge Management | |
| Gamification | |
| Time, Travel & Expenses | Its time entries could serve the investigations domain's time entry record. |
| Process Automation, Data Integration | Shared platform solutions, not domain apps. |
