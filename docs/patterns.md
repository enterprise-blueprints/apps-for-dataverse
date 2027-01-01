# Patterns across domains

[Backlog](backlog.md) · [Design conventions](design-conventions.md) · [Domain alignment](proposals/domain-alignment.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

The library and these modules are being designed across all their domains before anything else is built. This page collects the shapes that keep coming back, so each one can be designed once. The table below covers the library's first 21 domains and six of the new ones. The [build order](proposals/patterns-and-build-order.md#pages-for-each-step) shows where every domain stands now.

The library already shares twelve patterns, such as letters, tasks and conflict declarations. [Shared patterns](design-conventions.md#shared-patterns) says where each one lives here. The list below is what those twelve don't cover.

## How far the design has got

A domain is **compared** when it has a crosswalk, and **designed** when a page says what both sides should become.

| Business area | Domains | Where they stand |
| --- | --- | --- |
| Oversight | Investigations | Compared, and largely built |
| | Audits | Compared in its [design](proposals/oversight.md). No module, so there's no crosswalk. |
| | Ethics and financial disclosure | New to the library, and [designed](proposals/oversight.md). No module. *Changed December 30, 2026:* the library's domain is written, and tested against eight procurements. |
| Adjudication | Appeals, Court case management | Compared, and built through their first rounds |
| Workforce | EEO, Misconduct | Compared, and first rounds built |
| | Positions, Hiring | Compared and [designed](proposals/positions-and-hiring.md) |
| | Personnel, Learning | Compared and [designed](proposals/personnel-and-learning.md) |
| | Performance | [Designed](proposals/performance.md). No module, so there's no crosswalk. |
| | Separations, Retirement | [Designed](proposals/separations-and-retirement.md). No modules, so there are no crosswalks. |
| | Labor relations, Personnel vetting | New to the library, and [both](proposals/labor-relations.md) [designed](proposals/personnel-vetting.md). Personnel Security holds vetting today. *Changed December 30, 2026:* the library's vetting domain is written. *Changed December 31, 2026:* so is its Labor relations domain. |
| Regulatory | Licensing, Permits, Inspections | New to the library, and [designed together](proposals/regulatory.md) with a foundation. No modules. |
| Financial | Budget, Acquisition, Contract administration | Compared and [designed](proposals/financial.md). Financial Management splits into three modules. |
| | Grants | [Designed](proposals/financial.md). No module, so there's no crosswalk. |
| Public services | Contact center | Compared and [designed](proposals/public-services.md) |
| | Benefit claims, Public records, Civil rights | Compared in their [design](proposals/public-services.md). None has a module of its own, so there's no crosswalk. |

Thirteen of the library's 21 domains have a crosswalk. The other eight have no module, so their designs compare them instead. The other direction needs work too: the [modules without a domain](backlog.md#modules-without-a-domain) may each suggest one for the library.

## Candidate patterns

These come from scanning the library's records for all 21 domains, by name and field, and from designing seven Workforce domains in detail: Positions, Hiring, Personnel, Learning, Performance, Separations and Retirement. They're leads, not decisions. A lead becomes a pattern when at least three designed domains need the same record with the same fields.

**The open questions below were settled on December 29, 2026,** in [Shared patterns and a build order](proposals/patterns-and-build-order.md). How boards vote was settled later that day, in the [Boards design](proposals/boards-and-commissions.md). The table shows how each question came up.

| Pattern | What it is | Where it shows up in the library | Question to settle |
| --- | --- | --- | --- |
| **Proposed action** | An official proposes something unfavorable, the person gets notice and time to answer, and someone else decides | Misconduct's disciplinary action, Performance's removal, Hiring's suitability decision and pass-over request, EEO's proposed dismissal, Contracts' disallowance | Misconduct's and Performance's are the same process, so they share an [adverse action](proposals/performance.md#adverse-action-moved-from-misconduct) in the Workforce foundation. A suitability refusal stays apart, in [Personnel vetting](proposals/personnel-vetting.md), because applicants and contractors get one too and HR staff mustn't see the reasons. Regulatory's enforcement case has the same steps for the public, and is a table of its own. |
| **Decision by a group** | A board, panel or committee decides, and the record keeps who was there and why | The position management board, Hiring's selection review, Appeals' panels | Can Core's Formal Decision do this? Today it names one decision maker and one body, with no members. The Member Organizations module already manages boards, committees and their members, so it may be part of the answer. *Settled* in the [Boards design](proposals/boards-and-commissions.md#core-one-new-table-and-a-wider-one): the board and the result go in Core, and the votes stay in the module. |
| **Request with items** | One request covers several things, each with its own details | Position requests, purchase requests, awards for a group | Is this a rule for how to design requests? |
| **Funds confirmed** | A budget analyst confirms that the money is there before a decision | Positions' funding check, hiring requests, purchase requests, training requests, awards, incentives | *Decided:* one [funding confirmation](proposals/financial.md#core-three-records) in Core, because modules in four areas need it. |
| **Second look** | Another qualified person checks a decision before it stands | Classification evaluations, Hiring's priority claims, Misconduct's inquiry, Investigations' case review, Performance's unit review of ratings, Retirement's second review of a package | Does the shared quality review cover it, or is that only for sampling finished work? Oversight adds the review of work papers, the fact check of a report, and an ethics review. *Decided:* the shared [quality review](proposals/public-services.md#quality-review) only samples finished work. A second look is a step in its own case. |
| **Challenge outside the domain** | A person appeals to another body, and the domain tracks the outcome and carries it out | Classification appeals, reduction in force appeals, suitability appeals, EEO appeals, Misconduct's appeal or grievance, a denied step increase | Within Workforce, one [appeal](proposals/separations-and-retirement.md#workforce-appeal-wider-than-performances-design) in the foundation. Do other areas need the same, and should it be in Core? [Regulatory](proposals/regulatory.md) does: a refusal or a sanction can be appealed, and the facts are the same. Financial's protest isn't a third case, because a losing vendor challenges someone else's award. Benefit claims and Public records are likelier. Both do. *Decided:* one [Decision Appeal](proposals/public-services.md#decision-appeal) in Core for every area. |
| **Ranked list** | People are put in order by set rules, and the order has to be explained later | Hiring's certificate, Separations' retention register, and state eligible lists, which no domain has yet | The shape is common, but not the table. Each entry holds the facts used, the date they were true, the rank and any exception. Keep the agency's ranking rule out of the shape: [Washington](https://app.leg.wa.gov/WAC/default.aspx?cite=357-46-050) ranks by seniority alone. |
| **Extended deadline** | A due date moves, with a reason and someone who allowed it | Misconduct's inquiry and reply, EEO's complaint and investigation, Courts' deadline, Performance's opportunity to improve | Use the Adjudication foundation's deadline as the model? [Regulatory](proposals/regulatory.md) needs more: the clock on an application can stop several times, so each pause is a record. A public records request stops the same way. |
| **Agreement to keep** | Two sides agree to terms, and someone checks they're met | Civil rights' resolution agreement, EEO's settlement, Learning's service agreement, Personnel's telework agreement | Core's Agreement is between organizations, so it doesn't fit an agreement with an employee. Promises to stay in a job get a [service agreement](proposals/personnel-and-learning.md#service-agreement-new) in the Workforce foundation. Do the settlements need one of their own? *Decided:* no shared one. A [civil rights agreement](proposals/public-services.md#civil-rights-1) is between organizations, so it fits Core's Agreement. |
| **Report to a central body** | The agency tells OPM, OMB or a state office what it did, by a date | Positions' notices, Hiring's suitability decision, EEO's annual report, Personnel's actions, Learning's monthly training data | A date is enough when nothing comes back. When the outside body answers with questions or errors, as a retirement system does, each one needs a record with an owner and a due date. |
| **Reconsideration** | A person asks the same agency to look again, and someone else decides, before any outside appeal | A rating change, a denied step increase, a denied accommodation, a waiver of what's owed under a service agreement | Settled for Workforce: leave each where it is. Separations and Retirement have none, so sharing would save little. |
| **Checklist from a standard list** | A case starts with a set of things to finish, each with an owner, and shows what's missing | Separations' clearance items, Retirement's application documents, Hiring's onboarding | One checklist feature, or a table in each module? Regulatory has it twice, for what an application needs and what an inspector checks. Financial adds a contract's closeout and a grant application's documents. |
| **Review again each year** | An approval stands only if someone looks at it again by a date | Telework agreements, retention incentives, development plans | Is a next review date with an Action Item enough, or does each review need a record? |
| **Rules held as data** | The steps, checks or deadlines differ by contract, state or level, so they're reference records rather than choices | Labor relations' grievance steps, Personnel vetting's standards, Performance's rating levels, Retirement's plans | Is there one shape for "a set of steps with days to finish" that the Process Automation feature could hold? Financial adds approval limits and the deadlines for closeout and protests. Oversight adds filing dates, late fees and reporting periods. Public services adds exemptions, response deadlines, eligibility tests and civil rights laws. |
| **Status without the reasons** | One team needs to know the result, and mustn't see why | Hiring and Personnel vetting, Misconduct and grievances, supervisors and medical documents | A record in the layer below, holding only the status. Does the same work outside Workforce? Regulatory's hold on a person or a site works the same way. *Decided:* a standing [recusal](proposals/oversight.md#core-one-new-record) in Core, which gives no reason. |
| **Who it applies to** | A rule or offer covers a group of people, and the system works out who's in it | Learning's requirements and paths, Performance's programs and standard elements, group incentives | Within Workforce, one [audience](proposals/performance.md#workforce-audience-moved-from-learnings-design) in the foundation. Do other areas need it? |
| **Scoring against criteria** | Reviewers score each candidate or offer against published criteria, and explain each score | Hiring's evaluations, Acquisition's evaluation findings, Grants' reviews | The shape is common, but nobody needs to see another module's scores. Is it a shared feature, or a rule for how to design one? |
| **Access to shared records** | Records that several modules share, whose rows only some people may see | Oversight's recommendations and records requests, the Adjudication foundation's case | Which way suits each table: cascading, business units, team ownership or a flow? The [Oversight design](proposals/oversight.md#who-sees-the-shared-records) compares them. Core's Decision Appeal needs the same choice. The [access test](proposals/access-test.md#results) tried them, and a team for each case is approved. |
| **Another office's review** | An office is asked to review a draft, and agrees or disagrees, before someone signs or decides | Acquisition's and Civil rights' legal reviews, clearing a letter, and later Rulemaking and Policy | *Settled:* one [Review Request](proposals/correspondence-and-legal-matters.md#core-one-table-for-asking-another-office) in Core. |
| **What someone has to give back** | A person holds equipment, a badge or an account, and someone has to know when they leave | Separations' clearance items, Asset Management, Personnel Security's badges, IT Service Management's accounts, a contract's closeout | *Settled:* one [Item Held](proposals/agency-property.md#how-the-clearance-list-learns-what-someone-holds) in Core. |
| **Naming the emergency on a cost** | Someone has to add up what a disaster cost, across contracts, time and equipment | Emergency Management, Contract Administration, Asset Management, Time, Travel & Expenses, Grants | *Settled:* one [Emergency](proposals/emergency-management.md#core-one-new-table) in Core. |
| **Fixing what was found** | A review finds a problem, an office agrees to fix it by a date, and someone checks the proof | Oversight's corrective actions, IT Service Management's plans of action, Emergency Management's improvement items | *Settled:* one [Corrective Action](proposals/internal-controls.md#core-one-record-for-fixing-what-was-found) record in Core |

## Rules the designs suggest

- **Hand work over through a record both sides can see,** and let the receiver watch for it. The position does this between Positions and Hiring, as the personnel action does for seven domains.
- **When a requirement says "several", "each" or "in order", look for a missing record.** Both library gaps found in Positions and Hiring were rules that promised more than the record could hold.
- **When the same facts turn up in two modules, look for a foundation record.** Incentives, training agreements and paid parental leave each described the same promise to stay.
- **Share the result, and keep the reasons private.** The final rating goes in the foundation, and the appraisal behind it doesn't.
- **Make a scale reference data.** Its levels change from one agency to the next, but whether a level is acceptable is a question every module can ask.
- **Let a request be the signal, not only the result.** Clearing out someone who's leaving has to start before the action takes effect.
- **Check that a promise about privacy survives the links.** An exit survey isn't anonymous if it points to the person's separation.
- **Watch for one table doing several jobs.** Several status columns on one table are the sign. Training Enrollment has five, because it's a request, a seat and a completion at once.
- **Keep what the law requires apart from what the work requires.** Most of a domain's records serve any government. Federal steps such as notices to OPM should be marked as federal, not built into the shape.

## The full set, from the top down

**Done December 29, 2026, and approved:** the [full list of public sector domains](domain-list.md) answers the questions below. The rest of this section is what it started from.

So far the list of domains has grown from the bottom up: from the modules the original project had, and from the domains the library happened to write. Nobody has started from what governments do and asked what's missing. That's the next step, so the patterns can be judged against the full set.

**These gaps have already come up.** They're spread across both projects' backlogs, and none has been researched as a domain:

| Candidate | Where it came up | In the modules today |
| --- | --- | --- |
| Regulatory inspections and enforcement | The library's backlog, as considered | Nothing. Operational Excellence has inspections, but of the agency's own work. The [Regulatory design](proposals/regulatory.md) covers them. |
| Criminal case processing, jury management, court financials | The rest of a state court's work | Nothing. They would use the Adjudication foundation. |
| Personnel vetting and background investigations | The library's backlog, as considered | Personnel Security. The [design](proposals/personnel-vetting.md) moves Hiring's suitability decision there. |
| Civil service exams and eligible lists | The [Positions and Hiring design](proposals/positions-and-hiring.md#state-and-local-hiring) | Nothing |
| Grievances over pay, safety and working conditions | Left over when Dispute Resolution was removed | Nothing. The [Labor relations design](proposals/labor-relations.md) covers them. |
| Benefits enrollment | A module without a domain. [Designed](proposals/projects-and-benefits.md#benefits-enrollment). | HR Benefits |
| Time, attendance and travel | A module without a domain | Time, Travel & Expenses |
| Agency property | A module without a domain | Asset Management. The [design](proposals/agency-property.md) is approved. |
| IT operations and system authorization | A module without a domain | IT Service Management |
| Executive correspondence and tasking | A module without a domain | Executive Coordination. The [design](proposals/correspondence-and-legal-matters.md) is approved. *Changed December 31, 2026:* the library's domain is written and published. |
| Boards, commissions and committees | A module without a domain | Member Organizations. The [design](proposals/boards-and-commissions.md) is approved. |
| Readiness, incidents and exercises | A module without a domain | Operational Excellence. The [Emergency management design](proposals/emergency-management.md) takes its exercises and is approved. The [Internal controls design](proposals/internal-controls.md) is approved. It places the rest and retires the module. |
| Projects, events | Modules without a domain | Project Tracking, Event Management |

**Some large areas of government don't appear in either project.** Examples are licensing and permits, tax and revenue, emergency management, public safety, public health, child and family services, public works, elections, and land and property records. This is a list to check, not a finding.

**Questions for the top-down pass:**

1. Which outside list of what governments do should the set be measured against? The federal Business Reference Model and the Census Bureau's categories of government spending are two to look at. The first is federal, and the second covers states, counties and cities.
2. Which level of government does each domain serve: federal, state, county, city, or all of them?
3. Which candidates are domains of their own, which are part of one that exists, and which are really a shared pattern?
4. Which don't belong, because agencies buy a specialized system for them and wouldn't build an app?
5. For each one that stays, what area and foundation would it sit on, and which [candidate patterns](#candidate-patterns) does it add evidence for?

The result should be one table of every domain, built, designed or missing, with a suggested priority. It stays a list for now: no new modules, and no new library domains, until the maintainer has seen it.

## What's next

The [full list of domains](domain-list.md) is settled. Next, take one business area at a time, comparing the domains that haven't been compared and then designing the area as a set. New domains have no library content to compare yet, so designing one starts with research for the library.

1. *Done:* **the rest of Workforce.** All nine HR domains without a first round are designed, including the new [Labor relations](proposals/labor-relations.md) and [Personnel vetting](proposals/personnel-vetting.md), and EEO and Misconduct have their first rounds built.
2. *Done:* **Regulatory.** Licensing, Permits and Inspections are [designed](proposals/regulatory.md) with a Regulatory foundation. Rulemaking, priority 2, comes later.
3. *Done:* **Financial.** Budget, Acquisition, Contract administration and Grants are [designed](proposals/financial.md) with the Financial foundation.
4. *Done:* **Oversight.** Audits, Ethics and the Oversight foundation are [designed](proposals/oversight.md).
5. *Done:* **Public services.** Contact center, Benefit claims, Public records and Civil rights are [designed](proposals/public-services.md) with two shared features.
6. *Done:* **The open patterns and a build order** are [settled](proposals/patterns-and-build-order.md).
7. **Administration, Property and Emergency management,** starting with the priority 1 domains, then the rest of the list by priority. Boards, commissions and public meetings is [designed](proposals/boards-and-commissions.md) and approved. Executive correspondence and Legal matters are [designed together](proposals/correspondence-and-legal-matters.md) and approved. Agency property is [designed](proposals/agency-property.md) and approved. Emergency management is [designed](proposals/emergency-management.md) and approved. That's the last priority 1 domain. Facilities maintenance and Fleet are [designed together](proposals/facilities-maintenance-and-fleet.md) and approved. Internal controls, the first of the remaining priority 2 domains, is [designed](proposals/internal-controls.md) and approved. System authorization is [designed](proposals/system-authorization.md) and approved. Strategic planning is [designed](proposals/strategic-planning.md) and approved. Policy and directives is [designed](proposals/policy-and-directives.md) and approved. Workplace safety is [designed](proposals/workplace-safety.md) and approved. IT services is [designed](proposals/it-services.md) and approved.
8. **The other 36 domains** are [sketched and compared](proposals/remaining-domains.md) with everything else, as approved on December 30, 2026. Thirteen get designed next, in four groups, and five get checked against one shared record each. The first group, [time, travel and money owed to someone else](proposals/time-and-travel.md), is designed and approved. So is the second, [grants received, interagency agreements and disaster recovery](proposals/money-in-and-out.md). So is the third, [rulemaking, zoning, real property and capital projects](proposals/places-and-public-comment.md). So is the last, [human services](proposals/human-services.md), with a foundation for service plans. A [review of everything headed for Core](proposals/core-review.md) is approved too. So are a [general rule for people](proposals/people.md), and the [columns for step 1 and Public Records](proposals/public-records-columns.md). The [columns for Fees and Debts](proposals/fees-and-debts-columns.md) are approved as well. So is a design for [Projects and portfolios, and Benefits enrollment](proposals/projects-and-benefits.md), which adds a shared table for project estimates. A [review of every table together](proposals/table-review.md) is approved too. So are the [columns for the rest of Core](proposals/core-columns.md). The [rule for who owns a record](proposals/ownership.md) is approved.
