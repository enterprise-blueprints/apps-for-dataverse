# Appeals Changelog

## Unreleased

### Changed
- Findings, instructions, review petitions, challenged findings and preliminary questions number themselves, such as AF-01000. A rule names an issue after its case's number and its own. Records that are there keep their names until someone changes a column the name comes from.
- The 7 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.
- **Breaking:** renamed from Court Case Management to Appeals, for agency appeals boards, administrative law judge hearing offices and appellate courts. The solution's unique name changed from `appbase_courtcasemanagement` to `appbase_appeals`, its display name to "App Base - Appeals", and its folder from `government/court-case-management` to `government/appeals`. Dataverse treats a new unique name as a different solution, so an existing Court Case Management installation can't upgrade in place. Trial courts will get their own Court Case Management module on the same foundation.
- Appeals now requires the Adjudication Foundation, which holds the cases, parties, filings, docket, hearings, motions, orders, decisions and adjudicators every forum shares, and Core 1.5.0.6.

### Added
- Columns on the foundation's Adjudication Case for the decision under appeal: Decision Under Review, Decision Under Review Date, Deciding Office, Deciding Organization and Program.
- Tables: Issue, Finding, Instruction, Preliminary Question, Review Petition and Challenged Finding, with forms, views and five choices. Findings and challenged findings use the foundation's Adjudication Result.
- Flow: Appeals - Create Action Items for Instructions, which creates one Core Action Item for each instruction when its decision is issued.
- Security roles: Appeals - Case Analyst, Appeals - Docket Attorney and Appeals - Supervisor.
- The Appeals app, which shows the foundation's tables next to Appeals' own, with an Appeal form for the case and an Appeal Decision form for decisions.
- Sample data: a regional library's appeal of two disallowed grant charges, with its issues, findings and an instruction.
- The foundation's Appearance, Interpreter Request, Accommodation Request, Access Restriction and Internal Note in the app, with an Access group in the site map. Appearances are under Hearings and Internal Notes under Record.
- A Records tab on the Appeal form and public releases on the Appeal Decision form, from the foundation's link to Records Management, with its tables in the app. It requires Records Management 1.0.0.2, so install that first.

### Removed
- **Breaking:** the ten Court Case tables (Court Case, Court Case Decision, Court Case Docket Entry, Court Case Filing, Court Case Hearing, Court Case Order, Court Case Party, Court Case Representation, Court Case Work Item and Court Session), their fourteen choices, the Court Case Management app and its sample data. The Adjudication Foundation's tables replace them, and work items become Core Action Items regarding the case. No agency used the module, so there's no migration; an installation that has court case records should export them before removing the old solution.

### Fixed
- Appeals - Create Action Items for Instructions makes each action item due at 22:00 UTC on the instruction's due date, which is that same date everywhere in the 50 states. It also gives the action item its owner, and runs one at a time, so issuing a decision twice quickly doesn't make two.
- Lists of issues, findings, instructions, preliminary questions and review petitions inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.

## [1.3.1.0] - 2026-05-06

### Added
- Icons: Assigned custom table icons for all Court Case Management entities

---

## [1.3.0.0] - 2026-04-11

### Added
- Forms: Configured quick create forms for all Court Case Management entities including streamlined field layouts for rapid data entry
- Subgrids: Configured related subgrids for all applicable Court Case Management entities to enable comprehensive related record navigation and management

---

## [1.2.1.0] - 2026-03-13

### Added

#### User Interface
- Court Case: Configured Main form (Information) and Active view for case management
- Court Case Decision: Configured Main form (Information) and Active view for judicial rulings
- Court Case Docket Entry: Configured Main form (Information) and Active view for docket log entries
- Court Case Filing: Configured Main form (Information) and Active view for document submissions
- Court Case Hearing: Configured Main form (Information) and Active view for scheduled court appearances
- Court Case Order: Configured Main form (Information) and Active view for court directives
- Court Case Party: Configured Main form (Information) and Active view for party management
- Court Case Representation: Configured Main form (Information) and Active view for attorney-client relationships
- Court Case Work Item: Configured Main form (Information) and Active view for internal staff tasks
- Court Session: Configured Main form (Information) and Active view for court calendar blocks

## [1.2.0.0] - 2026-03-11

### Added

#### Case Management
- Court Case: Created table to track legal matters with case number/title, case type/stage, priority, filing/close dates, judicial district, assigned judge, court location, related cases, security classification, settlement tracking, jury trial flags, and case relationships
- Court Case Decision: Created table to record judicial rulings with decision number/title, decision type/date, deciding official, related hearing/filing, final decision flag, overall result, appeal status, publication status, legal authority, supporting documents, and legal reasoning
- Court Case Docket Entry: Created table for chronological case activity log with entry number, entry date/time, entry type, filed by party/organization, related filing/hearing/order/decision, security classification, public record flag, supporting documents, and descriptions

#### Documents & Filings
- Court Case Filing: Created table to manage document submissions with filing number/title, filing type, filing date/time, filed by party/person, approval status, priority, response tracking, filing fees, payment status, document reference, page count, electronic filing flag, organization unit, and descriptions

#### Hearings & Proceedings
- Court Case Hearing: Created table for scheduled appearances with hearing number/title, hearing type, scheduled/actual dates, duration, court case/session, presiding official, court reporter, location, participation mode, hearing stage, overall result, attendance status, priority, sealed hearing flag, recording/transcript availability, and notes
- Court Session: Created table for court calendar blocks with session number/title, session type/date, start/end times, presiding official, court reporter, bailiff, location, courtroom number, court organizational unit, operational status, participation mode, capacity, public/emergency session flags, and session notes

#### Orders & Compliance
- Court Case Order: Created table for formal court directives with order number/title, order type, issue/effective/expiration dates, court case, related decision, issuing official, order stage, priority, responsible party, compliance due date/status, compliance requirement, supporting document, temporary order flag, appeal status, and compliance notes

#### Parties & Representation
- Court Case Party: Created table to link persons/organizations to cases with party role/type, person/account references, start/end dates, primary party flag, party status, representation requirements, pro se flag, contact methods, notification details, service address, and descriptions
- Court Case Representation: Created table for attorney-client relationships with court case/party, representative person/organization, representation type, start/end dates, operational status, lead counsel flag, bar number/state, admission date, pro hac vice flag, contact information, and descriptions

#### Internal Work Management
- Court Case Work Item: Created table for staff task tracking with work item number/title, court case, work item type, general category, priority, action status, assignment details, due/completion dates, organization unit, estimated/actual hours, related filing/hearing/order/decision, supporting documents, and resolution notes

#### Choice Fields
- Court Case Stage: Configured choice field (Filed, Active, In Hearing, Under Review, Pending Decision, Decided, Appealed, Closed, Dismissed, Settled)
- Court Case Type: Configured choice field (Civil, Criminal, Family, Probate, Juvenile, Traffic, Small Claims, Administrative, Bankruptcy, Appeals)
- Court Decision Type: Configured choice field (Preliminary Ruling, Interlocutory Order, Summary Judgment, Final Judgment, Verdict, Sentencing, Dismissal, Default Judgment, Consent Decree)
- Court Docket Entry Type: Configured choice field (Filing Received, Hearing Scheduled, Hearing Held, Order Issued, Decision Rendered, Party Added, Motion Filed, Evidence Submitted, Continuance Granted, Status Update)
- Court Filing Type: Configured choice field (Complaint, Answer, Motion, Brief, Affidavit, Exhibit, Notice, Stipulation, Petition, Response, Reply, Memorandum)
- Court Hearing Type: Configured choice field (Initial Appearance, Arraignment, Pre-Trial Conference, Motion Hearing, Trial, Sentencing, Status Conference, Settlement Conference, Evidentiary Hearing, Appeals Hearing)
- Court Hearing Stage: Configured choice field (Scheduled, Preparation, Called to Order, In Session, Recessed, Continued, Under Deliberation, Decision Issued, Recorded, Closed)
- Court Order Type: Configured choice field (Temporary Order, Permanent Order, Protective Order, Restraining Order, Consent Order, Default Order, Enforcement Order, Modification Order, Show Cause Order, Dismissal Order)
- Court Order Stage: Configured choice field (Drafting, Under Review, Ready for Issuance, Issued, Entered on Record, Served / Notified, Effective, Monitoring Compliance, Satisfied, Closed)
- Court Party Role: Configured choice field (Plaintiff, Defendant, Petitioner, Respondent, Claimant, Appellant, Appellee, Intervener, Amicus Curiae, Third Party)
- Court Party Type: Configured choice field (Individual, Corporation, Partnership, Government Entity, Non-Profit Organization, Trust, Estate, Minor, Guardian, Conservator)
- Court Representation Type: Configured choice field (Retained Counsel, Court Appointed Counsel, Public Defender, Guardian Ad Litem, Legal Guardian, Conservator, Power of Attorney, Pro Bono Counsel, Special Counsel)
- Court Work Item Type: Configured choice field (Document Review, Filing Processing, Hearing Preparation, Order Preparation, Correspondence, Research, Scheduling, Notification, Compliance Check, Case Closure)
- Court Session Type: Configured choice field (Regular Session, Special Session, Emergency Session, Settlement Conference, Status Conference, Calendar Call, Motion Docket, Trial Docket)

#### Sample Data
- Created sample data for all 11 tables demonstrating typical court case workflows, party relationships, hearing schedules, filing processes, and compliance tracking

### Changed
- 
