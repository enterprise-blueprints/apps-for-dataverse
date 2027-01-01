# Adjudication Foundation Changelog

## Unreleased

### Added
- The Adjudication foundation, the records every adjudication forum shares: agency appeals boards, administrative law judge hearing offices, trial courts and appellate courts. It requires Core 1.5.0.0. Appeals and Court Case Management build on it.
- Tables: Case Type, Adjudication Case, Case Party, Representation, Filing, Docket Entry, Calendar Session, Hearing, Motion, Case Order, Decision, Delivery, Adjudicator Assignment and Conflict Declaration, with their forms and views. They replace Adjudication's ten Court Case tables.
- 25 choices, from Forum Type and Case Status to Eligibility Status, including Adjudication Result, which Appeals' findings share.
- The Adjudication Case Team access team. The case's relationships to the records under it cascade sharing, so the team sees the whole case.
- Flow: Adjudication - Add Eligible Adjudicators to the Case Team, which keeps each case's team in step with its eligible adjudicator assignments.
- Security roles: Adjudication - Docket Clerk, Adjudication - Adjudicator and Adjudication - Supervisor.
- The Adjudication - Restricted Information field security profile, for an assignment's Restricted Reason and a declaration's Declared Conflicts.
- Table: Deadline, a due date a rule sets from an event in a case, with its type, rule, triggering docket entry, responsible party, extension and status. It's on the Adjudication Case form, and every foundation role works on it.
- Choices: Adjudication Deadline Type and Adjudication Deadline Status.
- Case Status values Served, At Issue and Reopened; Disposition Type value Stricken; Docket Entry Type values Service Recorded, Default Entered, Judgment Entered and Writ Issued. Court Case Management uses them.
- Columns: Motion's Submitted Date Time, Filing's Priority and Responds To Motion, and Docket Entry's Corrects Entry. A motion's form lists the filings that respond to it.
- Table: Condition, something an order requires a party to do, with its order, responsible party, type, provider, due and met dates, proof and status. It's on the Adjudication Case and Case Order forms, with a Conditions Past Due view, and the foundation's roles work on it as they do on deadlines.
- Choices: Adjudication Condition Type and Adjudication Condition Status.
- Party Role values Protected Party, Minor Child, Person Under Guardianship, Guardian, Conservator, Personal Representative and Interested Person; Order Type values Protection Order, Custody Order and Appointment Order; Deadline Type value Review. Court Case Management uses them for family and probate cases.
- Participation and confidentiality. Tables: Appearance, Interpreter Request, Accommodation Request, Access Restriction and Internal Note, with forms and views. It requires Core 1.5.0.1, for Language.
- Accommodation requests and internal notes don't share with the case team, but they're deleted with the case. Internal notes have their own access team, Internal Note Readers, which gives Read, so an author chooses who reads each note.
- Choices: Adjudication Notice Role, Appearance Capacity, Appearance Status, Interpreter Qualification, Interpreter Status, Accommodation Type, Accommodation Decision, Accommodation Status, Restriction Level, Restriction Basis and Restriction Status. Case Access value Masked, between Public and Confidential.
- Columns on Case Party: Notice Role and Address Confidential.
- Flows: Adjudication - List Who's Expected at a New Hearing; Adjudication - Cancel Interpreter Requests When a Hearing Is Called Off; Adjudication - Apply an Access Restriction; and Adjudication - End Access Restrictions on Their Scheduled End Date.
- Views: Checked In Today, Did Not Appear, Not Confirmed, Hearing in 7 Days, Open Accommodation Requests, Denials Without Reasons, Access Restrictions In Effect, Access Restrictions Ending in 30 Days and My Internal Notes.
- Security role: Adjudication - Access Coordinator, the only role that sees accommodation requests across the business unit. The other foundation roles cover the new tables; Supervisor gets no accommodation requests, and every role reads only its own internal notes and the ones it's a reader of.
- The Hearing form lists a hearing's appearances and interpreter requests, the Adjudication Case form its access restrictions and internal notes, the Calendar Session form its internal notes, and the Case Party form its notice role and confidential address.
- Sample data: Johnson v. Chen's trial has a Mandarin interpreter for Chen's witness, four appearances, one by video, and Chen's request for a seat near the witness stand.
- Cases work with the Records Management Shared feature. It requires Records Management 1.0.0.2, so install that first.
- Lookups: Adjudication Case on Records Management's Retention Record and Records Search, and Decision and Case Order on its Public Release.
- A Records tab on the Adjudication Case form, with its retention records and records searches. The Decision and Case Order forms list their public releases.
- Flow, saved off: Adjudication - Start a Closed Case's Retention, which finds the schedule item by the case type's name.

### Changed
- The 33 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.
- Case Order no longer tracks compliance itself. Its Compliance Details, Compliance Due Date, Compliance Status and Responsible Party columns are gone, and the order's conditions take their place. The sample order to pay the judgment in Johnson v. Chen is now a Payment condition.
- Names no longer say more than a lookup should. Internal Note, Access Restriction, Accommodation Request, Appearance, Condition, Delivery, Interpreter Request and Representation number themselves, such as IN-00001. Rules name adjudicator assignments, orders, deadlines, decisions, docket entries, filings, hearings and motions after the case's number and what they are, such as "SC-2026-1547 Trial". Records that are there keep their names until someone changes a column the name comes from.
- A case's name changes to its number once Case Access is Masked, Confidential or Sealed. A party is named after the person or organization and the role, or after only the role and its number when access to the case is limited.
- Column on Case Party: Party Number, which numbers itself.
- It requires Core 1.5.0.6.

### Fixed
- Adjudication - Apply an Access Restriction, Adjudication - Cancel Interpreter Requests When a Hearing Is Called Off, and Adjudication - List Who's Expected at a New Hearing turn on. Apostrophes in their step names had broken their expressions.
- Adjudication - Apply an Access Restriction changes a case's Case Access only for a restriction on the whole case. A restriction on one filing used to mark a case Public when its Case Access had been set by hand. It also runs one at a time.
- Adjudication - End Access Restrictions on Their Scheduled End Date runs at 11:00 UTC, not 05:00, so restrictions no longer end the evening before in US time zones.
- Adjudication - Cancel Interpreter Requests When a Hearing Is Called Off writes how the hearing was called off in the request's Outcome Notes.
- Lists of a case's and a hearing's records, such as parties, filings and deadlines, inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.
