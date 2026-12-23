# Crosswalk: Court case management

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#courts) · [Foundation](../../foundation/adjudication) · [First round proposal](../proposals/court-case-management-first-round.md)

**December 23, 2026** · Library domain `us.state.courts`, release 0.19.0-draft.1 · Adjudication foundation `appbase_adjudicationfoundation` 1.0.0.0

This crosswalk compares the data model in the library's Court case management domain with the Adjudication foundation, which a Court Case Management module for state trial courts will build on. There is no court module yet: the old Court Case Management module became the foundation and Appeals in the first Adjudication round. So this crosswalk shows what the foundation already gives a trial court and what a court module would add. The [generated comparison](#appendix-generated-comparison) at the end lists the facts field by field; the sections above it say what they mean. See [Crosswalks](../building.md#crosswalks).

The library domain is the library's first state domain. It was written in December 2026 from NCSC's time standards, CourTools and case management standards, federal law that binds state courts and California's rules, and then tested against 617 items from D.C. Superior Court's and California's case management procurements (the library's `docs/rfi-analysis-courts.md`). The test added dispositions by claim and party, judgment awards, case groups, notes, conditions, bonds, recusals and appearances, which is why the library now has 37 records.

In short, the foundation was designed with trial courts in mind and it shows: 13 of the library's 37 records match a foundation table, and every relationship between them is already a lookup. What a trial court adds falls into three groups, which become the module's three rounds: the civil case from service to judgment and enforcement, family and probate, and access and the record.

## Records that match

"Fit" says how closely the table covers the library's entity. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Table | Fit | Differences |
| --- | --- | --- | --- |
| Case | Adjudication Case | Close | The number, type, received time, location, related case, access, caption (the case's name), disposition type and date, and closed date match. It lacks the caseflow track, the amount demanded and the probate estate's details (decedent, date of death, value). Case Status has no Served, At issue or Reopened, so a trial court can't show where a civil case stands. A case group comes in the third round. |
| Person | Contact | Close | Parties, attorneys, servers and fiduciaries are contacts, under this project's [convention](../design-conventions.md#people-are-contacts), and organizations are accounts. A contact's aliases, description and language are standard or easy columns; its address history is Dataverse's own address records. |
| Party | Case Party | Close | The case, person, role, self-representation, service address and service method match, and the foundation adds start and end dates and substitution, which hold the library's end date. The library adds a notice role (required or optional recipient) and custody status. Party Role lacks family and probate roles, such as protected party, decedent, ward and fiduciary. |
| Representation | Representation | Close | Every field matches, including the bar number. An appointed attorney's order and panel come with appointed counsel in the third round. |
| Filing | Filing | Close | The case, filer, type, receipt time, acceptance status, return reason and the filing it replaces match. Acceptance Status already has Accepted with Modifications, which holds the library's corrections. A filing can't point to the motion it opposes, and it has no priority, judge routing or deemed filing date. |
| Document | Core's Document | Partial | The tables link to Core's document. Accepting, returning and endorsing each document of a filing, and its page count and confidentiality, aren't there. |
| Register entry | Docket Entry | Close | The case, type, date, text and the filing, hearing, order and decision it records match, and it's marked public or not. A correction can't point to the entry it corrects. The entry's created on date holds the library's recorded date. |
| Judicial assignment | Adjudicator Assignment | Close | The judge, dates and end reason match, and an eligibility status records recusal on one case. It doesn't record the rule that made the assignment. Standing recusals come in the third round. |
| Calendar session | Calendar Session | Close | The room, presiding judge, start, end, capacity and conference link match, and the foundation adds a session type, court reporter and bailiff. The case types a session hears are a choice the module can add. |
| Hearing | Hearing | Close | The session, type, scheduled time, participation mode, status and change reason match, and a rescheduled hearing points to the one it replaces, which holds the library's continued-to link. A hearing's recording goes in its transcript document. |
| Motion | Motion | Close | The case, filer, type, filed and ruling dates, status, assigned judge and filing match. It lacks the date the motion was submitted for decision, which matters for the under-submission limit. |
| Order | Case Order | Close | The type, signer, issue date, motion and document match, and the foundation adds compliance tracking, which is a simple form of the library's conditions. A sanction's amount and payer aren't there. |
| Judgment | Decision | Partial | A judgment is a decision of type Judgment, with its result, signer, issue date and the decision it replaces. A court's judgment also needs its entry date, the notice of entry, a stay of enforcement, an expiry and renewal, and the awards it makes, which a decision doesn't have. |

## In the library, not in the module

These are the library's entities with no table, by the round that would build them. See the [first round proposal](../proposals/court-case-management-first-round.md) for the first.

**The civil case (first round).**

- **Service**: who was served, how, when and by whom, with the proof and the response deadline (`req.proof`).
- **Deadline**: a due date computed from an event and a rule, kept with any extension (`req.proof`, `req.schedule`). Appeals needs it too, in its second round, so it belongs in the foundation.
- **Default request**: the clerk's check of service, the time to respond and the military status report before a default (`req.default`).
- **Disposition**: the end of one claim as to one party (`req.disposition`).
- **Judgment award**: who owes whom money, possession or another thing under a judgment (`req.award`).
- **Writ**: a writ to enforce an award, with the levying officer's return and any claim of exemption (`req.enforce`).

**Family and probate (second round).** **Protection order**, **Mediation**, **Condition**, **Fiduciary report** and **Bond** (`req.protection`, `req.mediation`, `req.conditions`, `req.fiduciary`, `req.bond`).

**Access and the record (third round).** **Interpreter request**, **Accommodation request**, **Appearance**, **Access restriction**, **Note**, **Recusal**, **Case group** and appointed counsel (`req.interpreter`, `req.accommodation`, `req.remote`, `req.seal`, `req.notes`, `req.assign`, `req.related`, `req.appoint`).

**Shared patterns.** **Message**, **Fee**, **Retention**, **Suggestion** and **Quality review** follow the library's shared patterns. As with Appeals, they wait for Core or a Shared feature. Fees and their waivers matter more to a trial court than to a board, because most self-represented litigants ask for a waiver, so fees are the first candidate for a Shared feature.

## In the module, not in the library

- **Case type as a record.** The foundation's Case Type holds each type's time standard, response period, permitted results and filing fee. The library has only a case type field, and its time standards are in its measures.
- **Decision.** The foundation separates a decision, from draft to signed and issued, from an order. The library has orders and judgments, and a judgment's draft and review are in `req.order`.
- **Delivery.** Each attempt to send a decision or order, and its result. The library's letters pattern covers notices without attempts.
- **Conflict declaration.** A judge's signed declaration of any conflict in a case. The library's courts domain doesn't adopt the conflicts pattern; it handles recusal through assignments and standing recusals.
- **Order compliance, session staff and hearing details** such as the court reporter, bailiff, evidence policy and actual start and end times.

## Decisions this crosswalk raises

1. **Court Case Management is a domain module on the Adjudication foundation**, as the foundation's split decided: `government/court-case-management`, solution `appbase_courtcasemanagement`, with tables starting `appbase_Court`.
2. **Add trial court states to the foundation's Case Status**: Served, At Issue and Reopened. Appeals doesn't use them.
3. **Deadline goes in the foundation**, since Appeals needs it too.
4. **A judgment stays a Decision.** The court module adds the columns a judgment needs and keeps awards in their own table, rather than adding a second judgment table.
5. **Dispositions go in the court module**, because a board decides issues through findings instead.
6. **Three rounds**: the civil case first, then family and probate, then access and the record.

The [first round proposal](../proposals/court-case-management-first-round.md) asks the maintainer to decide these.

## Not compared yet

- The library's 42 requirements and their acceptance criteria, beyond the ones named above.
- Choice values beyond the status fields, such as party roles, filing types and order types.
- The library's 25 components and how a court app's forms, views and flows map to them.

<!-- crosswalk:begin -->

## Appendix: generated comparison

Generated by `.scripts/crosswalk.py` from library domain `us.state.courts` release 0.19.0-draft.1 and module `appbase_adjudicationfoundation` 1.0.0.0. Don't edit this part: confirm or correct a match in [courts.json](courts.json) and run `python .scripts/crosswalk.py courts` again.

The library describes 37 entities, 5 of them from its shared patterns, with 2 lifecycles and 42 requirements. The module has 14 tables. 13 entities have a matching table: 13 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Case | Adjudication Case | confirmed | caseNumber → Case Number; caseType → Case Type; filedAt → Received Date Time; status → Case Status; courtLocation → Location; relatedCaseId → Related Case; confidential → Case Access; caption → Name; dispositionKind → Disposition Type; disposedAt → Disposition Date; closedAt → Closed Date | track, division, amountDemanded, groupId, closeReason, decedentId, diedAt, estateValue |
| Person | Person (Core) | confirmed | – | name, birthDate, identifiers, language, kind, aliases, description |
| Party | Case Party | confirmed | caseId → Adjudication Case; personId → Person; role → Party Role ~; selfRepresented → Is Self Represented; serviceAddress → Service Address; eServiceConsent → Service Method | needsInterpreter, noticeRole, custodyStatus, endedAt, endReason |
| Representation | Representation | confirmed | partyId → Case Party; attorneyName → Representative Person; barNumber → Bar Number; startsAt → Start Date; endsAt → End Date | appointedBy, panel |
| Filing | Filing | confirmed | caseId → Adjudication Case; partyId → Filed By Party; documentType → Filing Type; submittedAt → Received Date Time; status → Acceptance Status; returnReason → Rejection Reason; replacesId → Replaces Filing | reviewedBy, acceptedAt, priority, motionId, routedTo, deemedFiledAt, deemedReason |
| Document | Document (Core) | confirmed | version → Version; status → (no column, confirmed) | filingId, title, pages, confidential, returnReason, endorsedAt |
| Register entry | Docket Entry | confirmed | caseId → Adjudication Case; kind → Entry Type; occurredAt → Entry Date Time; text → Entry Text; filingId → Filing; hearingId → Hearing; orderId → Case Order | correctsId, recordedAt, actingFor |
| Judicial assignment | Adjudicator Assignment | confirmed | caseId → Adjudication Case; judicialOfficer → Adjudicator; assignedAt → Start Date; endedAt → End Date; endReason → End Reason | rule |
| Calendar session | Calendar Session | confirmed | courtroom → Room; judicialOfficer → Presiding Official; startsAt → Start Date Time; endsAt → End Date Time; capacity → Capacity; remoteLink → Conference Link | caseTypes |
| Hearing | Hearing | confirmed | caseId → Adjudication Case; sessionId → Calendar Session; kind → Hearing Type; scheduledAt → Scheduled Date Time; remote → Participation Mode; outcome → Hearing Status; continuanceReason → Change Reason | continuedTo, recordingRef |
| Motion | Motion | confirmed | caseId → Adjudication Case; partyId → Filed By Party; kind → Motion Type; filedAt → Filed Date Time; ruledAt → Ruling Date; ruling → Motion Status; judicialOfficer → Assigned To; filingId → Filing | hearingId, submittedAt, priority |
| Order | Case Order | confirmed | caseId → Adjudication Case; kind → Order Type; signedBy → Signed By; signedAt → Issued Date; motionId → Motion; documentId → Document | enteredAt, amount, payerPartyId |
| Judgment | Decision | confirmed | caseId → Adjudication Case; kind → Decision Type; enteredAt → Issued Date | amount, noticeSentAt, satisfiedAt, expiresAt, amendsId, stayedUntil, renewedAt |

### Shared records

These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.

No table: Message (Letters); Fee (Fees and waivers); Retention (Records retention); Suggestion (AI assistance); Quality review (Quality review).

### Library entities with no table

"Confirmed" means the .json file records that the module has no table for it; the others have no table the script could suggest.

| Library entity | Fields | Note |
| --- | --- | --- |
| Case group | kind, leadCaseId, orderId |  |
| Address | personId, kind, address, validFrom, invalidAt, invalidReason |  |
| Note | caseId, subjectRef, author, audience, text, createdAt |  |
| Recusal | judicialOfficer, personId, reason, fromAt |  |
| Service | caseId, partyId, method, servedAt, server, proofFiledAt, responseDueAt, personServed |  |
| Deadline | caseId, kind, rule, dueAt, metAt, extendedTo |  |
| Appearance | hearingId, partyId, checkedInAt, appeared, mode |  |
| Interpreter request | partyId, hearingId, language, interpreter, bookedAt, provided |  |
| Accommodation request | partyId, hearingId, request, decision, decidedAt, decidedBy |  |
| Default request | caseId, partyId, requestedAt, serviceId, militaryStatus, militaryCheckedAt, affidavitAt, ruling |  |
| Mediation | caseId, referredAt, screenedAt, safetyConcern, separateSessions, sessionAt, result, mediator |  |
| Disposition | caseId, filingId, partyId, kind, disposedAt, orderId, judgmentId, replacesId |  |
| Judgment award | judgmentId, creditorPartyId, debtorPartyId, kind, amount, terms, installmentAmount, installmentFrequency, satisfiedAt, vacatedAt |  |
| Protection order | caseId, orderId, protectedPartyId, restrainedPartyId, kind, issuedAt, expiresAt, servedAt, registryEnteredAt, firearmsProhibited |  |
| Condition | caseId, orderId, partyId, kind, provider, dueAt, metAt, outcome |  |
| Writ | judgmentId, kind, issuedAt, amount, levyingOfficer, returnedAt, collected, exemptionClaimedAt, exemptionRuling |  |
| Fiduciary report | caseId, partyId, kind, dueAt, filedAt, examinedAt, finding, approvedAt |  |
| Bond | caseId, partyId, surety, amount, kind, filedAt, changedAt, releasedAt |  |
| Access restriction | caseId, documentId, level, basis, orderId, effectiveAt, endsAt, endsWhen |  |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Adjudication Case | Case Relationship Type, Description, Docketed Date, Judicial District, Organization Unit, Priority, Priority Reason |
| Person (Core) | Custom Page State |
| Case Party | Account, End Date, Is Primary Party, Service Email, Start Date, Substitutes For Party, Substitution Order |
| Representation | Adjudication Case, Admission Checked Date, Appointment Document, Bar State, Is Lead Representative, Pro Hac Vice, Representation Type, Representative Account |
| Filing | Description, Document, Filed By Person, Filing Fee Amount, Filing Fee Amount (Base), Filing Number, Is Public, Page Count, Payment Status, Received Method |
| Document (Core) | Author, Description, Document Number, External Author, File Name, File Size, File URL, General Category, Owning Organization Unit, Publication Date, Publication Status, Security Classification |
| Docket Entry | Decision, Document, Entered By, Entry Number, Is Public, Motion |
| Adjudicator Assignment | Assigned By, Assignment Role, Eligibility Status, Restricted Reason |
| Calendar Session | Bailiff, Court Reporter, Details, Is Public Session, Location, Organization Unit, Participation Mode, Session Status, Session Type |
| Hearing | Actual End Date Time, Actual Start Date Time, Closed To Public, Conference Link, Court Reporter, Details, Duration Minutes, Evidence Policy, Location, Presiding Official, Purpose, Replaces Hearing, Transcript Document, Transcript Required |
| Motion | Challenged Assignment, Details, Requested Relief, Response Due Date, Ruled By, Sworn Statement Date |
| Case Order | Compliance Details, Compliance Due Date, Compliance Status, Decision, Description, Effective Date, Expiration Date, Order Number, Order Status, Responsible Party |
| Decision | Decision Number, Decision Result, Decision Status, Decision Summary, Document, Hearing, Is Final Decision, Legal Authority, Prepared By, Replaces Decision, Returned Reason, Signed By, Signed Date Time, Version Number |

### Module tables with no library entity

| Module table | Columns | Description |
| --- | --- | --- |
| Case Type (`appbase_adjudicationcasetype`) | 16 | The rules for one kind of case: the forum that hears it, its time standards, the results its decisions may have and the authority that governs it. |
| Conflict Declaration (`appbase_adjudicationconflictdeclaration`) | 7 | An adjudicator's signed declaration of any conflict of interest in a case they're assigned to. |
| Delivery (`appbase_adjudicationdelivery`) | 14 | One attempt to send a decision or order to a party, and its result. A retry is a new delivery. |

### Relationships

Of the library's 15 relationships between two matched entities, the module has 13 as lookups, 2 as lookups the other way round, and lacks 0.

| Library relationship | In the module |
| --- | --- |
| Document → Filing (`filingId`) | the other way round: Filing looks up Document (Core) |
| Filing → Motion (`motionId`) | the other way round: Motion looks up Filing |

### Lifecycles

**Case**: Filed, Served, At issue, Disposed, Reopened, Closed.

- Adjudication Case, Case Status: has Closed; lacks Filed, Served, At issue, Disposed, Reopened; adds Received, Docketed, Active, Decided, Dismissed.

**Filing**: Submitted, With the judge, Accepted, Returned.

- Filing, Acceptance Status: has Accepted; lacks Submitted, With the judge, Returned; adds Pending, Accepted with Modifications, Rejected, Deferred.

<!-- crosswalk:end -->
