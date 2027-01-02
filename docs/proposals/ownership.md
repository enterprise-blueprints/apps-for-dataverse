# Who owns a record

[Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [The rule for people](people.md) · [Review of Core](core-review.md#who-sees-what) · [Core's columns](core-columns.md)

**Written December 30, 2026,** at the maintainer's request. **The maintainer approved all seven decisions the same day.** They asked for a general rule: is the owner whoever has the next action, a records administrator, or the person accountable? And which tables should the agency own? Nothing here is built.

## In short

- **The owner is whoever has to move the record forward today.** That's a person, or a team while the work is waiting for one.
- **The owner is about access and work, never a fact.** When someone needs to know later who was accountable, who approved or who did the work, that gets its own column.
- **An administrator isn't the owner.** Their role lets them see every record in their office.
- **The agency should own lists and rules: about 110 of our tables.** A user or team should own everything else.
- **When in doubt, choose user or team.** That can act like an agency-owned table later. The other way round can't be done.

## What the owner does in Dataverse

- **It opens the record.** Someone who owns a record, or is on the team that owns it, [can use it with any level of access](https://learn.microsoft.com/en-us/power-platform/admin/how-record-access-determined), as long as they have a role that covers the table.
- **It decides which office the record belongs to.** That controls who sees it through a role that covers an office. [A setting](https://learn.microsoft.com/en-us/power-platform/admin/wp-security-cds) decides whether the office changes when the owner does.
- **Handing it over can lock the last person out.** The old owner [may lose access](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/security-sharing-assigning), unless the agency turns on a setting that leaves them with full rights.
- **It can change on old records.** When someone leaves, an administrator can [reassign all their rows](https://learn.microsoft.com/en-us/power-apps/user/assign-or-share-records), and that includes closed ones.

**The last one decides it.** Five years later, the owner of a closed case may be someone who never touched it. So the owner can't be our proof of who was responsible.

## The three candidates

| Candidate | The owner? | Why |
| --- | --- | --- |
| Whoever has the next action | **Yes, when the whole record moves to them.** | They need to open and change it |
| | **No, when it's only a step.** | An opinion, a task or a signature is a Review Request, an Action Item or an approval. Otherwise the record bounces around, and people lose sight of it. |
| A records administrator | **No.** | They'd own thousands of records, and "my work" would mean nothing. A role at office level does the job. |
| The person accountable | **Only if they also do the work.** | A director is accountable for a case they may never open. They get a named column. |

## Four kinds of tables

| Kind | Examples | Owned by | Who the owner is |
| --- | --- | --- | --- |
| **Lists and rules** | Holiday, Funding Source, Authorization Type | The agency | Nobody |
| **Things that last** | Agreement, Asset, Subject Site, Position, IT System | A user or team | The team in the office that keeps it up to date. A person only when one person really looks after it. |
| **Work** | Case, request, review, corrective action | A user or team | The person working on it now. A team while it waits in a queue. |
| **Parts of something bigger** | Evidence, a party, a finding, an invoice line | A user or team | The same as the record it belongs to. People see it through that record. |

**A part stays with its parent for one more reason.** Dataverse lets only [one relationship to a table](../dataverse-notes.md) pass on sharing. The parent has to be the one.

### Should the agency own it?

Yes, if all four are true:

1. Everyone who can use the table may read every row.
2. Nobody has work to do on a row.
3. A few people keep the whole list.
4. No row will ever be sensitive.

**If any answer is "not sure", choose user or team.** Giving a role agency-wide Read makes such a table work like a list. But on an agency-owned table [a role reaches every row or none](https://learn.microsoft.com/en-us/power-platform/admin/wp-security-cds), and [that can't be changed later](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/types-of-entities).

Microsoft is previewing a third way, where a role can cover rows by the value in a column. It isn't meant for real use yet, so nothing here depends on it.

## When a fact needs its own column

**Add a column for a person when any of these is true:**

- Someone will ask later who it was.
- A rule compares it, such as "nobody approves their own".
- It can be a different person from the owner on the same day.

So a Quality Review keeps its Reviewer, even though the reviewer also owns it. A public records request needs no specialist column, because nobody asks later. Its messages and decisions already say who acted.

## Rules to build in

1. **A person who asks keeps sight of what they asked for.** Creating a request makes them its owner. Assigning it to staff can then hide it from them. So the app shares it back, to read only. *Found December 30, 2026:* sharing a case also shares the records under it, and the [access test](access-test.md#what-a-requester-sees) shows two safe ways.
2. **An approver doesn't become the owner.** They get in through their role or by sharing, and Approved By records it.
3. **A rule never checks the owner alone.** "Nobody approves their own" compares the approver with whoever did the work, since the owner can be changed first.
4. **Every flow that creates a record sets its owner.** Otherwise the account the flow runs as owns it, and staff can't see it.
5. **New work goes to a team, and a person picks it up.** A record is never left with someone who's gone.
6. **When a case changes hands, the last owner's parts of it go too.** Parts other people own stay with them. A flow also adds the new owner to the case's team and takes the last one off, because otherwise [they can't open those parts](access-test.md#a-new-owner-cant-open-whats-already-in-the-case). Dataverse has [a setting for this](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/configure-entity-relationship-cascading-behavior), and 79 of our 85 sharing relationships don't pass on a new owner at all today.
7. **Leave the setting that shares records with the last owner off.** It gives them every right, including delete.

## Every table that the agency should own

| Where | Tables |
| --- | --- |
| Core, new (8) | Holiday, Funding Source, Financial Classification, Time Code, Emergency, Public Body, Strategic Goal, Signing Authority |
| Core, built (24) | Clearance Level, Competency, Compliance Framework, Compliance Framework Category, Compliance Requirement, Content Template, Country, Credential Type, Fiscal Period, Grade-Rank, Job Series, Judicial District, Language, Legal Authority, Legal Amendment, Legal Cross-Reference, Location, Organization Unit, Organization Unit Type, Pay Grade, Personnel Type, Product, Program, State or Province |
| Shared features (13) | Notice Rule (*added January 1, 2027*), Fee Schedule Item, Contact Topic, KM Category, KM Item Type, Process Template, Process Step, Records Schedule, Records Schedule Item, Shift Location, Shift Role, Shift Rotation Pattern, Shift Template |
| Foundations (17) | Case Type, Authorization Type, Authorization Requirement, Regulatory Deadline, Inspection Type, Inspection Checklist Item, Asset Type, Job Classification, Personnel Action Type, Leave Type, Workforce Audience, Bargaining Unit, Rating Scale, Rating Level, Component Type, Technology Type, Hosting Location |
| Oversight and Technology (15) | Evidence Type, Evidence Storage Location, Investigative Category, Investigative Issue, Investigative Party Role, Investigative Referral Type, Investigative Type, Engagement Template, Engagement Template Step, Disclosure Report Type, Control Baseline, IT Catalog Item, Service Target, Risk Level Rule and Weakness Fix Rule (*both added December 31, 2026*) |
| Administrative (14) | Request Type and Request Question (*the second added January 1, 2027*), Directive Type, Executive Item Type, Executive Item Review Rule, Legal Matter Type, Board Meeting Rules, Project Criterion, Project Work Item Type, Records Request Track, Records Exemption, Event Type, Partner Topic and Communication Channel (*both added January 1, 2027*) |
| Workforce (21) | Vetting Standard, Training Requirement, Training Requirement Item, Appraisal Program, Appraisal Cycle, Standard Element, Retirement Plan, Agreement Article, Grievance Procedure, Procedure Step, Unit Status Change, Pay Period, Travel Purpose, Travel Rate, Expense Category, HR Benefit Plan, HR Benefit Option, HR Benefit Coverage Level, HR Benefit Rate, HR Benefit Eligibility Rule, HR Benefit Enrollment Period |
| Regulatory, Property, Public services and Human services (13) | Zone, Inspection Program, Maintenance Response Target, Vehicle Rate, Asset Disposal Rule, Eligibility Rule, Benefit Type, Civil Rights Rule. Also Program Service and Waiting List Preference, *both added December 31, 2026,* and Recreation Program, Rental Space and Recreation Pass Type, *all added January 1, 2027.* |
| Financial (1) | Coverage Requirement (*added January 1, 2027*) |

**Everything else is owned by a user or team.** Seven that look like lists aren't:

| Table | Why not |
| --- | --- |
| Organization Initiative | A project manager keeps their own |
| Document | Some are private |
| Board Seat | A clerk keeps their own board's |
| Performance Measure | Each office keeps its own |
| Auditable Area, Control | Auditors and control owners each work on theirs |
| Counsel Rate | What a law firm charges isn't for everyone |
| IT Entitlement | It says how to reach sensitive systems |

## What this changes

### In the approved Core columns

[Decision 4](core-columns.md#decisions) said the owner is the person responsible for an agreement, a corrective action or a risk. **It stands, with one fix:**

| Table | Who owns it | What's added |
| --- | --- | --- |
| Corrective Action | The person fixing it. A team in that office until someone's named. | **Completed By,** a lookup to User. The checker can't be that person. The office already has its own column. |
| Agreement | The person who looks after it, or their team | Nothing. It names the office, and the document shows who signed. |
| Risk Item | The person watching it, or their team | Nothing |

**The other work and lasting tables in Core:**

| Owner | Tables |
| --- | --- |
| The person or team doing the work | Funding Confirmation and Disbursement (the finance team), Review Request (the office that was asked), Decision Appeal, Quality Review, Safety Incident (the safety office), Agency Loss (whoever handles the claim, *added January 1, 2027*), Place Booking (whoever made the booking, or their office's team, *added January 1, 2027*), Required Report, Formal Decision |
| The person whose record it is | Time Entry, Conflict Declaration |
| The office that keeps it | Subject Site, Site Party, Financial Assurance, Risk Acceptance, Item Held (the office that takes it back), Recusal (the ethics office), Credential Assignment, Privacy Consent, Organization Initiative, Document |
| The same as its parent | Corrective Action Date Change, Quality Review Error, Initiative Estimate |

### In the modules that are built

**Almost every table we have belongs to a user or team: 367 of 373.** That includes Country and Pay Grade. Of the 57 lists above that are built, 51 are set that way.

| Choice | For | Against |
| --- | --- | --- |
| Rebuild them as agency-owned | Matches the rule. No owner to keep. | Core's 24 lists alone have 315 lookups pointing at them, and each one would be rebuilt too |
| **Leave them, and treat them as lists** | Nothing to rebuild. Our roles already let everyone read them. | Each row still has an owner that means nothing |

**I'd leave them.** Get it right on new tables, and on any list that's rebuilt or moved anyway, as Funding Source, Financial Classification and Time Code will be. For the rest, one "Reference Data" team owns every row, so nobody's departure matters.

## Decisions

Every decision is approved.

1. **The owner is whoever moves the record forward today,** a person or a team. *Approved.*
2. **The owner is never the proof of who did something.** Facts get their own column. *Approved.*
3. **Sort every table into the four kinds,** and use the four questions for agency-owned ones. *Approved.*
4. **Use the list above** for the tables the agency owns. *Approved.*
5. **Build in the seven rules.** *Approved.*
6. **Add Completed By to Corrective Action.** *Approved.*
7. **Leave the 51 built lists as they are,** owned by one team. *Approved.*

## What hasn't been checked

- **Handing over a case was tested on December 30, 2026.** Passing on the last owner's parts works, but the new owner still can't open parts that a colleague made. The [access test](access-test.md#a-new-owner-cant-open-whats-already-in-the-case) shows that adding them to the case's team opens the rest, and that's approved.
- **Teams.** A team needs a role of its own before it can own a record. Who sets up a team for each office, and how it matches our Organization Unit, isn't designed.
- **Offices.** An agency with several business units has to decide whether a record's office follows its owner. That's the same open question as [Oversight's shared records](oversight.md#who-sees-the-shared-records).
- **The lists.** I sorted them from what each design says a table holds. Each one gets a last look when its columns are written.
