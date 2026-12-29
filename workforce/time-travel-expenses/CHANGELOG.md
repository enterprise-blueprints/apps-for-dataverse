# Time, Travel, and Expenses Changelog

## Unreleased

### Added
- Tables: Time Off Request, Time Off Entry and Overtime Entry, with forms and views. They replace HR Administration's tables of the same names. Time off requests no longer point to an HR Request, and Approved By now points to a user.
- Choice: Overtime Type. Time off uses the Workforce foundation's Leave Type, so the module now requires the Workforce foundation 1.0.0.0.
- Sample data: HR Administration's 9 time off requests, 59 time off entries and 12 overtime entries.

### Changed
- The 38 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.

### Fixed
- Lists of time off requests, time off entries and overtime entries inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.

## [1.2.1.0] - 2026-05-06

### Added
- Icons: Assigned custom table icons for all Time, Travel, and Expenses entities

---

## [1.2.0.0] - 2026-04-11

### Added
- Forms: Configured quick create forms for all Time, Travel, and Expenses entities including streamlined field layouts for rapid data entry
- Subgrids: Configured related subgrids for all applicable Time, Travel, and Expenses entities to enable comprehensive related record navigation and management

---

## [1.1.0.0] - 2026-04-07

### Added
- **10 entities** with **270+ fields** supporting time tracking, travel management, and expense reimbursement:
  - Time tracking entities (Time Period, Time Code, Time Entry, Time Commitment) for operational time recording and workforce planning
  - Travel management entities (Travel Purpose, Travel Request, Travel Segment) for trip authorization and itinerary tracking
  - Expense management entities (Expense Category, Expense Report, Expense Item) for reimbursement processing
- **14 choice sets** for time codes, travel purposes, transportation methods, expense categories, and report types
- Stage-based workflow patterns for Time Entry (6 stages), Time Commitment (5 stages), Travel Request (8 stages), Travel Segment (6 stages), Expense Report (6 stages), and Expense Item (6 stages)
- Support for time period locking, billable time tracking, approval workflows, travel itinerary management, and expense receipt requirements

### Changed
- Initial baseline release for unified time, travel, and expense management
