# Design conventions

[Backlog](backlog.md)

These conventions apply to every module. A module's own `DESIGN.md`, next to its `BUILD.md` and `CHANGELOG.md`, holds notes for implementors that apply only to that module. A module has one only where its design needs explaining.

## People are contacts

Every person is a Contact, whatever their role: staff, investigators, complainants, applicants, subjects or witnesses. Modules don't add role-specific person tables, such as an Agent, Complainant or Employee table. Separate tables for each role would add dozens of tables across the modules, and the same person would end up in several of them.

- **A person's role in a record** goes on the lookup's name, such as Lead Investigator, Subject Person or Reporter Person.
- **Data that belongs to a person's part in a case or process** goes on a relationship record, such as Investigation Party, which records one person's role in one investigation.
- **Protections for sensitive people**, such as a complainant's identity, come from Dataverse security, not from splitting tables. Column-level security on a lookup limits who can see which contact it points to.

When a library domain describes a person entity, its crosswalk maps it to Contact and records where any role-specific fields went.
