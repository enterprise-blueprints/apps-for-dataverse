# Crosswalk: Appeals

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#appeals) · [Module](../../adjudication/appeals) · [Foundation](../../foundation/adjudication)

**December 23, 2026** · Library domain `us.federal.appeals`, release 0.19.0-draft.1 · Module `appbase_appeals` 1.3.1.0, on the Adjudication foundation `appbase_adjudicationfoundation` 1.0.0.4

This crosswalk compares the data model in the library's Appeals domain with the Appeals module and the Adjudication foundation it builds on. The library describes 64 entities, 19 of them from its shared patterns, with 1 lifecycle and 53 requirements. The foundation has 21 tables and Appeals adds 6. The [generated comparison](#appendix-generated-comparison) at the end lists the facts field by field; the sections above it say what they mean. See [Crosswalks](../building.md#crosswalks).

The first round rebuilt the old Court Case module around the library, following the [first round proposal](../proposals/adjudication-first-round.md). The records every forum shares, such as the case, parties, filings, hearings, motions, orders, decisions and adjudicator assignments, are in the [Adjudication foundation](../../foundation/adjudication/DESIGN.md). [Appeals](../../adjudication/appeals/DESIGN.md) adds what only appeals need: the decision under review, issues, findings, instructions, preliminary questions and review petitions. Court Case Management, for state and local trial courts, will build on the same foundation; see the [backlog](../backlog.md#domains).

In short, the library's central idea is now in place. A case is a set of issues, a decision has a finding for each issue, and a finding can require instructions, which become Core action items, and can be challenged in a review petition. What's still missing is the versioned record behind the findings (record versions, page citations, transfers), most of what a deadline records, and the library's hearing, group and publication records. Those are the second and third rounds.

## Records that match

"Fit" says how closely the table covers the library's entity. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Table | Fit | Differences |
| --- | --- | --- | --- |
| Appeal | Adjudication Case, with Appeals' columns | Close | The case number, received time, case type and status match, and Appeals adds the decision under review, its date, the deciding office and organization, and the program. Case Status has the library's six states, but calls "In review" **Active**, because a trial court's open case isn't in review. The decision under review is text and a date, not a reference looked up in the program's system. |
| Party | Case Party | Close | Every field matches, including substitution, which points to the party it replaces and the order that approved it. Party Role's values are the forum's roles, so the library's role names only partly match. The foundation adds a primary party flag, self-representation and how the party wants papers served. |
| Representation | Representation | Close | The party, the representative, the dates and the appointment document match, and so do the bar number and state, the date the admission was checked, the lead representative and admission for one case only. An appointment covers the whole party; the library's can name the issues it covers. |
| Filing | Filing | Close | The case, the filing party and the received time match, and a corrected filing points to the filing it replaces. A filing points to a Core document rather than a document version, until the second round. The foundation adds acceptance, the filing fee and its payment status, page count and whether the filing is public. |
| Hearing | Hearing | Close | The schedule, purpose, evidence policy, transcript, location, channel, conference link and status match, and a rescheduled hearing points to the hearing it replaces. It has no time zone. Who attended comes with attendance records in the third round. |
| Attendance | Appearance (foundation) | Close | The hearing, the participant, their capacity and whether they attended match. The foundation adds the case party, how they took part, when they checked in and whether they appeared from custody. Court Case Management's third round added it. |
| Note | Internal Note (foundation) | Close | The case, hearing, author, text, time and reply match; the audience is the note's own access team, and a note can also be on a calendar session. Court Case Management's third round added it. |
| Motion | Motion | Close | Every field matches, including a challenge to an adjudicator's assignment with its sworn statement date. |
| Procedural order | Case Order | Partial | The motion it rules on, the effective dates and the signer match. An order doesn't record what it changes, such as a new deadline or a stayed issue. What an order requires each party to do is a Condition. |
| Decision | Decision | Close | The case, the version, the signer and the decision it replaces match, and its status runs from draft through review and signature to issued. It doesn't point to a record version or a template version yet. |
| Decision issue | Finding | Close | The decision, the issue, the result and the reasoning match. Until citations come in the second round, a finding points to its supporting filing and pages. It has no group membership, which comes with group proceedings. |
| Issue | Issue | Close | The case, the question, the passage it comes from and the status match. Splitting and combining issues waits for issue history; until then a replaced issue is marked Replaced. |
| Instruction | Instruction | Close | The finding, the action, the responsible party and the review date match. The flow **Appeals - Create Action Items for Instructions** creates an action item regarding each issued instruction. |
| Preliminary question | Preliminary Question | Close | The kind, the response filing, the ruling and who ruled match. |
| Panel assignment | Adjudicator Assignment | Close | The adjudicator, the dates, the eligibility status and the secured restricted reason match. An assignment's role marks the presiding member. |
| Conflict declaration | Conflict Declaration | Close | The signed time and the declared conflicts match; the conflicts column is secured. |
| Delivery | Delivery | Close | Every field matches, and a retried delivery is a new record with the next attempt number. A delivery can also send an order. |
| Review petition | Review Petition | Close | The decision, the reviewing office, the dates and the outcome match. |
| Challenged finding | Challenged Finding | Close | The petition, the finding, the result, the finding that replaces it and the instruction it leads to match. |
| Case type | Case Type | Close | The code, name, forum, time standard, permitted results, required decision sections, effective date and filing fee match, so a board and a hearing office can share one installation. |
| Calendar session | Calendar Session (foundation) | Close | The office, the presiding official, the times, the room, the link, the number of hearings it takes and the status match. It lacks the time zone and why a session was canceled. |
| Docket entry | Docket Entry (foundation) | Close | The number, kind, text, who entered it, whether it’s public and the record it’s about match, and a correction points to the entry it corrects. It has one date, where the library keeps when the event happened and when it was entered, and it doesn’t name the party who filed. |
| Condition | Condition (foundation) | Close | The order, the party, what’s required, the dates, the status and the proof match. It lacks when the party was reminded and who excused it. |
| Program | Program (Core) | Close | Every field matches, and Core adds more. |
| Task (shared) | Core's Action Item | Partial | The owner and due date match. An action item points to the instruction or case it's about through Regarding, which the generated comparison doesn't count as a lookup. It lacks the queue, the deadline, reminder and review dates, and the priority basis. |
| Source document | Core's Document | Partial | The tables link to Core's shared document. It lacks the repository key, custody and language, and the library's document versions. |
| Person | Contact | Close | Parties, representatives and recipients are contacts, under this project's [convention](../design-conventions.md#people). Adjudicators and the officials who sign are users, under its [exception](../design-conventions.md#people). |

## In the library, not in the module

These are the library's entities with no table, by the round that would build them.

**The record (second round).**

- **Record version** and **Index entry**: a fixed version of the record for one review, with a page range for each filing (`req.index`).
- **Document version**, **Citation** and **Finding citation**: the file a citation points to, and the page behind a finding (`req.cite`, `req.versions`, `req.source`).
- **Record transfer**: a certified record sent to a court or another office (`req.certify`).
- **Receipt**: incoming mail logged before it's matched to a case (`req.match`).
- **Deadline**: a due date computed from an event and a rule, with earlier calculations kept (`req.priority`). The foundation added a Deadline table for Court Case Management, with the case, the docket entry it runs from, the rule and the due date. Appeals' second round adds the calendar, the rule's version and the calculation it supersedes.
- **Exchange item** and **Resolution**: requests for information between parties, and settlements or withdrawals of particular issues (`req.exchange`, `req.settlement`).
- **Issue history**: how issues were split or combined (`req.scope`).

**Hearings, groups and publication (third round).** **Participation event**; **Group proceeding**, **Group membership** and **Shared exhibit**; **Docket publication** and **Designation** (`req.transcript`, `req.checkin`, `req.group`, `req.membership`, `req.release`, `req.publish`, `req.precedent`).

**Not yet planned.**

- **Review comment**: a reviewer's comment on a draft decision, which must be resolved before signature (`req.review`, `req.sign`). The decision's In Review and Returned statuses cover the flow without the comments.
- **Office handoff**: work passed to another office after a review petition (`req.petition`).
- **Program reference**: the original decision and the party's standing, as looked up in the program's system (`req.program`). Appeals records the decision under review as text for now.

**Shared patterns.** **Message**, **Fee**, **Balance entry** and **Waiver request**, **Quality review**, **Contact**, **Suggestion** and **Task event** follow the library's shared patterns. Investigations needs most of them too, so they're candidates for Core or a Shared feature rather than for each module. **Retention**, **Records search** and **Public release** are built, in [Records Management](../../features/records-management/DESIGN.md), and the foundation links them to its case, decisions and orders.

## In the module, not in the library

These are candidates to offer the library, mostly for courts and hearing offices. Calendar sessions, the docket, conditions and representation details were here too. The library added them on January 2, 2027, when it renamed the domain from Board of Appeals.

- **Filing acceptance and fees.** Whether a filing was accepted, why not, and its fee and payment status.
- **Case access and related cases.** One Case Access choice (Public, Confidential, Sealed), and a link to a related case with the kind of relationship.

## Decisions this crosswalk raised

The maintainer approved these with the [first round proposal](../proposals/adjudication-first-round.md), and the first round built them.

1. **Forum-neutral names.** *Built.* The tables start with `appbase_Adjudication`, and display names drop the subject where they're clear on their own. The case is "Adjudication Case", because Dataverse already has a table called Case.
2. **Case type is a record, with the forum on it.** *Built.* Case Type replaces the old Case Type choice, and carries the forum, the time standard, permitted results, required decision sections and filing fee (`req.casetype`).
3. **The library's states for the case.** *Built,* with Active in place of "In review". The library can follow.
4. **Decide by issue.** *Built.* Issue, Finding and Instruction are in Appeals, and an issued instruction creates a Core action item.
5. **The versioned record comes in the second round.** *Decided.* Until then a finding points to the filing and pages behind it.
6. **Officials who act in the app are users.** *Built.* Adjudicator Assignment replaces Assigned Judge, and its flow keeps the case's access team in step, so a recused adjudicator loses access to the case. Court reporters and bailiffs stay contacts.
7. **Procedure in the first round.** *Built.* Motion, Case Order ruling on a motion, Preliminary Question, Conflict Declaration, Delivery, Review Petition and Challenged Finding.
8. **Shared-pattern records wait for Core.** *Decided.* The filing fee stays on Filing until fees are a Shared feature.
9. **Keep calendar sessions and the docket, and offer them to the library.** *Built* in the foundation, and recorded under [Library changes](../backlog.md#library-changes).

### Rounds

- **First round: the case and its decision.** *Built.* See the [first round proposal](../proposals/adjudication-first-round.md).
- **Second round: the record.** Record versions, index entries, document versions and citations, record transfers, receipts, deadlines, exchange items, resolutions and issue history.
- **Third round: hearings, groups and publication.** Participation events, group proceedings, the public docket and designations.

## Not compared yet

- The library's 50 requirements and their acceptance criteria, beyond the ones named above.
- Choice values beyond the status fields, such as party roles, filing types and decision types.
- The library's 23 components and how the module's forms, views and app map to them.

<!-- crosswalk:begin -->

## Appendix: generated comparison

Generated by `.scripts/crosswalk.py` from library domain `us.federal.appeals` release 0.19.0-draft.1 and module `appbase_appeals` 1.3.1.0. Don't edit this part: confirm or correct a match in [adjudication.json](adjudication.json) and run `python .scripts/crosswalk.py adjudication` again.

The library describes 64 entities, 19 of them from its shared patterns, with 1 lifecycle and 53 requirements. The module has 6 tables. 34 entities have a matching table: 34 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Appeal | Adjudication Case (Adjudication Foundation) | confirmed | docketNumber → Case Number; originalDecisionId → Decision Under Review; receivedAt → Received Date Time; stage → Case Status; typeId → Case Type; programId → Program | – |
| Party | Case Party (Adjudication Foundation) | confirmed | appealId → Adjudication Case; role → Party Role; contactRef → Service Address; personId → Person; substitutesFor → Substitutes For Party; effectiveFrom → Start Date | – |
| Filing | Filing (Adjudication Foundation) | confirmed | appealId → Adjudication Case; partyId → Filed By Party; receivedAt → Received Date Time; documentVersionId → Document | – |
| Docket entry | Docket Entry (Adjudication Foundation) | confirmed | appealId → Adjudication Case; number → Entry Number; kind → Entry Type; text → Entry Text; happenedAt → (no column, confirmed); enteredAt → Entry Date Time; enteredBy → Entered By; isPublic → Is Public; filingId → Filing; hearingId → Hearing; motionId → Motion; orderId → Case Order; decisionId → Decision; correctsDocketEntryId → Corrects Entry | filedByPartyId |
| Decision | Decision (Adjudication Foundation) | confirmed | appealId → Adjudication Case; version → Version Number; authorizedAt → Signed Date Time; authorizedBy → Signed By; priorDecisionId → Replaces Decision | recordId, templateVersion |
| Delivery | Delivery (Adjudication Foundation) | confirmed | decisionId → Decision; partyId → Case Party; sentAt → Sent Date Time; status → Delivery Status; recipientId → Recipient Person; attemptNumber → Attempt Number; confirmedAt → Confirmed Date Time | – |
| Representation | Representation (Adjudication Foundation) | confirmed | partyId → Case Party; representativeId → Representative Person; startsAt → Start Date; endsAt → End Date; authorityRef → Appointment Document; isLead → Is Lead Representative ~; barNumber → Bar Number; barState → Bar State; admissionCheckedAt → Admission Checked Date | issueId, thisCaseOnly |
| Issue | Issue | confirmed | appealId → Adjudication Case; noticePassage → Source Passage; question → Question; status → Issue Status | – |
| Calendar session | Calendar Session (Adjudication Foundation) | confirmed | office → Organization Unit; officialId → Presiding Official; startsAt → Start Date Time; endsAt → End Date Time; kind → Session Type; room → Room; remoteLink → Conference Link; capacity → Capacity; openToPublic → Is Public Session; status → Session Status | timeZone, cancelReason |
| Source document | Document (Core) | confirmed | classification → Security Classification ~ | repository, sourceKey, custody, language, translationStatus |
| Hearing | Hearing (Adjudication Foundation) | confirmed | appealId → Adjudication Case; sessionId → Calendar Session; scheduledAt → Scheduled Date Time; replacesId → Replaces Hearing; status → Hearing Status; transcriptVersionId → Transcript Document; purpose → Purpose; evidencePolicy → Evidence Policy; transcriptRequired → Transcript Required; location → Location; channel → Participation Mode; conferenceRef → Conference Link; outcome → (no column, confirmed) | timeZone |
| Attendance | Appearance (Adjudication Foundation) | confirmed | hearingId → Hearing; participantId → Person; capacity → Appearance Capacity; attended → Appearance Status | – |
| Decision issue | Finding | confirmed | decisionId → Decision; issueId → Issue; disposition → Finding Result; reasoning → Reasoning | membershipId |
| Instruction | Instruction | confirmed | findingId → Finding; action → Required Action; ownerId → Responsible Party; reviewAt → Review Date | – |
| Preliminary question | Preliminary Question | confirmed | appealId → Adjudication Case; kind → Question Type; requestedAt → Raised Date Time; responseRef → Response Filing; officialId → Ruled By; finding → Ruling | sourceEventId |
| Deadline | Deadline (Adjudication Foundation) | confirmed | appealId → Adjudication Case; eventId → Triggering Entry; dueAt → Due Date | calendarId, ruleVersion, calculatedAt, supersedesId |
| Motion | Motion (Adjudication Foundation) | confirmed | appealId → Adjudication Case; requesterId → Filed By Party; action → Requested Relief; filedAt → Filed Date Time; assignedTo → Assigned To; status → Motion Status; kind → Motion Type; assignmentId → Challenged Assignment; swornStatementAt → Sworn Statement Date | – |
| Procedural order | Case Order (Adjudication Foundation) | confirmed | motionId → Motion; validFrom → Effective Date; validUntil → Expiration Date; signedBy → Signed By | action, targetId |
| Condition | Condition (Adjudication Foundation) | confirmed | orderId → Case Order; partyId → Responsible Party; requirement → Requirement; dueAt → Due Date; status → Condition Status; metAt → Met Date; proofFilingId → Proof Filing; excusedReason → Outcome Notes | remindedAt, excusedBy |
| Panel assignment | Adjudicator Assignment (Adjudication Foundation) | confirmed | appealId → Adjudication Case; memberId → Adjudicator; startsAt → Start Date; endsAt → End Date; eligibilityStatus → Eligibility Status; restrictedReasonRef → Restricted Reason | – |
| Review petition | Review Petition | confirmed | decisionId → Decision; officeId → Reviewing Office; receivedAt → Received Date; completedAt → Completed Date; disposition → Petition Status | – |
| Challenged finding | Challenged Finding | confirmed | petitionId → Review Petition; findingId → Finding; result → Challenge Result; resultingFindingId → Resulting Finding; instructionId → Instruction | – |
| Case type | Case Type (Adjudication Foundation) | confirmed | code → Code; title → Name; forumType → Forum Type; timeStandards → Target Days To Decision; permittedResults → Permitted Results; decisionSections → Required Decision Sections; effectiveFrom → Effective Date; feeSchedule → Filing Fee Amount | – |
| Person | Person (Core) | confirmed | – | name, kind, identifiers, loginRef, contactHistory, standingRef, standingCheckedAt |
| Note | Internal Note (Adjudication Foundation) | confirmed | appealId → Adjudication Case; hearingId → Hearing; subjectRef → (no column, confirmed); authorId → Owner; audience → (no column, confirmed); text → Text; createdAt → Created On; replyToId → Reply To Note | – |

### Shared records

These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Task | Action Item (Core) | confirmed | ownerId → Owner; dueAt → Due Date | issueId, queueId, enteredAt, state, remindedAt, reviewAt, instructionId, deadlineId, priorityBasis |
| Conflict declaration | Conflict Declaration (Adjudication Foundation) | confirmed | assignmentId → Adjudicator Assignment; signedAt → Signed Date Time; conflicts → Declared Conflicts | recusalsCheckedAt, recusalResult |
| Public release | Public Release (Records Management) | confirmed | decisionId → Decision; orderId → Case Order; edition → Edition Number ~; approvedBy → Approved By; publishedAt → Published DateTime; address → Public Address ~; replacesId → Replaces Release; correction → Correction Details ~; summary → Summary; withdrawnAt → Withdrawn Date | – |
| Program | Program (Core) | confirmed | code → Program Code; name → Name; office → Administering Organization Unit; authority → Legal Authority; startsAt → Effective Start Date; endsAt → Effective End Date | – |
| Retention | Retention Record (Records Management) | confirmed | scheduleItemId → Schedule Item; cutoffAt → Cutoff Date; disposeAfter → Dispose After Date; action → Disposition Completed; onHold → On Hold; approvedBy → Approved By; disposedAt → Disposed Date; appealId → Adjudication Case | – |
| Records schedule item | Records Schedule Item (Records Management) | confirmed | schedule → Records Schedule; itemNumber → Item Number; authorityNumber → Authority Number; description → Description; cutoffEvent → Cutoff Event; period → Retention Period; periodUnit → Retention Period Unit; disposition → Records Disposition; replacedByItemId → Superseded By Item | – |
| Records hold | Records Hold (Records Management) | confirmed | kind → Records Hold Type; referenceNumber → Reference Number; scope → Scope; requestedBy → Requested By Person; placedBy → Placed By; placedAt → Placed DateTime; releasedBy → Released By; releasedAt → Released DateTime; releaseReason → Release Reason | – |
| Held record | Held Record (Records Management) | confirmed | recordsHoldId → Records Hold; retentionId → Retention Record; heldAt → Held DateTime; releasedAt → Released DateTime | – |
| Records search | Records Search (Records Management) | confirmed | request → Request Number ~; kind → Records Search Type; requestedBy → Requested By Account ~; scope → Scope; dueAt → Due Date; custodian → Custodian; recordsHoldId → Records Hold; locations → Locations Searched ~; terms → Search Terms ~; result → Result Details ~; returnedAt → Returned Date; appealId → Adjudication Case | – |

No table: Message (Letters); Quality review (Quality review); Quality review error (Shared record); Suggestion (AI assistance); Contact (Public contact); Fee (Fees and waivers); Fee schedule item (Shared record); Balance entry (Shared record); Payment received (Shared record); Waiver request (Shared record).

### Library entities with no table

"Confirmed" means the .json file records that the module has no table for it; the others have no table the script could suggest.

| Library entity | Fields | Note |
| --- | --- | --- |
| Record version | appealId, revision, preparedBy, preparedAt | confirmed |
| Index entry | recordId, filingId, firstPage, lastPage | confirmed |
| Receipt | transmissionId, receivedAt, sender, matchStatus, filingId | confirmed |
| Issue history | predecessorId, successorId, reason, actorId, changedAt | confirmed |
| Task event | taskId, eventType, effectiveAt, recordedAt, actorId, reason, ruleVersion | confirmed |
| Document version | documentId, revision, digest, pageCount, textStatus | confirmed |
| Citation | issueId, entryId, documentVersionId, sourcePage, passage | confirmed |
| Finding citation | findingId, citationId | confirmed |
| Review comment | decisionId, authorId, text, blocking, resolvedAt | confirmed |
| Group proceeding | commonQuestion, authorizedBy, openedAt, closedAt, sharedAnswer | confirmed |
| Group membership | groupId, issueId, status, authorizedBy, startsAt, endsAt, exitReason | confirmed |
| Shared exhibit | groupId, documentVersionId, permittedAudience, approvedBy, approvedAt | confirmed |
| Exchange item | issueId, requestedBy, requestedFrom, requestedAt, status, responseRef, filingId | confirmed |
| Resolution | issueId, kind, authorizedBy, orderRef, effectiveAt, commitmentRef | confirmed |
| Record transfer | recordId, inventoryRef, certifiedBy, certifiedAt, destination, receivedAt, priorTransferId | confirmed |
| Participation event | hearingId, participantId, eventType, channel, occurredAt | confirmed |
| Docket publication | publicDocketRef, docketEntryId, entryType, releaseId, publicLabel, displayedAt, coverageNote | confirmed |
| Designation | releaseId, passage, status, effectiveAt, endsAt, authorityRef | confirmed |
| Office handoff | petitionId, instructionId, sendingOffice, receivingOffice, sentAt, receivedAt, taskId | confirmed |
| Program reference | appealId, system, recordKey, purpose, retrievedAt, retrievedVersion | confirmed |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Adjudication Case (Adjudication Foundation) | Case Access, Case Relationship Type, Closed Date, Description, Disposition Date, Disposition Type, Docketed Date, Judicial District, Location, Organization Unit, Priority, Priority Reason, Related Case, Deciding Office, Deciding Organization, Decision Under Review Date |
| Case Party (Adjudication Foundation) | Account, Address Confidential, End Date, Is Primary Party, Is Self Represented, Notice Role, Party Number, Service Email, Service Method, Substitution Order |
| Filing (Adjudication Foundation) | Acceptance Status, Description, Filed By Person, Filing Fee Amount, Filing Fee Amount (Base), Filing Number, Filing Type, Is Public, Page Count, Payment Status, Priority, Received Method, Rejection Reason, Replaces Filing, Responds To Motion |
| Docket Entry (Adjudication Foundation) | Document |
| Decision (Adjudication Foundation) | Decision Number, Decision Result, Decision Status, Decision Summary, Decision Type, Document, Hearing, Is Final Decision, Issued Date, Legal Authority, Prepared By, Returned Reason |
| Delivery (Adjudication Foundation) | Adjudication Case, Case Order, Delivery Method, Details, Recipient Account, Tracking Reference |
| Representation (Adjudication Foundation) | Adjudication Case, Pro Hac Vice, Representation Type, Representative Account |
| Issue | Issue Number, Raised By Party |
| Calendar Session (Adjudication Foundation) | Bailiff, Court Reporter, Details, Location, Participation Mode |
| Action Item (Core) | (Deprecated) Process Stage, (Deprecated) Traversed Path, Activity Additional Parameters, Activity Type, Actual Duration, Actual End, Actual Start, BCC, Category, CC, Customers, Date Delivery Last Attempted, Date Sent, Delay activity processing until, Delivery Priority, Description, Exchange Item ID, Exchange WebLink, From, Is Billed, Is Private, Is Regular Activity, Is Workflow Created, Last On Hold Time, Last SLA applied, Left Voice Mail, On Hold Time (Minutes), Optional Attendees, Organizer, Outsource Vendors, Parent Action Item, Priority, Process, Recurring Instance Type, Regarding, Required Attendees, Resources, Scheduled Duration, Sender's Mailbox, Series Id, SLA, Social Channel, Sort Date, Start Date, To, Virtual Regarding ID, Virtual Regarding Type |
| Document (Core) | Author, Description, Document Number, External Author, File Name, File Size, File URL, General Category, Owning Organization Unit, Publication Date, Publication Status, Version |
| Hearing (Adjudication Foundation) | Actual End Date Time, Actual Start Date Time, Change Reason, Closed To Public, Court Reporter, Details, Duration Minutes, Hearing Type, Presiding Official |
| Appearance (Adjudication Foundation) | Adjudication Case, Case Party, Checked In Date Time, In Custody, Participation Mode |
| Finding | Finding Number, Supporting Filing, Supporting Pages |
| Instruction | Completed Date, Due Date, Instruction Status |
| Preliminary Question | Basis, Raised By, Ruling Date, Ruling Reason |
| Deadline (Adjudication Foundation) | Deadline Status, Deadline Type, Extended To Date, Extension Order, Met Date, Responsible Party, Rule |
| Motion (Adjudication Foundation) | Details, Filing, Response Due Date, Ruled By, Ruling Date, Submitted Date Time |
| Case Order (Adjudication Foundation) | Adjudication Case, Decision, Description, Document, Issued Date, Order Number, Order Status, Order Type |
| Condition (Adjudication Foundation) | Adjudication Case, Condition Type, Provider |
| Adjudicator Assignment (Adjudication Foundation) | Assigned By, Assignment Role, End Reason |
| Conflict Declaration (Adjudication Foundation) | Declared By, Has Conflict, Recused |
| Public Release (Records Management) | Approved DateTime, Document, Information Omitted, Public Release Status, Withdrawal Reason |
| Review Petition | Adjudication Case, Details, Filing, Petitioner Party, Reviewing Organization |
| Challenged Finding | Reason |
| Case Type (Adjudication Foundation) | Case Category, Description, End Date, Filing Fee Amount (Base), Legal Authority, Organization Id, Organization Unit, Response Period Days |
| Program (Core) | Annual Budget, Annual Budget (Base), Description, Funding Source, Is Public, Organization Initiative, Parent Program, Policy Document, Program Manager, Program Type, Purpose, Strategic Goals, Target Population, Visibility, Website URL |
| Person (Core) | Custom Page State, Interpreter Needed, Preferred Language |
| Internal Note (Adjudication Foundation) | Calendar Session |
| Retention Record (Records Management) | Approved DateTime, Description, Disposed By, Document, Organization Unit, Retention Status, Return Reason, Storage Location, Transfer Reference |
| Records Schedule Item (Records Management) | Default For, Organization Id |
| Records Hold (Records Management) | Requested By Account |
| Records Search (Records Management) | Organization Unit, Records Found, Records Search Status, Requested By Person |

### Module tables with no library entity

None.

### Relationships

Of the library's 53 relationships between two matched entities, the module has 48 as lookups, 0 as lookups the other way round, and lacks 5.

| Library relationship | In the module |
| --- | --- |
| Representation → Issue (`issueId`) | missing: Representation (Adjudication Foundation) has no lookup to Issue |
| Task → Issue (`issueId`) | missing: Action Item (Core) has no lookup to Issue |
| Task → Instruction (`instructionId`) | missing: Action Item (Core) has no lookup to Instruction |
| Task → Deadline (`deadlineId`) | missing: Action Item (Core) has no lookup to Deadline (Adjudication Foundation) |
| Docket entry → Party (`filedByPartyId`) | missing: Docket Entry (Adjudication Foundation) has no lookup to Case Party (Adjudication Foundation) |

### Lifecycles

**Appeal**: Received, Docketed, In review, Decided, Dismissed, Closed.

- Adjudication Case, Case Status: has Received, Docketed, Decided, Dismissed, Closed; lacks In review; adds Served, At Issue, Active, Reopened.

<!-- crosswalk:end -->
