# Learning Changelog

## Unreleased

### Changed
- The 60 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.
- **Breaking:** renamed from Training and Certification to Learning to match its Enterprise Blueprints domain. The solution's unique name changed from `appbase_trainingandcertification` to `appbase_learning`, its display name to "App Base - Learning", and its folder from `workforce/training-and-certification` to `workforce/learning`. Dataverse treats a new unique name as a different solution, so an existing Training and Certification installation can't upgrade in place. Table, column and app names are unchanged.

## [1.2.1.0] - 2026-05-06

### Added
- Icons: Assigned custom table icons for all Training and Certification entities

---

## [1.2.0.0] - 2026-04-11

### Added
- Forms: Configured quick create forms for all Training and Certification entities including streamlined field layouts for rapid data entry
- Subgrids: Configured related subgrids for all applicable Training and Certification entities to enable comprehensive related record navigation and management

---

## [1.1.0.0] - 2026-04-07

### Added
- **20 entities** with **430+ fields** supporting comprehensive learning, credentialing, and qualification management:
  - Learning delivery entities (Training Course, Training Course Requirement, Training Objective, Training Instructor, Academic Term, Training Session, Training Enrollment, Training Session Attendance, Training Completion) for course catalog, scheduling, and attendance
  - Learning paths (Learning Path, Learning Path Course) for curated course sequences and skill development
  - Certification entities (Training Certificate, Training Certificate Requirement, Training Certificate Achievement, Training Certificate Renewal) for credential lifecycle management
  - Academic programs (Academic Program, Academic Program Requirement, Academic Program Completion) for degree and diploma programs
  - Qualification requirements (Qualification Requirement, Qualification Requirement Item) for role-based and operational eligibility enforcement
- **25 choice sets** for course types, attendance statuses, academic honors, delivery methods, certificate types, and program levels
- Support for prerequisites and corequisites, attendance tracking, grade and scoring, certificate expiration and renewal, continuing education requirements, and flexible qualification enforcement

### Changed
- Initial baseline release supporting higher education, workforce development, compliance training, and professional certification programs
