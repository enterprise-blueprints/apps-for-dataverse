# Positions Changelog

## Unreleased

### Added
- The Positions module, for position management, on the Workforce foundation. It requires Core 1.5.0.1 and the Workforce foundation 1.0.0.0.
- Table: Position Description, one version of a position's description of duties, with its status from the manager's draft through classification to the official version. It replaces HR Administration's Position Description, whose Approval Status and Description Status become Description Status.
- Choice: Position Description Status (Draft, Submitted, Classified, Official, Under Review, Replaced).
- The Positions app, with positions, position descriptions, assignments and job classifications.
- Security role: Positions - Classification Specialist, which works on position descriptions and reads the business unit's positions.
- Sample data: HR Administration's 16 position descriptions.

### Changed
- A rule names a position description after its position's number and its version, such as "POS-0001, version 1.0". Records that are there keep their names until someone changes a column the name comes from.
- The 2 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.

### Fixed
- Lists of position descriptions inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.
