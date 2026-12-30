# Positions: design notes

[Design conventions](../../docs/design-conventions.md) · [Workforce foundation](../../foundation/workforce/DESIGN.md) · [Proposal](../../docs/proposals/workforce-foundation.md)

Positions covers position management: establishing and classifying positions and keeping the description of each one's duties. It's the library's Positions domain. The position itself, who holds it, and job classifications are in the [Workforce foundation](../../foundation/workforce/DESIGN.md), because Hiring, Budget and the rest use them too. This module adds what only position management needs.

## Tables

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_PositionDescription` | Position Description | One version of a position's description of duties: purpose, duties, responsibilities, qualifications and working conditions |

A description moves through Description Status: Draft while the manager writes it, Submitted when the manager certifies it, Classified when the classifier records the series and grade, Official when both certifications are in, Under Review during a desk audit or classification appeal, and Replaced when a newer version becomes official. A replaced version stays, so the position keeps its history.

Approved By is the classifier, a user, since it records what staff did in the app.

## App and role

The Positions app shows positions, position descriptions, assignments and job classifications, with Core's Action Items.

| Role | Access |
| --- | --- |
| Positions - Classification Specialist | Everything on position descriptions across the business unit, and reads the business unit's positions to attach descriptions to them. Pair it with Workforce - HR Specialist to add or change positions and classifications. |

## Later rounds

The library's position request, classification action, desk audit and classification appeal come in later rounds, which the [crosswalk](../../docs/crosswalks/positions.md) sets out. A processed classification action that changes a position's grade will request a personnel action, following the foundation's handoff.
