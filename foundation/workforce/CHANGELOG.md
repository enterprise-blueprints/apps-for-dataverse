# Workforce Foundation Changelog

## Unreleased

### Added
- The Workforce foundation, the records the human resources domain modules share: positions and who holds them, personnel actions and their types, and job classifications. It requires Core 1.5.0.1. Positions, Personnel and Hiring build on it, and Time, Travel & Expenses uses its Leave Type.
- Tables: Position, Position Assignment, Personnel Action, Personnel Action Type and Job Classification, with forms and views. They replace HR Administration's Position, Position Assignment, Employment Action, Action Type and Job Classification.
- An alternate key on Position Number.
- Choices: Position Status, Assignment Type, Assignment Status, Personnel Action Status, Action Category, Assignment Effect, Action Source and Leave Type.
- Flows: Workforce - Fill In an Action's Current Position and Workforce - Apply a Processed Personnel Action. Both are saved off.
- Security roles: Workforce - HR Specialist and Workforce - Supervisor.
- Sample data: HR Administration's positions, assignments, personnel actions, action types and job classifications, moved to the new tables, with nature of action codes and assignment effects on the action types.
- Sample data: a Suspension action type, which Misconduct's sample case requests.

### Fixed
- The 12 date-only columns, such as Effective Date and Start Date, store a date with no time. Dates that flows or the sample data filled in no longer show a day early in US time zones.
- Both flows turn on. Apostrophes in their step names had broken their expressions.
- Workforce - Fill In an Action's Current Position works when the position has no pay grade, location or organization unit.
- Workforce - Apply a Processed Personnel Action names each new assignment after its employee and position.
- Lists of positions, assignments, personnel actions and job classifications inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.
