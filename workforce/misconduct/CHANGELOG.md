# Misconduct Changelog

## Unreleased

### Added
- The Misconduct module, on the Workforce foundation. With EEO, it replaces Dispute Resolution. It requires Core 1.5.0.6 and the Workforce foundation 1.0.0.5.
- Tables: Misconduct Report, Misconduct Party, Misconduct Allegation, Misconduct Access Grant, Interim Measure, Misconduct Inquiry, Misconduct Statement and Corrective Action Decision, with forms and views.
- Choices: Misconduct Report Status, Misconduct Report Source, Misconduct Type, Misconduct Handling, Misconduct Party Role, Interim Measure Type, Misconduct Inquiry Type, Misconduct Inquiry Status, Corrective Action Type.
- Lookups: Misconduct Report on Core's Document and Conflict Declaration, Corrective Action Decision on the Workforce foundation's Adverse Action, and Misconduct Allegation on its Adverse Action Ground. Forms for both of those tables show them.
- Access teams on misconduct reports, which share the records under them.
- Flows, saved off: Misconduct - Set a Report's Deadlines, Misconduct - Ask the Manager for a Decision and Misconduct - Give Access to a Report.
- Sample data: six of Dispute Resolution's harassment, retaliation, nepotism and privacy disputes, re-created as reports, and a new case that runs from a report through a suspension to its personnel action.
- The Misconduct app.
- Security roles: Misconduct - Anti-Harassment Coordinator, Misconduct - Fact-Finder, Misconduct - Manager, Misconduct - Employee Relations Specialist.
- Misconduct's records work with the Records Management Shared feature. It requires Records Management 1.0.0.3, so install that first.
- Lookups: Misconduct Report and Adverse Action on Records Management's Retention Record and Records Search.
- A Records tab on the Misconduct Report and Adverse Action forms, with each one's retention records and records searches.
- Flows, saved off: Misconduct - Start a Closed Report's Retention and Misconduct - Start a Closed Action's Retention. A report and an adverse action follow different schedule items.

### Changed
- A misconduct report's number fills itself in, such as MR-2027-1000, and nobody can change it. A rule copies it to the name, because other records show the name to people who can't open the report. The old name's words go in the new Short Title column. Add everyone who starts or works reports to the Misconduct - Case Links field security profile, which shows the number.
- Corrective action decisions, interim measures, access grants and statements number themselves, such as IM-01000. Rules name an allegation and an inquiry after the report's number, and a party after the role and its own number, never the person. Records that are there keep their names until someone changes a column the name comes from.
- Columns: Allegation Number on Misconduct Allegation and Party Number on Misconduct Party. Both number themselves.
- **Breaking:** Discipline uses the Workforce foundation's Adverse Action, Adverse Action Ground, Adverse Action Material and Adverse Action Reply, and Core's Decision Appeal. The module's Disciplinary Action, Disciplinary Charge, Material Relied On, Disciplinary Reply and Discipline Appeal are gone, with their five choices, the Disciplinary Action lookups and the Disciplinary Action Team. So is Misconduct - Request the Personnel Action for Discipline, which is now the foundation's flow.
- **Upgrade step:** If you installed a development copy, move your disciplinary records to the new tables before you upgrade, because upgrading deletes them. Give employee relations staff the **Workforce - Employee Relations Specialist** role and the **Workforce - Adverse Action Links** profile, and change the Default For of your schedule's "Disciplinary Action" item to "Adverse Action".
- The 35 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.
- **Upgrade step:** The lookups to a report or adverse action on documents, conflict declarations, retention records and records searches, and the lookups from an adverse action and its grounds to a report's records, are hidden from everyone without the new **Misconduct - Case Links** field security profile, because a lookup shows a case's name even to people who can't open the case. Add the users or teams who work these cases to the profile, or they can't add documents or conflict declarations to a case, and its lists of them look empty. Do the same for the account the flows run as, unless it's a system administrator. Without it, the flow that requests personnel actions can't find the ones it already made.

### Fixed
- Misconduct - Ask the Manager for a Decision runs one at a time, so quick changes no longer create a second record.
- Lists of Misconduct's 8 tables inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.
- Searching a list or a lookup finds records by number and person, such as a report's number or a party's name. Before, it looked only at the name. A search matches from the start of the number or name, so to find someone by last name, put an asterisk first, as in `*Cox`.
- Conflict Declaration, Document, Misconduct Access Grant, Misconduct Party and Misconduct Statement are in the Misconduct app, so adding one from another record's form opens the quick create form.
