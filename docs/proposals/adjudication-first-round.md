# Proposal: Adjudication, first round

[Adjudication crosswalk](../crosswalks/adjudication.md) · [Backlog](../backlog.md) · [Design conventions](../design-conventions.md)

**Proposed and built December 23, 2026.** What was built is in the design notes for the [Adjudication foundation](../../foundation/adjudication/DESIGN.md) and [Appeals](../../adjudication/appeals/DESIGN.md).

This proposal turns the [Adjudication crosswalk's](../crosswalks/adjudication.md#decisions-this-crosswalk-raised) first round into tables, columns and choices. It follows the decided split. The records every forum shares go in a new **Adjudication foundation** solution. The current Adjudication module becomes **Appeals**, for agency appeals boards, ALJ hearing offices and appellate courts, and it adds what only appeals need. A Court Case Management module for trial courts will build on the same foundation later, so the foundation is designed for trial courts too.

No agency uses the module, so its ten Court Case tables are replaced rather than migrated. Where an old column carries over, its row says what it was.

## Questions for the maintainer

1. **Case status values.** The proposal uses the library's six states, but calls the middle one **Active** instead of "In review", because a trial court's open case isn't "in review". The library can follow.
2. **Display names.** "Adjudication Case", because Dataverse already has a table called Case. "Case Party" and "Case Order", because Party is vague and Dynamics 365 Sales has an Order table. "Calendar Session" for the old Court Session, and "Adjudicator Assignment" for a board member, ALJ or judge assigned to decide a case.
3. **One Case Access choice** (Public, Confidential, Sealed) replaces Is Sealed, Visibility and the security classification up to Top Secret.
4. **Tasks become Core Action Items** regarding the case or a record under it, instead of a module Work Item table. Investigations' peer reviews already do this.
5. **Issue history waits for the second round.** Splitting and combining issues needs a link table. Until then, an issue that's replaced is marked Replaced.

## How to read the tables

Each table lists its columns with their schema names, which follow the [naming convention](../design-conventions.md#column-types): `appbase_` and PascalCase, dates ending in Date or DateTime, yes or no using Core's `appbase_yesno`, and lookups named for the role. Every table also has `appbase_Name`, its owner and Dataverse's own status. "New choice" means a global choice in that solution. Its values are listed under [Choices](#choices).

## The Adjudication foundation

Solution `appbase_adjudicationfoundation`, "App Base - Adjudication Foundation", in `foundation/adjudication`. It's built in APP BASE - FOUNDATION and depends only on Core. Its tables start with `appbase_Adjudication`.

### Case Type

`appbase_AdjudicationCaseType`, a reference table, organization-owned. Holds the rules for each kind of case (`req.casetype`). An agency's board and its hearing office can share one installation, each with its own types.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Code | `appbase_Code` | Text | A short code, such as GCD |
| Forum Type | `appbase_ForumType` | New choice | Appeals board, hearing office, trial court or appellate court |
| Case Category | `appbase_CaseCategory` | New choice | Administrative, or a court category for statistical reporting |
| Organization Unit | `appbase_OrganizationUnit` | Lookup to Organization Unit | The board, office or court that hears this type; blank for any |
| Target Days To Decision | `appbase_TargetDaysToDecision` | Whole number | The time standard that aging views measure against |
| Response Period Days | `appbase_ResponsePeriodDays` | Whole number | Days a respondent has to answer, shown on the acknowledgment |
| Permitted Results | `appbase_PermittedResults` | Choices, Adjudication Result | The results a decision of this type may have |
| Required Decision Sections | `appbase_RequiredDecisionSections` | Multiple lines of text | |
| Filing Fee Amount | `appbase_FilingFeeAmount` | Currency | Until fees become a shared feature |
| Legal Authority | `appbase_LegalAuthority` | Lookup to Legal Authority | The rules that govern this type |
| Effective Date | `appbase_EffectiveDate` | Date only | Rules are dated, so a later change doesn't rewrite earlier cases |
| End Date | `appbase_EndDate` | Date only | |
| Description | `appbase_Description` | Multiple lines of text | |

### Adjudication Case

`appbase_AdjudicationCase`. Replaces Court Case. Name holds the caption, such as "Riverside Library v. Department of Education". The owner is the responsible clerk or team. The case has an access team, and its relationships to the records under it cascade sharing, as Investigations does. Activities are enabled, so Action Items and emails can be regarding it.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Case Number | `appbase_CaseNumber` | Text | Carried over |
| Case Type | `appbase_CaseType` | Lookup to Case Type | Was a choice of court case types |
| Organization Unit | `appbase_OrganizationUnit` | Lookup to Organization Unit | The board, office or court hearing it |
| Case Status | `appbase_CaseStatus` | New choice | Received, Docketed, Active, Decided, Dismissed, Closed. Was Court Case Stage |
| Received DateTime | `appbase_ReceivedDateTime` | Date and time | When the notice or first filing arrived; it never changes (`req.screen`). Was Filing Date |
| Docketed Date | `appbase_DocketedDate` | Date only | |
| Disposition Type | `appbase_DispositionType` | New choice | How the case ended, for clearance and time-to-disposition reporting |
| Disposition Date | `appbase_DispositionDate` | Date only | |
| Closed Date | `appbase_ClosedDate` | Date only | Carried over |
| Case Access | `appbase_CaseAccess` | New choice | Public, Confidential or Sealed. Replaces Is Sealed, Visibility and Security Classification |
| Priority | `appbase_Priority` | Core `appbase_priority` | Carried over |
| Priority Reason | `appbase_PriorityReason` | Multiple lines of text | Why the case was advanced (`req.docket`) |
| Location | `appbase_Location` | Lookup to Location | Was Court Location |
| Judicial District | `appbase_JudicialDistrict` | Lookup to Judicial District | Carried over |
| Related Case | `appbase_RelatedCase` | Lookup to Adjudication Case | Carried over |
| Case Relationship Type | `appbase_CaseRelationshipType` | Core `appbase_caserelationshiptype` | Carried over |
| Description | `appbase_Description` | Multiple lines of text | Carried over |

Dropped: Assigned Judge (now Adjudicator Assignment), Case Title (now Name), Jury Trial Requested (for a later Jury Management module), Settlement Amount (for resolutions in the second round), Next Hearing Date and Last Action Date (shown from hearings and the docket instead).

### Case Party

`appbase_AdjudicationParty`. One person's or organization's role in one case.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Party Role | `appbase_PartyRole` | New choice | Neutral across forums, such as appellant, respondent, plaintiff, defendant |
| Person | `appbase_Person` | Lookup to Contact | Person or Account, as Investigation Party does |
| Account | `appbase_Account` | Lookup to Account | |
| Is Primary Party | `appbase_IsPrimaryParty` | Yes or no | Carried over |
| Is Self Represented | `appbase_IsSelfRepresented` | Yes or no | Was Is Pro Se |
| Start Date | `appbase_StartDate` | Date only | Carried over |
| End Date | `appbase_EndDate` | Date only | Carried over |
| Substitutes For Party | `appbase_SubstitutesForParty` | Lookup to Case Party | The earlier party this one replaces (`req.substitute`) |
| Substitution Order | `appbase_SubstitutionOrder` | Lookup to Case Order | The order that approved it |
| Service Method | `appbase_ServiceMethod` | Core `appbase_methodofcontact` | How the party wants papers sent. Was Contact Method |
| Service Email | `appbase_ServiceEmail` | Email | For this case only, when it differs from the contact's |
| Service Address | `appbase_ServiceAddress` | Multiple lines of text | For this case only. Replaces four address columns |

Dropped: Party Type (Person or Account says it), Party Status (a generic project choice), Representation Required, Notification Phone, Description.

### Representation

`appbase_AdjudicationRepresentation`. Who acts for a party, from when to when.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | Carried over |
| Case Party | `appbase_CaseParty` | Lookup | Carried over |
| Representative Person | `appbase_RepresentativePerson` | Lookup to Contact | Was Representative |
| Representative Account | `appbase_RepresentativeAccount` | Lookup to Account | The firm or legal aid organization. Was Representative Organization |
| Representation Type | `appbase_RepresentationType` | New choice | |
| Is Lead Representative | `appbase_IsLeadRepresentative` | Yes or no | Was Is Lead Counsel |
| Start Date | `appbase_StartDate` | Date only | Carried over |
| End Date | `appbase_EndDate` | Date only | Carried over; notices stop going to the representative after it |
| Bar Number | `appbase_BarNumber` | Text | Carried over |
| Bar State | `appbase_BarState` | Lookup to State or Province | Carried over |
| Admission Checked Date | `appbase_AdmissionCheckedDate` | Date only | When the bar admission or accreditation was checked (`req.authority`) |
| Pro Hac Vice | `appbase_ProHacVice` | Yes or no | Carried over |
| Appointment Document | `appbase_AppointmentDocument` | Lookup to Document | The notice of appearance or appointment |

Dropped: Contact Email and Contact Phone (on the contact), Operational Status, Admission Date, Description. Which issues an appointment covers comes with Appeals in the second round.

### Filing

`appbase_AdjudicationFiling`. Something a party or the agency submits.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Filing Number | `appbase_FilingNumber` | Text | Carried over |
| Filing Type | `appbase_FilingType` | New choice | |
| Filed By Party | `appbase_FiledByParty` | Lookup to Case Party | Carried over |
| Filed By Person | `appbase_FiledByPerson` | Lookup to Contact | The person who submitted it, often a representative |
| Received DateTime | `appbase_ReceivedDateTime` | Date and time | The receipt time; it never changes. Was Filing Date Time |
| Received Method | `appbase_ReceivedMethod` | Core `appbase_methodofcontact` | Was Is Electronic Filing |
| Document | `appbase_Document` | Lookup to Document | Carried over |
| Page Count | `appbase_PageCount` | Whole number | Carried over |
| Acceptance Status | `appbase_AcceptanceStatus` | Core `appbase_itemacceptancestatus` | Pending, accepted or rejected. Was Approval Status |
| Rejection Reason | `appbase_RejectionReason` | Multiple lines of text | |
| Replaces Filing | `appbase_ReplacesFiling` | Lookup to Filing | A corrected filing points to the one it replaces |
| Is Public | `appbase_IsPublic` | Yes or no | Whether the public docket may show it |
| Filing Fee Amount | `appbase_FilingFeeAmount` | Currency | Carried over, until fees become a shared feature |
| Payment Status | `appbase_PaymentStatus` | Core `appbase_paymentstatus` | Carried over |
| Description | `appbase_Description` | Multiple lines of text | Carried over |

Dropped: Priority, Organization Unit, Response Due Date and Response Received Date (deadlines come in the second round).

### Docket Entry

`appbase_AdjudicationDocketEntry`. The case's official register of actions.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Entry Number | `appbase_EntryNumber` | Whole number | Was text; a number sorts in order |
| Entry DateTime | `appbase_EntryDateTime` | Date and time | Carried over |
| Entry Type | `appbase_EntryType` | New choice | |
| Entry Text | `appbase_EntryText` | Multiple lines of text | The wording the docket shows. Was Description |
| Is Public | `appbase_IsPublic` | Yes or no | Was Is Public Record |
| Entered By | `appbase_EnteredBy` | Lookup to User | |
| Filing | `appbase_Filing` | Lookup | Was Related Filing |
| Hearing | `appbase_Hearing` | Lookup | Was Related Hearing |
| Motion | `appbase_Motion` | Lookup | |
| Case Order | `appbase_CaseOrder` | Lookup | Was Related Order |
| Decision | `appbase_Decision` | Lookup | Was Related Decision |
| Document | `appbase_Document` | Lookup to Document | For an entry with no filing, such as a minute entry |

Dropped: Filed By and Filed By Organization (on the filing), Security Classification.

### Calendar Session

`appbase_AdjudicationSession`. A block on the calendar that hearings are scheduled into. Replaces Court Session.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Organization Unit | `appbase_OrganizationUnit` | Lookup to Organization Unit | Was Court |
| Session Type | `appbase_SessionType` | New choice | |
| Start DateTime | `appbase_StartDateTime` | Date and time | Was Session Date and Start Time |
| End DateTime | `appbase_EndDateTime` | Date and time | Was End Time |
| Location | `appbase_Location` | Lookup to Location | Carried over |
| Room | `appbase_Room` | Text | Was Courtroom Number |
| Presiding Official | `appbase_PresidingOfficial` | Lookup to User | Was a contact |
| Participation Mode | `appbase_ParticipationMode` | Core `appbase_participationmode` | Carried over |
| Conference Link | `appbase_ConferenceLink` | URL | |
| Capacity | `appbase_Capacity` | Whole number | Carried over |
| Is Public Session | `appbase_IsPublicSession` | Yes or no | Carried over |
| Court Reporter | `appbase_CourtReporter` | Lookup to Contact | Carried over |
| Bailiff | `appbase_Bailiff` | Lookup to Contact | Carried over |
| Session Status | `appbase_SessionStatus` | New choice | Scheduled, Held, Cancelled. Was Operational Status |
| Details | `appbase_Details` | Multiple lines of text | Was Session Notes |

Dropped: Session Number, Is Emergency Session (now a session type), Description.

### Hearing

`appbase_AdjudicationHearing`. One scheduled hearing in a case (`req.schedule`, `req.argument`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Calendar Session | `appbase_CalendarSession` | Lookup | Was Court Session |
| Hearing Type | `appbase_HearingType` | New choice | |
| Purpose | `appbase_Purpose` | Multiple lines of text | What the hearing will address |
| Evidence Policy | `appbase_EvidencePolicy` | New choice | Testimony and new evidence, or argument on the existing record |
| Scheduled DateTime | `appbase_ScheduledDateTime` | Date and time | Carried over |
| Duration Minutes | `appbase_DurationMinutes` | Whole number, duration | Carried over |
| Location | `appbase_Location` | Lookup to Location | Carried over |
| Participation Mode | `appbase_ParticipationMode` | Core `appbase_participationmode` | Carried over |
| Conference Link | `appbase_ConferenceLink` | URL | |
| Presiding Official | `appbase_PresidingOfficial` | Lookup to User | Was a contact |
| Hearing Status | `appbase_HearingStatus` | New choice | Replaces Hearing Stage, Overall Result and Attendance Status |
| Replaces Hearing | `appbase_ReplacesHearing` | Lookup to Hearing | A rescheduled hearing points to the one it replaces |
| Change Reason | `appbase_ChangeReason` | Multiple lines of text | Required when it replaces another |
| Actual Start DateTime | `appbase_ActualStartDateTime` | Date and time | Carried over |
| Actual End DateTime | `appbase_ActualEndDateTime` | Date and time | Carried over |
| Transcript Required | `appbase_TranscriptRequired` | Yes or no | |
| Transcript Document | `appbase_TranscriptDocument` | Lookup to Document | Was Transcript Available |
| Court Reporter | `appbase_CourtReporter` | Lookup to Contact | Carried over |
| Closed To Public | `appbase_ClosedToPublic` | Yes or no | Was Is Sealed Hearing |
| Details | `appbase_Details` | Multiple lines of text | Was Hearing Notes |

Dropped: Hearing Number, Priority, Recording Available, Description. Who attended comes in the third round.

### Motion

`appbase_AdjudicationMotion`, new. A party's procedural request, with its own status while the case continues (`req.motion`, `req.disqualify`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Motion Type | `appbase_MotionType` | New choice | |
| Filed By Party | `appbase_FiledByParty` | Lookup to Case Party | |
| Filing | `appbase_Filing` | Lookup to Filing | The filing that carries the motion |
| Filed DateTime | `appbase_FiledDateTime` | Date and time | |
| Requested Relief | `appbase_RequestedRelief` | Multiple lines of text | |
| Motion Status | `appbase_MotionStatus` | New choice | |
| Assigned To | `appbase_AssignedTo` | Lookup to User | The docket attorney or official preparing the ruling |
| Response Due Date | `appbase_ResponseDueDate` | Date only | |
| Ruled By | `appbase_RuledBy` | Lookup to User | |
| Ruling Date | `appbase_RulingDate` | Date only | The ruling itself is a Case Order that points to the motion |
| Challenged Assignment | `appbase_ChallengedAssignment` | Lookup to Adjudicator Assignment | For a claim that an adjudicator is biased |
| Sworn Statement Date | `appbase_SwornStatementDate` | Date only | A bias claim without one goes back to the party |
| Details | `appbase_Details` | Multiple lines of text | |

### Case Order

`appbase_AdjudicationOrder`. Replaces Court Case Order.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Order Number | `appbase_OrderNumber` | Text | Carried over |
| Order Type | `appbase_OrderType` | New choice | |
| Motion | `appbase_Motion` | Lookup to Motion | The motion it rules on |
| Decision | `appbase_Decision` | Lookup to Decision | The decision it carries out. Carried over |
| Order Status | `appbase_OrderStatus` | New choice | Replaces Order Stage's ten values |
| Signed By | `appbase_SignedBy` | Lookup to User | Was Issuing Official, a contact |
| Issued Date | `appbase_IssuedDate` | Date only | Carried over |
| Effective Date | `appbase_EffectiveDate` | Date only | Carried over |
| Expiration Date | `appbase_ExpirationDate` | Date only | Carried over |
| Document | `appbase_Document` | Lookup to Document | Carried over |
| Responsible Party | `appbase_ResponsibleParty` | Lookup to Case Party | Who must comply. Carried over |
| Compliance Due Date | `appbase_ComplianceDueDate` | Date only | Carried over |
| Compliance Status | `appbase_ComplianceStatus` | Core `appbase_compliancestatus` | Carried over |
| Compliance Details | `appbase_ComplianceDetails` | Multiple lines of text | Was Compliance Notes |
| Description | `appbase_Description` | Multiple lines of text | Carried over |

Dropped: Compliance Requirement (a Core compliance framework record, which doesn't fit), Appeal Status, Is Temporary (the expiration date says it), Priority.

### Decision

`appbase_AdjudicationDecision`. Replaces Court Case Decision. A decision has versions until it's signed (`req.sign`). In Appeals, its findings for each issue hang off it.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Decision Number | `appbase_DecisionNumber` | Text | Carried over |
| Decision Type | `appbase_DecisionType` | New choice | |
| Decision Result | `appbase_DecisionResult` | New choice, Adjudication Result | Was Overall Result |
| Decision Status | `appbase_DecisionStatus` | New choice | Replaces Publication Status |
| Version Number | `appbase_VersionNumber` | Whole number | The version that's signed |
| Prepared By | `appbase_PreparedBy` | Lookup to User | The decision writer |
| Signed By | `appbase_SignedBy` | Lookup to User | Was Deciding Official, a contact |
| Signed DateTime | `appbase_SignedDateTime` | Date and time | Was Decision Date Time |
| Issued Date | `appbase_IssuedDate` | Date only | When it was sent to the parties |
| Returned Reason | `appbase_ReturnedReason` | Multiple lines of text | Why a draft was sent back to the writer |
| Replaces Decision | `appbase_ReplacesDecision` | Lookup to Decision | A later decision on the same case |
| Is Final Decision | `appbase_IsFinalDecision` | Yes or no | Carried over |
| Hearing | `appbase_Hearing` | Lookup to Hearing | Was Related Hearing |
| Document | `appbase_Document` | Lookup to Document | The signed copy. Was Supporting Document |
| Legal Authority | `appbase_LegalAuthority` | Lookup to Legal Authority | Carried over |
| Decision Summary | `appbase_DecisionSummary` | Rich text | Was Legal Reasoning; reasoning for each issue goes on its finding |

Dropped: Appeal Status and Appealed Date (now a review petition), Related Filing, Description.

### Delivery

`appbase_AdjudicationDelivery`, new. Each attempt to send a decision or order to a party, with its result (`req.send`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Decision | `appbase_Decision` | Lookup to Decision | |
| Case Order | `appbase_CaseOrder` | Lookup to Case Order | |
| Case Party | `appbase_CaseParty` | Lookup to Case Party | The party the copy is for |
| Recipient Person | `appbase_RecipientPerson` | Lookup to Contact | The party or their representative |
| Recipient Account | `appbase_RecipientAccount` | Lookup to Account | |
| Delivery Method | `appbase_DeliveryMethod` | Core `appbase_methodofcontact` | |
| Sent DateTime | `appbase_SentDateTime` | Date and time | |
| Attempt Number | `appbase_AttemptNumber` | Whole number | A retry is a new delivery; the earlier one stays |
| Delivery Status | `appbase_DeliveryStatus` | New choice | |
| Confirmed DateTime | `appbase_ConfirmedDateTime` | Date and time | |
| Tracking Reference | `appbase_TrackingReference` | Text | |
| Details | `appbase_Details` | Multiple lines of text | |

### Adjudicator Assignment

`appbase_AdjudicationAssignment`, new. The board members, ALJs or judges deciding a case, each for a dated interval (`req.conflict`). Replaces Assigned Judge.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Adjudicator | `appbase_Adjudicator` | Lookup to User | A user, because adjudicators rule and sign in the app |
| Assignment Role | `appbase_AssignmentRole` | New choice | |
| Assigned By | `appbase_AssignedBy` | Lookup to User | |
| Start Date | `appbase_StartDate` | Date only | |
| End Date | `appbase_EndDate` | Date only | |
| Eligibility Status | `appbase_EligibilityStatus` | New choice | Declaration pending until a conflict declaration is signed |
| End Reason | `appbase_EndReason` | New choice | |
| Restricted Reason | `appbase_RestrictedReason` | Multiple lines of text, secured | The reason for a recusal, which stays out of the public history |

A flow adds the adjudicator to the case's access team while the assignment is eligible, and removes them when it ends. That's how a recused member loses access to the draft.

### Conflict Declaration

`appbase_AdjudicationConflictDeclaration`, new. Matches Investigations' table.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudicator Assignment | `appbase_AdjudicatorAssignment` | Lookup | |
| Declared By | `appbase_DeclaredBy` | Lookup to User | |
| Signed DateTime | `appbase_SignedDateTime` | Date and time | |
| Has Conflict | `appbase_HasConflict` | Yes or no | |
| Declared Conflicts | `appbase_DeclaredConflicts` | Multiple lines of text, secured | |
| Recused | `appbase_Recused` | Yes or no | |

### Removed

Court Case Work Item goes. Work on a case becomes Core Action Items regarding the case or a record under it, with their owner, due date and status.

## Appeals

Solution `appbase_appeals`, "App Base - Appeals", in `adjudication/appeals`, renamed from Adjudication. It's built in APP BASE - DOMAINS and depends on Core and the Adjudication foundation. Its tables start with `appbase_Appeal`.

### Columns Appeals adds to Adjudication Case

A domain module can add columns to a foundation table. These say what decision is under appeal, which a trial court case doesn't have.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Decision Under Review | `appbase_DecisionUnderReview` | Text | The agency's or lower body's decision, by its reference |
| Decision Under Review Date | `appbase_DecisionUnderReviewDate` | Date only | Timeliness runs from it |
| Deciding Office | `appbase_DecidingOffice` | Lookup to Organization Unit | The agency office that decided it |
| Deciding Organization | `appbase_DecidingOrganization` | Lookup to Account | When another agency or a lower court decided it |
| Program | `appbase_Program` | Lookup to Program | The program the decision was made under |

### Issue

`appbase_AppealIssue`, new. One question the appeal raises (`req.scope`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Issue Number | `appbase_IssueNumber` | Whole number | |
| Question | `appbase_Question` | Multiple lines of text | |
| Source Passage | `appbase_SourcePassage` | Multiple lines of text | The words in the notice it came from |
| Raised By Party | `appbase_RaisedByParty` | Lookup to Case Party | |
| Issue Status | `appbase_IssueStatus` | New choice | |

### Finding

`appbase_AppealFinding`, new. The decision on one issue (`req.decision`, `req.draft`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Decision | `appbase_Decision` | Lookup to Decision | |
| Issue | `appbase_Issue` | Lookup to Issue | |
| Finding Number | `appbase_FindingNumber` | Whole number | |
| Finding Result | `appbase_FindingResult` | Foundation choice, Adjudication Result | |
| Reasoning | `appbase_Reasoning` | Rich text | |
| Supporting Filing | `appbase_SupportingFiling` | Lookup to Filing | Until citations to a page come in the second round |
| Supporting Pages | `appbase_SupportingPages` | Text | Such as "pp. 1–2" |

### Instruction

`appbase_AppealInstruction`, new. An action a finding requires (`req.return`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Finding | `appbase_Finding` | Lookup | |
| Required Action | `appbase_RequiredAction` | Multiple lines of text | |
| Responsible Party | `appbase_ResponsibleParty` | Lookup to Case Party | Usually the agency |
| Due Date | `appbase_DueDate` | Date only | |
| Review Date | `appbase_ReviewDate` | Date only | |
| Instruction Status | `appbase_InstructionStatus` | New choice | |
| Completed Date | `appbase_CompletedDate` | Date only | |

When the decision is issued, a flow creates one Action Item regarding each instruction, and never a second one for the same instruction.

### Preliminary Question

`appbase_AppealPreliminaryQuestion`, new. Whether the board can hear the appeal (`req.screen`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Question Type | `appbase_QuestionType` | New choice | |
| Raised DateTime | `appbase_RaisedDateTime` | Date and time | |
| Raised By | `appbase_RaisedBy` | Lookup to User | |
| Basis | `appbase_Basis` | Multiple lines of text | Why it was flagged |
| Response Filing | `appbase_ResponseFiling` | Lookup to Filing | The party's answer |
| Ruling | `appbase_Ruling` | New choice | |
| Ruled By | `appbase_RuledBy` | Lookup to User | |
| Ruling Date | `appbase_RulingDate` | Date only | |
| Ruling Reason | `appbase_RulingReason` | Multiple lines of text | |

### Review Petition

`appbase_AppealReviewPetition`, new. A request for further review of particular findings (`req.petition`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup | |
| Decision | `appbase_Decision` | Lookup to Decision | |
| Petitioner Party | `appbase_PetitionerParty` | Lookup to Case Party | |
| Filing | `appbase_Filing` | Lookup to Filing | |
| Received Date | `appbase_ReceivedDate` | Date only | |
| Reviewing Office | `appbase_ReviewingOffice` | Lookup to Organization Unit | |
| Reviewing Organization | `appbase_ReviewingOrganization` | Lookup to Account | When another body, such as a court, reviews it |
| Petition Status | `appbase_PetitionStatus` | New choice | |
| Completed Date | `appbase_CompletedDate` | Date only | |
| Details | `appbase_Details` | Multiple lines of text | |

### Challenged Finding

`appbase_AppealChallengedFinding`, new. One finding a petition challenges, and what became of it.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Review Petition | `appbase_ReviewPetition` | Lookup | |
| Finding | `appbase_Finding` | Lookup | |
| Challenge Result | `appbase_ChallengeResult` | Foundation choice, Adjudication Result | |
| Resulting Finding | `appbase_ResultingFinding` | Lookup to Finding | The finding that replaced it |
| Instruction | `appbase_Instruction` | Lookup to Instruction | Such as a return to the original office |
| Reason | `appbase_Reason` | Multiple lines of text | |

## Choices

Every value list is proposed. Each choice is global in its solution, named with the solution's subject so it can't collide with another module's.

**Adjudication foundation:**

| Choice | Used by | Values |
| --- | --- | --- |
| `appbase_adjudicationforumtype` | Case Type | Appeals Board, Hearing Office, Trial Court, Appellate Court |
| `appbase_adjudicationcasecategory` | Case Type | Administrative, Civil, Criminal, Family, Juvenile, Probate, Traffic, Small Claims |
| `appbase_adjudicationcasestatus` | Case | Received, Docketed, Active, Decided, Dismissed, Closed |
| `appbase_adjudicationdispositiontype` | Case | Decided On The Merits, Dismissed, Withdrawn, Settled, Default, Transferred, Consolidated |
| `appbase_adjudicationcaseaccess` | Case | Public, Confidential, Sealed |
| `appbase_adjudicationpartyrole` | Case Party | Appellant, Respondent, Petitioner, Plaintiff, Defendant, Intervenor, Amicus, Real Party In Interest, Third Party |
| `appbase_adjudicationrepresentationtype` | Representation | Retained Attorney, Pro Bono Attorney, Legal Aid, Court Appointed Attorney, Agency Counsel, Accredited Representative, Non-Attorney Representative, Guardian Ad Litem, Power Of Attorney |
| `appbase_adjudicationfilingtype` | Filing | Notice Of Appeal, Petition, Complaint, Answer, Response, Reply, Motion, Brief, Exhibit, Declaration, Record, Transcript, Notice, Correspondence, Other |
| `appbase_adjudicationdocketentrytype` | Docket Entry | Filing Received, Filing Rejected, Party Added, Motion Filed, Motion Ruled, Hearing Scheduled, Hearing Held, Order Issued, Decision Issued, Notice Sent, Status Changed, Minute Entry, Other |
| `appbase_adjudicationsessiontype` | Calendar Session | Regular Calendar, Motion Calendar, Trial Calendar, Hearing Docket, Oral Argument Calendar, Settlement Conference, Special Session, Emergency Session |
| `appbase_adjudicationsessionstatus` | Calendar Session | Scheduled, Held, Cancelled |
| `appbase_adjudicationhearingtype` | Hearing | Prehearing Conference, Status Conference, Motion Hearing, Evidentiary Hearing, Oral Argument, Trial, Settlement Conference, Other |
| `appbase_adjudicationevidencepolicy` | Hearing | Testimony And New Evidence, Argument On The Existing Record |
| `appbase_adjudicationhearingstatus` | Hearing | Scheduled, Held, Postponed, Cancelled, Withdrawn, No Show |
| `appbase_adjudicationmotiontype` | Motion | Extension Of Time, Stay, Continuance, Dismiss, Summary Decision, Compel, Protective Order, Disqualify Adjudicator, Reconsideration, Amend, Intervene, Substitute Party, Other |
| `appbase_adjudicationmotionstatus` | Motion | Pending, Under Advisement, Granted, Granted In Part, Denied, Withdrawn, Moot, Returned |
| `appbase_adjudicationordertype` | Case Order | Procedural Order, Scheduling Order, Ruling On Motion, Stay Order, Protective Order, Substitution Order, Consolidation Order, Remand Order, Dismissal Order, Show Cause Order, Consent Order, Other |
| `appbase_adjudicationorderstatus` | Case Order | Draft, Signed, Issued, Vacated, Expired |
| `appbase_adjudicationdecisiontype` | Decision | Initial Decision, Recommended Decision, Final Decision, Judgment, Dismissal, Remand, Decision On Reconsideration, Consent Decision, Default Decision |
| `appbase_adjudicationresult` | Decision, Case Type, and Appeals' Finding and Challenged Finding | Granted, Granted In Part, Denied, Affirmed, Affirmed In Part, Reversed, Modified, Remanded, Dismissed, Moot |
| `appbase_adjudicationdecisionstatus` | Decision | Draft, In Review, Returned, Signed, Issued, Superseded |
| `appbase_adjudicationdeliverystatus` | Delivery | Pending, Delivered, Returned, Failed |
| `appbase_adjudicationassignmentrole` | Adjudicator Assignment | Presiding, Member, Sole Adjudicator, Alternate |
| `appbase_adjudicationeligibilitystatus` | Adjudicator Assignment | Declaration Pending, Eligible, Recused, Disqualified |
| `appbase_adjudicationassignmentendreason` | Adjudicator Assignment | Recused, Disqualified, Reassigned, Unavailable, Case Closed |

**Appeals:**

| Choice | Used by | Values |
| --- | --- | --- |
| `appbase_appealissuestatus` | Issue | Open, Decided, Settled, Withdrawn, Remanded, Replaced |
| `appbase_appealinstructionstatus` | Instruction | Open, Completed, Outstanding, Cancelled |
| `appbase_appealquestiontype` | Preliminary Question | Jurisdiction, Timeliness, Standing, Exhaustion, Other |
| `appbase_appealpreliminaryruling` | Preliminary Question | Proceed, Proceed In Part, Dismiss, Deferred |
| `appbase_appealpetitionstatus` | Review Petition | Pending, Granted, Granted In Part, Denied, Dismissed, Withdrawn |

**Core choices reused:** `appbase_yesno`, `appbase_priority`, `appbase_caserelationshiptype`, `appbase_methodofcontact`, `appbase_itemacceptancestatus`, `appbase_paymentstatus`, `appbase_participationmode` and `appbase_compliancestatus`.

The current module's fourteen court choices, such as `appbase_courtcasestage` and `appbase_courtpartyrole`, go with its tables.

## Around the tables

- **Flows.** One puts each eligible adjudicator on the case's access team and takes them off when their assignment ends. Another creates the follow-up Action Item for each instruction when a decision is issued. Both use Core's Dataverse connection reference, as Investigations' case team flow does. A flow that writes docket entries when a filing is accepted or an order or decision is issued is a candidate for later.
- **Security roles.** Each solution ships roles for its own tables, following the [conventions](../design-conventions.md#security-roles). The foundation would have Adjudication - Docket Clerk, Adjudication - Adjudicator and Adjudication - Supervisor. Appeals would add Appeals - Case Analyst and Appeals - Docket Attorney for its own tables. The exact privileges come with the build.
- **Apps.** The foundation ships tables, forms and views, but no app. The Appeals app shows the foundation's tables next to its own, and Court Case Management will have its own app later.
- **Sample data.** Two worked cases. One is the library's example, a regional library's appeal of two disallowed grant charges, with its issues, findings and an instruction. The other is a small claims case carried over from the module's scenario, which tests the foundation against a trial court.

## Build order

1. Rename the module to Appeals (`adjudication/appeals`, `appbase_appeals`), and remove its Court Case tables, choices and sample data in APP BASE - DOMAINS.
2. Build the Adjudication foundation in APP BASE - FOUNDATION: choices, tables, relationships, forms, views, the access team flow and roles. Install it as managed in APP BASE - DOMAINS.
3. Build Appeals in APP BASE - DOMAINS: the columns it adds to the case, its tables, the instruction flow, roles, the app and sample data.
4. Write each solution's `DESIGN.md` from this proposal, rerun the crosswalk, and update the changelogs and backlog.

## Later rounds

- **Second round, the record:** record versions, index entries, document versions and citations to a page, record transfers, receipts, issue history, which issues a representative covers, deadlines, exchange items and resolutions.
- **Third round, hearings, groups and publication:** attendance and participation events, group proceedings, public releases, the public docket and precedential designations.
- **Shared patterns:** letters, fees, notes, quality reviews, public contacts, retention, records searches and AI suggestions, as Shared features or Core records that every domain can use.
