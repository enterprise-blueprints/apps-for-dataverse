# Investigations: design notes

[Design conventions](../../docs/design-conventions.md) · [Crosswalk with the library](../../docs/crosswalks/investigations.md) · [Library domain](https://enterprise-blueprints.github.io/#investigations)

Notes for anyone implementing or extending this module. The module serves the Enterprise Blueprints domain for Inspector General investigations.

## People

Following the project's [people convention](../../docs/design-conventions.md#people-are-contacts), every person lookup in this module points to Contact.

| Role | Where it's recorded |
| --- | --- |
| Staff on the case | Investigation: Lead Investigator. Intake: Received By, Screened By. Interview: Primary Interviewer. Finding: Determined By. |
| People in the case, such as subjects, witnesses and victims | Investigation Party, with its role in Investigative Party Role |
| The person who reported the complaint | Investigation Intake: Reporter Person |
| People in interviews | Investigation Interview Participant |
| Evidence custodians and witnesses | Evidence Item, Evidence Custody Record, Evidence Storage Location |

A few approval lookups point to users instead: Approved By and Prepared By on Investigation Report and Investigation Outcome, and Recorded By on Evidence Custody Record and Investigation Recovery Record. Whether these should become contacts is still open.

## Protecting complainants

*Proposed, not built yet.* Investigation Intake currently stores the reporter's name and contact details as text, so anyone who can read an intake can see who made the complaint. The proposed design:

1. Drop the Reporter Name and Reporter Contact text fields, and keep only the Reporter Person lookup.
2. Put column-level security on Reporter Person, so only a defined group can see which contact made the complaint.
3. Add an Identity disclosure record that logs each time the identity is shared, with the reason and who approved it.

Who belongs to the group that can read the reporter is still to be decided. See [decision 2 in the crosswalk](../../docs/crosswalks/investigations.md#decisions-this-crosswalk-raises).
