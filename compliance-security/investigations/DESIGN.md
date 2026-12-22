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

These lookups point to users on purpose, because they record the app user who performed the action ([the convention's exception](../../docs/design-conventions.md#the-exception-users-acting-in-the-app)):

| Table | User lookups |
| --- | --- |
| Investigation Report | Approved By, Prepared By |
| Investigation Outcome | Approved By, Prepared By |
| Evidence Custody Record | Recorded By |
| Investigation Recovery Record | Recorded By |

Other lookups that sound like actions point to contacts. Some fit the convention, because the person may not use the app, like the agency manager who gives Response By on a recommendation. Others look like staff acting in the app and may belong with the exception. Which is which is still open:

| Table | Contact lookups that name who acted |
| --- | --- |
| Investigation Intake | Received By, Screened By |
| Investigation Plan | Approved By, Prepared By |
| Investigation Finding | Determined By |
| Investigation Recommendation | Recommended By, Response By |
| Investigation Referral | Referred By |
| Investigation Corrective Action | Verified By |

## Protecting complainants

*Proposed, not built yet.* Investigation Intake currently stores the reporter's name and contact details as text, so anyone who can read an intake can see who made the complaint. The proposed design:

1. Drop the Reporter Name and Reporter Contact text fields, and keep only the Reporter Person lookup.
2. Put column-level security on Reporter Person, so only a defined group can see which contact made the complaint.
3. Add an Identity disclosure record that logs each time the identity is shared, with the reason and who approved it.

Who belongs to the group that can read the reporter is still to be decided. See [decision 2 in the crosswalk](../../docs/crosswalks/investigations.md#decisions-this-crosswalk-raises).
