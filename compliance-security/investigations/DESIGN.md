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

*Partly built in 1.3.0.0.* The complainant and identity disclosure tables exist; the intake still has its reporter fields, and no security role or access team template exists yet. Investigation Intake currently stores the reporter's name and contact details, so anyone who can read an intake can see who made the complaint. The design:

1. Remove the four reporter fields from the intake: Reporter Person, Reporter Contact, Reporter Name and Reporter Account. Keep Is Anonymous.
2. Add a complainant record that links the intake to the contact, with confidentiality requested and consent to disclose. The contact stays an ordinary contact; the link is what's secret.
3. Restrict the complainant record by record-level security. Hotline analysts read it through their security role. The agents on a case get it shared through the case's access team. Nobody else sees it, and a referral to the agency never carries it.
4. Add an Identity disclosure record that logs each time the identity is shared: the reason, the recipient, whether the complainant consented and who approved it.
5. Never record the complainant as an Investigation Party, because parties are visible to everyone who can read the case.

Column-level security was considered and set aside. It works by role across every record, so it can't limit the identity to the agents on one case. Table and column names come back for review before they're built.
