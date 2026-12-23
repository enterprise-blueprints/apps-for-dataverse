# Crosswalk: Board of Appeals

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#appeals) · [Module](../../government/adjudication)

**December 23, 2026** · Library domain `us.federal.appeals`, release 0.19.0-draft.1 · Module `appbase_adjudication` 1.3.1.0

This crosswalk compares the data model in the library's Board of Appeals domain with the tables in the Adjudication module. The library describes 53 entities, 10 of them from its shared patterns, with 1 lifecycle and 50 requirements. The module has 10 tables. The [generated comparison](#appendix-generated-comparison) at the end lists the facts field by field; the sections above it say what they mean. See [Crosswalks](../building.md#crosswalks).

The module serves boards of appeals, administrative law judges and state and local courts, told apart by a forum type; see the [backlog](../backlog.md#domains). The library describes an agency appeals board and notes how first-level hearings and appellate courts differ.

In short, the module has the outer shell of a case: the case itself, its parties and their representatives, filings, hearings, decisions and orders. Every relationship the library draws between those records exists as a lookup. What the module lacks is the library's central idea. A case is a set of separate questions, called issues. Each issue is decided on a fixed version of the record, with a citation to the page behind the finding, and each finding can lead to follow-up work and to a later challenge. The module also lacks the procedure around a case: motions and preliminary questions, panel assignments and conflicts, deadlines, delivery of the decision and further review. It was built as a general court system, so its choice values describe civil, criminal and family courts, and some of its columns, such as Settlement Amount, Jury Trial Requested and a security classification up to Top Secret, don't fit a board. No agency uses the module yet, so the decisions below rebuild it around the library rather than patch it.

## Records that match

"Fit" says how closely the module's table covers the library's entity. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Module table | Fit | Differences |
| --- | --- | --- | --- |
| Appeal | Court Case | Partial | Case number, filing date, stage and type match. The type is a choice of court case types, such as civil, criminal and probate, rather than a record that carries time standards, permitted results, required decision sections and a fee schedule. Court Case Stage has its own ten values, which include three of the library's six states. The case doesn't name the decision under appeal or look it up in the program's system. It adds an assigned judge, a jury trial flag, a settlement amount, sealing and a link to one related case. |
| Party | Court Case Party | Close | The case, the role and the person or organization match. The module adds a pro se flag, a primary party flag, a service address and notification details. It lacks substitution, where a new party replaces an earlier one from an effective date. Party Role mixes court roles (plaintiff, defendant) with appeal roles (appellant, appellee), and Party Status uses a generic project choice. |
| Representation | Court Case Representation | Close | The party, the representative and the dates match. The module adds the bar number and state, lead counsel and pro hac vice. An appointment covers the whole party, while the library's names the issues it covers. It lacks the authority behind the appointment and the date the bar admission was checked. |
| Filing | Court Case Filing | Close | The case, the filing party and the time received match. The filing points to a Core document rather than to a document version. The module adds a filing type, a fee with its payment status, a page count and a review status. |
| Hearing | Court Case Hearing | Partial | The case, the schedule, the location, the participation mode, the stage and the result match. It lacks the hearing's purpose, its evidence policy, whether a transcript is required, the transcript itself and the hearing it replaces. Attendance is one choice on the hearing, not a record for each participant. |
| Decision | Court Case Decision | Partial | The case, the deciding official and the decision date match. A decision is one record with its reasoning as text. It has no findings for each issue, no link to the record version it reviewed, no signed version and no link to the decision it replaces. Appeal Status and Appealed Date stand in for the library's review petition. |
| Procedural order | Court Case Order | Partial | The effective and expiry dates and the issuing official match. The module adds compliance tracking, with a status, a due date and a Core compliance requirement. An order doesn't name the motion it rules on or what it changes. Order Type lists court orders, such as protective and restraining orders. |
| Task (shared) | Court Case Work Item | Partial | The owner, the status and the due date match. A work item doesn't name the issue, the queue, the instruction or the deadline behind it, and it has no reminder or review date. The module adds estimated and actual hours, and links to the filing, hearing, decision or order the work is about. |
| Source document | Core's Document table | Partial | The module's tables link to Core's shared document. It lacks the repository key, custody and language, and the library's document versions, which citations point to. |
| Person | Contact | Close | Every person is a contact, under this project's [convention](../design-conventions.md#people-are-contacts). Parties, representatives and officials all point to Contact. Sign-in, identifiers and standing checks aren't modeled. |

## In the library, not in the module

These are the library's entities with no table, in groups. The first four groups carry most of the library's requirements.

**Issues and findings.** These are the core of the domain: the board decides each question on its own.

- **Issue** and **Issue history**: each question in an appeal, and how questions were split or combined (`req.scope`).
- **Decision issue**, the finding on one issue in a decision, with its disposition and reasoning (`req.decision`, `req.draft`).
- **Instruction**: an action a finding requires, which becomes a task that's followed until the agency has done it (`req.return`).
- **Finding citation**, which links a finding to the citations behind it.

**Procedure.**

- **Preliminary question**: whether the board can hear the appeal, covering authority, standing and timeliness, each with its ruling (`req.screen`).
- **Motion**: a party's procedural request, such as an extension, a stay or a claim that a member is biased, with its status and ruling (`req.motion`, `req.disqualify`). A procedural order rules on a motion.
- **Deadline**: a due date computed from an event and a rule, with earlier calculations kept (`req.priority`).
- **Panel assignment**: the members deciding a case, with dated intervals, and the **Conflict declaration** each one signs (`req.conflict`).
- **Exchange item**: a request for information between parties, kept apart from the record (`req.exchange`).
- **Resolution**: a settlement or withdrawal of particular issues (`req.settlement`).

**The record.**

- **Record version** and **Index entry**: a fixed version of the record for one review, with a page range for each filing (`req.index`).
- **Document version** and **Citation**: the file a citation points to, and the page behind a finding (`req.cite`, `req.versions`, `req.source`).
- **Record transfer**: a certified record sent to a court or another office (`req.certify`).
- **Receipt**: incoming mail logged before it's matched to a case (`req.match`).

**After the decision.**

- **Delivery**: each attempt to send the decision to a party, with its result (`req.send`).
- **Review comment**: a reviewer's comment on a draft, which must be resolved before signature (`req.review`, `req.sign`).
- **Review petition**, **Challenged finding** and **Office handoff**: further review of particular findings, and work passed to another office (`req.petition`).

**Hearings.** **Attendance** and **Participation event**: who attended each session in what capacity, and the check-in, waiting and reconnection events of a virtual hearing (`req.transcript`, `req.checkin`).

**Group proceedings.** **Group proceeding**, **Group membership** and **Shared exhibit**: one common question heard across several appeals, while each case stays separate (`req.group`, `req.membership`).

**Publication.** **Public release**, **Docket publication** and **Designation**: the approved public copy of a decision, the public docket, and whether a decision or passage is precedential (`req.release`, `req.publish`, `req.precedent`).

**Reference and shared records.**

- **Case type**: the rules for each kind of case (`req.casetype`).
- **Program reference**: the original decision and the party's standing, as looked up in the program's system (`req.program`).
- **Message**, **Fee** and **Fee entry**, **Note**, **Quality review**, **Contact**, **Retention**, **Records search**, **Suggestion** and **Task event** follow the library's shared patterns. Investigations needs most of them too, so they're candidates for Core or a Shared feature rather than for each module.

## In the module, not in the library

These are candidates to offer the library, mostly for courts and hearing offices.

- **Court sessions.** Court Session is a block on the court's calendar, with a courtroom, a presiding official, a bailiff and a court reporter, that hearings are scheduled into. Courts and hearing offices work from calendars like this. The library schedules each hearing on its own.
- **The docket.** Court Case Docket Entry is the case's official register of actions: each filing, hearing, order and decision as a numbered, dated entry, marked public or not. The library has the parts, such as logged filings and a public docket, but no single docket record.
- **Order compliance.** An order records whether the party it binds has complied, by when, and against which requirement. The library's instructions track the agency's follow-up on a decision, but not a party's compliance with an order.
- **Representation details.** The bar number and state, lead counsel and pro hac vice admission.

## Decisions this crosswalk raises

*Decided since:* the module splits. The records every forum shares go in an Adjudication foundation solution, this module becomes Appeals, for agency appeals boards, ALJ hearing offices and appellate courts, and a Court Case Management module for state and local trial courts follows; see the [backlog](../backlog.md#domains). The decisions below still apply, but the first round divides between the foundation and Appeals.

Each decision below is *proposed* until the maintainer decides it. New tables, columns and choices go to the maintainer for review before they're built.

1. **Rebuild the tables under forum-neutral names.** *Proposed.* "Court Case" misleads a board or a hearing office. Recreate the tables with the module's subject in front, following the [naming convention](../design-conventions.md#column-types), such as `appbase_AdjudicationCase`, `appbase_AdjudicationFiling` and `appbase_AdjudicationHearing`. Display names drop the subject where the name is clear on its own, as Investigations' Subpoena does. The case would be "Adjudication Case", because Dataverse already has a table called Case. While recreating them, rework the columns and choices that came from the general court model.
2. **Make case type a record, and put the forum on it.** *Proposed.* A Case Type reference table replaces the Case Type choice. Each type names its forum (board of appeals, hearing office or court) and carries its time standards, permitted results, required decision sections and fee schedule (`req.casetype`). An agency's board and its hearing office can then share one installation, each with its own types.
3. **Use the library's states for the case.** *Proposed.* Case status becomes Received, Docketed, In Review, Decided, Dismissed and Closed, as Investigations did with its library's states. Appealed goes, because a review petition records that. Settled becomes Dismissed, with the settlement recorded as a resolution, as in the library's withdraw transition.
4. **Decide by issue.** *Proposed.* Add Issue, a finding for each issue a decision addresses, and Instruction, which creates a follow-up task. The decision keeps its overall result, signer and date. This is the change the rest of the library builds on.
5. **When to build the versioned record.** *Proposed: in a second round.* Record versions, index entries, document versions and citations to a page are the library's way of making every finding traceable to evidence. They're the largest piece of work, and they touch Core's Document table. Until they're built, a finding can point to the filing behind it.
6. **Officials who act in the app are users.** *Proposed.* Board members, judges and docket attorneys rule and sign in the app, so under the [user exception](../design-conventions.md#the-exception-users-acting-in-the-app) they're users. A Panel Assignment table records the members deciding a case, with a presiding role, and replaces Assigned Judge. Deciding Official becomes Signed By, and Issuing Official and Presiding Official point to users. Court reporters and bailiffs stay contacts.
7. **Procedure in the first round.** *Proposed.* Add Motion, with orders ruling on motions, Preliminary Question, Conflict Declaration on each panel assignment, Delivery for decisions and orders, and Review Petition with its challenged findings. Deadlines, exchange items and resolutions follow in the second round with the record.
8. **Shared-pattern records wait for Core.** *Proposed.* Letters, fees, notes, quality reviews, public contacts, retention, records searches and AI suggestions are needed by Investigations and most other domains too. Leave them for a decision on Core or Shared features, rather than building a copy in each module. The filing fee stays on Filing until then.
9. **Keep court sessions and the docket, and offer them to the library.** *Proposed.* Both serve courts and hearing offices. The library isn't released yet, so it can take the module's records and field names where they're better, not only the other way round. Court sessions, the docket, order compliance and representation details are recorded under [Library changes](../backlog.md#library-changes), along with the rename to Adjudication.

### Proposed rounds

The first round's tables, columns and choices are in the [first round proposal](../proposals/adjudication-first-round.md), for the maintainer's review.

- **First round: the case and its decision.** Decisions 1 to 4, 6 and 7: the recreated tables, Case Type, the case states, Issue, Finding, Instruction, Panel Assignment, Conflict Declaration, Motion, Preliminary Question, Delivery and Review Petition.
- **Second round: the record.** Record versions, index entries, document versions and citations, record transfers, receipts, deadlines, exchange items and resolutions.
- **Third round: hearings, groups and publication.** Attendance and participation events, group proceedings, public releases, the public docket and designations.

## Not compared yet

- The library's 50 requirements and their acceptance criteria, beyond the ones named above.
- Choice values beyond the status fields, such as party roles, filing types and decision types.
- The library's 23 components and how the module's forms, views and app map to them.

<!-- crosswalk:begin -->

## Appendix: generated comparison

Generated by `.scripts/crosswalk.py` from library domain `us.federal.appeals` release 0.19.0-draft.1 and module `appbase_adjudication` 1.3.1.0. Don't edit this part: confirm or correct a match in [adjudication.json](adjudication.json) and run `python .scripts/crosswalk.py adjudication` again.

The library describes 53 entities, 10 of them from its shared patterns, with 1 lifecycle and 50 requirements. The module has 10 tables. 10 entities have a matching table: 10 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Appeal | Court Case | confirmed | docketNumber → Case Number; receivedAt → Filing Date; stage → Court Case Stage; typeId → Case Type | originalDecisionId |
| Party | Court Case Party | confirmed | appealId → Court Case; role → Party Role ~; personId → Person | contactRef, substitutesFor, effectiveFrom |
| Filing | Court Case Filing | confirmed | appealId → Court Case; partyId → Filed By Party; receivedAt → Filing Date Time; documentVersionId → Document | – |
| Decision | Court Case Decision | confirmed | appealId → Court Case; authorizedAt → Decision Date Time; authorizedBy → Deciding Official | recordId, version, templateVersion, priorDecisionId |
| Representation | Court Case Representation | confirmed | partyId → Court Case Party; representativeId → Representative; startsAt → Start Date ~; endsAt → End Date | issueId, authorityRef |
| Source document | Document (Core) | confirmed | classification → Security Classification ~ | repository, sourceKey, custody, language, translationStatus |
| Hearing | Court Case Hearing | confirmed | appealId → Court Case; scheduledAt → Scheduled Date Time; status → Hearing Stage; location → Location; channel → Participation Mode; outcome → Overall Result | timeZone, replacesId, transcriptVersionId, purpose, evidencePolicy, transcriptRequired, conferenceRef |
| Procedural order | Court Case Order | confirmed | validFrom → Effective Date; validUntil → Expiration Date; signedBy → Issuing Official | motionId, action, targetId |
| Person | Person (Core) | confirmed | – | name, kind, identifiers, loginRef, contactHistory, standingRef, standingCheckedAt |

### Shared records

These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Task | Court Case Work Item | confirmed | ownerId → Assigned To; state → Action Status; dueAt → Due Date | issueId, queueId, enteredAt, remindedAt, reviewAt, instructionId, deadlineId, priorityBasis |

No table: Message (Letters); Quality review (Quality review); Conflict declaration (Conflicts of interest); Public release (Public release); Suggestion (AI assistance); Contact (Public contact); Fee (Fees and waivers); Retention (Records retention); Records search (Records searches and holds).

### Library entities with no table

"Confirmed" means the .json file records that the module has no table for it; the others have no table the script could suggest.

| Library entity | Fields | Note |
| --- | --- | --- |
| Record version | appealId, revision, preparedBy, preparedAt |  |
| Index entry | recordId, filingId, firstPage, lastPage |  |
| Delivery | decisionId, partyId, sentAt, status, recipientId, attemptNumber, confirmedAt |  |
| Receipt | transmissionId, receivedAt, sender, matchStatus, filingId |  |
| Issue | appealId, noticePassage, question, status |  |
| Issue history | predecessorId, successorId, reason, actorId, changedAt |  |
| Task event | taskId, eventType, effectiveAt, recordedAt, actorId, reason, ruleVersion |  |
| Document version | documentId, revision, digest, pageCount, textStatus |  |
| Citation | issueId, entryId, documentVersionId, sourcePage, passage |  |
| Attendance | hearingId, participantId, capacity, attended |  |
| Decision issue | decisionId, issueId, disposition, reasoning, membershipId |  |
| Finding citation | findingId, citationId |  |
| Instruction | findingId, action, ownerId, reviewAt |  |
| Review comment | decisionId, authorId, text, blocking, resolvedAt |  |
| Preliminary question | appealId, kind, sourceEventId, requestedAt, responseRef, officialId, finding |  |
| Deadline | appealId, eventId, calendarId, ruleVersion, calculatedAt, dueAt, supersedesId |  |
| Motion | appealId, requesterId, action, filedAt, assignedTo, status, kind, assignmentId, swornStatementAt |  |
| Panel assignment | appealId, memberId, startsAt, endsAt, eligibilityStatus, restrictedReasonRef |  |
| Group proceeding | commonQuestion, authorizedBy, openedAt, closedAt, sharedAnswer |  |
| Group membership | groupId, issueId, status, authorizedBy, startsAt, endsAt, exitReason |  |
| Shared exhibit | groupId, documentVersionId, permittedAudience, approvedBy, approvedAt |  |
| Exchange item | issueId, requestedBy, requestedFrom, requestedAt, status, responseRef, filingId |  |
| Resolution | issueId, kind, authorizedBy, orderRef, effectiveAt, commitmentRef |  |
| Record transfer | recordId, inventoryRef, certifiedBy, certifiedAt, destination, receivedAt, priorTransferId |  |
| Participation event | hearingId, participantId, eventType, channel, occurredAt |  |
| Docket publication | publicDocketRef, entryType, releaseId, publicLabel, displayedAt, coverageNote |  |
| Designation | releaseId, passage, status, effectiveAt, endsAt, authorityRef |  |
| Review petition | decisionId, officeId, receivedAt, completedAt, disposition |  |
| Challenged finding | petitionId, findingId, result, resultingFindingId, instructionId |  |
| Office handoff | petitionId, instructionId, sendingOffice, receivingOffice, sentAt, receivedAt, taskId |  |
| Case type | code, title, timeStandards, permittedResults, decisionSections, effectiveFrom, feeSchedule | confirmed |
| Program reference | appealId, system, recordKey, purpose, retrievedAt, retrievedVersion |  |
| Note | appealId, hearingId, subjectRef, authorId, audience, text, createdAt, replyToId |  |
| Fee entry | feeId, kind, amount, method, serviceRef, payer, refundTo, recordedAt |  |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Court Case | Assigned Judge, Case Relationship Type, Case Title, Close Date, Court Location, Description, Is Sealed, Judicial District, Jury Trial Requested, Last Action Date, Next Hearing Date, Organization Unit, Priority, Related Case, Security Classification, Settlement Amount, Settlement Amount (Base), Visibility |
| Court Case Party | Account, Contact Method, Description, End Date, Is Primary Party, Is Pro Se, Notification Email, Notification Phone, Party Status, Party Type, Representation Required, Service Address City, Service Address Line 1, Service Address Postal Code, Service Address State, Start Date |
| Court Case Filing | Approval Status, Description, Filed By Person, Filing Fee Amount, Filing Fee Amount (Base), Filing Number, Filing Title, Filing Type, Is Electronic Filing, Organization Unit, Page Count, Payment Status, Priority, Response Due Date, Response Received Date |
| Court Case Decision | Appeal Status, Appealed Date, Decision Number, Decision Title, Decision Type, Description, Is Final Decision, Legal Authority, Legal Reasoning, Overall Result, Publication Status, Related Filing, Related Hearing, Supporting Document |
| Court Case Representation | Admission Date, Bar Number, Bar State, Contact Email, Contact Phone, Court Case, Description, Is Lead Counsel, Operational Status, Pro Hac Vice, Representation Type, Representative Organization |
| Court Case Work Item | Actual Hours, Assigned By, Assigned Date, Completion Date, Court Case, Description, Estimated Hours, General Category, Organization Unit, Priority, Related Decision, Related Filing, Related Hearing, Related Order, Resolution Notes, Supporting Document, Work Item Number, Work Item Title, Work Item Type |
| Document (Core) | Author, Description, Document Number, External Author, File Name, File Size, File URL, General Category, Owning Organization Unit, Publication Date, Publication Status, Version |
| Court Case Hearing | Actual End Date Time, Actual Start Date Time, Attendance Status, Court Reporter, Court Session, Description, Duration Minutes, Hearing Notes, Hearing Number, Hearing Title, Hearing Type, Is Sealed Hearing, Presiding Official, Priority, Recording Available, Transcript Available |
| Court Case Order | Appeal Status, Compliance Due Date, Compliance Notes, Compliance Requirement, Compliance Status, Court Case, Court Case Decision, Description, Document, Is Temporary, Issue Date, Order Number, Order Stage, Order Title, Order Type, Priority, Responsible Party |
| Person (Core) | Custom Page State |

### Module tables with no library entity

| Module table | Columns | Description |
| --- | --- | --- |
| Court Case Docket Entry (`appbase_courtcasedocketentry`) | 15 |  |
| Court Session (`appbase_courtsession`) | 20 |  |

### Relationships

Of the library's 7 relationships between two matched entities, the module has 7 as lookups, 0 as lookups the other way round, and lacks 0.

### Lifecycles

**Appeal**: Received, Docketed, In review, Decided, Dismissed, Closed.

- Court Case, Court Case Stage: has Decided, Dismissed, Closed; lacks Received, Docketed, In review; adds Filed, Active, In Hearing, Under Review, Pending Decision, Appealed, Settled.

<!-- crosswalk:end -->
