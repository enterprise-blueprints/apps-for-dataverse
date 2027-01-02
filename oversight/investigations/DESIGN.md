# Investigations: design notes

[Design conventions](../../docs/design-conventions.md) · [Crosswalk with the library](../../docs/crosswalks/investigations.md) · [Library domain](https://enterprise-blueprints.github.io/#investigations)

Notes for anyone implementing or extending this module. The module serves the Enterprise Blueprints domain for Inspector General investigations.

## People

Following the project's [people convention](../../docs/design-conventions.md#people), every person lookup in this module points to Contact.

| Role | Where it's recorded |
| --- | --- |
| Staff on the case | Intake: Received By, Screened By. Interview: Primary Interviewer. Finding: Determined By. Agents who sign in are users instead; see below. |
| People in the case, such as subjects, witnesses and victims | Investigation Party, with its role in Investigative Party Role |
| The person who made the complaint | Investigation Complainant: Person (see [Protecting complainants](#protecting-complainants)). A reprisal complaint names its complainant record, not the contact. |
| People in interviews | Investigation Interview Participant |
| Evidence custodians and witnesses | Evidence Item, Evidence Custody Record, Evidence Storage Location |

These lookups point to users on purpose, because they record the app user who performed the action or the agent who works the case in the app ([the convention's exception](../../docs/design-conventions.md#people)):

| Table | User lookups |
| --- | --- |
| Investigation Report | Approved By, Prepared By |
| Investigation Outcome | Approved By, Prepared By |
| Evidence Custody Record | Recorded By |
| Investigation Recovery Record | Recorded By |
| Investigation Identity Disclosure | Approved By |
| Case Review | Reviewed By |
| Assignment | Agent, Assigned By |
| Conflict Declaration | Agent |
| Investigation | Lead Agent, filled in by the assignment flow |
| Serious Problem Report | Drafted By |
| Interference | Recorded By |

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

*Built.* The tables, the access team template and the intake change are in 2.0.0.0, and the [security roles](#security-roles), including the hotline analyst's, followed in 2.1.0.0. Before 2.0.0.0, Investigation Intake stored the reporter's name and contact details, so anyone who could read an intake could see who made the complaint. The design:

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
| Investigations - Special Agent | Agents who work cases | The cases they own or whose Case Team they're on, and everything under them, including subpoenas, records requests and conflict declarations. Reads the case's reviews, assignments and serious problem reports, which supervisors write, and records interference. Doesn't see semiannual reports or peer reviews. Reads intakes across the business unit. Can't create or delete a case. Sees complainants, identity disclosures and reprisal complaints only through a complainant's access team. |
| Investigations - Special Agent in Charge | Supervisors | Every case, intake and agency referral in the business unit, with delete, assign and share, and the module's reference tables. Semiannual reports, serious problem reports, interference and peer reviews, and the activities in the business unit, which include peer review recommendations. Sees complainants the same way an agent does. |
| Investigations - Agency Action Official | Agency managers who answer referrals and recommendations | Only the agency referrals, recommendations and corrective actions assigned or shared to them. Never the case file or complainants. |

Every role reads the module's reference tables, such as evidence types and investigative categories. Only the Special Agent in Charge changes them.

Evidence custody records and access logs can be added to but never changed or deleted, by any of these roles, so the chain of custody can't be edited.

### Case numbers

An investigation and an intake number themselves, and a rule copies the number to the name. The number is a locked column, so that nobody can change it. Dataverse lets people start a case, or see its number, only with the **Investigations - Case Numbers** field security profile. Add everyone who uses the app to it, and the account the flows run as unless it's a system administrator.

### Who sees a case

An agent sees a case they own, or one whose Case Team they're on. Assigning an agent to the case puts them on the Case Team, through the flow described in [Running a case](#running-a-case). A supervisor can also add people on the Case Team grid on the investigation's General tab. The Investigation Case Team template gives read, write, append and append to, but not delete, share or assign.

Sharing cascades from the investigation to the records under it, so joining the Case Team reaches all of them, including records added later. Leaving it takes the access away. That covers evidence items and links, allegations, findings, issues, interviews, parties, locations, plans, reports, outcomes, recommendations, corrective actions, recovery records, agency and prosecutive referrals, the case's related-case links, the case management records: subpoenas, records requests, case reviews, assignments, conflict declarations and law enforcement notices, and the serious problem reports and interference recorded against the case. It also covers the records under those: customer notices under subpoenas, custody records and access logs under evidence items, participants under interviews, and judicial actions under prosecutive referrals. Dataverse records this as inherited access, which the Share dialog doesn't list.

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

## Oversight

The oversight records cover what the office reports about itself, as the library describes it. They sit in the Oversight group of the app's navigation.

- **Semiannual Report.** Twice a year, for the six months ending March 31 and September 30, the office reports its results to the agency head, who sends the report to Congress within 30 days. The report holds the counts the law asks for, how each was made, and what the agency did about each retaliation finding, without naming the whistleblower. The special agent in charge enters the counts for now, and they stay as signed. A flow or report that draws them from the cases, as the library asks, is a later step. The senior employee counts need a way to mark a party as a senior government employee, which Investigation Party doesn't have yet.
- **Serious Problem Report.** The library's "seven-day letter": a particularly serious or flagrant problem a case revealed goes to the agency head at once, and the agency head sends it to Congress within 7 calendar days. Serious Problem Reports Awaiting Congress lists the ones sent to the agency head and not yet sent on. Congress Due Date is a plain date, as the other deadlines are.
- **Interference.** Each attempt by the agency to limit or delay the office's work, such as records refused, access restricted or a budget limit, with the agency's reason, for the semiannual report. A refusal can link the records request it started with. Ongoing Interference lists the ones that haven't ended.
- **Peer Review and Peer Review Case.** At least every three years another office reviews the investigations, sampling the cases closed in the past 12 months, and rates the office compliant or noncompliant. Each sampled case is a Peer Review Case, with any exception found in its file. Each recommendation is a Core Action Item regarding the review, so it has an owner, a due date and an open or completed status, and the semiannual report can list the open ones. The library also asks that reviewers see only the cases in their sample; Peer Review Case is the list a later flow or role can grant access from.

The sample peer review samples two cases that aren't closed, because the sample data has no closed cases.

## Running a case

The case management records cover the work an office does around a case, as the library describes it. They sit on the Case Management tab of the investigation form.

- **Subpoena and Customer Notice.** A subpoena demands documents, not testimony, from a person or company outside the federal government, after counsel's review and the Inspector General's signature. When the recipient is a bank, credit union or card issuer (Financial Institution = Yes), each customer whose records are sought gets a Customer Notice. Under the Right to Financial Privacy Act, the customer has 10 days to object after the notice is delivered in person, or 14 after it's mailed, and the records aren't taken in before then. Objection Due Date is a plain date, as the reprisal deadlines are, so other laws fit too.
- **Records Request.** An agent asks an agency office for records or help. When the office refuses or doesn't answer, the request is marked Refused or Delayed and the Inspector General reports it to the agency head, which Reported To Agency Head Date records. Overdue Records Requests lists the ones past due.
- **Case Review.** A supervisor reviews each open case at least every quarter and records the decision. Cases Due for Review lists open cases with no review in the last 90 days.
- **Assignment.** Each agent's time on a case is a record, so a reassignment keeps the earlier agent in the history. Agent is a user, because agents sign in and work the case, and the assignment flow below gives them access. The case's Lead Agent comes from its open assignment whose role is Lead Agent, so the case and its assignments can't disagree.
- **Conflict Declaration.** Each agent declares any conflict with the case's people before working it. Has Conflict and Recused let a supervisor list the conflicts and see what was done.
- **Law Enforcement Notice.** The library's FBI notice under a general name, because state and local offices notify a state police agency or an attorney general. An office with law enforcement authority tells the FBI within 30 days of opening a criminal case both could investigate. Direction records whether the office sent the notice or received one, and an incoming notice can be recorded before there's a case.

### Records

An investigation's Records tab lists its retention records and its records searches, both from [Records Management](../../features/records-management/DESIGN.md). **Investigations - Start a Closed Case's Retention** starts the retention period when Closure Date is set, with the schedule item whose Default For is "Investigation". See [how that works](../../features/records-management/DESIGN.md#how-a-closed-case-starts-its-retention). For a significant case that follows a longer item, pick that item by hand; the flow keeps it.

A **Records Search** is this office looking through its own files for someone else's request. A **Records Request** goes the other way: this office asks an agency for records.

An investigation report's public copies are Public Releases, listed on the report. The report's own Is Public and External Release Authorized columns stay for now.

A retention record or search shows the investigation's name to anyone who can read it, so the name is only its number. What the case is about goes in Short Title, which only people who can open the case see.

### The assignment flow

The cloud flow **Investigations - Add Assigned Agents to the Case Team** keeps the Case Team in step with the assignments. It runs when an assignment is added, or its case, agent, end date or status changes. It then looks for any open assignment for that agent on that case: active, with no End Date.

- If there is one, it adds the agent to the case's Investigation Case Team.
- If there isn't, it takes the agent off. Filling in End Date or deactivating the assignment ends the agent's access, unless they have another open assignment on the case.

Both steps are safe to repeat: adding someone already on the team, or removing someone who isn't, does nothing.

The flow then sets the case's **Lead Agent** to the agent on its open Lead Agent assignment, the latest one by start date if there are several, and clears it when there's none. Assignments with no agent are skipped. Lead Agent is read-only on the form, because the flow would overwrite a change made by hand.

The flow runs as the owner of the connection on Core's **Dataverse** connection reference, so that person needs to be able to share investigations. The agent needs a role with Append on Investigation, which Special Agent and Special Agent in Charge have; without one, Dataverse refuses to add them and the run fails.

It leaves some things to a supervisor, on purpose:

- **Deleting an assignment** doesn't take the agent off, because Dataverse doesn't tell the flow which case or agent a deleted row had. Fill in End Date instead. Special Agents can't delete assignments.
- **Changing an assignment's agent or case** adds the new agent or case, but leaves the earlier agent on the earlier case's team, for the same reason. End the assignment and add a new one instead, which also keeps the history.
- **People added by hand** on the Case Team grid stay on it. The flow only adds and removes the agent on the assignment that changed.

The sample assignments and conflict declarations have no Agent, and the sample case reviews have no Reviewed By, because a lookup to a user only loads in an environment where that user exists.
