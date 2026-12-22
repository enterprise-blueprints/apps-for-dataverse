# Design conventions

[Backlog](backlog.md)

These conventions apply to every module. A module's own `DESIGN.md`, next to its `BUILD.md` and `CHANGELOG.md`, holds notes for implementors that apply only to that module. A module has one only where its design needs explaining.

## People are contacts

Every person is a Contact, whatever their role: staff, investigators, complainants, applicants, subjects or witnesses. There's one exception, for app users recording their own actions, [described below](#the-exception-users-acting-in-the-app). Modules don't add role-specific person tables, such as an Agent, Complainant or Employee table. Separate tables for each role would add dozens of tables across the modules, and the same person would end up in several of them.

- **A person's role in a record** goes on the lookup's name, such as Lead Investigator, Subject Person or Reporter Person.
- **Data that belongs to a person's part in a case or process** goes on a relationship record, such as Investigation Party, which records one person's role in one investigation.
- **Protections for sensitive people**, such as a complainant's identity, come from Dataverse security, not from splitting tables. Column-level security on a lookup limits who can see which contact it points to.

### The exception: users acting in the app

A lookup that records **which app user performed an action**, such as Approved By, Prepared By or Recorded By, points to the User table instead. These people are signed in and doing the work themselves, so the lookup names the account that took the action. The test is whether the person acts in the app or is someone the record is about. A person the record is about, or a staff member assigned to a role, stays a contact.

Each module's `DESIGN.md` lists its user lookups, so implementors know which ones are deliberate.

When a library domain describes a person entity, its crosswalk maps it to Contact and records where any role-specific fields went.
