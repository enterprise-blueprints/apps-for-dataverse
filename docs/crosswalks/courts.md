# Crosswalk: Court case management

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#courts) · [Court Case Management](../../government/court-case-management/DESIGN.md) · [Foundation](../../foundation/adjudication/DESIGN.md) · [First round proposal](../proposals/court-case-management-first-round.md)

**December 23, 2026** · Library domain `us.state.courts`, release 0.19.0-draft.1 · Court Case Management `appbase_courtcasemanagement` 1.0.0.0, on the Adjudication foundation `appbase_adjudicationfoundation` 1.0.0.2

This crosswalk compares the data model in the library's Court case management domain with the Court Case Management module for state trial courts and the Adjudication foundation it builds on. The [generated comparison](#appendix-generated-comparison) at the end lists the facts field by field; the sections above it say what they mean. See [Crosswalks](../building.md#crosswalks).

The library domain is the library's first state domain. It was written in December 2026 from NCSC's time standards, CourTools and case management standards, federal law that binds state courts and California's rules, and then tested against 617 items from D.C. Superior Court's and California's case management procurements (the library's `docs/rfi-analysis-courts.md`). The test added dispositions by claim and party, judgment awards, case groups, notes, conditions, bonds, recusals and appearances, which is why the library now has 37 records.

The first round is built. Before it, 13 of the library's 37 records matched a foundation table. The first round, from the [proposal](../proposals/court-case-management-first-round.md), added the civil case from service to judgment and enforcement: Deadline in the foundation, and Service, Default Request, Disposition, Judgment Award and Writ in the module. Now 19 records match a table, and 22 of the 24 relationships between them are lookups. Family and probate come in the second round, and access and the record in the third.

## Records that match

"Fit" says how closely the table covers the library's entity. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Table | Fit | Differences |
| --- | --- | --- | --- |
| Case | Adjudication Case, with the module's columns | Close | The number, type, received time, location, related case, access, caption (the case's name), disposition type and date, and closed date match, and the module adds the caseflow track and the amount demanded. Case Status now has Served, At Issue and Reopened. The probate estate's details (decedent, date of death, value) come in the second round, and a case group in the third. |
| Person | Contact | Close | Parties, attorneys, servers and fiduciaries are contacts, under this project's [convention](../design-conventions.md#people-are-contacts), and organizations are accounts. A contact's aliases, description and language are standard or easy columns; its address history is Dataverse's own address records. |
| Party | Case Party | Close | The case, person, role, self-representation, service address and service method match, and the foundation adds start and end dates and substitution, which hold the library's end date. The library adds a notice role (required or optional recipient) and custody status. Party Role lacks family and probate roles, such as protected party, decedent, ward and fiduciary. |
| Representation | Representation | Close | Every field matches, including the bar number. An appointed attorney's order and panel come with appointed counsel in the third round. |
| Filing | Filing | Close | The case, filer, type, receipt time, acceptance status, return reason and the filing it replaces match, and a filing now has a priority and can point to the motion it responds to. Acceptance Status already has Accepted with Modifications, which holds the library's corrections. Judge routing and a deemed filing date aren't there. |
| Document | Core's Document | Partial | The tables link to Core's document. Accepting, returning and endorsing each document of a filing, and its page count and confidentiality, aren't there. |
| Register entry | Docket Entry | Close | The case, type, date, text and the filing, hearing, order and decision it records match, it's marked public or not, and a correction now points to the entry it corrects. Entry Type now has Service Recorded, Default Entered, Judgment Entered and Writ Issued. The entry's created on date holds the library's recorded date. |
| Judicial assignment | Adjudicator Assignment | Close | The judge, dates and end reason match, and an eligibility status records recusal on one case. It doesn't record the rule that made the assignment. Standing recusals come in the third round. |
| Calendar session | Calendar Session | Close | The room, presiding judge, start, end, capacity and conference link match, and the foundation adds a session type, court reporter and bailiff. The case types a session hears are a choice the module can add. |
| Hearing | Hearing | Close | The session, type, scheduled time, participation mode, status and change reason match, and a rescheduled hearing points to the one it replaces, which holds the library's continued-to link. A hearing's recording goes in its transcript document. |
| Motion | Motion | Close | The case, filer, type, filed, submitted and ruling dates, status, assigned judge and filing match. The module's Motions Under Submission view lists the motions waiting for a ruling. |
| Order | Case Order | Close | The type, signer, issue date, motion and document match, and the foundation adds compliance tracking, which is a simple form of the library's conditions. A sanction's amount and payer aren't there. |
| Judgment | Decision, with the module's columns | Close | A judgment is a decision of type Judgment or Default Decision, with its result, signer and the decision it replaces. The module adds the entry date, notice of entry, stay of enforcement, expiration and renewal. The amount and satisfaction are on each Judgment Award. |
| Service | Service | Close | Every field matches. Each attempt is its own record with a status, and a served attempt points to the filed proof and the response deadline. |
| Deadline | Deadline (foundation) | Close | Every field matches, with the docket entry it runs from, the party that must act and the order that extended it. A flow creates the response deadline when a service is served. |
| Default request | Default Request | Close | Every field matches, including the military status check and the declaration date. The module adds the requesting party, the request's filing and a reason when it's returned. |
| Disposition | Disposition | Close | Every field matches: the claim, the party, how it ended, the order or judgment and the disposition it replaces. A flow sets the case's disposition when its last claim is disposed of. |
| Judgment award | Judgment Award | Close | Every field matches, and the module adds costs, an award status and the case. |
| Writ | Writ | Close | Every field matches except that a writ points to the judgment award it enforces rather than to the judgment, so a writ can't ask for more than one award is owed. The judgment is one step away. |

## In the library, not in the module

These are the library's entities with no table yet, by the round that would build them.

**Family and probate (second round).** **Protection order**, **Mediation**, **Condition**, **Fiduciary report** and **Bond** (`req.protection`, `req.mediation`, `req.conditions`, `req.fiduciary`, `req.bond`).

**Access and the record (third round).** **Interpreter request**, **Accommodation request**, **Appearance**, **Access restriction**, **Note**, **Recusal**, **Case group**, **Address** and appointed counsel (`req.interpreter`, `req.accommodation`, `req.remote`, `req.seal`, `req.notes`, `req.assign`, `req.related`, `req.appoint`).

**Shared patterns.** **Message**, **Fee**, **Retention**, **Suggestion** and **Quality review** follow the library's shared patterns. As with Appeals, they wait for Core or a Shared feature. Fees and their waivers matter more to a trial court than to a board, because most self-represented litigants ask for a waiver, so fees are the first candidate for a Shared feature.

## In the module, not in the library

- **Case type as a record.** The foundation's Case Type holds each type's time standard, response period, permitted results and filing fee. The library has only a case type field, and its time standards are in its measures. The response deadline flow reads the response period from it.
- **Decision.** The foundation separates a decision, from draft to signed and issued, from an order. The library has orders and judgments, and a judgment's draft and review are in `req.order`.
- **Delivery.** Each attempt to send a decision or order, and its result. The library's letters pattern covers notices without attempts.
- **Conflict declaration.** A judge's signed declaration of any conflict in a case. The library's courts domain doesn't adopt the conflicts pattern; it handles recusal through assignments and standing recusals.
- **Next Event Date** on the case, kept current by two flows, which the caseflow views use. The library computes the next event in `req.inactive` rather than storing it.
- **Order compliance, session staff and hearing details** such as the court reporter, bailiff, evidence policy and actual start and end times.

## What the first round decided

1. **Court Case Management is a domain module on the Adjudication foundation**: `government/court-case-management`, solution `appbase_courtcasemanagement`, with tables starting `appbase_Court`.
2. **Trial court states are in the foundation's Case Status**: Served, At Issue and Reopened. Appeals doesn't use them.
3. **Deadline is in the foundation**, since Appeals needs it too.
4. **A judgment stays a Decision.** The module adds the columns a judgment needs and keeps awards in their own table.
5. **Dispositions are in the court module**, because a board decides issues through findings instead.
6. **Three roles, not two.** Judges hold Court - Judge, because sharing a case doesn't reach records their roles have no privileges on.

## Not compared yet

- The library's 42 requirements and their acceptance criteria, beyond the ones named above.
- Choice values beyond the status fields, such as party roles, filing types and order types.
- The library's 25 components and how the app's forms, views and flows map to them.

<!-- crosswalk:begin -->

## Appendix: generated comparison

Generated by `.scripts/crosswalk.py` from library domain `us.state.courts` release 0.19.0-draft.1 and module `appbase_courtcasemanagement` 1.0.0.0. Don't edit this part: confirm or correct a match in [courts.json](courts.json) and run `python .scripts/crosswalk.py courts` again.

The library describes 37 entities, 5 of them from its shared patterns, with 2 lifecycles and 42 requirements. The module has 5 tables. 19 entities have a matching table: 19 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Case | Adjudication Case (Adjudication Foundation) | confirmed | caseNumber → Case Number; caseType → Case Type; filedAt → Received Date Time; status → Case Status; track → Track; courtLocation → Location; relatedCaseId → Related Case; confidential → Case Access; caption → Name; amountDemanded → Amount Demanded; dispositionKind → Disposition Type; disposedAt → Disposition Date; closedAt → Closed Date | division, groupId, closeReason, decedentId, diedAt, estateValue |
| Person | Person (Core) | confirmed | – | name, birthDate, identifiers, language, kind, aliases, description |
| Party | Case Party (Adjudication Foundation) | confirmed | caseId → Adjudication Case; personId → Person; role → Party Role ~; selfRepresented → Is Self Represented; serviceAddress → Service Address; eServiceConsent → Service Method | needsInterpreter, noticeRole, custodyStatus, endedAt, endReason |
| Representation | Representation (Adjudication Foundation) | confirmed | partyId → Case Party; attorneyName → Representative Person; barNumber → Bar Number; startsAt → Start Date; endsAt → End Date | appointedBy, panel |
| Filing | Filing (Adjudication Foundation) | confirmed | caseId → Adjudication Case; partyId → Filed By Party; documentType → Filing Type; submittedAt → Received Date Time; status → Acceptance Status; returnReason → Rejection Reason; replacesId → Replaces Filing; priority → Priority; motionId → Responds To Motion | reviewedBy, acceptedAt, routedTo, deemedFiledAt, deemedReason |
| Document | Document (Core) | confirmed | version → Version; status → (no column, confirmed) | filingId, title, pages, confidential, returnReason, endorsedAt |
| Register entry | Docket Entry (Adjudication Foundation) | confirmed | caseId → Adjudication Case; kind → Entry Type; occurredAt → Entry Date Time; text → Entry Text; filingId → Filing; hearingId → Hearing; orderId → Case Order; correctsId → Corrects Entry | recordedAt, actingFor |
| Judicial assignment | Adjudicator Assignment (Adjudication Foundation) | confirmed | caseId → Adjudication Case; judicialOfficer → Adjudicator; assignedAt → Start Date; endedAt → End Date; endReason → End Reason | rule |
| Service | Service | confirmed | caseId → Adjudication Case; partyId → Party Served; method → Service Method; servedAt → Served Date Time; server → Server; proofFiledAt → Proof Filed Date; responseDueAt → Response Deadline; personServed → Person Served | – |
| Deadline | Deadline (Adjudication Foundation) | confirmed | caseId → Adjudication Case; kind → Deadline Type; rule → Rule; dueAt → Due Date; metAt → Met Date; extendedTo → Extended To Date | – |
| Calendar session | Calendar Session (Adjudication Foundation) | confirmed | courtroom → Room; judicialOfficer → Presiding Official; startsAt → Start Date Time; endsAt → End Date Time; capacity → Capacity; remoteLink → Conference Link | caseTypes |
| Hearing | Hearing (Adjudication Foundation) | confirmed | caseId → Adjudication Case; sessionId → Calendar Session; kind → Hearing Type; scheduledAt → Scheduled Date Time; remote → Participation Mode; outcome → Hearing Status; continuanceReason → Change Reason | continuedTo, recordingRef |
| Motion | Motion (Adjudication Foundation) | confirmed | caseId → Adjudication Case; partyId → Filed By Party; kind → Motion Type; filedAt → Filed Date Time; submittedAt → Submitted Date Time; ruledAt → Ruling Date; ruling → Motion Status; judicialOfficer → Assigned To; filingId → Filing | hearingId, priority |
| Default request | Default Request | confirmed | caseId → Adjudication Case; partyId → Defaulting Party; requestedAt → Requested Date; serviceId → Service; militaryStatus → Military Status; militaryCheckedAt → Military Status Checked Date; affidavitAt → Military Affidavit Date; ruling → Default Ruling | – |
| Order | Case Order (Adjudication Foundation) | confirmed | caseId → Adjudication Case; kind → Order Type; signedBy → Signed By; signedAt → Issued Date; motionId → Motion; documentId → Document | enteredAt, amount, payerPartyId |
| Disposition | Disposition | confirmed | caseId → Adjudication Case; filingId → Claim; partyId → Party; kind → Disposition Type; disposedAt → Disposed Date; orderId → Case Order; judgmentId → Judgment; replacesId → Replaces Disposition | – |
| Judgment | Decision (Adjudication Foundation) | confirmed | caseId → Adjudication Case; kind → Decision Type; amount → (no column, confirmed); enteredAt → Entered Date; noticeSentAt → Notice Of Entry Date; satisfiedAt → (no column, confirmed); expiresAt → Expiration Date; amendsId → Replaces Decision; stayedUntil → Enforcement Stayed Until; renewedAt → Renewed Date | – |
| Judgment award | Judgment Award | confirmed | judgmentId → Judgment; creditorPartyId → Creditor; debtorPartyId → Debtor; kind → Award Type; amount → Amount; terms → Terms; installmentAmount → Installment Amount; installmentFrequency → Installment Frequency; satisfiedAt → Satisfied Date; vacatedAt → Vacated Date | – |
| Writ | Writ | confirmed | kind → Writ Type; issuedAt → Issued Date; amount → Amount; levyingOfficer → Levying Officer; returnedAt → Returned Date; collected → Amount Collected; exemptionClaimedAt → Exemption Claimed Date; exemptionRuling → Exemption Ruling | judgmentId |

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
| Appearance | hearingId, partyId, checkedInAt, appeared, mode |  |
| Interpreter request | partyId, hearingId, language, interpreter, bookedAt, provided |  |
| Accommodation request | partyId, hearingId, request, decision, decidedAt, decidedBy |  |
| Mediation | caseId, referredAt, screenedAt, safetyConcern, separateSessions, sessionAt, result, mediator |  |
| Protection order | caseId, orderId, protectedPartyId, restrainedPartyId, kind, issuedAt, expiresAt, servedAt, registryEnteredAt, firearmsProhibited |  |
| Condition | caseId, orderId, partyId, kind, provider, dueAt, metAt, outcome |  |
| Fiduciary report | caseId, partyId, kind, dueAt, filedAt, examinedAt, finding, approvedAt |  |
| Bond | caseId, partyId, surety, amount, kind, filedAt, changedAt, releasedAt |  |
| Access restriction | caseId, documentId, level, basis, orderId, effectiveAt, endsAt, endsWhen |  |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Adjudication Case (Adjudication Foundation) | Case Relationship Type, Description, Docketed Date, Judicial District, Organization Unit, Priority, Priority Reason, Amount Demanded (Base), Next Event Date, Track Assigned Date |
| Person (Core) | Custom Page State |
| Case Party (Adjudication Foundation) | Account, End Date, Is Primary Party, Service Email, Start Date, Substitutes For Party, Substitution Order |
| Representation (Adjudication Foundation) | Adjudication Case, Admission Checked Date, Appointment Document, Bar State, Is Lead Representative, Pro Hac Vice, Representation Type, Representative Account |
| Filing (Adjudication Foundation) | Description, Document, Filed By Person, Filing Fee Amount, Filing Fee Amount (Base), Filing Number, Is Public, Page Count, Payment Status, Received Method |
| Document (Core) | Author, Description, Document Number, External Author, File Name, File Size, File URL, General Category, Owning Organization Unit, Publication Date, Publication Status, Security Classification |
| Docket Entry (Adjudication Foundation) | Decision, Document, Entered By, Entry Number, Is Public, Motion |
| Adjudicator Assignment (Adjudication Foundation) | Assigned By, Assignment Role, Eligibility Status, Restricted Reason |
| Service | Proof Filing, Server Registration Number, Service Status |
| Deadline (Adjudication Foundation) | Deadline Status, Extension Order, Responsible Party, Triggering Entry |
| Calendar Session (Adjudication Foundation) | Bailiff, Court Reporter, Details, Is Public Session, Location, Organization Unit, Participation Mode, Session Status, Session Type |
| Hearing (Adjudication Foundation) | Actual End Date Time, Actual Start Date Time, Closed To Public, Conference Link, Court Reporter, Details, Duration Minutes, Evidence Policy, Location, Presiding Official, Purpose, Replaces Hearing, Transcript Document, Transcript Required |
| Motion (Adjudication Foundation) | Challenged Assignment, Details, Requested Relief, Response Due Date, Ruled By, Sworn Statement Date |
| Default Request | Request Filing, Requesting Party, Return Reason, Ruled By, Ruling Date |
| Case Order (Adjudication Foundation) | Compliance Details, Compliance Due Date, Compliance Status, Decision, Description, Effective Date, Expiration Date, Order Number, Order Status, Responsible Party |
| Disposition | In Favor Of, With Prejudice |
| Decision (Adjudication Foundation) | Decision Number, Decision Result, Decision Status, Decision Summary, Document, Hearing, Is Final Decision, Issued Date, Legal Authority, Prepared By, Returned Reason, Signed By, Signed Date Time, Version Number |
| Judgment Award | Adjudication Case, Amount (Base), Award Status, Costs, Costs (Base), Installment Amount (Base) |
| Writ | Adjudication Case, Amount (Base), Amount Collected (Base), Exemption Hearing, Judgment Award, Requested Date, Writ Status |

### Module tables with no library entity

None.

### Relationships

Of the library's 24 relationships between two matched entities, the module has 22 as lookups, 1 as lookups the other way round, and lacks 1.

| Library relationship | In the module |
| --- | --- |
| Document → Filing (`filingId`) | the other way round: Filing (Adjudication Foundation) looks up Document (Core) |
| Writ → Judgment (`judgmentId`) | missing: Writ has no lookup to Decision (Adjudication Foundation) |

### Lifecycles

**Case**: Filed, Served, At issue, Disposed, Reopened, Closed.

- Adjudication Case, Case Status: has Served, At issue, Reopened, Closed; lacks Filed, Disposed; adds Received, Docketed, Active, Decided, Dismissed.

**Filing**: Submitted, With the judge, Accepted, Returned.

- Filing, Acceptance Status: has Accepted; lacks Submitted, With the judge, Returned; adds Pending, Accepted with Modifications, Rejected, Deferred.

<!-- crosswalk:end -->
