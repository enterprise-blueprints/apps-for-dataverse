# Investigations: design notes

[Design conventions](../../docs/design-conventions.md) · [Crosswalk with the library](../../docs/crosswalks/investigations.md) · [Library domain](https://enterprise-blueprints.github.io/#investigations)

Notes for anyone implementing or extending this module. The module serves the Enterprise Blueprints domain for Inspector General investigations.

## People

Following the project's [people convention](../../docs/design-conventions.md#people-are-contacts), every person lookup in this module points to Contact.

| Role | Where it's recorded |
| --- | --- |
| Staff on the case | Investigation: Lead Investigator. Intake: Received By, Screened By. Interview: Primary Interviewer. Finding: Determined By. |
| People in the case, such as subjects, witnesses and victims | Investigation Party, with its role in Investigative Party Role |
| The person who made the complaint | Investigation Complainant: Person (see [Protecting complainants](#protecting-complainants)). A reprisal complaint names its complainant record, not the contact. |
| People in interviews | Investigation Interview Participant |
| Evidence custodians and witnesses | Evidence Item, Evidence Custody Record, Evidence Storage Location |

These lookups point to users on purpose, because they record the app user who performed the action ([the convention's exception](../../docs/design-conventions.md#the-exception-users-acting-in-the-app)):

| Table | User lookups |
| --- | --- |
| Investigation Report | Approved By, Prepared By |
| Investigation Outcome | Approved By, Prepared By |
| Evidence Custody Record | Recorded By |
| Investigation Recovery Record | Recorded By |
| Investigation Identity Disclosure | Approved By |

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

*Built.* The tables, the access team template and the intake change are in 2.0.0.0, and the [security roles](#security-roles), including the hotline analyst's, are built for the next release. Before 2.0.0.0, Investigation Intake stored the reporter's name and contact details, so anyone who could read an intake could see who made the complaint. The design:

1. Remove the four reporter fields from the intake: Reporter Person, Reporter Contact, Reporter Name and Reporter Account. Keep Is Anonymous. *Done.*
2. Add a complainant record that links the intake to the contact, with confidentiality requested and consent to disclose. The contact stays an ordinary contact; the link is what's secret. *Done: Investigation Complainant.*
3. Restrict the complainant record by record-level security. Hotline analysts read it through their security role. The agents on a case get it shared through the case's access team. Nobody else sees it, and a referral to the agency never carries it. *Done.* The Hotline Analyst and Whistleblower Protection Coordinator roles read complainants across the business unit. Other roles reach a complainant only through its own access team: the Investigation Complainant Access template gives the team read, write and append to, and append to lets them log disclosures against it. Users are added through the Case Access subgrid on the complainant form. One gap remains:
   - The complainant's team is separate from the investigation's [Case Team](#who-sees-a-case). Nothing copies the agents on a case to its complainants' teams, so someone has to add them by hand. A flow or plug-in could keep them in step.
4. Add an Identity disclosure record that logs each time the identity is shared: the reason, the recipient, whether the complainant consented and who approved it. *Done: Investigation Identity Disclosure.*
5. Never record the complainant as an Investigation Party, because parties are visible to everyone who can read the case.

Column-level security was considered and set aside. It works by role across every record, so it can't limit the identity to the agents on one case.

An anonymous intake (Is Anonymous = Yes) has no complainant record. A complaint from several people gets one complainant record each.

## Security roles

Following the [security roles convention](../../docs/design-conventions.md#security-roles), a user holds Basic User and Core - User, then one or more of these. They're a starting point that an agency can copy and change.

| Role | For | What it reaches |
| --- | --- | --- |
| Investigations - Hotline Analyst | Hotline staff who receive, screen and refer complaints | Intakes, complainants, identity disclosures and agency referrals across the business unit. Reads investigations, to link an intake to one. |
| Investigations - Whistleblower Protection Coordinator | Staff who take in reprisal complaints | Reprisal complaints, complainants and intakes across the business unit. Reads investigations and corrective actions. |
| Investigations - Special Agent | Agents who work cases | The cases they own or whose Case Team they're on, and everything under them. Reads intakes across the business unit. Can't create or delete a case. Sees complainants, identity disclosures and reprisal complaints only through a complainant's access team. |
| Investigations - Special Agent in Charge | Supervisors | Every case, intake and agency referral in the business unit, with delete, assign and share, and the module's reference tables. Sees complainants the same way an agent does. |
| Investigations - Agency Action Official | Agency managers who answer referrals and recommendations | Only the agency referrals, recommendations and corrective actions assigned or shared to them. Never the case file or complainants. |

Every role reads the module's reference tables, such as evidence types and investigative categories. Only the Special Agent in Charge changes them.

Evidence custody records and access logs can be added to but never changed or deleted, by any of these roles, so the chain of custody can't be edited.

### Who sees a case

An agent sees a case they own, or one whose Case Team they're on. A supervisor adds agents on the Case Team grid on the investigation's General tab. The Investigation Case Team template gives read, write, append and append to, but not delete, share or assign.

Sharing cascades from the investigation to the records under it, so joining the Case Team reaches all of them, including records added later. Leaving it takes the access away. That covers evidence items and links, allegations, findings, issues, interviews, parties, locations, plans, reports, outcomes, recommendations, corrective actions, recovery records, agency and prosecutive referrals, and the case's related-case links. It also covers the records under those: custody records and access logs under evidence items, participants under interviews, and judicial actions under prosecutive referrals. Dataverse records this as inherited access, which the Share dialog doesn't list.

Some records don't cascade, on purpose:

- **Complainants, identity disclosures and reprisal complaints** stay under the complainant's own access team. See [Protecting complainants](#protecting-complainants).
- **Intakes** belong to the hotline. Agents read them through their role.
- **Other investigations,** including parent and child cases and the case on the other side of a related-case link, each have their own Case Team.

Column-level security, business units for each office and teams that own records are all ways an agency might extend this. The module leaves them out to keep the starting point simple.

## Reprisal complaints

A reprisal complaint comes from an employee of a contractor or grantee who says they were fired, demoted or otherwise harmed for reporting wrongdoing. Reprisal Complaint follows it from receipt through screening and findings to the agency head's decision on relief. Its Complaint Status follows the library's lifecycle: Received, Investigating, Not Investigated, Findings Reported and Decided.

- **It's a child of the complainant.** The lookup to Investigation Complainant is parental, so sharing, assigning or deleting a complainant does the same to its reprisal complaints. That includes the complainant's access team: the people on it can see the reprisal complaints too. Apart from them, only the Whistleblower Protection Coordinator role reads reprisal complaints across the business unit. Dataverse records this as inherited access, which the record's Share dialog doesn't list.
- **Deadlines are plain dates.** Federal law gives 180 days for findings, 30 more for the agency head's decision, and court access after 210 days with two years to file. State and local whistleblower laws set other clocks, so the module doesn't calculate the dates. Legal Authority names the law that applies. A flow could fill the dates in for a given law later.
- **An extension needs the employee's agreement.** Record Extended Due Date with Extension Agreed Date. Nothing enforces that yet.
- **The investigation is optional.** A reprisal complaint can be worked on its own or as an Investigation, which Investigation names.
- **Relief is a multi-select choice,** so an order can grant any mix of the four remedies, with Relief Amount for back pay, benefits and costs. Action against officials is an Investigation Corrective Action that names the reprisal complaint.

A reprisal complaint is never referred to the agency to look into. The module doesn't enforce that either.

## Referrals

A referral goes one of two ways, and each has its own table.

- **Agency Referral** (schema name `appbase_InvestigationReferral`) sends a complaint to an agency office or another authority. It starts from the intake, with an optional investigation. The agency names an inquiry official and responds by the due date. The hotline then records a sufficiency decision: Accepted closes the complaint, and Rejected returns it with the steps still needed. A response that suggests a crime is a reason to open an investigation, not a value on the referral. An agency referral never carries the complainant's identity.
- **Investigation Prosecutive Referral** sends a case to prosecutors. It records the early consultation, when the case was presented, and the decision with its date and any declination reason. Each indictment, plea, conviction or sentence is an Investigation Judicial Action against a subject. Restitution and fines are Investigation Recovery Records with the referral in Prosecutive Referral, so the money isn't recorded twice.

Both decisions use Core's Item Acceptance Status (Pending, Accepted, Accepted with Modifications, Rejected, Deferred), following the convention to [use Core's choices](../../docs/design-conventions.md#choices) where they fit.
