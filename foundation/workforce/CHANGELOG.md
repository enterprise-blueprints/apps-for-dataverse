# Workforce Foundation Changelog

## Unreleased

### Added
- The Workforce foundation, the records the human resources domain modules share: positions and who holds them, personnel actions and their types, and job classifications. Positions, Personnel and Hiring build on it, and Time, Travel & Expenses uses its Leave Type.
- Tables: Position, Position Assignment, Personnel Action, Personnel Action Type and Job Classification, with forms and views. They replace HR Administration's Position, Position Assignment, Employment Action, Action Type and Job Classification.
- An alternate key on Position Number.
- Choices: Position Status, Assignment Type, Assignment Status, Personnel Action Status, Action Category, Assignment Effect, Action Source and Leave Type.
- Flows: Workforce - Fill In an Action's Current Position and Workforce - Apply a Processed Personnel Action. Both are saved off.
- Security roles: Workforce - HR Specialist and Workforce - Supervisor.
- Tables: Adverse Action, Adverse Action Ground, Adverse Action Material and Adverse Action Reply, moved from Misconduct so that Performance can use them too. They add the basis, the notice and how it was delivered, work during the notice period, a concurring official, salary reductions and the first reply due date. An appeal is Core's Decision Appeal, which gains Adverse Action, Result Reason and an Adverse Action Appeal form.
- Position Assignment: Not To Exceed Date, Competitive, Reimbursable and Agreement, for details and temporary promotions.
- Personnel Action: Adverse Action, which only people with the Workforce - Adverse Action Links field security profile see.
- Assignment effects: Starts Temporary Assignment and Ends Temporary Assignment.
- Choices: Adverse Action Basis, Adverse Action Status, Adverse Action Penalty, Adverse Action Ground Result and Work During Notice.
- Flows, saved off: Workforce - Keep an Adverse Action's Team, Workforce - Share an Appeal With Its Action's Team and Workforce - Request the Personnel Action for an Adverse Action. The last one moved from Misconduct.
- Security role: Workforce - Employee Relations Specialist. Field security profile: Workforce - Adverse Action Links.
- Rules that run inside a save: an adverse action's number is its name, its first reply due date is kept, and the official who proposed it can't decide it.
- Sample data: HR Administration's positions, assignments, personnel actions, action types and job classifications, moved to the new tables, with nature of action codes and assignment effects on the action types.
- Sample data: a Suspension action type, which Misconduct's sample case requests.

### Changed
- It requires Core 1.5.0.5.
- A personnel action's name is a number, and a position assignment's name is the position's number and its start date. Neither shows the employee's name. Their lookups show the employee beside the name.

### Fixed
- A detail or a temporary promotion starts a second assignment. Before, it ended the employee's own assignment and marked their position Vacant.
- The 12 date-only columns, such as Effective Date and Start Date, store a date with no time. Dates that flows or the sample data filled in no longer show a day early in US time zones.
- Both flows turn on. Apostrophes in their step names had broken their expressions.
- Workforce - Fill In an Action's Current Position works when the position has no pay grade, location or organization unit.
- Lists of positions, assignments, personnel actions and job classifications inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.
