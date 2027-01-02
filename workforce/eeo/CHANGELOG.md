# EEO Changelog

## Unreleased

### Added
- The EEO module, on the Workforce foundation. With Misconduct, it replaces Dispute Resolution. It requires Core 1.5.0.2 and the Workforce foundation 1.0.0.0.
- Tables: Request For Resolution, EEO Complaint, EEO Claim, Proposed Dismissal, ADR Session, EEO Settlement, EEO Investigation, EEO Sworn Statement, Final Agency Decision, EEO Relief, EEO Appeal, with forms and views.
- Choices: EEO Applicable Rules, EEO Requester Relationship, EEO Basis, EEO Other Process, EEO Request Outcome, EEO Complaint Status, EEO End Reason, EEO Challenged Action, EEO Claim Source, EEO Claim Disposition, EEO Dismissal Ground, EEO Dismissal Decision, EEO Liability Finding, EEO ADR Method, EEO ADR Outcome, EEO Investigation Type, EEO Investigation Status, EEO Witness Role, EEO Decision Type, EEO Relief Type, EEO Appeal Forum, EEO Appeal Outcome.
- Lookups: EEO Complaint on Core's Document and Conflict Declaration, and EEO Relief on the Workforce foundation's Personnel Action.
- An access team on complaints, which shares the records under them but not requests, ADR sessions or settlements.
- Flows, saved off: EEO - Set a Request's Resolution Date, EEO - Set a Complaint's Deadlines and EEO - Request the Personnel Action for Relief.
- Sample data: Dispute Resolution's six age, disability, religion, pregnancy, race and sex discrimination disputes, re-created as requests and complaints. The age case runs from a request to a retroactive promotion. A seventh request follows the revised rule.
- The EEO app.
- Security roles: EEO - Specialist, EEO - Investigator, EEO - Decision Writer, EEO - Director.
- EEO's records work with the Records Management Shared feature. It requires Records Management 1.0.0.2, so install that first.
- Lookups: EEO Complaint and Request For Resolution on Records Management's Retention Record and Records Search.
- A Records tab on the EEO Complaint and Request For Resolution forms, with each one's retention records and records searches.
- Flows, saved off: EEO - Start a Closed Complaint's Retention and EEO - Start a Closed Request's Retention. A complaint and a request follow different schedule items.

### Changed
- A complaint's and a request's number fills itself in, such as EEO-2027-0001, and nobody can change it. A rule copies it to the name, because other records show the name to people who can't open the case. The old name's words go in the new Short Title column. Add everyone who starts or works these cases to the EEO - Case Links field security profile, which shows the numbers.
- Relief, settlements, sworn statements, appeals, claims and proposed dismissals number themselves, such as RE-00001. Rules name an investigation after its complaint's number and its kind, and a final decision and an ADR session after the case's number and a date. Records that are there keep their names until someone changes a column the name comes from.
- Column on EEO Relief: Description, for what the complainant gets, because the name no longer says it.
- The 46 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.
- **Upgrade step:** The lookups to a complaint, request or relief item on documents, conflict declarations, personnel actions, retention records and records searches are hidden from everyone without the new **EEO - Case Links** field security profile, because a lookup shows a case's name even to people who can't open the case. Add the users or teams who work these cases to the profile, or they can't add documents or conflict declarations to a case, and its lists of them look empty. Do the same for the account the flows run as, unless it's a system administrator. Without it, the flow that requests personnel actions can't find the ones it already made.

### Fixed
- EEO - Request the Personnel Action for Relief names the action after its type, and runs one at a time, so quick changes no longer request a second one.
- Lists of EEO's 11 tables inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.
- Searching a list or a lookup finds records by number and person, such as a complaint's number or its complainant. Before, it looked only at the name. A search matches from the start of the number or name, so to find someone by last name, put an asterisk first, as in `*Okafor`.
- Conflict Declaration, Document, Personnel Action, Proposed Dismissal and EEO Sworn Statement are in the EEO app, so adding one from another record's form opens the quick create form.
