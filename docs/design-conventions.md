# Design conventions

[Backlog](backlog.md)

These conventions apply to every module. A module's own `DESIGN.md`, next to its `BUILD.md` and `CHANGELOG.md`, holds notes for implementors that apply only to that module. A module has one only where its design needs explaining.

## Small modules, in layers

Modules are kept small, so an agency can compose a larger solution from only the pieces it needs. A library domain usually gets a module of its own rather than sharing one with other domains.

Modules sit in layers, and a module may depend only on the layers below it:

| Layer | Holds | May depend on |
| --- | --- | --- |
| Core | Reference data and records every module uses, such as people, organization units, locations and fiscal periods | Nothing in this repository |
| Shared | Platform solutions and records several domain modules need, such as Process Automation | Core |
| Domain modules | One domain's records and apps | Core and Shared |

**No domain module depends on another domain module.** That covers solution dependencies, lookups, forms, views and sample data. When two domain modules need the same record, it moves down to Shared or Core, and a lookup that would point sideways or upward is dropped. Dataverse can't install a solution until its dependencies are installed, so this keeps every module installable on top of Core and Shared alone.

## People are contacts

Every person is a Contact, whatever their role: staff, investigators, complainants, applicants, subjects or witnesses. There's one exception, for app users recording their own actions, [described below](#the-exception-users-acting-in-the-app). Modules don't add role-specific person tables, such as an Agent, Complainant or Employee table. Separate tables for each role would add dozens of tables across the modules, and the same person would end up in several of them.

- **A person's role in a record** goes on the lookup's name, such as Lead Investigator, Subject Person or Reporter Person.
- **Data that belongs to a person's part in a case or process** goes on a relationship record, such as Investigation Party, which records one person's role in one investigation.
- **Protections for sensitive people**, such as a complainant's identity, come from Dataverse security, not from splitting tables. Column-level security on a lookup limits who can see which contact it points to.

### The exception: users acting in the app

A lookup that records **which app user performed an action**, such as Approved By, Prepared By or Recorded By, points to the User table instead. These people are signed in and doing the work themselves, so the lookup names the account that took the action. The test is whether the person acts in the app or is someone the record is about. A person the record is about, or a staff member assigned to a role, stays a contact.

Each module's `DESIGN.md` lists its user lookups, so implementors know which ones are deliberate.

When a library domain describes a person entity, its crosswalk maps it to Contact and records where any role-specific fields went.
