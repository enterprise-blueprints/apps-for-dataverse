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

### Changed
- The 46 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.

### Fixed
- EEO - Request the Personnel Action for Relief names the action after its type, and runs one at a time, so quick changes no longer request a second one.
