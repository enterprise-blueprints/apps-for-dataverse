# Personnel Changelog

## Unreleased

### Added
- The Personnel module, for processing personnel actions and the employee records that go with them, on the Workforce foundation. It requires Core 1.5.0.1 and the Workforce foundation 1.0.0.0.
- Tables: Accommodation Request, Telework Agreement, Leave Donation and Service Milestone. They replace HR Administration's Workplace Accommodation, Telework Request, Leave Donation and Employment Milestone. Their HR Request lookups are dropped, and Approved By and Recorded By now point to users.
- Choices: Accommodation Type, Telework Type and Milestone Type. Leave donations use the foundation's Leave Type.
- The Personnel app, with personnel actions, assignments, accommodation requests, telework agreements, leave donations, service milestones and action types.
- Security role: Personnel - HR Specialist.
- Sample data: HR Administration's accommodation, telework, leave donation and milestone records.

### Changed
- The 17 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.

### Fixed
- Lists of accommodation requests, telework agreements, leave donations and service milestones inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.
