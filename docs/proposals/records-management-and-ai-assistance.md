# Proposal: Records Management and AI Assistance

[Domain alignment](domain-alignment.md) · [Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

**Proposed and approved December 29, 2026.** All eight decisions were approved as written. [Records Management](../../features/records-management/DESIGN.md) is built, with six flows instead of the five planned here, and its design notes describe it as it is now. Investigations, the Adjudication foundation, EEO and Misconduct are connected to it. 

**AI Assistance is on hold.** On December 29, 2026 the maintainer decided that Microsoft Agent 365 suits this kind of governance better. Agent 365 is a register and control plane for an organization's agents, including other vendors'. The AI Assistance design below stays for reference. If a module ever gets an agent of its own, come back to one question first: where to keep what a person decided about each suggestion on a case, which the library asks for.

The [domain alignment](domain-alignment.md#3-shared-patterns) approved two new Shared features that every library domain uses: Records Management, for keeping, holding, searching and publishing records, and AI Assistance, for what AI agents suggest and what people decide about it. This proposal says what each one holds, column by column, how the modules connect to them, and what the library should change to match.

## In short

- **Records Management has seven tables:** records schedules and their items, retention records, holds and the files they cover, records searches, and public releases.
- **AI Assistance has three:** a register of AI agents, their tested versions, and their suggestions.
- **A suggestion should be an ordinary table, not an activity.** This changes one detail of the approved alignment. Activities share one set of privileges, so a report on every suggestion would need a role that can also read everyone's email.
- **A hold should be a record of its own.** The library keeps one hold on each retention entry, but one lawsuit can hold many files, and one file can be under several holds.
- **Build Records Management first,** and connect it to the modules already built from the library. Build AI Assistance after it, with Investigations as its first user.
- **The app never deletes a file by itself.** It records that disposal was approved and done. People delete the records.

## What the library asks for

The four patterns have the same fields in every domain that uses them. Each domain adds only a link to its own record, and a few add fields of their own, mostly to public releases.

| Library pattern | Domains using it | What it requires |
| --- | --- | --- |
| Records retention | 21 | A file is destroyed or transferred only when its schedule allows, no hold is open and an authorized person approves. Each disposal is recorded with the schedule item it followed. |
| Records searches and holds | 20 | Each search records where the custodian looked, the terms used and what was found, even when nothing was. The records a request names stay on hold until the requester releases them. |
| Public release | 8 | Only an approved copy is published. A correction becomes a new edition that says what changed and which edition it replaces. |
| AI assistance | 21 | A suggestion stays marked as one until a named person accepts, changes or rejects it. Only that person's action changes a record, a route or a deadline. |

The library also describes 44 AI agents across the 21 domains, and each one names what it never does and who checks it. Its control for them requires a test before use and after every change, a comparison of results across the groups of people affected, and switching an agent off after a serious incident. In the request for information behind the [Board of Appeals](https://enterprise-blueprints.github.io/#appeals) domain's AI assistance, the Department of Veterans Affairs asked for a register of every AI function, with its use, data, checks and guardrails.

## Records Management

The solution is `appbase_recordsmanagement`, "App Base - Records Management", in `features/records-management`. It depends only on Core.

### Records Schedule (`appbase_RecordsSchedule`)

An approved schedule that says how long kinds of records are kept, such as General Records Schedule 2.3 or a state's own schedule. Organization-owned reference data.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | |
| Schedule Number | Text, required | Such as GRS 2.3 |
| Legal Authority | Lookup to Legal Authority | Core |
| Document | Lookup to Document | Core. The schedule itself. |
| Approved Date, Superseded Date | Date | |
| Description | Long text | |

### Records Schedule Item (`appbase_RecordsScheduleItem`)

One kind of record on a schedule, with its period and what happens at the end. Organization-owned reference data.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | Such as "EEO formal complaints" |
| Records Schedule | Lookup to Records Schedule, required | |
| Item Number | Text, required | Such as 111 |
| Authority Number | Text | The disposition authority the archives assigned |
| Cutoff Event | Text, required | What starts the period, such as "The complaint is resolved" |
| Retention Period | Whole number | Blank for records kept permanently |
| Retention Period Unit | Choice | New: Days, Months, Years |
| Records Disposition | Choice, required | New: Destroy, Transfer To Archives, Keep Permanently |
| Default For | Text | The kind of file this item covers unless someone picks another, such as "EEO Complaint". A module's flow finds its item this way, so an agency can use its own schedule without changing a flow. |
| Superseded By Item | Lookup to Records Schedule Item | |
| Description | Long text | Including any "whichever is later" rule |

### Retention Record (`appbase_RetentionRecord`)

How long one file is kept, and what happened to it in the end. The library's Retention. User-owned.

A file usually gets one when it closes. It gets one sooner when a hold names it while it's still open. A file can have more than one, because part of it may follow a different item: a court destroys a small claims file after ten years but keeps its judgment.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | Uses the file's number, never a person's name, such as "EEO-2026-001" |
| Retention Status | Choice, required | New: Open File, Retained, Disposal Approved, Disposed |
| Schedule Item | Lookup to Records Schedule Item | A view lists closed files without one |
| Cutoff Date | Date | The day the period starts |
| Dispose After Date | Date | A flow works it out from the cutoff and the item. A person can change it. |
| On Hold | Yes/No | Kept by a flow from the file's holds |
| Document | Lookup to Document | Core. For a document that follows an item of its own. |
| Organization Unit | Lookup to Organization Unit | Core. The office that keeps the file. |
| Storage Location | Text | Where files outside the app are kept |
| Approved By | Lookup to User | Who approved the disposal |
| Approved DateTime | Date and time | |
| Disposition Completed | Choice | Records Disposition: what was done, which may differ from what the item says |
| Disposed By | Lookup to User | |
| Disposed Date | Date | |
| Transfer Reference | Text | The archives' reference for a transferred file |
| Return Reason | Long text | Why an approval was sent back |
| Description | Long text | What the file covers and what was removed |

### Records Hold (`appbase_RecordsHold`)

An order to keep records, whatever their schedule says, until someone releases it. User-owned. A hold is open while its Released DateTime is blank.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | |
| Records Hold Type | Choice, required | New: Litigation, Appeal, Audit, Investigation, Records Request, Peer Review, Other |
| Reference Number | Text | The lawsuit's, audit's or request's own number |
| Scope | Long text, required | Which records it covers |
| Requested By Person, Requested By Account | Lookups to Contact, Account | |
| Placed By | Lookup to User | |
| Placed DateTime | Date and time, required | |
| Released By | Lookup to User | |
| Released DateTime | Date and time | |
| Release Reason | Long text | |

### Held Record (`appbase_HeldRecord`)

One file under one hold. User-owned.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | |
| Records Hold | Lookup to Records Hold, required | |
| Retention Record | Lookup to Retention Record, required | |
| Held DateTime | Date and time, required | |
| Released DateTime | Date and time | Set when the hold ends, or sooner for one file |

### Records Search (`appbase_RecordsSearch`)

One custodian's search for the records a request names. A request that goes to three offices has three searches. User-owned.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | |
| Records Search Type | Choice, required | New: FOIA Request, Privacy Act Request, State Public Records Request, Litigation, Discovery Request, Audit Request, Investigation Request |
| Request Number | Text | The requester's own number. Public Records Requests adds a lookup when it's built. |
| Requested By Person, Requested By Account | Lookups to Contact, Account | |
| Scope | Long text, required | |
| Due Date | Date | |
| Custodian | Lookup to User | |
| Organization Unit | Lookup to Organization Unit | Core |
| Records Search Status | Choice, required | New: Assigned, Searching, Returned, Cancelled |
| Records Hold | Lookup to Records Hold | The library's hold dates come from here |
| Locations Searched | Long text | Required before the search can be returned |
| Search Terms | Long text | Required before the search can be returned |
| Records Found | Yes/No | Required before the search can be returned |
| Result Details | Long text | |
| Returned Date | Date | |

This isn't the same as Investigations' Records Request, which an Inspector General sends out to get an agency's records. That one stays, and moves to the Oversight foundation as planned.

### Public Release (`appbase_PublicRelease`)

One edition of a public copy, such as a decision, a report summary or a released record. User-owned.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | |
| Edition Number | Whole number, required | |
| Document | Lookup to Document, required | Core. The exact copy approved. |
| Public Release Status | Choice, required | New: Draft, Awaiting Approval, Approved, Published, Replaced, Withdrawn |
| Summary | Rich text | The public summary, where there is one |
| Information Omitted | Yes/No | Whether the copy leaves something out |
| Approved By | Lookup to User | |
| Approved DateTime | Date and time | |
| Published DateTime | Date and time | |
| Public Address | URL | |
| Replaces Release | Lookup to Public Release | |
| Correction Details | Long text | What changed from the edition before |
| Withdrawn Date | Date | |
| Withdrawal Reason | Long text | |

Core's Publication Status doesn't fit, because it has no value for a withdrawn copy.

### Flows

All are saved off and use Core's Dataverse connection reference.

- **Records - Set a File's Disposal Date.** When the cutoff date or the schedule item changes, it works out the Dispose After Date.
- **Records - Keep a File's Hold Current.** When a held record is added or released, it sets the file's On Hold. When a hold is released, it releases every file still under it.
- **Records - Check a Disposal Approval.** When someone approves a disposal, it records who and when. If the file is on hold, its date hasn't come or it has no schedule item, it puts the file back to Retained and says why.
- **Records - Place the Hold for a Search.** When a search is created without a hold, it creates one and links it. The custodian adds the files.
- **Records - Replace the Earlier Edition.** When a release is published, the edition it replaces becomes Replaced.

A flow acts a moment after someone saves, so an approval on a held file shows briefly before it's sent back. That's acceptable because nothing in the app destroys a file on approval. If an agency automates disposal later, that step must check for holds itself.

These flows don't need the [time zone setting](time-zone-setting.md) that's on hold. Everything a flow stamps is a date and time, not a date alone, and a view, not a flow, lists the files due for disposal. The approval check compares with the date in UTC, so on a US evening it could allow an approval a few hours early, after a period of years.

### Roles

| Role | Access |
| --- | --- |
| Records Management - Records Officer | Keeps schedules and their items, works every retention record, hold and search in the business unit, and approves disposal |
| Records Management - Custodian | Works the searches assigned to them, and places holds and names the files under them. Reads schedules. Can't change a retention record. |
| Records Management - Release Approver | Approves, publishes and withdraws public releases across the business unit |

In most library domains a program lead approves disposal, such as the EEO Director or the special agent in charge. An agency can give that person the Records Officer role, or copy it with less access.

### App

The Records Management app has three groups: Files (retention records, holds), Requests (searches) and Publishing (releases), plus Settings (schedules and items). Its views cover files due for disposal, files on hold, closed files with no schedule item, searches past due, and releases awaiting approval.

## AI Assistance

The solution is `appbase_aiassistance`, "App Base - AI Assistance", in `features/ai-assistance`. It depends only on Core. It holds no agent and calls no AI service. An agency can use it with any vendor's agents.

### Why a suggestion isn't an activity

The approved alignment called for a Suggestion activity that can regard any record. Working through it turned up three problems:

1. **Access.** Activities share one set of privileges. The library wants a report of suggestions by agent version, with how many were accepted, changed and rejected. Someone who reads every suggestion as an activity can also read every email, letter and phone call.
2. **Reach.** An activity can regard a table only if activities are turned on for it, and that can't be turned off again. Only nine of this repository's tables have them on.
3. **The agent's own rights.** An agent should be able to add a suggestion but not decide one. Shared activity privileges can't tell a suggestion from an email.

An ordinary table solves all three, and works like the rest of the design: the module adds a lookup to its case.

### AI Agent (`appbase_AIAgent`)

One AI agent the agency uses or is testing. Together they're the agency's register. Organization-owned.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | Such as "Complaint intake assistant" |
| AI Agent Job | Choice, required | New: Intake, Research, Drafting, Review, Monitoring, Public Guide. The library's six jobs. |
| AI Agent Status | Choice, required | New: Testing, In Use, Switched Off, Retired |
| Purpose | Long text, required | |
| Limits | Long text, required | What it never does |
| Checked By Role | Text, required | The job of the person who decides its suggestions |
| Responsible Person | Lookup to Contact | |
| Product Name | Text | The product it's built with |
| Data Used | Long text | |
| High Impact | Yes/No, required | For federal agencies, under OMB Memorandum M-25-21 |
| High Impact Reason | Long text | Why it is, or why the agency decided it isn't |
| Impact Assessment | Lookup to Document | Core |
| Switched Off Date | Date | |
| Switched Off Reason | Long text | |

### AI Agent Version (`appbase_AIAgentVersion`)

One version of an agent, with the test it passed. A change to its model, instructions or knowledge makes a new version. Organization-owned.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | Such as "Complaint intake assistant 1.2" |
| AI Agent | Lookup to AI Agent, required | |
| Version Number | Text, required | |
| Change Summary | Long text | |
| Tested Date | Date | |
| Tested By Person | Lookup to Contact | |
| Test Result | Choice | Core's `appbase_passfailstatus` |
| Compared Across Groups | Yes/No | Whether results were compared across the groups of people it affects |
| Test Details | Long text | |
| Test Report | Lookup to Document | Core |
| Start Date, End Date | Date | When it was in use |

### AI Suggestion (`appbase_AISuggestion`)

One thing an agent proposed, why, and what a person decided. User-owned.

| Column | Type | Notes |
| --- | --- | --- |
| Name | Text, required | |
| AI Agent Version | Lookup to AI Agent Version, required | Names the agent too |
| AI Suggestion Kind | Choice, required | New: Field Value, Category, Match, Route, Summary, Draft, Problem Found, Redaction, Lead |
| Suggested DateTime | Date and time, required | |
| Applies To | Text, required | In words, such as "Exhibit 14, page 3" |
| Applies To Table, Applies To Record, Applies To Column | Text | The exact record and column, for an automation. Action Item already points at records this way. |
| Suggested Value | Long text, required | |
| Basis | Long text, required | The passage, rule or record behind it |
| Decision | Choice, required | Core's `appbase_itemacceptancestatus`: Pending, Accepted, Accepted with Modifications, Rejected, Deferred |
| Final Value | Long text | What the person changed it to |
| Decision Reason | Long text | |
| Reviewed By | Lookup to User | |
| Reviewed DateTime | Date and time | |
| Reviewer Rating | Choice | Core's `appbase_overallrating` |

Accepting a suggestion doesn't change the case by itself. The person makes the change, or a module's own flow does it after the decision.

### Flow, roles and app

- **AI Assistance - Record Who Decided a Suggestion** fills in Reviewed By and Reviewed DateTime when a decision is made. A new suggestion that arrives already decided goes back to Pending. The flow is saved off, like the others.

| Role | Access |
| --- | --- |
| AI Assistance - Agent | For the account an agent runs as. Reads the register and creates suggestions. Can't change or decide one. |
| AI Assistance - Reviewer | Reads the register, and decides the suggestions they own or that come with a case shared with them |
| AI Assistance - Manager | Keeps the register and versions, and reads every suggestion in the business unit |

An agent's account also needs to read whatever it works on. That role belongs to the module, and must not let the agent change the case.

The app has the register, versions and suggestions, with views of suggestions waiting for a decision and of decisions by agent version.

## How the modules connect

Following the [handoff convention](../design-conventions.md#handoffs-between-domains), each module adds a lookup from the shared tables to its own case, puts the lists on a Records tab of the case's form, and adds the tables to its app. Installing the module then requires the Shared feature.

| Solution | Retention and searches point to | A file closes when | Public releases |
| --- | --- | --- | --- |
| Investigations | Investigation | Closure Date is set | Investigation Report |
| Adjudication foundation | Adjudication Case | Closed Date is set | Decision and Case Order |
| EEO | EEO Complaint and Request For Resolution, which follow different items | Closed Date is set | None |
| Misconduct | Misconduct Report and Disciplinary Action, which follow different items | The report's Closed Date is set. A disciplinary action has no such date, so it needs a new Closed Date column. | None |

- **Each of these gets one closing flow for each kind of file.** It creates the retention record, or updates the one a hold already made, with the cutoff date and the default item. Reopening a case puts the record back to Open File and clears its cutoff.
- **The Adjudication foundation takes the lookups, not Appeals and Court Case Management.** Both would otherwise add the same column. The cost is that every adjudication module then requires Records Management, which all of them need anyway.
- **Hiring, Personnel, Positions, Learning and Contact Center** connect in their own crosswalk rounds. Personnel's accommodation files, for one, start their period when the employee leaves, which needs its own design.
- **AI suggestions connect one module at a time,** when that module's first agent is built. That keeps AI Assistance out of agencies that don't use it.

**Names can reveal a sensitive case.** Records officers see retention records across the business unit, and EEO complaints are named for people. Before connecting EEO and Misconduct, test whether a case lookup shows the case's name to someone who can't open the case. If it does, secure those lookups with column security. *Tested December 29, 2026: it does, so those lookups have column security, and so do the ones EEO and Misconduct already had on documents, conflict declarations and personnel actions.*

## Sample data

- General Records Schedule 2.3 with the two items the library cites for EEO: 3 years after resolution for a request resolved before a complaint (item 110), and 7 years for a formal complaint (item 111).
- A fictional agency schedule for investigations and adjudication, and a fictional court schedule with a 10-year small claims item and a permanent item for judgments.
- Retention records for the sample cases that have closed, one of them under two holds, and one disposal that was approved and recorded.
- A public records request with two searches, one of which found nothing.
- A published decision with a corrected second edition.
- For AI Assistance, the Complaint intake assistant with two tested versions, and suggestions that were accepted, changed and rejected.

## Library changes

The library can change too. These would go in the backlog's [library changes](../backlog.md#library-changes):

| Change | Why |
| --- | --- |
| Make the hold a record, linked to the files it covers and to the search that placed it. | Retention has one `hold` and one `holdReason`, and the search has its own hold dates. The library's own rules name several reasons to hold one file, and a request can name many files. |
| Make the schedule item a record, with its cutoff event, period and disposition. | `schedule` and `item` are only text on each retention entry, so nothing in the model can work out a disposal date. |
| Add `withdrawnAt` and `summary` to the public release pattern. | Appeals already adds the first. Audits, Civil rights and Investigations each add the second. |
| Add the suggested value and the person's final value to the suggestion. | A suggestion can be "changed", but the record doesn't keep what it was changed from or to. |
| Add a record for the agent and its tested versions. | The control requires a test of every version, but the record keeps only the agent's name and version. |
| Count the high-impact agents again in `docs/ai-agents.md`. | It lists five, and the data now marks six, including Benefit claims' rating assistant. |

## Order of work

1. Build Records Management in APP BASE - FEATURES, with its app, flows, roles, role checks and sample data.
2. Install it in FOUNDATION and DOMAINS, then connect Investigations, the Adjudication foundation, EEO and Misconduct.
3. Update the crosswalks, which list these records as missing today, and make the library changes.
4. Build AI Assistance and connect Investigations.
5. Propose the first agent separately. The Complaint intake assistant is the best candidate, because it works on a complaint before any decision about a person.

Nothing here breaks an existing module.

## Left for later

- Deleting a case's records from Dataverse after disposal, or moving them to long-term storage.
- Transfer packages with the metadata the National Archives requires.
- Tracking AI incidents and the 72-hour report. For now, an agent's Switched Off Date and Reason record that it was stopped.
- Merging Investigations' Evidence Type retention notes. Evidence keeps its own disposition in the library.

## Decisions for the maintainer

1. Build Records Management's seven tables, seven choices, five flows and three roles.
2. Make a hold a record of its own, linked to files through Held Record.
3. Build AI Assistance's three tables, three choices, flow and three roles.
4. Make AI Suggestion an ordinary table instead of an activity, which changes the approved alignment.
5. Let the Adjudication foundation depend on Records Management.
6. Add a Closed Date to Misconduct's Disciplinary Action.
7. Connect AI Assistance only to modules that have an agent, starting with Investigations.
8. Offer the library the six changes above.
