# Appeals: design notes

[Design conventions](../../docs/design-conventions.md) · [Crosswalk with the library](../../docs/crosswalks/adjudication.md) · [Adjudication Foundation](../../foundation/adjudication/DESIGN.md) · [Library domain](https://enterprise-blueprints.github.io/#appeals)

Notes for anyone implementing or extending this module. Appeals serves agency appeals boards, administrative law judge (ALJ) hearing offices and appellate courts: a party asks for a decision to be reviewed, the forum screens the appeal, frames its issues, decides each one and tells the agency what to do next.

Appeals builds on the [Adjudication Foundation](../../foundation/adjudication/DESIGN.md), which holds the case, its parties and representatives, filings, docket, calendar, hearings, motions, orders, decisions, deliveries and adjudicators. Appeals adds what only appeals need. Trial courts have their own [Court Case Management](../court-case-management/DESIGN.md) module on the same foundation.

## What Appeals adds

### Columns on the foundation's Adjudication Case

| Column | Type | What it holds |
| --- | --- | --- |
| Decision Under Review (`appbase_DecisionUnderReview`) | Text | The agency's or lower body's decision under appeal, by its reference |
| Decision Under Review Date (`appbase_DecisionUnderReviewDate`) | Date only | When that decision was made; timeliness runs from it |
| Deciding Office (`appbase_DecidingOffice`) | Lookup to Organization Unit | The agency office that decided it |
| Deciding Organization (`appbase_DecidingOrganization`) | Lookup to Account | Another agency or a lower court that decided it |
| Program (`appbase_Program`) | Lookup to Program | The program the decision was made under |

A trial court case has no decision under review, so these columns belong to Appeals rather than the foundation. Because Appeals adds columns to it, Adjudication Case stays in the Appeals solution as a table with only those columns.

### Tables

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_AppealIssue` | Issue | One question the appeal raises, with the words in the notice it came from |
| `appbase_AppealFinding` | Finding | A decision's ruling on one issue, with its reasoning and the record that supports it |
| `appbase_AppealInstruction` | Instruction | An action a finding requires, such as recalculating an award, with who must do it and by when |
| `appbase_AppealPreliminaryQuestion` | Preliminary Question | Whether the forum can hear the appeal: jurisdiction, timeliness, standing or exhaustion |
| `appbase_AppealReviewPetition` | Review Petition | A party's request for further review of particular findings |
| `appbase_AppealChallengedFinding` | Challenged Finding | One finding a petition challenges, and what became of it |

```
Adjudication Case ─┬─ Preliminary Question
                   ├─ Issue ───────────── Finding ─── Instruction
                   ├─ Decision ─────────┘   │
                   └─ Review Petition ─ Challenged Finding
```

A finding belongs to a decision and decides one issue. Its result uses the foundation's Adjudication Result, as the decision's overall result does, and so does a challenged finding's result. A challenged finding can point to the finding that replaced it and to an instruction, such as a return to the original office.

### Choices

| Choice | Values |
| --- | --- |
| Appeal Issue Status (`appbase_appealissuestatus`) | Open, Decided, Settled, Withdrawn, Remanded, Replaced |
| Appeal Instruction Status (`appbase_appealinstructionstatus`) | Open, Completed, Outstanding, Cancelled |
| Appeal Question Type (`appbase_appealquestiontype`) | Jurisdiction, Timeliness, Standing, Exhaustion, Other |
| Appeal Preliminary Ruling (`appbase_appealpreliminaryruling`) | Proceed, Proceed In Part, Dismiss, Deferred |
| Appeal Petition Status (`appbase_appealpetitionstatus`) | Pending, Granted, Granted In Part, Denied, Dismissed, Withdrawn |

Values run in one series from 147130000. Splitting and combining issues needs a link table, which waits for the second round; until then, an issue that's replaced is marked Replaced.

## People

Parties and petitioners are the foundation's Case Party records, so every person behind them is a contact or account. Two lookups point to users, because they record an app user's own action ([the convention's exception](../../docs/design-conventions.md#the-exception-users-acting-in-the-app)): a preliminary question's Raised By and Ruled By.

## Who sees an appeal

Issues, preliminary questions and review petitions look up the case, and their relationships cascade Share, Unshare and Reparent, so the case's Adjudication Case Team sees them. Findings sit under the decision, instructions under the finding, and challenged findings under the petition, and those relationships cascade too, so the team reaches the whole chain.

## Instructions become action items

The flow **Appeals - Create Action Items for Instructions** runs when a decision's status changes. When it becomes Issued, the flow creates one Core Action Item regarding each active instruction on the decision's findings, owned by the decision's owner and due on the instruction's due date, at 22:00 UTC (5 or 6 p.m. Eastern). It checks first, so an instruction never gets a second action item, even if the decision is issued again. Instruction has activities enabled for that. The flow uses Core's Dataverse connection reference, so it runs once a connection is picked and it's turned on.

## Security roles

| Role | For |
| --- | --- |
| Appeals - Case Analyst | Screens appeals and frames them: preliminary questions, issues and review petitions. Reads findings and keeps instructions up to date until they're done. |
| Appeals - Docket Attorney | Drafts findings and instructions, and rules on preliminary questions and challenged findings. Board members who write findings hold it too. |
| Appeals - Supervisor | Every Appeals record across the business unit, including Delete, Assign and Share. |

Each role covers only Appeals' tables, so people also hold a foundation role: a case analyst usually holds Adjudication - Docket Clerk, a docket attorney or board member Adjudication - Adjudicator, and a supervisor Adjudication - Supervisor. Staff roles work at User depth and reach appeals through the case team.

## The app

The Appeals app shows the foundation's tables next to Appeals' own, along with Core's Action Items. It opens cases in the **Appeal** form and decisions in the **Appeal Decision** form, which Appeals adds to the foundation's tables: the Appeal form adds the decision under review, screening and issues, and review petitions, and the Appeal Decision form adds the decision's findings and petitions.

## Sample data

The sample appeal follows the library's example: Riverside Regional Library appeals the Department of Education's disallowance of two charges under a library services grant. It has its parties, a notice of appeal, a timeliness question ruled on, two issues, a final decision with a finding on each, and an instruction to recalculate the award.

## Later rounds

- **Second round, the record:** record versions, index entries and citations to a page, receipts, issue history, which issues a representative covers, deadlines, exchange items and resolutions.
- **Third round, hearings, groups and publication:** attendance, group proceedings, public releases, the public docket and precedential designations.
