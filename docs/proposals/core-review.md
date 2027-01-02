# Review: everything headed for Core

[Backlog](../backlog.md) · [Shared patterns and build order](patterns-and-build-order.md) · [The remaining domains](remaining-domains.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day.** Nothing here is built. The designs each added to Core one at a time. This puts all of it in one list, to catch overlaps before the first table is built.

## In short

- **Core would go from 39 tables to 56.** The designs add 22 and remove three. This review adds one more and removes three others. *Changed December 30, 2026:* it's 57, with [Initiative Estimate](projects-and-benefits.md#core-one-table-for-estimates) in step 10. The [table review](table-review.md) then adds [Signing Authority and Required Report](table-review.md#two-tables-for-core), which makes 59.
- **The 22 hold up.** Each has at least three domains behind it, or supports a table that does. I found no two that do the same job.
- **Two things have to be built earlier than planned:** the link from a user to their contact, and Emergency.
- **Who can see each table has to be settled first,** because Dataverse [can't change how a table is owned](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/types-of-entities) after it's created.
- **Two names clash** with tables Microsoft already has, and one clashes with our own Audits design.

## What's coming

| Step | Table | What it's for | Comes from |
| --- | --- | --- | --- |
| 1 | [Decision Appeal](public-services.md#decision-appeal) | A decision someone challenges | Misconduct |
| 1 | [Holiday](patterns-and-build-order.md#deadlines-and-the-days-they-count) | Days that don't count toward a deadline | New |
| 3 | [Funding Source](financial.md#core-three-records) | A fund or appropriation | Financial Management |
| 3 | [Funding Confirmation](financial.md#core-three-records) | Whether the money is there | New |
| 4 | [Recusal](oversight.md#core-one-new-record) | What a person has to stay out of | New |
| 4 | [Corrective Action, and its date changes](internal-controls.md#core-one-record-for-fixing-what-was-found) | Something this agency has to fix. Two tables. | Investigations, and new |
| 4 | [Time Code, Time Entry](time-and-travel.md#core-hours-worked) | Hours worked, and what they're charged to | Time, Travel & Expenses |
| 4, was 11 | [Emergency](emergency-management.md#core-one-new-table) | The disaster a cost belongs to | New |
| 5 | [Financial Classification](financial.md#core-three-records) | What kind of spending it is | Financial Management |
| 5 | [Disbursement](money-in-and-out.md#core-money-going-out) | One amount to pay | New |
| 5 | [Review Request](correspondence-and-legal-matters.md#core-one-table-for-asking-another-office) | Another office's review of a draft | New |
| 6 | [Public Body](boards-and-commissions.md#core-one-new-table-and-a-wider-one) | A board or commission | Member Organizations |
| 6 | [Site, Site Party](places-and-public-comment.md#sites-move-to-core) | A place outside the agency, and who runs it | New |
| 6 | [Financial Assurance](places-and-public-comment.md#bonds-and-insurance-one-table-in-core) | A bond, policy or deposit | New |
| 7 | [Item Held](agency-property.md#how-the-clearance-list-learns-what-someone-holds) | Something a person has to give back | New |
| 7 | [Goal](strategic-planning.md#core-one-new-table) | A result the agency wants | New |
| 8 | [Quality Review](public-services.md#quality-review) | A check of finished work | New |
| 9 | [Safety Incident](workplace-safety.md#core-one-record-for-what-happened) | An event that hurt someone or something, or nearly did | New |
| 12 | [Risk Acceptance](system-authorization.md#core-move-risk-acceptance-there) | A risk or exception accepted until a date | New |

**Steps** are from the [build order](patterns-and-build-order.md#a-build-order). The first step that needs a table builds it.

**Seven tables already in Core change:**

| Table | Change | Step |
| --- | --- | --- |
| [Agreement](money-in-and-out.md#what-changes-in-cores-agreement) | Who pays, an owner, the next review, signature dates, the law, a public link, more types and one more status | 5 |
| [Formal Decision](boards-and-commissions.md#core-one-new-table-and-a-wider-one) | The board, who asked, the date needed, the staff recommendation, and the result with any conditions | 6 |
| [Compliance Requirement](system-authorization.md#core-move-risk-acceptance-there) | Loses its status | 6, before Inspections uses it |
| Credential Assignment | [Continuing education hours](personnel-and-learning.md) | 7 |
| Program and Organization Initiative | [Links to Goal](strategic-planning.md#core-one-new-table) | 7 |
| [Risk Item](internal-controls.md#cores-risk-record-needs-work) | A response, an owner, the next review, and marks for kinds of risk | 12 |
| [Privacy Consent](human-services.md#privacy) | Who receives the information, what it covers, and who asked | 18 |

## What I found

### Two things are needed sooner

**The link from a user to their contact** was planned for Learning, Performance and Retirement, in step 7. But Recusal needs it in step 4. A recusal names a contact, and a case gets assigned to a user, so nothing can compare the two without the link. The rule that nobody approves their own hours needs it too. It's small, so it should be in step 1.

**Emergency** was planned for step 11. Time Code points to it in step 4, and contracts and grants would use it in step 5. It's a small table, so build it with Time Code.

### Three names clash

| Name | Clashes with | What I'd do |
| --- | --- | --- |
| Goal | [A Dataverse table called Goal](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/reference/entities/goal) | Call it **Strategic Goal** |
| Site | [A Power Pages table called Site](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/reference/entities/powerpagesite), which the [portals](portals.md) would bring in | Call it **Subject Site:** the place a case is about |
| Quality Review | A table [planned in Audits](oversight.md#audits), for how well the audit office itself works | Call that one **Audit Quality Check.** Its Quality Deficiency becomes a Corrective Action, which has the same cause, fix and owner. |

The first two would still work. But anyone building a view or a flow would see two tables with one name and have to guess. Our Position table already has this problem.

### Quality Review needs a second table

One piece of work can have several errors, and the library sends each one that affects a person to be corrected. So each error needs its own row: what it was, whether it affects a person, who corrects it, and when that was done.

### Three more tables can leave

[After Action Report](emergency-management.md#core-one-new-table) moves out, and [Analysis and Impact](internal-controls.md#cores-risk-record-needs-work) go. Those are approved. I'd add:

- **Discussion Item.** Only Member Organizations' motions use it, and [Boards and Commissions](boards-and-commissions.md) replaces that module. It goes then.
- **Personal Information and Personal Information Type.** Nothing uses them. They hold any private fact about a person as typed text, so they invite people to store Social Security numbers. A [privacy program](../domain-list.md) wouldn't need them either, since it tracks where such data is kept and not the data.

### Pairs that look alike and aren't

| Pair | The difference |
| --- | --- |
| Review Request and Formal Decision | Advice, and the final answer |
| Recusal and Conflict Declaration | Stands until it ends, and is about one case |
| Corrective Action and Risk Acceptance | Fixing it, and living with it |
| Funding Confirmation and Disbursement | Is the money there, and pay it |
| Emergency and Safety Incident | A storm, and one person hurt in it |
| Subject Site and Location | Their place, and ours |
| Strategic Goal and Organization Initiative | The result, and the work to get there |

## Who sees what

**A table is owned either by the whole agency or by a user or team.** With the first, a role reads all of it or none. This can't be changed later, so it's the one choice to get right now.

| Group | Tables | Owned by | What Core - User gives |
| --- | --- | --- | --- |
| **Everyone reads it** | Holiday, Public Body, Funding Source, Financial Classification, Time Code, Emergency, Strategic Goal | The agency | Read all |
| **Everyone reads it, and only its office changes it** | Place Booking (*added January 1, 2027*) | A user or team | Read all |
| **Your own, and what's shared with you** | Funding Confirmation, Review Request, Corrective Action and its date changes, Risk Acceptance, Quality Review and its errors, Item Held, Time Entry, Safety Incident, Subject Site, Site Party, Financial Assurance | A user or team | Your own rows |
| **Only the people who handle it** | Decision Appeal, Disbursement, Recusal, Agency Loss (*added January 1, 2027*) | A user or team | Nothing |

**Module roles open it up from there.** An inspector's role could read every site in the office, for example. Our [conventions](../design-conventions.md#security-roles) say a role covers only its own solution's tables. Court Case Management's mediator role already reaches the foundation's cases, so I'd change the rule: a role may also cover tables in the layers below it.

**Recusal needs care.** A list of companies each official has to avoid says something about their money. So a flow should check it and answer only "clear" or "recused".

**Agreement should close.** Everyone can read every agreement today. That was fine for reference data. It isn't once the table holds civil rights agreements and links between secure systems.

## Rules for every new Core table

1. **One set of names for an approval:** Approval Status, Approved By, Approval Date and Approval Notes. Today 26 tables say Approval Date and nine say Approved Date in some form. A decision about someone outside the agency keeps Decision Status and Decision Date.
2. **A person or an organization is always two lookups,** ending in Person and Account, with only one filled in. Disbursement, Decision Appeal, Recusal, Site Party, Financial Assurance and Privacy Consent all need this.
3. **One lookup for each role.** Time Entry has four pairs that name the same role as both a contact and a user. It should keep the contact whose hours they are, and the user who approved them.
4. **A plain title,** because a lookup shows a record's name even to someone who can't open it.
5. **Funding Source is a lookup.** 18 columns hold it, or a cost center, as text. Each changes when its module is next worked on.

## Should Core be split?

**No.** 56 tables is a lot, but each app shows only the ones it uses. Splitting off money, for example, would make a new Shared feature. Fees and Debts would need it, and features can't depend on each other.

**Review all the columns together, and build in steps.** Seeing the 23 new tables side by side is how the names stay consistent. Building each one only when a module needs it means every table gets tried right away.

## Decisions

The maintainer agreed to all 11 as recommended on December 30, 2026, and asked for a closer look at the [general rule for people](people.md).

1. **Keep the 22 approved tables in Core,** and don't split it. *Approved.*
2. **Link users to contacts in step 1,** and build Emergency in step 4. *Approved.*
3. **Rename Goal to Strategic Goal and Site to Subject Site.** *Approved.*
4. **Rename Audits' Quality Review to Audit Quality Check,** and use Corrective Action for its deficiencies. *Approved.*
5. **Add a Quality Review Error table.** *Approved.*
6. **Remove Discussion Item, Personal Information and Personal Information Type.** *Approved.*
7. **Set ownership and access in three groups,** as above. *Approved.*
8. **Let a role cover tables in the layers below its own.** *Approved.*
9. **Stop everyone from reading every agreement.** *Approved.*
10. **Use the five rules** for each new Core table, and add them to the conventions. *Approved.*
11. **Review all the columns at once, before step 1.** *Approved.*

**One older question comes back.** The [time zone setting](time-zone-setting.md) is on hold. Step 2 counts working days, and without it a flow that runs in the evening can start from the wrong day. It's worth deciding before then.

## What hasn't been checked

- **The columns.** The designs describe them in words. Most have no types, choices or lengths yet.
- **The three access groups.** They come from reading each design. Nobody has tried them in Dataverse.
- **What the library calls these records.** Several aren't in it yet, and the names should match.
- **How a flow would check a recusal** quickly enough while someone waits to assign a case.
