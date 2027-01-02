# Misconduct: design notes

[Design conventions](../../docs/design-conventions.md) · [Workforce foundation](../../foundation/workforce/DESIGN.md) · [Proposal](../../docs/proposals/eeo-and-misconduct.md)

Misconduct handles reports of workplace misconduct, from receipt through an inquiry to management's decision, and the discipline that follows. It's the library's workplace misconduct and discipline domain, and one of the two modules that replace Dispute Resolution. The other is [EEO](../eeo/DESIGN.md), which shares no records with it: the anti-harassment coordinator stays out of EEO complaints about the same conduct.

## Tables

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_MisconductReport` | Misconduct Report | A report of possible workplace misconduct, from receipt through any inquiry to management's decision. The parent of the inquiry records. |
| `appbase_MisconductParty` | Misconduct Party | One person's part in a misconduct report: the person who reported, was affected, was accused or saw what happened. |
| `appbase_MisconductAllegation` | Misconduct Allegation | One thing a person is accused of, with the inquiry's finding on it. |
| `appbase_MisconductAccessGrant` | Misconduct Access Grant | Permission for one user to see a misconduct report, with the reason and who gave it. A flow adds the user to the report's access team and takes them off when the grant ends. |
| `appbase_MisconductInterimMeasure` | Interim Measure | A step taken to protect people while a report is looked into, such as separating workspaces. Reviewed every two weeks. |
| `appbase_MisconductInquiry` | Misconduct Inquiry | A management inquiry or formal investigation into a report, from the fact-finder's assignment to the findings sent to the deciding manager. |
| `appbase_MisconductStatement` | Misconduct Statement | What one person said in an inquiry's interview, with their corrections and signature. |
| `appbase_MisconductCorrectiveAction` | Corrective Action Decision | The deciding manager's decision on what to do about a report's findings, from no action to proposed discipline. |

There are two files, not one. The misconduct report holds the parties, allegations, interim measures, inquiries, statements and corrective action decisions. Discipline is an [adverse action](../../foundation/workforce/DESIGN.md#adverse-actions) in the Workforce foundation, which Performance will use too. It holds the grounds, the material relied on and the replies, and any appeal is Core's Decision Appeal. Only employee relations and the officials involved see it. The action points back to the decision that led to it, and each ground to its allegation.

Allegations and grounds are records of their own, so each one gets its own finding or result. Allegations use Core's Finding Result, and statements use Core's Participation Mode.

The module adds a Misconduct Report lookup to Core's Document and Conflict Declaration. To the foundation's Adverse Action it adds Corrective Action Decision, and to Adverse Action Ground it adds Misconduct Allegation, with forms of its own that show them. It adds Misconduct Report and Adverse Action lookups to [Records Management](../../features/records-management/DESIGN.md)'s Retention Record and Records Search. All of these lookups are [hidden](#hidden-links-to-cases) from people who don't work these cases. Letters are emails and letters regarding the report or action, and tasks are Core's Action Items.

## Flows

- **Misconduct - Set a Report's Deadlines** sets the forward due date to 10 days after receipt.
- **Misconduct - Ask the Manager for a Decision** creates the corrective action decision, due in 60 days, when an inquiry's findings go to the manager. The proposal had this in the flow above, but it starts from a different record, and a flow has one trigger.
- **Misconduct - Give Access to a Report** adds the user on an access grant to the report's access team, and takes them off when their last open grant ends. To move access to someone else, end the grant and add a new one.
- **Misconduct - Start a Closed Report's Retention** and **Misconduct - Start a Closed Action's Retention** start the retention period when Closed Date is set. See [Records Management](../../features/records-management/DESIGN.md#how-a-closed-case-starts-its-retention). They find the schedule items whose Default For is "Misconduct Report" and "Adverse Action".

The flows that keep an action's team, share its appeals and request its personnel action are the Workforce foundation's.

All of them are saved off. The maintainer picks a connection for Core's Dataverse connection reference and turns them on after import. Dates that land on a weekend move to Monday. Core has no holiday calendar, so staff move a date that lands on a holiday.

## People

Every person in a record is a Contact, including contractors who do part of the work. These lookups point to users instead, because they record what someone did in the app, or give them access to do it: Misconduct Report's Received By; Misconduct Access Grant's Granted To and Granted By; Misconduct Inquiry's Fact Finder and Reviewed By; Corrective Action Decision's Confirmed By.

## App and security roles

The Misconduct app is shown to people who hold one of these roles. Hold each one with Core - User.

| Role | Access |
| --- | --- |
| Misconduct - Anti-Harassment Coordinator | Works every misconduct report and the records under it across the business unit, and gives and ends access. Sees no adverse actions. |
| Misconduct - Fact-Finder | Reads the reports they've been given access to, and works their own inquiries and statements. |
| Misconduct - Manager | Creates reports, works interim measures and corrective action decisions, and sees the reports, adverse actions and appeals they own or have been given access to. |
| Misconduct - Employee Relations Specialist | Sees a misconduct report only when given access to it, and works the retention records and searches for discipline. Hold Workforce - Employee Relations Specialist too, which works every adverse action across the business unit. |

- **The report's access team** gives Read and Append To. Sharing cascades to its parties, allegations, interim measures, inquiries, statements and corrective action decisions. Someone on the team sees only the kinds of record their role covers, so managers don't see statements.
- **An adverse action has its own team,** which the Workforce foundation's flows keep: its owner and its proposing, deciding and concurring officials. See [the foundation](../../foundation/workforce/DESIGN.md#adverse-actions). Sharing a report never shares the discipline.
- **Work is assigned.** Give an inquiry to its fact-finder, and a corrective action decision to its manager, by making them the owner.
- **Access grants, conflict declarations and documents** don't come with a report's team. Share a document with the people who need it.
- **The accused and the reporting employee** get no role.

Employee relations specialists who also process the personnel action hold Workforce - HR Specialist too.

## Hidden links to cases

A lookup shows a record's name even to people who can't open it. The lookups this module adds to shared tables are secured columns, and only people with the **Misconduct - Case Links** field security profile read or set them.

- **Add everyone who holds a Misconduct role to the profile,** or a team they're all in. Without it, they can't add a document or conflict declaration to a report, and its lists of those look empty.
- **The profile also covers a report's number.** Dataverse fills it in and nobody can change it, and a rule copies it to the name. Without the profile, people can't start a report or see its number. What the report is about goes in Short Title.
- **Add the account the flows run as,** unless it's a system administrator. Otherwise the retention flows can't see the records they already made. It needs the foundation's **Workforce - Adverse Action Links** profile too.
- **A personnel action's own name and type still say it's a suspension,** because HR has to process it. What's hidden is the link to the adverse action, by the Workforce foundation's own profile.
- **The profile covers reports and adverse actions together.** Someone who works only one kind can see the names of the other through a shared record.

## Later rounds

- Leave placements, discipline settlements and resignation notes, which each have detailed legal limits of their own.
