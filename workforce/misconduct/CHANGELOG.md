# Misconduct Changelog

## Unreleased

### Added
- The Misconduct module, on the Workforce foundation. With EEO, it replaces Dispute Resolution. It requires Core 1.5.0.2 and the Workforce foundation 1.0.0.0.
- Tables: Misconduct Report, Misconduct Party, Misconduct Allegation, Misconduct Access Grant, Interim Measure, Misconduct Inquiry, Misconduct Statement, Corrective Action Decision, Disciplinary Action, Disciplinary Charge, Material Relied On, Disciplinary Reply, Discipline Appeal, with forms and views.
- Choices: Misconduct Report Status, Misconduct Report Source, Misconduct Type, Misconduct Handling, Misconduct Party Role, Interim Measure Type, Misconduct Inquiry Type, Misconduct Inquiry Status, Corrective Action Type, Disciplinary Action Status, Disciplinary Penalty, Disciplinary Charge Result, Discipline Appeal Forum, Discipline Appeal Result.
- Lookups: Misconduct Report on Core's Document and Conflict Declaration, and Disciplinary Action on the Workforce foundation's Personnel Action.
- Access teams on misconduct reports and disciplinary actions, which share the records under them.
- Flows, saved off: Misconduct - Set a Report's Deadlines, Misconduct - Ask the Manager for a Decision, Misconduct - Give Access to a Report and Misconduct - Request the Personnel Action for Discipline.
- Sample data: six of Dispute Resolution's harassment, retaliation, nepotism and privacy disputes, re-created as reports, and a new case that runs from a report through a suspension to its personnel action.
- The Misconduct app.
- Security roles: Misconduct - Anti-Harassment Coordinator, Misconduct - Fact-Finder, Misconduct - Manager, Misconduct - Employee Relations Specialist.
- Misconduct's records work with the Records Management Shared feature. It requires Records Management 1.0.0.2, so install that first.
- Lookups: Misconduct Report and Disciplinary Action on Records Management's Retention Record and Records Search.
- Column: Closed Date on Disciplinary Action, which starts its retention period.
- A Records tab on the Misconduct Report and Disciplinary Action forms, with each one's retention records and records searches.
- Flows, saved off: Misconduct - Start a Closed Report's Retention and Misconduct - Start a Closed Action's Retention. A report and a disciplinary action follow different schedule items.

### Changed
- The 35 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.
- **Upgrade step:** The lookups to a report or disciplinary action on documents, conflict declarations, personnel actions, retention records and records searches are hidden from everyone without the new **Misconduct - Case Links** field security profile, because a lookup shows a case's name even to people who can't open the case. Add the users or teams who work these cases to the profile, or they can't add documents or conflict declarations to a case, and its lists of them look empty. Do the same for the account the flows run as, unless it's a system administrator. Without it, the flow that requests personnel actions can't find the ones it already made.

### Fixed
- Misconduct - Request the Personnel Action for Discipline names the action after its type and employee.
- Misconduct - Ask the Manager for a Decision and Misconduct - Request the Personnel Action for Discipline run one at a time, so quick changes no longer create a second record.
- Lists of Misconduct's 13 tables inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.
- Searching a list or a lookup finds records by number and person, such as a report's number or an action's employee. Before, it looked only at the name. A search matches from the start of the number or name, so to find someone by last name, put an asterisk first, as in `*Cox`.
- Conflict Declaration, Disciplinary Charge, Disciplinary Material, Disciplinary Reply, Document, Misconduct Access Grant, Misconduct Party and Misconduct Statement are in the Misconduct app, so adding one from another record's form opens the quick create form.
