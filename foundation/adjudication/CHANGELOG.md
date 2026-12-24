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

### Changed
- Case Order no longer tracks compliance itself. Its Compliance Details, Compliance Due Date, Compliance Status and Responsible Party columns are gone, and the order's conditions take their place. The sample order to pay the judgment in Johnson v. Chen is now a Payment condition.
