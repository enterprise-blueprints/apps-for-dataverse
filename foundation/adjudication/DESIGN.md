# Adjudication Foundation: design notes

[Design conventions](../../docs/design-conventions.md) · [Crosswalk with the library](../../docs/crosswalks/adjudication.md) · [First round proposal](../../docs/proposals/adjudication-first-round.md)

Notes for anyone implementing or extending this solution. The Adjudication foundation holds the records every adjudication forum shares: agency appeals boards, administrative law judge (ALJ) hearing offices, trial courts and appellate courts. It's a [foundation solution](../../docs/design-conventions.md#foundation-solutions), so it depends only on Core, and domain modules build on it:

- [Appeals](../../adjudication/appeals/DESIGN.md) adds what only appeals need, such as the decision under review, issues, findings and review petitions.
- [Court Case Management](../../adjudication/court-case-management/DESIGN.md) adds what state and local trial courts need for civil, family and probate cases, such as service, defaults, dispositions by claim, judgment awards, writs, protection orders, mediation, fiduciary reports and bonds. Criminal Case Processing, Court Financials and Jury Management come after it.

The foundation ships tables, forms, views, flows and security roles, but no app. Each domain module's app shows the foundation's tables next to its own.

## Tables

All table names start with `appbase_Adjudication`. Every table has `appbase_Name`, an owner and Dataverse's own status, and every record under a case looks up the case in `appbase_AdjudicationCase`.

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_AdjudicationCaseType` | Case Type | The rules for one kind of case: the forum, its category, time standards, permitted results, filing fee and governing authority. Organization-owned reference data. |
| `appbase_AdjudicationCase` | Adjudication Case | A matter before a board, office or court. Its name holds the caption, or only its number once access to the case is limited. |
| `appbase_AdjudicationParty` | Case Party | One person's or organization's role in a case, with how they want papers served |
| `appbase_AdjudicationRepresentation` | Representation | Who acts for a party, from when to when, with their bar admission |
| `appbase_AdjudicationFiling` | Filing | Something a party or the agency submits, with its receipt time and whether it was accepted |
| `appbase_AdjudicationDocketEntry` | Docket Entry | The case's official register of actions |
| `appbase_AdjudicationSession` | Calendar Session | A block on a calendar that hearings are scheduled into |
| `appbase_AdjudicationHearing` | Hearing | One scheduled hearing in a case, and what happened to it |
| `appbase_AdjudicationMotion` | Motion | A party's procedural request, with its own status |
| `appbase_AdjudicationOrder` | Case Order | An order, such as a ruling on a motion, a protection order or an appointment |
| `appbase_AdjudicationDecision` | Decision | A decision, from draft to signed and issued |
| `appbase_AdjudicationDelivery` | Delivery | One attempt to send a decision or order to a party |
| `appbase_AdjudicationAssignment` | Adjudicator Assignment | A board member, ALJ or judge assigned to decide a case, for a dated interval |
| `appbase_AdjudicationConflictDeclaration` | Conflict Declaration | An adjudicator's signed declaration of any conflict of interest |
| `appbase_AdjudicationDeadline` | Deadline | A due date the rules set from an event, such as the time to respond after service, and whether it was met |
| `appbase_AdjudicationCondition` | Condition | Something an order requires a party to do, such as a parenting class or a payment, and whether it was met |
| `appbase_AdjudicationAppearance` | Appearance | One person at one hearing: whether they came, how they took part and when they checked in |
| `appbase_AdjudicationInterpreterRequest` | Interpreter Request | One person's need for an interpreter at one hearing, and its booking |
| `appbase_AdjudicationAccommodationRequest` | Accommodation Request | A disability accommodation request and its decision, seen only by the people deciding and arranging it |
| `appbase_AdjudicationAccessRestriction` | Access Restriction | A law, rule or order that closes a case, filing or document, who may still see it, and until when |
| `appbase_AdjudicationInternalNote` | Internal Note | A judge's or staff member's note on a case, hearing or session, kept out of the record and read only by the people its author chooses |

"Adjudication Case" avoids Dataverse's own Case table, and "Case Party" and "Case Order" avoid the vague "Party" and Dynamics 365 Sales' Order table. Investigations also has a table called Conflict Declaration, so an environment with both shows two tables of that name.

### Choices that show where a record is

| Table | Column | Values |
| --- | --- | --- |
| Adjudication Case | Case Status | Received, Docketed, Served, At Issue, Active, Decided, Dismissed, Reopened, Closed |
| Calendar Session | Session Status | Scheduled, Held, Cancelled |
| Hearing | Hearing Status | Scheduled, Held, Postponed, Cancelled, Withdrawn, No Show |
| Motion | Motion Status | Pending, Under Advisement, Granted, Granted In Part, Denied, Withdrawn, Moot, Returned |
| Case Order | Order Status | Draft, Signed, Issued, Vacated, Expired |
| Decision | Decision Status | Draft, In Review, Returned, Signed, Issued, Superseded |
| Delivery | Delivery Status | Pending, Delivered, Returned, Failed |
| Adjudicator Assignment | Eligibility Status | Declaration Pending, Eligible, Recused, Disqualified |
| Deadline | Deadline Status | Open, Met, Missed, Extended, Vacated |
| Condition | Condition Status | Open, Met, Excused, Not Met |
| Appearance | Appearance Status | Expected, Checked In, Appeared, Did Not Appear, Excused |
| Interpreter Request | Interpreter Status | Requested, Booked, Confirmed, Provided, Not Provided, Cancelled |
| Accommodation Request | Accommodation Status | Received, Decided, Arranged, Withdrawn |
| Access Restriction | Restriction Status | In Effect, Ended |

Case Status's middle value is Active rather than the library's "In review", because a trial court's open case isn't "in review". Served and At Issue are for trial courts, whose time standards and caseflow reports treat a case differently before the other side is served and has answered. Reopened is for a case that comes back after it was decided or dismissed, such as when a default is set aside. Appeals doesn't use those three. Party Role covers family and probate cases too: Protected Party, Minor Child, Person Under Guardianship, Guardian, Conservator, Personal Representative and Interested Person. Order Type has Protection Order, Custody Order and Appointment Order, and Deadline Type has Review, for a date the court must look at a case again, such as a minor ward's eighteenth birthday. Adjudication Result (`appbase_adjudicationresult`) is shared: a decision's result, the results a case type permits, and in Appeals each finding's result and what became of a challenged finding.

The foundation's 40 choices are global and start with `appbase_adjudication`. Their values run in one series from 147130000. The foundation also uses Core's Yes or No, Priority, Case Relationship Type, Method Of Contact, Item Acceptance Status, Payment Status and Participation Mode.

### Records that replace or follow other records

Several tables keep history by pointing to the record they replace instead of overwriting it:

- A corrected filing points to the one it **replaces**, and both stay on the docket.
- A rescheduled hearing points to the hearing it **replaces**, with a **change reason**.
- A later decision on the same case points to the decision it **replaces**.
- A substituted party points to the party it **substitutes for**, and to the order that approved it.
- A retried delivery is a new delivery with the next **attempt number**; the failed one stays.
- A correcting docket entry points to the entry it **corrects**, and the earlier entry stays.
- An opposition or reply filing points to the motion it **responds to**.

Received Date Time on the case and on each filing records when it arrived, and never changes. A motion's Submitted Date Time records when it was submitted for decision, which starts the count of days under submission.

## People

Following the [people convention](../../docs/design-conventions.md#people), the parties, representatives, filers, court reporters, bailiffs and delivery recipients are contacts or accounts.

These lookups point to users on purpose, because they record an app user's own action or the official who rules and signs in the app ([the convention's exception](../../docs/design-conventions.md#people)):

| Table | User lookups |
| --- | --- |
| Adjudicator Assignment | Adjudicator, Assigned By |
| Conflict Declaration | Declared By |
| Calendar Session | Presiding Official |
| Hearing | Presiding Official |
| Motion | Assigned To, Ruled By |
| Case Order | Signed By |
| Decision | Prepared By, Signed By |
| Docket Entry | Entered By |
| Accommodation Request | Decided By |

## Who sees a case

The case has an access team, **Adjudication Case Team**, with read, write, append and append to. Its relationships to the records under it cascade Share, Unshare and Reparent, as Investigations' do, so someone on the team sees the whole case, including records added later. Conflict declarations sit under the adjudicator assignment, and that relationship cascades too.

The flow **Adjudication - Add Eligible Adjudicators to the Case Team** keeps the team in step with the assignments. When an assignment is added or changes, it checks the adjudicator's assignments on the case. If one is active, has no end date and is Eligible, it adds the adjudicator to the team. Otherwise it takes them off. That's how a recused member loses access to the draft decision. The flow uses Core's Dataverse connection reference, so it runs once a connection is picked and it's turned on.

Two columns are secured, so only people with the **Adjudication - Restricted Information** field security profile read them: an assignment's Restricted Reason, which explains a recusal and stays out of the public history, and a declaration's Declared Conflicts. An administrator adds the users or teams who need them to the profile.

Case Access (Public, Masked, Confidential, Sealed) records how open the case is to the public. It doesn't change who can see the record inside the court; sharing and the roles do that. A flow keeps it in step with the case's access restrictions.

Accommodation requests and internal notes are the exceptions to the case team. Their relationships to the case don't cascade sharing, so the team doesn't see them, but they're deleted with the case. An accommodation request is seen by the clerk who took it, the Access Coordinator, and anyone the coordinator shares it with, such as the judge who decides it. An internal note is seen by its author and the people on its own access team, **Internal Note Readers**, which gives Read. Adding someone to a team requires their roles to hold every right the team gives, so a reader needs Read on internal notes.

## Security roles

| Role | For |
| --- | --- |
| Adjudication - Docket Clerk | Opens cases and keeps their records: parties, representations, filings, the docket, calendar sessions, hearings, motions, orders, conditions, deadlines and deliveries. Works on cases they own or are on the team for, and reads decisions and assignments there. Reads the calendar across the business unit. |
| Adjudication - Adjudicator | Works on the cases whose team they're on: drafts and signs decisions and orders, rules on motions, holds hearings, and signs their own conflict declarations. Reads the calendar across the business unit. |
| Adjudication - Supervisor | Runs the office or court: everything across the business unit, including Delete, Assign and Share, assigns adjudicators, reads conflict declarations, and keeps the case types. It doesn't see accommodation requests or other people's internal notes. |
| Adjudication - Access Coordinator | Books interpreters and decides or arranges accommodation requests for every hearing in the business unit, and reads the cases, parties, hearings, sessions and appearances there. The only role that sees accommodation requests it didn't take. Held with Core - User. |

Staff roles work at User depth, so they reach a case they don't own through its team. Every role reads case types across the organization. Calendar sessions are read across the business unit by every role, because scheduling a hearing needs the whole calendar. Domain modules ship their own roles for their own tables.

## Work on a case

Work on a case, such as reviewing a filing or drafting a section, is a Core Action Item regarding the case. The case has activities enabled for that.

A **Deadline** is different: it's a due date that a rule sets from an event in the case, such as 30 days to respond after personal service. It points to the docket entry it runs from, the party that must act (blank when the court must), and any order that extended it. Extended To Date keeps the original Due Date, and Deadline Status records whether it was met, missed, extended or vacated. Court Case Management computes response deadlines from service; Appeals will use deadlines for briefing schedules. Deadlines sit under the case, so the case team sees them, and every foundation role works on them as it does on motions.

A **Condition** is something an order requires one party to do, such as finish a parenting class, file a document before the next hearing or pay an amount. An order can set several, for different parties, so each is its own record with its order, responsible party, type, provider, due date and the proof that it was met. It stays Open until the court records it as Met, Excused or Not Met, and the **Conditions Past Due** view is the judge's list of open conditions whose due date has passed. Conditions replace the single compliance due date, status and responsible party Case Order had. They sit under the case, and the foundation's roles work on them as they do on deadlines.

## Records and public copies

A case's Records tab lists its retention records and records searches, and a decision or an order lists its public releases, all from [Records Management](../../features/records-management/DESIGN.md). **Adjudication - Start a Closed Case's Retention** starts the retention period when Closed Date is set. See [how that works](../../features/records-management/DESIGN.md#how-a-closed-case-starts-its-retention).

- **The schedule item follows the case type.** The flow finds the item whose Default For is the case type's name, such as "Small Claims". A case type with no item gets a retention record with no item, and the Closed Files With No Schedule Item view lists it. The flow doesn't guess, because the wrong item could destroy a file too early.
- **A judgment that's kept longer than its file** gets a retention record of its own, with the document in Document. The flow leaves that one alone.
- **A limited case shows only its number here.** A rule changes a case's name to its number once Case Access is Masked, Confidential or Sealed, so a retention record or search no longer shows a sealed case's caption to everyone who can read it. A case with no number keeps its caption, so give it a number first. When access opens again, type the caption again.
- **Its parties catch up when they're saved.** A rule can't reach the records under a case, so a party's name changes the next time its case, person, organization or role is saved. A flow will do it when the case's access changes. The same goes for a filing entered before its case has a number, until its case or kind is saved.

## Participation and confidentiality

An **Appearance** records one person at one hearing: a party, a representative, a witness or an interpreter, how they took part (in person, by video or by telephone), when they checked in, whether they appeared from custody, and whether they appeared. The flow **Adjudication - List Who's Expected at a New Hearing** adds an Expected appearance for each current party when a hearing is created, so the courtroom clerk checks them in, and the Did Not Appear view counts failures to appear.

An **Interpreter Request** is one person's need for an interpreter at one hearing, in a language from Core's Language table. The same flow adds one for each party whose contact needs an interpreter, in their preferred language. The coordinator books and confirms the interpreter, and the Not Confirmed, Hearing in 7 Days view is their list. A booking the interpreter cancels goes back to Requested. When a hearing is postponed, cancelled or withdrawn, **Adjudication - Cancel Interpreter Requests When a Hearing Is Called Off** cancels its open requests; the rescheduled hearing is a new hearing and gets new ones.

An **Accommodation Request** is taken in any form at any time, records the person's own words, and is decided with written reasons. The Denials Without Reasons view catches a denial that has none.

An **Access Restriction** closes a whole case, a filing or one document, by statute or rule, by order or by case type. It records who may still see it and when or on what outcome it ends. **Adjudication - Apply an Access Restriction** sets the case's Case Access to the strictest whole-case restriction in effect and a filing's Is Public to No while a restriction on it is in effect, and **Adjudication - End Access Restrictions on Their Scheduled End Date** ends restrictions once a day, at 11:00 UTC, which is early morning across the 50 states. A restriction on a filing or a document leaves Case Access alone, so a case marked Confidential by hand stays that way. When the last whole-case restriction ends, the case becomes Public, so record a case type's own confidentiality as a restriction too. Nothing public reads them yet; a public search or a copy request would.

An **Internal Note** is a judge's or staff member's note on a case, hearing or calendar session. It never reaches the docket. Its author adds readers to its access team, and a reply points to the note it answers.

A Case Party's **Notice Role** marks who the law requires to get notice, such as an estate's heirs, and **Address Confidential** marks a party whose service address is a substitute, such as the state's address confidentiality program, so no letter shows it to another party.

## Later rounds

- **The record:** record versions, index entries, document versions and citations to a page, record transfers, receipts, exchange items and resolutions.
- **Hearings, groups and publication:** participation events (waiting and reconnecting), group proceedings, the public docket and precedential designations.
- **Shared patterns:** letters, fees, quality reviews and public contacts, as Shared features or Core records that every domain can use.
