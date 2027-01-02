# Design conventions

[Backlog](backlog.md) · [Building and changing modules](building.md) · [Versions and releases](releasing.md)

These conventions apply to every module. A module's own `DESIGN.md`, next to its `BUILD.md` and `CHANGELOG.md`, holds notes for implementors that apply only to that module. A module has one only where its design needs explaining.

## Small modules, in layers

Modules are kept small, so an agency can compose a larger solution from only the pieces it needs. A library domain usually gets a module of its own rather than sharing one with other domains.

Modules sit in four layers, and a module may depend only on the layers below it:

| Layer | Holds | May depend on |
| --- | --- | --- |
| Core | Reference data and records every module uses, such as people, organization units, locations and fiscal periods. | Nothing in this repository |
| Features | Shared features: cross-functional features any module can use, such as process automation, knowledge management and document management. Shared features don't hold domain records, and they don't depend on each other. | Core |
| Foundation | Records that several domain modules in one business area share, such as the case, parties, filings and hearings that appeals and courts both use. Foundation solutions don't depend on each other. | Core and Features |
| Domains | Domain modules: one domain's records and apps | Core, Features and Foundation |

**No domain module depends on another domain module.** That covers solution dependencies, lookups, forms, views and sample data. A lookup that would point sideways or upward is dropped.

Each layer has a folder and a development environment of its own: `core/` in APP BASE - CORE, `features/` in APP BASE - FEATURES, `foundation/` in APP BASE - FOUNDATION, and the domain modules, grouped by business area, in APP BASE - DOMAINS. The business areas follow the library's topics: `adjudication/`, `oversight/`, `public-services/`, `workforce/` and `financial/`. Modules that match no library domain yet are in `administrative/` and `operations/`. Each layer's solutions are unmanaged in its environment, and everything below them is installed managed. See [Building and changing modules](building.md#before-you-start).

### Foundation solutions

When several domain modules in one business area need the same record, it goes in that area's foundation solution, in `foundation/<area>`. For example, the case records belong in the Adjudication foundation, because Appeals and Court Case Management both work with cases. Position belongs in the Workforce foundation, because Hiring, Positions and Personnel all work with positions, and Contract belongs in the Financial foundation, because Acquisition awards contracts and Contract Administration manages them. An installation includes only the foundation solutions its domain modules need.

Each business area has at most one foundation, named for the area. The [domain alignment](proposals/domain-alignment.md#2-foundations-one-per-business-area-that-needs-one) settled what each one holds:

| Foundation | Area | Holds |
| --- | --- | --- |
| Adjudication (built) | `adjudication/` | The case and everything a forum shares: parties, filings, the docket, calendar, hearings, motions, orders and decisions. |
| Workforce (built) | `workforce/` | Position and the personnel action, which seven HR domains lead into. |
| Oversight | `oversight/` | The Oversight File, one for each investigation or audit, and what they share: recommendations, recoveries, records requests, interference, serious problem reports, the office's report, peer reviews, time and referrals. |
| Financial | `financial/` | Contract, purchase request, allotment, financial posting, eligibility check and signing authority. The funding source and financial classification go in Core. |
| Property | A new area | Assets and who has them, and work orders with their plans, requests, deferrals, costs and meter readings, for Asset Management, Facilities Maintenance and Fleet. [Its first two tables](proposals/agency-property.md#a-property-foundation) and [the other ten](proposals/facilities-maintenance-and-fleet.md#the-property-foundation-grows) are approved. |
| Technology | A new area | Systems, their components and technologies, and where they're hosted, for System Authorization and IT services. [Seven tables](proposals/system-authorization.md#a-technology-foundation) come from IT Service Management, and [System Change](proposals/it-services.md#the-technology-foundation-gains-one-table) is new. All eight are approved. |
| Human Services | `human-services/` | One person's case in one program, with its assessment, plan, services, referrals, contacts and waiting list. [Eleven tables](proposals/human-services.md#the-human-services-foundation) are approved. |

A domain module in another area may depend on a foundation when it needs that area's records, as Budget does on the Workforce foundation for positions.

A foundation solution can point to Shared features, but each one it depends on becomes required for every domain module above it. Keep those dependencies few and deliberate. A domain module can add a column to a foundation table when it needs one.

### Handoffs between domains

The library records where one domain's process leads into another's, such as Hiring's selection leading into Personnel's personnel action. Since domain modules never depend on each other, a handoff follows two rules:

1. **The receiving module watches a shared record, and the sending module never writes the receiver's tables.** Hiring creates a personnel action in the Workforce foundation. Personnel works the action, and Learning assigns new-hire training when the action is an appointment. Neither needs to know the other is installed. Where no shared record fits, as when Investigations refers a matter to Misconduct, the handoff is a referral by flow or message that carries the other side's reference number.
2. **A shared record points at a domain's case through a lookup the domain module adds.** A records search lives in a Shared feature, and Investigations adds an Investigation lookup to it. The same goes for Core tables, as modules already do with Contact. When the case's name is sensitive, secure the lookup with `secure=True` and give the module a "<Module> - Case Links" field security profile, because a lookup shows a record's name even to people who can't open it. [EEO](../workforce/eeo/DESIGN.md#hidden-links-to-cases) and Misconduct do this. The lookup must not cascade sharing, because a table allows only one relationship that does, and a second module that needed one couldn't be installed.

### Shared patterns

The library's shared patterns are records nearly every domain uses. Each has one home below the domains, so no domain module carries its own copy:

| Pattern | Home |
| --- | --- |
| Staff tasks | Core's Action Item |
| Letters | Dataverse's Letter and Email activities, with Core's Content Template |
| Conflicts of interest, quality review (samples of finished work only) | Core |
| The appeal of a decision, whoever decides it | Core's [Decision Appeal](proposals/public-services.md#decision-appeal) |
| Fixing what a review, audit, test or exercise found in this agency | Core's [Corrective Action](proposals/internal-controls.md#core-one-record-for-fixing-what-was-found). What an outside party has to fix stays in the module. |
| A result the agency wants, that work, risks or ratings point to | Core's [Strategic Goal](proposals/strategic-planning.md#core-one-new-table) |
| Citing a law, or one of the agency's own policies | Core's [Legal Authority](proposals/policy-and-directives.md#core-one-list-of-rules-to-cite). A text box holds only the section. |
| Who can sign or approve what, up to how much | Core's [Signing Authority](proposals/table-review.md#two-tables-for-core) |
| A report the agency owes someone, and when | Core's [Required Report](proposals/table-review.md#two-tables-for-core) |
| An event in which a person or property was harmed, or nearly was | Core's [Safety Incident](proposals/workplace-safety.md#core-one-record-for-what-happened) |
| What one claim or one piece of damage cost the agency | Core's [Agency Loss](proposals/risk-and-insurance.md#core-one-record-for-what-it-cost). Whoever handles the claim writes the amounts. |
| Who has a place, and when | Core's [Place Booking](proposals/recreation.md#core-one-record-for-who-has-a-place-and-when). Vehicles stay in Fleet. |
| A short question for staff who have no license | Process Automation's [Staff Question](proposals/staff-without-a-license.md#one-shared-table-staff-question). Their own reports come in through a form. |
| Accepting a risk, or an exception to a rule or policy, until a set date | Core's [Risk Acceptance](proposals/system-authorization.md#core-move-risk-acceptance-there) |
| AI assistance (the suggestion) | None for now. Microsoft Agent 365 governs the agents; see the [proposal](proposals/records-management-and-ai-assistance.md). |
| Records retention, records searches and holds, public release | Records Management, a Shared feature |
| Public contact | Public Contact, a Shared feature, moved down from Contact Center |
| Fees and waivers, debts owed to the agency | Fees and Debts, a Shared feature |
| Caseload | Views and dashboards in each module. Totals and trends go in [Power BI reports](proposals/first-reports.md), which hold no names. |

Each module that uses a shared table adds its own lookup to it, so it can hide a sensitive case's name. A shared table that people read across modules also has a Source Module text column, [as approved](proposals/table-review.md#how-a-shared-record-says-what-its-about).

These are built when their first domain needs them. [Records Management](../features/records-management/DESIGN.md) is built, and Investigations, the Adjudication foundation, EEO and Misconduct are connected to it. Core's Conflict Declaration is built, and Misconduct and EEO use it. The Adjudication foundation's and Investigations' own conflict declarations stay until they merge into it.

Put a new table in Core or a Shared feature only when three domains need the same fields and something gains from having the rows together. Otherwise each module keeps its own table. When these shapes come up, [follow the same design each time](proposals/patterns-and-build-order.md#the-open-patterns):

| Shape | Rule |
| --- | --- |
| A list of work to do | Action Items made from a Process Automation template |
| A list of things to prove | A table in the module: what's needed, whether it's required, when it came, who checked it, the result, and why it was waived |
| A deadline set by a rule | The number of days, calendar or working days, what starts the clock, and the dates the rule is in force |
| A deadline that moves once | Due Date is always the date that counts now. First Due Date keeps the original, locked. Add the reason and who allowed it, on the record. |
| A deadline that can move many times | A record for each move: Old Due Date, New Due Date, the reason and who allowed it. The main record still has Due Date and First Due Date. |
| A clock that stops several times | A record for each stop, with the due date worked out from them |
| Scoring against criteria | A record for each criterion, and each reviewer's own score with a reason. The combined result is worked out, never typed. |
| A decision by a group | The body, the date, the result and the reason, on the request. A board that votes in public gets a Formal Decision in Core, and its [votes stay in the Boards module](proposals/boards-and-commissions.md#core-one-new-table-and-a-wider-one). |
| Another office's review of a draft | A [Review Request](proposals/correspondence-and-legal-matters.md#core-one-table-for-asking-another-office) in Core: who's asked, by when, the version reviewed, and whether they agree |
| Something a person has to give back or have turned off | An [Item Held](proposals/agency-property.md#how-the-clearance-list-learns-what-someone-holds) in Core, written by the module that gave it to them |
| The disaster or emergency a cost belongs to | An [Emergency](proposals/emergency-management.md#core-one-new-table) in Core, with a lookup from each module's cost records |
| A request for several things | Items from the start, if each can get its own answer |
| Something an outside party has to do, such as a condition on a permit, a grant or a sentence | A table in the module: what's promised, by when or how often, the proof, who checked it, and what happened if it wasn't kept. Core's Corrective Action is only for what this agency has to fix. |
| A question and its answer | Question Text, Asked By, Asked Date, Due Date, Answer Text, Answered By and Answered Date, in the module's own table. Leave out what it doesn't need. |
| A review that repeats | A next review date and an Action Item. Add a record only when the review decides something. |

The Public Body, Review Request, Item Held, Emergency, Corrective Action, Risk Acceptance, Strategic Goal, Safety Incident, Agency Loss and Place Booking tables, the wider Formal Decision, and Staff Question and the other changes to Process Automation that these need are approved in principle and not built.

### New tables in Core

The [Core review](proposals/core-review.md) set these rules, approved December 30, 2026:

- **Choose who owns the table before creating it.** Dataverse can't change that later. The next section has the rule.
- **Name an approval the same way each time:** Approval Status, Approved By, Approval Date and Approval Notes. A decision about someone outside the agency uses Decision Status and Decision Date.
- **Give each role one lookup,** and use a lookup to Funding Source instead of text.
- **Keep the title plain.** A lookup shows a record's name even to someone who can't open it. [What a name shows](#what-a-name-shows) has the rule.

### Columns on a shared table

*Approved January 1, 2027,* after the [review of every column](proposals/column-review.md#who-builds-a-column-on-a-shared-table).

- **Build a column any module could use in the shared table's own solution.** If one module adds it, the others can't use it.
- **A module adds only its lookups, and columns that mean nothing outside it.** Start those with the module's subject, such as Legal Charged Amount on Time Entry.

### Who owns a record

*Approved December 30, 2026.* The [rule for who owns a record](proposals/ownership.md) has the reasons, and every table the agency owns.

- **The owner is whoever has to move the record forward today:** a person, or a team while the work waits for one. An administrator gets in through a role, and the person accountable gets a named column.
- **The owner never proves who did something.** An administrator can reassign closed records too. Add a column when someone will ask later, when a rule compares the person, or when they can differ from the owner.
- **The agency owns a list or rule** when everyone may read every row, nobody works on a row, a few people keep it and no row will ever be sensitive. If any of those is in doubt, choose user or team.
- **Something that lasts, such as an agreement or an asset,** belongs to the team that keeps it up to date. A part of something bigger belongs to whoever owns the parent.
- **When the app reassigns a request, it shares the request back** with the person who asked, to read only. If the request is also the case, that shares everything under it that their role can read. So do it only when the request is its own record, or the requester's role has no rights on the staff's tables. The [access test](proposals/access-test.md#what-a-requester-sees) tried both.
- **A rule compares named people,** never only the owner.
- **A flow that creates a record sets its owner.**

### Choices

Before adding a choice, look for one in Core that fits, and use it when its values say what the column needs, even if its name is more general. For example, a decision that can be pending, accepted or rejected uses Core's `appbase_itemacceptancestatus`. When nothing in Core fits, a module-specific choice is fine.

Global choices follow the same layering as tables. A choice that more than one foundation solution or domain module uses goes in Core, which everything can depend on. A choice that only one foundation solution or one domain module uses lives in that solution. When unsure, put it in Core: a choice there never creates a dependency problem, and choices cost almost nothing to carry.

Before moving a choice out of Core, check that no other solution uses it. A choice in a foundation solution or a domain module must never be used by a column in another solution of the same layer or a lower one.

**No two choices in the project share a name,** even in modules that may never be installed together, because Dataverse finds a global choice by its name. The column can keep the short name: a debt's Close Reason uses the choice Debt Close Reason. *Approved January 1, 2027,* with two small choices for Core: Yes No Not Sure and Yes No Not Checked.

### Column types

- **Names:** schema names use the `appbase_` prefix followed by PascalCase words, such as `appbase_ReferredToAccount`; logical names are the same in lower case. Display names are the schema name's words, each capitalized: "Referred To Account". Tables in a domain module start with the module's subject, such as `appbase_InvestigationReferral`, and every table's primary column is `appbase_Name`. No two tables in the project share a display name, even in modules that may never be installed together.
- **Dates:** use date only, unless the exact time could matter, such as when something was received. A date-only column uses Dataverse's Date Only behavior, which stores no time, so everyone sees the same date; `schema.date()` sets it. End the name with Date for a date-only column, such as `appbase_ResponseDueDate`, and with DateTime for one that keeps the time, such as `appbase_IntakeDateTime`. Its display name ends with Date Time.
- **Words to use every time:** *Approved January 1, 2027.* A date says what happened, and a reason names the act: Returned Date, but Return Reason. Use Decision Date and Decision Reason, never Decided Date. Use Sort Order for the order things show in. Spell Canceled with one L.
- **Long text:** use Description for what the record is, and Details for the narrative or working notes about it. When a long text column has one purpose, name it for that purpose, such as `appbase_DisclosureReason` or `appbase_DecisionRationale`. Long text is plain text with a 4,000-character limit, unless it's narrative people read and format, such as a summary or a section of a report, which uses rich text.
- **Lookups to people:** name them for the role, such as Received By or Approved By. When a role can be a person or an organization, use a pair ending in Person and Account, such as Disclosed To Person and Disclosed To Account. Save Person for a contact: a lookup to a user is Responsible User, not Responsible Person.
- **Yes or no:** use the global choice `appbase_yesno` rather than a true/false column. Use a more specific choice only when it says something Yes and No can't.

### What a name shows

*Approved January 1, 2027.* [What each table's name shows](proposals/name-columns.md) has the reasons, and the choice for every table.

- **Choose one of four:** a title someone types, a number, parts of other columns, or a person's name. When two fit, take the more private one.
- **A person's name needs an approved exception.** The page lists them.
- **Never show** an accusation, a health condition, a kind of leave, or why something was refused.
- **A number is the name column itself,** numbered by Dataverse and labeled for what it is, such as "Request Number". A sensitive case keeps a separate locked number, and a [rule copies it to the name](proposals/legal-matters-test.md#a-matters-name).
- **Parts need a rule, so use them only when something points to the table.** Otherwise it's a number. Use the parent's number when it has one, because a title can change. Build the name from [required columns](proposals/name-columns-test.md#names-made-of-parts), because an empty one leaves a gap. When a part can be empty, `rules.name_from()` in `.scripts/dataverse` leaves it out.
- **Every lookup view shows the columns that identify the row,** because a number alone says nothing.

### Rules and worked-out values

*Approved December 31, 2026,* after the [Legal Matters test](proposals/legal-matters-test.md).

- **A flow does the work, unless a wrong save can't be undone.** A flow runs after the save, so it can't stop one. For something like a payment, use a real-time workflow. It refuses the save.
- **Limit a rule on a shared table to its own module's rows.** A payment rule for settlements has to let a grant's payment through.
- **Never use a formula column to read a restricted record or a hidden column.** It shows the value to everyone who can open the row. A flow fills it in, and we choose who sees it.

### Installation

Versions, changelogs and releases follow [Versions and releases](releasing.md).


Each solution stays small, and installation stays one step: a package built with `pac package` bundles a domain module with everything below it that it needs, such as Core, any Shared features and the foundation solutions it uses, and imports them in order. Dataverse also refuses to import a solution whose dependencies are missing and names them, so a wrong order fails loudly. Dataverse can't install a solution until its dependencies are installed, so this keeps every module installable on top of the layers below it alone.

## People

*Changed December 30, 2026.* The [rule for people](proposals/people.md) has the reasons and more examples.

A person, their account and the part they play are three different things. For each lookup, ask in order:

1. **Does the app act on the account?** It gives access, assigns work, checks who signed in or records who clicked, as with Approved By or an assigned agent. Point to a **User**.
2. **Does the part have facts of its own, or can several people play it?** Use **a table for the part**, such as Investigation Party or Position Assignment. It points to the contact and never copies them. Add a User lookup when the part gives access.
3. **Anything else** points to a **Contact**, which works whether or not the person signs in.

- **A person's role in a record** goes on the lookup's name, such as Lead Agent, Subject Person or Reporter Person.
- **When both cases really happen, use two lookups** with only one filled in: Investigator for the user and Investigator Person for the contact.
- **Don't add a table for a kind of person,** such as Complainant or Employee, that only repeats their name and details. There would be dozens, with the same person in several.
- **Protect sensitive people with Dataverse security.** Column-level security on a lookup limits who can see which contact it points to.

Each module's `DESIGN.md` lists its user lookups, so implementors know which ones are deliberate. When a library domain describes a person entity, its crosswalk maps it to Contact and records where any role-specific fields went.

### Details typed on a form

Store what someone typed on the form's own record. The contact lookup is optional, and staff fill it in when they match the person. Make or match a contact only when the agency will deal with them again, they sign in to a portal, they have rights or duties in the case, or staff need to see everything about them in one place. A web form never changes a contact.

Use these names: First Name, Middle Name, Last Name, Name Suffix, Organization Name, Email, Phone, Address Line 1, Address Line 2, City, State Or Province, Postal Code and Country. Put the role in front when there's more than one person, such as Requester First Name. Ask only for what the form needs.

### Facts as they were

A lookup shows how things are now. When a decision, signature or notice relied on a fact, copy it onto the record as text at that moment, and lock it. Keep the lookup too. Use dated rows for who held a job or seat and when, and keep the document for exactly what someone was sent.

## Security roles

Each module ships security roles for the jobs its app serves. They're a starting point: an agency can copy one and change it to fit how its people work. [Building and changing modules](building.md#security-roles-and-access) explains how to make them.

- **Names:** `<Module> - <Job>`, such as "Investigations - Special Agent". Core's roles start with "Core -".
- **Each solution ships its own roles,** with privileges on its own tables, and on tables in the layers below when the job needs them. No solution changes another solution's role, because the change would take over that role's layer when it's installed.
- **Roles add up.** A user holds Dataverse's Basic User, then Core - User, then one or more module roles. Dataverse grants the widest access any of them gives, so a module role doesn't repeat what Core - User already grants.
- **Staff work at User depth.** A role for the people doing the work lets them create records and work on the ones they own. They see more through sharing and access teams, not through a wider depth.
- **Supervisors work at Business Unit depth,** and hold Delete, Assign and Share. No role gives Organization depth on case or work records. Contacts and accounts are the exception, because they're the agency's shared directory of people and organizations.
- **Reference tables are read across the organization.** Every role that uses one gets Read and Append To at Organization depth. Only a manager role changes them: Core - Reference Data Manager for Core's, and the module's lead role for the module's.
- **Sensitive records stay out of the broad roles.** Only the role whose job is to handle them reads them across the business unit. Everyone else sees one through its access team.
- **A case shares its records.** When people need everything under one record, such as the agents on an investigation, that record gets an access team, and its relationships to the records under it cascade Share, Unshare and Reparent. Adding someone to the team shares the whole case, including records added to it later. Giving someone the case doesn't: they can't open what's already in it until they're on the team. So a flow adds each new owner to the team and takes the last one off. A case that has records in another module, such as an appeal, uses a team we create, because an automatic team can't be shared with a second record.
- **Each module's app is mapped to its roles,** so it shows only to people who hold one, and to administrators.
- **Activity tables have no privileges of their own.** They use Dataverse's shared Activity privileges, which Basic User already grants.

Each module's `DESIGN.md` lists its roles and what each one is for.

Core ships two roles:

| Role | For |
| --- | --- |
| Core - User | Everyone who uses a module app. Reads Core's reference data, creates and updates contacts and accounts, and works on their own after action reports, analyses, discussion items, documents, decisions, decision appeals, impacts and risks. It grants nothing on personal information, privacy consents or credential assignments. |
| Core - Reference Data Manager | Keeps Core's reference data, such as organization units, locations, programs, legal authorities, agreements, holidays, and pay and grade tables. |
