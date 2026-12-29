# Hiring Changelog

## Unreleased

### Added
- It requires the Workforce foundation 1.0.0.0.
- Columns: Position on Workforce Request and Requisition, and Selection Decision on the foundation's Personnel Action.
- Flow: Hiring - Request the Appointment. When a candidate accepts an offer, it requests an appointment personnel action for the candidate's contact, to the requisition's position. It's saved off.
- Sample data: Patricia Adams' accepted offer for the HR Benefits Specialist requisition, now linked to her contact and to position POS-0016, and her processed appointment and assignment.

### Changed
- The 30 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.
- **Breaking:** renamed from HR Recruiting to Hiring to match its Enterprise Blueprints domain. The solution's unique name changed from `appbase_hrrecruiting` to `appbase_hiring`, its display name to "App Base - Hiring", and its folder from `workforce/hr-recruiting` to `workforce/hiring`. Dataverse treats a new unique name as a different solution, so an existing HR Recruiting installation can't upgrade in place. Table, column and app names are unchanged.

### Fixed
- Hiring - Request the Appointment turns on, names the action after the candidate, and works when the offer has no application, organization unit, pay grade or location. Accepting the same offer again no longer requests a second appointment.

## [1.2.1.0] - 2026-05-06

### Added
- Icons: Assigned custom table icons for all HR Recruiting entities

---

## [1.2.0.0] - 2026-04-11

### Added
- Forms: Configured quick create forms for all HR Recruiting entities including streamlined field layouts for rapid data entry
- Subgrids: Configured related subgrids for all applicable HR Recruiting entities to enable comprehensive related record navigation and management

---

## [1.1.0.0] - 2026-04-07

### Added
- **HR Recruiting Module**: 14 entities with 290+ fields supporting end-to-end hiring lifecycle from workforce planning through offer acceptance
  - Workforce Planning & Requisitions: HR Workforce Request, HR Requisition, HR Requisition Posting, HR Requisition Requirement
  - Candidate & Application Management: HR Candidate, HR Application, HR Application Skill Assessment, HR Application Evaluation
  - Interview & Evaluation: HR Interview, HR Evaluation
  - Selection & Offer: HR Selection Decision, HR Offer, HR Pre-Hire Requirement
- **Choice Sets**: 25 global option sets including request types, posting channels, requirement types, candidate sources, interview types, hiring recommendations, evaluation categories, offer responses, pre-hire requirement types, and workflow stages for requisitions, applications, interviews, and offers
- **Baseline Forms and Views**: Initial configuration for all 14 entities

### Changed
- **Status Field Refactoring**: Replaced 7 legacy status-specific choice fields with standardized Stage workflow patterns and Core reusable statuses (Item Decision Status, Item Completion Status)
- **Core Field Promotion**: Promoted 4 recruiting-specific choice fields to Core for broader reuse (Proficiency Level, Education Level, Overall Rating, Attendance Status)

### Removed
- Legacy choice fields: Recruiting Candidate Status, Recruiting Application Status, Recruiting Interview Status, Recruiting Decision Status, Recruiting Offer Status, Recruiting Requirement Status, Recruiting Requisition Status — replaced with Stage and Core status fields

---
