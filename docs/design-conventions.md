# Design conventions

[Backlog](backlog.md) · [Building and changing modules](building.md) · [Versions and releases](releasing.md)

These conventions apply to every module. A module's own `DESIGN.md`, next to its `BUILD.md` and `CHANGELOG.md`, holds notes for implementors that apply only to that module. A module has one only where its design needs explaining.

## Small modules, in layers

Modules are kept small, so an agency can compose a larger solution from only the pieces it needs. A library domain usually gets a module of its own rather than sharing one with other domains.

Modules sit in layers, and a module may depend only on the layers below it:

| Layer | Holds | May depend on |
| --- | --- | --- |
| Core | The main Core solution holds reference data and records every module uses, such as people, organization units, locations and fiscal periods. Area solutions beside it, such as Core Workforce and Core Financial, hold records that several domain modules in one business area share. | Main Core: nothing in this repository. An area solution: main Core only. |
| Shared | Cross-functional features any module can use, such as process automation, knowledge management and document management. Shared modules don't hold domain records, and they don't depend on each other. | Core |
| Domain modules | One domain's records and apps | Core and Shared |

**No domain module depends on another domain module.** That covers solution dependencies, lookups, forms, views and sample data. A lookup that would point sideways or upward is dropped.

### Records shared within a business area

When several domain modules in one business area need the same record, it goes in that area's Core solution. For example, Position belongs in Core Workforce, because Hiring, Positions and Personnel all work with positions. Contract belongs in Core Financial, because Acquisition awards contracts and Contract Administration manages them. Area solutions don't depend on each other, and the main Core doesn't depend on them. An installation includes only the area solutions its domain modules need.

Area solutions are developed in the Core environment, next to the main Core. They sit below Shared, so their tables can't point to Shared features. A Shared feature can still point to them, and a domain module can add a column to an area table when it needs one.

A separate foundation layer, with its own environment between Shared and the domain modules, would let these records use Shared features too. It's left for later, because each layer needs its own development environment. If one is added, the area solutions move up to it whole, which is far easier than moving tables between solutions.

Because the main Core and its area solutions are developed unmanaged in one environment, the main Core can pick up a reference to an area table without warning. Check each solution's dependencies after exporting it.

### Choices

Before adding a choice, look for one in Core that fits, and use it when its values say what the column needs, even if its name is more general. For example, a decision that can be pending, accepted or rejected uses Core's `appbase_itemacceptancestatus`. When nothing in Core fits, a module-specific choice is fine.

Global choices follow the same layering as tables. A choice that more than one area or domain module uses goes in the main Core, which everything can depend on. A choice that only one area solution or one domain module uses lives in that solution. When unsure, put it in the main Core: a choice there never creates a dependency problem, and choices cost almost nothing to carry.

Before moving a choice out of the main Core, check that no other solution uses it. A choice in an area solution or a domain module must never be used by a column in another solution of the same layer or a lower one.

### Column types

- **Names:** schema names use the `appbase_` prefix followed by PascalCase words, such as `appbase_ReferredToAccount`; logical names are the same in lower case. Display names are the schema name's words, each capitalized: "Referred To Account". Tables in a domain module start with the module's subject, such as `appbase_InvestigationReferral`, and every table's primary column is `appbase_Name`.
- **Dates:** use date only, unless the exact time could matter, such as when something was received. End the name with Date for a date-only column, such as `appbase_ResponseDueDate`, and with DateTime for one that keeps the time, such as `appbase_IntakeDateTime`.
- **Long text:** use Description for what the record is, and Details for the narrative or working notes about it. When a long text column has one purpose, name it for that purpose, such as `appbase_DisclosureReason` or `appbase_DecisionRationale`. Long text is plain text with a 4,000-character limit, unless it's narrative people read and format, such as a summary or a section of a report, which uses rich text.
- **Lookups to people:** name them for the role, such as Received By or Approved By. When a role can be a person or an organization, use a pair ending in Person and Account, such as Disclosed To Person and Disclosed To Account.
- **Yes or no:** use the global choice `appbase_yesno` rather than a true/false column. Use a more specific choice only when it says something Yes and No can't.

### Installation

Versions, changelogs and releases follow [Versions and releases](releasing.md).


Each solution stays small, and installation stays one step: a package built with `pac package` bundles a domain module with everything below it that it needs, such as the main Core, the area solutions it uses and any Shared features, and imports them in order. Dataverse also refuses to import a solution whose dependencies are missing and names them, so a wrong order fails loudly. Dataverse can't install a solution until its dependencies are installed, so this keeps every module installable on top of Core and Shared alone.

## People are contacts

Every person is a Contact, whatever their role: staff, investigators, complainants, applicants, subjects or witnesses. There's one exception, for app users recording their own actions, [described below](#the-exception-users-acting-in-the-app). Modules don't add role-specific person tables, such as an Agent, Complainant or Employee table. Separate tables for each role would add dozens of tables across the modules, and the same person would end up in several of them.

- **A person's role in a record** goes on the lookup's name, such as Lead Investigator, Subject Person or Reporter Person.
- **Data that belongs to a person's part in a case or process** goes on a relationship record, such as Investigation Party, which records one person's role in one investigation.
- **Protections for sensitive people**, such as a complainant's identity, come from Dataverse security, not from splitting tables. Column-level security on a lookup limits who can see which contact it points to.

### The exception: users acting in the app

A lookup that records **which app user performed an action**, such as Approved By, Prepared By or Recorded By, points to the User table instead. These people are signed in and doing the work themselves, so the lookup names the account that took the action. The test is whether the person acts in the app or is someone the record is about. A person the record is about stays a contact.

The same goes for **staff who do the work in the app**, such as an agent assigned to a case or declaring a conflict on it. They sign in and need access to the record, and a user lookup lets an automation give it to them, such as adding the assigned agent to the case's access team. A staff member named in a role who may not use the app, such as the counsel who reviewed a subpoena, stays a contact.

Each module's `DESIGN.md` lists its user lookups, so implementors know which ones are deliberate.

When a library domain describes a person entity, its crosswalk maps it to Contact and records where any role-specific fields went.

## Security roles

Each module ships security roles for the jobs its app serves. They're a starting point: an agency can copy one and change it to fit how its people work. [Building and changing modules](building.md#security-roles-and-access) explains how to make them.

- **Names:** `<Module> - <Job>`, such as "Investigations - Special Agent". Core's roles start with "Core -".
- **Each solution ships its own roles,** with privileges only on its own tables. No solution changes another solution's role, because the change would take over that role's layer when it's installed.
- **Roles add up.** A user holds Dataverse's Basic User, then Core - User, then one or more module roles. Dataverse grants the widest access any of them gives, so a module role doesn't repeat what Core - User already grants.
- **Staff work at User depth.** A role for the people doing the work lets them create records and work on the ones they own. They see more through sharing and access teams, not through a wider depth.
- **Supervisors work at Business Unit depth,** and hold Delete, Assign and Share. No role gives Organization depth on case or work records. Contacts and accounts are the exception, because they're the agency's shared directory of people and organizations.
- **Reference tables are read across the organization.** Every role that uses one gets Read and Append To at Organization depth. Only a manager role changes them: Core - Reference Data Manager for Core's, and the module's lead role for the module's.
- **Sensitive records stay out of the broad roles.** Only the role whose job is to handle them reads them across the business unit. Everyone else sees one through its access team.
- **A case shares its records.** When people need everything under one record, such as the agents on an investigation, that record gets an access team, and its relationships to the records under it cascade Share, Unshare and Reparent. Adding someone to the team shares the whole case, including records added to it later.
- **Each module's app is mapped to its roles,** so it shows only to people who hold one, and to administrators.
- **Activity tables have no privileges of their own.** They use Dataverse's shared Activity privileges, which Basic User already grants.

Each module's `DESIGN.md` lists its roles and what each one is for.

Core ships two roles:

| Role | For |
| --- | --- |
| Core - User | Everyone who uses a module app. Reads Core's reference data, creates and updates contacts and accounts, and works on their own after action reports, analyses, discussion items, documents, decisions, impacts and risks. It grants nothing on personal information, privacy consents or credential assignments. |
| Core - Reference Data Manager | Keeps Core's reference data, such as organization units, locations, programs, legal authorities, agreements, and pay and grade tables. |
