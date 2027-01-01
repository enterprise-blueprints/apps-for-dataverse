# Shared patterns and a build order: proposal

[Patterns across domains](../patterns.md) · [Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Handoff](../handoff.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Nothing here is built. All 21 of the library's domains now have a design or a first round built. This page answers the questions the designs left open in the [candidate patterns](../patterns.md#candidate-patterns), and says what to build first.

## In short

- **Most of the open patterns should be rules, not tables.** The designs often share a shape, but nobody needs to see another module's rows.
- **Two new things are worth sharing:** a list of holidays in Core, and tasks made from a standard list, in Process Automation.
- **One question waits.** How boards vote belongs to the Boards, commissions and public meetings domain, which is priority 1 and not designed yet.
- **Build first where the layer below already exists.** That means the shared layers, then Public Records, then Positions, Hiring and Personnel Vetting. The two new foundations, Financial and Regulatory, come later.

## How I decided

A shape becomes a shared table only if both of these are true:

1. At least three designed domains need it, with the same fields.
2. Something is gained by having the rows in one place. For example, another module reads them, or one flow serves them all.

If only the first is true, it becomes a **rule for designing the table**, and each module keeps its own.

This test is for Core and the Shared features. A foundation is different: two modules in one area are enough when they work on the same record, as Acquisition and Contract Administration do with a contract.

## The open patterns

| Pattern | Answer | New tables |
| --- | --- | --- |
| [Checklist from a standard list](#checklists) | Tasks come from Process Automation. Things to prove stay in the module. | None |
| [Rules held as data](#deadlines-and-the-days-they-count) | A rule for the columns, and holidays in Core | Holiday |
| [Extended deadline](#deadlines-and-the-days-they-count) | Two shapes: a date that moves once, and a clock that stops | None |
| [Access to shared records](#who-sees-shared-records) | Choose for each table, with one limit on how modules link to it | None |
| [Decision by a group](#decisions-by-a-group) | Record the body and the result. Votes wait for the Boards domain. | None |
| [Scoring against criteria](#scoring-and-ranking) | A rule | None |
| [Ranked list](#scoring-and-ranking) | A rule | None |
| [Who it applies to](#smaller-ones) | Stays in the Workforce foundation | None |
| [Review again each year](#smaller-ones) | A date and a task, unless the review decides something | None |
| [Request with items](#smaller-ones) | A rule | None |
| [Report to a central body](#smaller-ones) | A rule | None |
| [Proposed action](#smaller-ones) | Closed. Each area keeps its own. | None |

Six others already have answers: funds confirmed, second look, challenge outside the domain, agreement to keep, reconsideration, and status without the reasons.

### Checklists

The designs use "checklist" for three different things:

| Kind | Where | Answer |
| --- | --- | --- |
| **Work to do.** Someone does it by a date. | Onboarding in Hiring, a contract's closeout, an audit's milestones | Core's Action Item, made from a standard list |
| **Something to prove.** It arrives, and someone accepts or rejects it. | What a permit or license needs, a grant application's documents, a retirement application's documents, things a leaving employee returns | A table in the module or its foundation |
| **Something to inspect.** An inspector records what they saw. | Inspections | The Regulatory foundation's own two tables |

**For work to do, Process Automation is most of the way there.** It has templates with ordered steps, and it adds both lookups to Action Item. But its Action Pane app creates one task for the whole process, and none for the steps. It needs these:

- **Two columns on Process Step:** the days until it's due, and who usually does it.
- **A flow** that creates one Action Item for each step when a template is chosen for a record.

This would drop the Closeout Item planned for [Contract Administration's second round](financial.md#contract-administration-first). A contract couldn't close while one of its required tasks is open, so the step also needs a yes or no for "required".

**Audits keeps its own template.** Its steps are mostly tests, and each becomes a work paper rather than a task. Only its milestones could use this.

**For something to prove, use the same columns each time:** what's needed, whether it's required, when it came, who checked it, the result, and why it was waived.

**The cost:** Hiring and Contract Administration would each require Process Automation.

### Deadlines and the days they count

**Nothing in the apps knows which days are holidays.** Yet the designs keep needing working days:

| Area | What counts working days |
| --- | --- |
| Public services | A federal records request: [20 working days](public-services.md) |
| Workforce | Some [grievance steps](labor-relations.md) |
| Regulatory | Contesting a [workplace safety citation](regulatory.md): 15 working days |
| Oversight | An agency's reply to a [draft audit in Florida](oversight.md): 20 working days |
| Financial | Notice of a [protest in South Carolina](financial.md): 7 business days |

Three built modules have a related gap. EEO and Misconduct move a date off a weekend, but staff have to move it off a holiday. Court Case Management's response deadline [does neither](../backlog.md#open-items).

**Add one table to Core: Holiday.** It holds the name, the date, and the calendar it belongs to, since a state's holidays differ from the federal ones. Dataverse has [holiday schedules](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/types-calendars) of its own, made for customer service hours. Look at those first. I found no Microsoft page that shows a flow reading them.

**Each module keeps its own rules,** because the rest of the rule differs. A request track, a grievance step and a kind of permit have little else in common. They should all use the same columns for the clock:

- The number of days.
- Whether they're calendar or working days, from one choice in Core.
- What starts the clock.
- The dates the rule itself is in force.

**A deadline that moves has two shapes:**

- **It moves once.** Keep the first date, the new date, the reason and who allowed it, on the record itself.
- **The clock stops, perhaps several times.** Each stop is a record with a reason, a start and an end. The due date is worked out from them. Permits and Public Records both need this, and they keep their own tables. A third case is EEO's paused investigation, but one pair of dates is enough there.

### Who sees shared records

The [Oversight design](oversight.md#who-sees-the-shared-records) compares four ways to give access: cascading, business units, team ownership, and a flow or plug-in. **There's no single best one, so choose for each table.** These questions help:

| Question | If yes, start with |
| --- | --- |
| Does every row belong to one case in the same solution, and does that case have a team? | Cascading from the case |
| Is it enough to keep one office's rows from another office? | Business units, or a team that owns the rows |
| Does access follow something the others can't see, such as a case in another module? | A flow |

**One limit comes from the layers.** A table can have only one relationship that cascades sharing. If two modules each added a cascading lookup to the same Core table, they'd break each other. *Corrected December 30, 2026:* they can both be installed, but then no record that names both cases can be saved. So **a module's lookup to a table in a lower layer shouldn't cascade.** No module does this today with Records Management's tables, Core's Conflict Declaration or the personnel action.

**Decision Appeal is the first real test.** In Misconduct today, access to an appeal cascades from the disciplinary action. Once the table is in Core, it can't. I'd start with a flow that shares the appeal with the action's team, because those teams already exist and change from case to case. Team ownership is the fallback. Test it with two people on different cases before any other area uses the table. *Found December 30, 2026:* Microsoft says a case's automatic team can't be shared with another record, and the [access test](access-test.md#an-appeal-shared-by-several-modules) confirmed it. A team we create for each case works for both, and is approved.

This doesn't settle Oversight's own choice. *Changed December 30, 2026:* that's [settled too](oversight-audits-ethics-columns.md#who-sees-what).

### Decisions by a group

| Where | Who decides |
| --- | --- |
| Positions | A position management board, in some agencies |
| Hiring | A committee that reviews a selection |
| Appeals | A panel of judges or board members |
| Acquisition | A review board, before a solicitation or an award |
| Licensing | A licensing board |

**For now, record the body, the date, the result and the reason** on the request being decided. Core's Formal Decision already holds those, with the body's name as text. Appeals has its own adjudicator assignments, which can name each person on a panel.

**Votes and attendance are a different job.** Member Organizations holds members, terms, motions and votes, but it's a domain module, so nothing else can point to it. When the Boards domain is designed, ask whether the body and its members should move to a lower layer. Licensing boards are the strongest reason, because they vote in public on named people.

*Changed December 29, 2026:* the [Boards design](boards-and-commissions.md#core-one-new-table-and-a-wider-one) settles this. The board and the result go in Core, and members, meetings and votes stay in the module.

### Scoring and ranking

**Scoring:** Hiring, Acquisition and Grants each score against published criteria. Keep the tables apart, and follow one shape:

- The criterion is a record, with its weight and its highest score, and it's fixed once scoring starts.
- Each reviewer has their own score for each criterion, with a reason.
- A reviewer signs Core's Conflict Declaration first.
- The combined result is worked out from the scores, and never typed in.

Acquisition differs a little: its evaluators can record strengths and weaknesses instead of numbers.

**Ranking:** Hiring's certificate and a layoff's order each keep the facts used, the date they were true, the rank and any exception. The agency's own rule works out the rank. Civil service eligible lists would be the third case, and they aren't designed yet. Look at it again then.

### Smaller ones

- **Who it applies to:** keep [Workforce Audience](performance.md#workforce-audience-moved-from-learnings-design) where it is. No other area picked groups of employees.
- **Review again each year:** a next review date and an Action Item are enough when the answer is only "still fine". Add a record when the review decides something, as with a retention incentive.
- **Request with items:** if one request can cover several things and each can get its own answer, give it items from the start.
- **Report to a central body:** a date is enough if nothing comes back. If questions or errors come back, each one is a record with an owner and a due date.
- **Proposed action:** three areas have one, and the people and the privacy differ. Adverse Action stays in Workforce, Proposed Denial in Personnel Vetting and Enforcement Case in Regulatory. They follow the same steps: the notice, the evidence, the time to answer, and a different person deciding.

## A build order

**Four things guided the order:**

1. Move tables before their solution's first release. Afterward, a move means new tables and moved data.
2. Build first where the layer below exists.
3. Start small, with something that tests several shared records at once.
4. Keep the order already approved inside each area.

| Step | Build | What it needs first | Why here |
| --- | --- | --- | --- |
| 1 | **The shared layers:** Decision Appeal and Holiday in Core, Misconduct's other four disciplinary tables to the Workforce foundation, and the fix for temporary assignments | Nothing | Neither Misconduct nor the foundation has been released. *Changed December 30, 2026:* it also gets the [link from a user to their contact](core-review.md#two-things-are-needed-sooner). |
| 2 | **Fees and Debts, then Public Records** | Step 1. Records Management is built. *Changed December 30, 2026:* the [check against Court financials](time-and-travel.md#what-changes-in-fees-and-debts) is done, and adds a Payment. | It's small, every government has it, and it uses most of the shared records. *Changed December 30, 2026:* its second round needs Core's [Required Report](table-review.md#two-tables-for-core), unless another module built it first. |
| 3 | **Positions, Hiring and Personnel Vetting,** first rounds | The Workforce foundation, which is built, and its Vetting Request | They hand work to each other. Personnel Security has no roles today, so its roles come first. *Added December 30, 2026:* the [columns](positions-hiring-vetting-columns.md) are approved. |
| 4 | **Oversight foundation, Audits, then Ethics** | Core's Recusal, for Ethics. *Changed December 30, 2026:* also Core's [Corrective Action](internal-controls.md#core-one-record-for-fixing-what-was-found). | Investigations is built and supplies eight of the foundation's 11 tables. *Changed December 30, 2026:* it's 10, without Time Charge. Core needs [Time Entry and Time Code](time-and-travel.md#core-hours-worked) first. *Changed December 30, 2026:* [Emergency](core-review.md#two-things-are-needed-sooner) gets built here too, with Time Code. *Added December 30, 2026:* the [columns](oversight-audits-ethics-columns.md) are approved. The foundation has 12 tables, and Ethics has eight in its first round. *Added December 31, 2026:* Core's [Corrective Action Check](internal-controls-columns.md#corrective-action-check) gets built with Corrective Action. |
| 5 | **Financial foundation, Contract Administration, Acquisition, Grants, Budget** | Core's fund, classification and funding confirmation. *Changed December 29, 2026:* also Core's [Review Request](correspondence-and-legal-matters.md#core-one-table-for-asking-another-office), for Acquisition. | A new foundation, but Financial Management has much of it. *Changed December 30, 2026:* also Core's [Disbursement](money-in-and-out.md#core-money-going-out). Grants Received and Interagency Agreements follow Grants. The foundation has [11 tables](table-review.md#two-tables-for-core), and Core's Signing Authority gets built here. *Added December 30, 2026:* the columns are approved, for the [foundation, Contracts and Acquisition](financial-columns.md) and for [Grants and Budget](grants-and-budget-columns.md). The library's changes are written to match, and published. *Added January 1, 2027:* the [columns for Grants Received, Interagency Agreements and disaster help](money-in-and-out-columns.md) are written and wait for review. |
| 6 | **Regulatory foundation, Permits, Inspections, Licensing** | Fees and Debts. *Changed December 29, 2026:* the first two rounds of [Boards and Commissions](boards-and-commissions.md) come before Licensing. | A new foundation, and nothing to start from. *Changed December 30, 2026:* the foundation has 15 tables. It needs Core's [Site and Financial Assurance](places-and-public-comment.md#shared-records), and Notice and Comment before Permits' second round. Planning and Zoning follows Permits. Rulemaking can come any time after Notice and Comment. Boards needs that feature too, for speakers and meeting notices. *Added December 30, 2026:* the [columns](regulatory-columns.md) are approved, and the foundation has 19 tables. *Added December 31, 2026:* the [columns for Notice and Comment, Rulemaking, and Planning and Zoning](notice-rulemaking-zoning-columns.md) are approved. *Added January 1, 2027:* the [columns for Boards and Commissions](boards-and-commissions-columns.md) are approved. |
| 7 | **The rest of Workforce:** Personnel, Learning, Performance, Separations, Retirement, Labor Relations | The other Workforce foundation tables. *Changed December 29, 2026:* also Core's [Item Held](agency-property.md#how-the-clearance-list-learns-what-someone-holds), for Separations. | Mostly improvements to modules that exist, then new ones. *Added December 30, 2026:* the columns are written in two parts and approved: [the foundation, Personnel and Learning](personnel-and-learning-columns.md) and [the four new modules](performance-separations-retirement-labor-columns.md). *Added December 31, 2026:* the [columns for Time and Attendance, and Travel and Expenses](time-and-travel-columns.md) are approved. |
| 8 | **Public Contact, Contact Center, Public Benefits, Civil Rights** | Fees and Debts, and Core's Quality Review for Contact Center | Public Benefits is the largest module, and has the most to learn from the others. *Added December 31, 2026:* the [columns](public-services-columns.md) are written and approved. |
| 9 | **Correspondence and Tasking, then Legal Matters** | Review Request, and a Hold Notice in Records Management | *Changed December 29, 2026:* added with their [design](correspondence-and-legal-matters.md). Correspondence is small and tests Review Request the hardest. *Added December 31, 2026:* the [columns](correspondence-and-legal-columns.md) are approved. |
| 10 | **Property foundation, with Asset Management, Facilities Maintenance and Fleet** | Core's fund, and Fees and Debts | *Changed December 29, 2026:* added with its [design](agency-property.md). All three modules work on the same asset, so its columns need all three designs. *Changed December 30, 2026:* [Facilities maintenance and Fleet](facilities-maintenance-and-fleet.md) are designed, so this step has three parts: the asset tables with Asset Management, the work order tables with Facilities Maintenance, then Fleet. *Changed December 30, 2026:* [Real Property and Capital Projects](places-and-public-comment.md#real-property) follow. The foundation has 13 tables. *Changed December 30, 2026:* Core's [Initiative Estimate](projects-and-benefits.md#core-one-table-for-estimates) gets built with Capital Projects. *Added December 31, 2026:* the columns are written in two parts and approved: [the foundation and Asset Management](property-columns.md), and [Facilities Maintenance and Fleet](facilities-and-fleet-columns.md). *Added December 31, 2026:* the [columns for Real Property and Capital Projects](real-property-and-capital-projects-columns.md) are approved. |
| 11 | **Emergency Management** | Core's [Emergency](emergency-management.md#core-one-new-table), built with its first round | *Changed December 29, 2026:* added with its [design](emergency-management.md). The first round needs only Core, so it could go earlier. The response round needs a real test before anyone relies on it. *Changed December 30, 2026:* [Disaster Recovery](money-in-and-out.md#the-disaster-recovery-module) follows its first round, and needs the Financial foundation. *Changed December 30, 2026:* its Emergency record now comes in step 4. *Added December 31, 2026:* the [columns](emergency-and-recovery-columns.md) for both modules are approved. |
| 12 | **Internal Controls** | Core's Corrective Action and [Risk Acceptance](system-authorization.md#core-move-risk-acceptance-there), and the Oversight foundation | *Changed December 30, 2026:* added with its [design](internal-controls.md). The first round answers audits and could follow step 4. Its third round brings [Staff Question](staff-without-a-license.md#one-shared-table-staff-question) to Process Automation, unless another module needs it first. *Added December 31, 2026:* the [columns](internal-controls-columns.md) are approved. |
| 13 | **Technology foundation and System Authorization** | Core's Corrective Action and Risk Acceptance | *Changed December 30, 2026:* added with its [design](system-authorization.md). The first round could follow step 4. *Added December 31, 2026:* the [columns](system-authorization-columns.md) are approved. |
| 14 | **Strategic Planning** | Core's [Goal](strategic-planning.md#core-one-new-table) | *Changed December 30, 2026:* added with its [design](strategic-planning.md). Goal gets built before Performance and Internal Controls. The module's first round could go any time after that. *Added December 31, 2026:* the [columns](strategic-planning-columns.md) are approved. |
| 15 | **Policy and Directives** | Core's Review Request and Risk Acceptance | *Changed December 30, 2026:* added with its [design](policy-and-directives.md). Nothing waits for it, so it comes late. *Added December 31, 2026:* the [columns](policy-and-directives-columns.md) are approved. |
| 16 | **Workplace Safety** | Core's [Safety Incident](workplace-safety.md#core-one-record-for-what-happened) and Corrective Action | *Changed December 30, 2026:* added with its [design](workplace-safety.md). Safety Incident gets built before Legal Matters and Fleet. The module can come any time after that. *Added December 31, 2026:* the [columns](workplace-safety-columns.md) are approved. |
| 17 | **IT services** | The Technology foundation, with its [System Change](it-services.md#the-technology-foundation-gains-one-table), and Core's Item Held and Review Request | *Changed December 30, 2026:* added with its [design](it-services.md). It reworks IT Service Management in three rounds. *Added December 31, 2026:* the [columns](it-services-columns.md) are approved. |
| 18 | **Human Services foundation and Service Coordination,** then Adult Protective Services, Employment Services and Housing | Public Benefits, and Core's wider [Privacy Consent](human-services.md#privacy) | *Changed December 30, 2026:* added with its [design](human-services.md). Test how to keep programs apart before any of these holds a real person's record. *Added December 31, 2026:* the columns for the [foundation and Service Coordination](human-services-columns.md) and the [other three modules](protective-employment-housing-columns.md) are approved. |
| 19 | **Projects and Portfolios** | Core's Initiative Estimate and Time Entry | *Changed December 30, 2026:* added with its [design](projects-and-benefits.md#projects-and-portfolios). It reworks Project Tracking in three rounds, with oversight first. *Added December 31, 2026:* the [columns](projects-columns.md) are approved. |
| 20 | **Benefits Enrollment** | The Workforce foundation, Fees and Debts, and a portal | *Changed December 30, 2026:* added with its [design](projects-and-benefits.md#benefits-enrollment). It reworks HR Benefits in two rounds. Ask an agency whether it would enroll people here first. *Added December 31, 2026:* the [columns](benefits-enrollment-columns.md) are approved. |

**Public Records tests the most for its size.** Its first round has nine tables, and Fees and Debts has [seven](fees-and-debts-columns.md). Together they use Decision Appeal, fees, working days, a clock that stops, records searches, public release and retention.

**What changes from the [earlier order](domain-alignment.md#6-order-of-work):** it put Oversight and then Financial next, with Public Records after them. Oversight can wait, because there are no installs to protect when Investigations' tables move. If audits matter more to you than public records, steps 2 and 4 can swap.

**Positions needs one thing from step 5.** Its requests use Core's Funding Confirmation, so that record and the fund it points to get built in step 3.

**Build each foundation table when its first module needs it.** The Regulatory foundation was already split this way.

### For each domain, the library goes first

1. Make the domain's approved changes in the library, and test its model.
2. Bring the columns to the maintainer for review.
3. Build the module's round, with its roles and sample data.
4. Update the crosswalk, so both sides show where they still differ.

That way each module is built from a page that already says the right thing, and neither project gets far ahead.

### Releases

**Step 1 is a good point to release.** Core, Records Management, the Adjudication and Workforce foundations and the modules on them have waited a while. [The handoff](../handoff.md#not-tested-yet) lists the screens nobody has looked at yet, and those come first.

## A correction to the Regulatory design

Its foundation has 18 tables, and one of them is Regulatory Appeal. Core's Decision Appeal replaces it, as [approved](public-services.md#decision-appeal). That leaves 17, with 14 for Permits and three more for Inspections. I missed this when I recorded the Public services decisions, and the [Regulatory page](regulatory.md#the-regulatory-foundation) now says so.

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put a table in Core or a Shared feature only when three domains need the same fields and something gains from having the rows together.** *Approved.* Otherwise it's a rule for the design. Foundations keep their own test.
2. **Make standard task lists with Process Automation,** and drop the planned Closeout Item. *Approved.*
3. **Keep a table in the module for things to prove,** with the same columns each time. *Approved.*
4. **Add Holiday to Core,** and one choice for calendar or working days. *Approved,* after a look at Dataverse's own holiday schedules.
5. **Use two shapes for a deadline that moves.** *Approved.*
6. **Choose access for each shared table,** and never cascade from a module's lookup to a lower layer. *Approved.*
7. **Try a flow first for access to Decision Appeal,** in Misconduct. *Approved.*
8. **Leave votes to the Boards domain.** *Approved.* Until then, record the body and its result.
9. **Keep scoring, ranking and the smaller patterns as rules.** *Approved.*
10. **Follow the build order above,** starting with the shared layers and then Public Records. *Approved.*
11. **Change the library first for each domain,** right before its module is built. *Approved.*

The approval covers the order. Building still waits for the maintainer to say so.

## What hasn't been checked

- **Nothing here was tried in Dataverse.** The limit on cascading comes from Microsoft's documentation and our own [notes](../dataverse-notes.md).
- **Whether one flow can count working days for every module.** Microsoft's page on [child flows](https://learn.microsoft.com/en-us/power-automate/create-child-flows) shows both flows in one solution. It needs a test across solutions, or each module's flow does its own counting.
- **How long each step would take.** I haven't estimated it.
- **The domains still to be designed.** Administration, Property and Emergency management could add a case to any pattern here. Boards almost certainly will.
