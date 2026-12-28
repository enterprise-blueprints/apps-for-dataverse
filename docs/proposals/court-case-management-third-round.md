# Proposal: Court Case Management, third round

[Court case management crosswalk](../crosswalks/courts.md) · [Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [Second round](court-case-management-second-round.md)

**Proposed and built December 23, 2026.** The maintainer approved this proposal with assignment and appointment split off for a later round. What was built is in [Court Case Management's design notes](../../adjudication/court-case-management/DESIGN.md) and the [Adjudication foundation's](../../foundation/adjudication/DESIGN.md).

This proposal covers how people take part in a case, and what the court keeps from the public and from each other. It takes the part of the [crosswalk](../crosswalks/courts.md)'s third round about participation and confidentiality:

- **Interpreters:** `req.interpreter`.
- **Accommodations:** `req.accommodation`.
- **Appearances and remote appearance:** `req.remote`, and the appearances in `req.minutes`.
- **Sealing and access restrictions:** `req.seal` and `req.publicaccess`.
- **Internal notes:** `req.notes`.
- **The party's remaining fields:** notice role, custody status and a confidential address, from `req.correspond` and `req.related`.

The rest of the crosswalk's third round is assignment: standing recusals, case groups, and the panels for appointed counsel and mediators. That can be a fourth round, and question 1 asks whether to split them off.

Boards need most of this as much as courts do. An unemployment appeals office books interpreters, decides accommodation requests under the ADA, records who appeared, seals records and keeps internal notes. The library's Appeals domain has its own Attendance and Note. So most of this round goes in the foundation. Core gets a Language table, and the court module adds only a party's custody status.

## Questions for the maintainer

1. **Split the third round in two.** Everything the crosswalk lists for the third round comes to about 13 tables. This proposal builds the participation and confidentiality half: 5 foundation tables, a Core table and a few columns. A fourth round would take assignment and appointment:
   - standing recusals, and the rule that made an assignment (`req.assign`);
   - case groups, with a lead case whose register entries reach the other cases (`req.related`);
   - panels and rotations for appointed counsel, guardians ad litem and mediators, with each member's bar status and conflicts (`req.appoint`, `req.mediation`).

   Those all share one shape: picking a person by a rule that skips anyone with a conflict. The alternative is one large round.
2. **Language is a Core table.** Interpreter bookings are counted by language, and a free-text language would split "Mandarin" from "Chinese (Mandarin)". So Core gets a small reference table of languages, like Country, with each one's ISO 639-3 code. A contact gets a Preferred Language and Interpreter Needed, which hold the library's person language and the party's needsInterpreter. Letters and public contact will use the same columns later. Core's Participation Mode also gets **Telephone**, because a remote appearance or interpretation by phone isn't the same as by video. The alternative is a text column on the interpreter request.
3. **An accommodation request stays out of the case team.** The library says only the people deciding and arranging a request may see it. Its relationship to the case doesn't cascade sharing, and no role reads it across the business unit except a new **Adjudication - Access Coordinator** role. The clerk who takes a request sees the ones they took. The coordinator shares a request with the judge when the judge decides it. Supervisors don't see requests at all. The request is still deleted with its case.
4. **An internal note is private to its author until they share it.** Dataverse's own notes go to everyone who can read the record, so they can't keep a judge's note to the judge and their clerk. An Internal Note doesn't cascade sharing from the case, and every role reads notes only at User depth, the supervisor's included. Each note has its own access team, **Internal Note Readers**, which gives Read. The author adds the people who may read it. A note is deleted with its case, and it never reaches the docket.
5. **An access restriction is a record, and a flow applies it.** Each restriction names the case and, if it's narrower, the filing or document. It records its level, its basis (a statute, an order or the case type), the order or rule, who may still see it, and when or on what outcome it ends. A flow keeps the case's Case Access and each filing's Is Public in step with the restrictions in effect. Case Access gets a new value, **Masked**, for a case left out of public search for a time, such as an eviction. No public search exists yet, so the restriction is what one, or a copy request, would read. Inside the court, staff still see restricted records through their roles.
6. **A protected party's address stays off the record.** A Case Party gets **Address Confidential**. When it's set, the party's Service Address holds a substitute, such as the state's address confidentiality program, and the residence isn't stored on the contact. If the court must keep it, it goes in a confidential filing, restricted by rule, as California does with its confidential information form. Address history waits for Core, because every module that mails things needs it. Until then, a returned letter shows as a returned Delivery.
7. **Appeals' app gets the new tables.** The foundation's Hearing form will show a hearing's appearances and interpreter requests, so Appeals' site map gets them too, along with internal notes and access restrictions. Appeals' second round can take it further.

## How to read the tables

As in the [first round](court-case-management-first-round.md#how-to-read-the-tables): schema names follow the [naming convention](../design-conventions.md#column-types), every table also has `appbase_Name`, its owner and Dataverse's own status, and "New choice" means a global choice in that solution, with its values under [Choices](#choices).

## Changes to Core

Solution `appbase_core`, in `core`, built in APP BASE - CORE and upgraded as managed in APP BASE - FEATURES, APP BASE - FOUNDATION and APP BASE - DOMAINS.

### Language

`appbase_Language`, organization-owned reference data, like Country.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Name | `appbase_Name` | Text | Such as Mandarin, Spanish or American Sign Language |
| Language Code | `appbase_LanguageCode` | Text | The ISO 639-3 code, such as cmn, spa or ase |

The sample data has the languages courts book most often: Spanish, Mandarin, Cantonese, Vietnamese, Korean, Tagalog, Russian, Arabic, Armenian, Punjabi, Haitian Creole, Portuguese, Somali, Amharic and American Sign Language.

### Columns on Contact

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Preferred Language | `appbase_PreferredLanguage` | Lookup to Language | |
| Interpreter Needed | `appbase_InterpreterNeeded` | Core's `appbase_yesno` | |

### New value in an existing choice

`appbase_participationmode` gets **Telephone**, after Virtual.

## Changes to the Adjudication foundation

Solution `appbase_adjudicationfoundation`, in `foundation/adjudication`, built in APP BASE - FOUNDATION and installed as managed in APP BASE - DOMAINS. Its new choice values run on from 147130228.

### New value in an existing choice

`appbase_adjudicationcaseaccess` gets **Masked**, between Public and Confidential: left out of public search and copies, but open to the parties.

### Columns on Case Party

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Notice Role | `appbase_NoticeRole` | New choice | Required, Courtesy Copy, Not Noticed. Where the law names who must get notice, such as an estate's heirs |
| Address Confidential | `appbase_AddressConfidential` | Core's `appbase_yesno` | The service address is a substitute, and no letter shows it to another party |

### Appearance

`appbase_AdjudicationAppearance`, user-owned, under the case. One person at one hearing: whether they came, how, and when they checked in (`req.remote`, `req.minutes`). It covers the courts library's Appearance and the Appeals library's Attendance. A flow lists the parties when a hearing is scheduled; the clerk adds witnesses and others.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Hearing | `appbase_Hearing` | Lookup to Hearing | Required |
| Person | `appbase_Person` | Lookup to Contact | Required. Who appeared, or was expected |
| Case Party | `appbase_CaseParty` | Lookup to Case Party | The party they are, or appear for |
| Appearance Capacity | `appbase_AppearanceCapacity` | New choice | Party, Representative, Witness, Interpreter, Other |
| Participation Mode | `appbase_ParticipationMode` | Core's `appbase_participationmode` | In Person, Virtual or Telephone |
| Checked In Date Time | `appbase_CheckedInDateTime` | Date and time | |
| In Custody | `appbase_InCustody` | Core's `appbase_yesno` | Whether they appeared from custody |
| Appearance Status | `appbase_AppearanceStatus` | New choice | Expected, Checked In, Appeared, Did Not Appear, Excused |

### Interpreter Request

`appbase_AdjudicationInterpreterRequest`, user-owned, under the case. One person's need for an interpreter at one hearing, and its booking (`req.interpreter`). A flow creates one for each party whose contact needs an interpreter when a hearing is scheduled, and cancels the open ones when a hearing is postponed or cancelled. The coordinator's list is every request not yet confirmed for a hearing in the next seven days.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Hearing | `appbase_Hearing` | Lookup to Hearing | Required |
| Person | `appbase_Person` | Lookup to Contact | Required. A party or a witness |
| Case Party | `appbase_CaseParty` | Lookup to Case Party | When the person is a party |
| Language | `appbase_Language` | Lookup to Language | Required |
| Requested Date | `appbase_RequestedDate` | Date only | Required |
| Interpreter | `appbase_Interpreter` | Lookup to Contact | |
| Interpreter Qualification | `appbase_InterpreterQualification` | New choice | Certified, Registered, Provisionally Qualified, Not Credentialed |
| Participation Mode | `appbase_ParticipationMode` | Core's `appbase_participationmode` | How the interpreter takes part |
| Booked Date | `appbase_BookedDate` | Date only | |
| Confirmed Date | `appbase_ConfirmedDate` | Date only | |
| Interpreter Status | `appbase_InterpreterStatus` | New choice | Requested, Booked, Confirmed, Provided, Not Provided, Cancelled. A booking the interpreter cancels goes back to Requested |
| Outcome Notes | `appbase_OutcomeNotes` | Multiple lines of text | Such as why one wasn't provided |

### Accommodation Request

`appbase_AdjudicationAccommodationRequest`, user-owned, related to the case without sharing (question 3). A request by a person with a disability, taken in any form at any time, and its decision (`req.accommodation`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Hearing | `appbase_Hearing` | Lookup to Hearing | Blank when it covers the whole case |
| Person | `appbase_Person` | Lookup to Contact | Required |
| Case Party | `appbase_CaseParty` | Lookup to Case Party | When the person is a party |
| Requested Date | `appbase_RequestedDate` | Date only | Required |
| Received Method | `appbase_ReceivedMethod` | Core's `appbase_methodofcontact` | Phone, Email, In Person, Mail and so on. A request is never refused for its form |
| Accommodation Type | `appbase_AccommodationType` | New choice | Assistive Listening, Captioning, Seating Or Physical Access, Breaks Or Scheduling, Support Person, Alternative Format, Remote Appearance, Other |
| Request | `appbase_Request` | Multiple lines of text | Required. What the person asked for, in their words, which get primary consideration |
| Accommodation Decision | `appbase_AccommodationDecision` | New choice | Granted, Granted In Part, Alternative Offered, Denied |
| Decided Date | `appbase_DecidedDate` | Date only | |
| Decided By | `appbase_DecidedBy` | Lookup to User | The coordinator or judge who decided it in the app |
| Decision Reasons | `appbase_DecisionReasons` | Multiple lines of text | Written reasons, required for a denial |
| Alternative | `appbase_Alternative` | Multiple lines of text | What the court offers instead |
| Arranged Date | `appbase_ArrangedDate` | Date only | |
| Accommodation Status | `appbase_AccommodationStatus` | New choice | Received, Decided, Arranged, Withdrawn |

### Access Restriction

`appbase_AdjudicationAccessRestriction`, user-owned, under the case. A rule or order that closes a case, a filing or a document, saying who may still see it and until when (`req.seal`, `req.publicaccess`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Filing | `appbase_Filing` | Lookup to Filing | Blank when the whole case is restricted |
| Document | `appbase_Document` | Lookup to Core's Document | One document of a filing, such as an exhibit |
| Restriction Level | `appbase_RestrictionLevel` | New choice | Masked, Confidential, Sealed |
| Restriction Basis | `appbase_RestrictionBasis` | New choice | Statute Or Rule, Court Order, Case Type |
| Legal Authority | `appbase_LegalAuthority` | Lookup to Core's Legal Authority | The statute or rule |
| Ordering Order | `appbase_OrderingOrder` | Lookup to Case Order | The sealing order |
| Motion | `appbase_Motion` | Lookup to Motion | The motion to seal |
| Who May See | `appbase_WhoMaySee` | Multiple lines of text | Such as "the parties and the court" |
| Effective Date | `appbase_EffectiveDate` | Date only | Required |
| Scheduled End Date | `appbase_ScheduledEndDate` | Date only | A flow ends it on this date |
| End Condition | `appbase_EndCondition` | Text | An outcome that ends it, such as "unless the landlord prevails" |
| Ended Date | `appbase_EndedDate` | Date only | |
| Ending Order | `appbase_EndingOrder` | Lookup to Case Order | Such as an order unsealing it |
| Ended Reason | `appbase_EndedReason` | Multiple lines of text | |
| Restriction Status | `appbase_RestrictionStatus` | New choice | In Effect, Ended |

### Internal Note

`appbase_AdjudicationInternalNote`, user-owned, with its own access team (question 4). A judge's or staff member's note about a case, hearing or calendar session, kept out of the record (`req.notes`). The name is the note's subject, and the owner is its author.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Deleted with the case; doesn't share |
| Hearing | `appbase_Hearing` | Lookup to Hearing | |
| Calendar Session | `appbase_CalendarSession` | Lookup to Calendar Session | A note on a session has no case |
| Text | `appbase_Text` | Multiple lines of text | Required |
| Reply To Note | `appbase_ReplyToNote` | Lookup to Internal Note | As in the Appeals library's Note |

## Court Case Management

Solution `appbase_courtcasemanagement`, in `adjudication/court-case-management`, built in APP BASE - DOMAINS.

### Columns Court Case Management adds to Case Party

For a party held in a jail, prison or detention center, who needs a transport order or a remote appearance.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| In Custody | `appbase_InCustody` | Core's `appbase_yesno` | The library's custodyStatus |
| Custody Facility | `appbase_CustodyFacility` | Lookup to Account | |

Criminal Case Processing will use them most, but a parent in a custody case can be in custody too.

## Choices

Every value list is proposed.

**Adjudication foundation**, from 147130228:

| Choice | Used by | Values |
| --- | --- | --- |
| `appbase_adjudicationnoticerole` | Case Party | Required, Courtesy Copy, Not Noticed |
| `appbase_adjudicationappearancecapacity` | Appearance | Party, Representative, Witness, Interpreter, Other |
| `appbase_adjudicationappearancestatus` | Appearance | Expected, Checked In, Appeared, Did Not Appear, Excused |
| `appbase_adjudicationinterpreterqualification` | Interpreter Request | Certified, Registered, Provisionally Qualified, Not Credentialed |
| `appbase_adjudicationinterpreterstatus` | Interpreter Request | Requested, Booked, Confirmed, Provided, Not Provided, Cancelled |
| `appbase_adjudicationaccommodationtype` | Accommodation Request | Assistive Listening, Captioning, Seating Or Physical Access, Breaks Or Scheduling, Support Person, Alternative Format, Remote Appearance, Other |
| `appbase_adjudicationaccommodationdecision` | Accommodation Request | Granted, Granted In Part, Alternative Offered, Denied |
| `appbase_adjudicationaccommodationstatus` | Accommodation Request | Received, Decided, Arranged, Withdrawn |
| `appbase_adjudicationrestrictionlevel` | Access Restriction | Masked, Confidential, Sealed |
| `appbase_adjudicationrestrictionbasis` | Access Restriction | Statute Or Rule, Court Order, Case Type |
| `appbase_adjudicationrestrictionstatus` | Access Restriction | In Effect, Ended |

**Reused:** Core's `appbase_yesno`, `appbase_participationmode` (with Telephone) and `appbase_methodofcontact`.

## Around the tables

- **Flows** in the foundation, all using Core's Dataverse connection reference and off until the maintainer picks a connection:
  - **Adjudication - List Who's Expected at a New Hearing.** When a hearing is created, it adds an Expected appearance for each current party on the case. It also adds a Requested interpreter request for each party whose contact needs an interpreter, in their preferred language. A rescheduled hearing is a new hearing, so it gets its own.
  - **Adjudication - Cancel Interpreter Requests When a Hearing Is Called Off.** When a hearing is postponed, cancelled or withdrawn, its requested, booked and confirmed interpreter requests become Cancelled.
  - **Adjudication - Apply an Access Restriction.** When a restriction is added or changes, it sets the case's Case Access to the strictest whole-case restriction in effect, or Public, and sets Is Public on the filing to No while a restriction on it is in effect.
  - **Adjudication - End Access Restrictions on Their Scheduled End Date**, once a day.
- **Views.**
  - Appearances: Checked In Today, and Did Not Appear, which counts failures to appear.
  - Interpreter Requests: Not Confirmed, Hearing in 7 Days.
  - Accommodation Requests: Open Accommodation Requests, and Denials Without Reasons.
  - Access Restrictions: In Effect, and Ending in 30 Days.
  - Internal Notes: My Internal Notes.
- **Security roles.**
  - Core's roles read Language across the organization, and Core - Reference Data Manager keeps it.
  - The foundation's **Docket Clerk** works on appearances, interpreter requests and access restrictions at User depth. It creates accommodation requests and reads and writes the ones it owns.
  - The foundation's **Adjudicator** works on appearances and reads interpreter requests and access restrictions. It reads and writes the accommodation requests shared with it.
  - The foundation's **Supervisor** gets appearances, interpreter requests and access restrictions across the business unit, but no accommodation requests.
  - The new **Adjudication - Access Coordinator** role has every right on interpreter and accommodation requests across the business unit. It reads cases, parties, hearings, calendar sessions and appearances there, because it arranges for every hearing in the court. It's held with Core - User.
  - Every foundation role works on its own internal notes at User depth, with Share, so authors can add readers.
  - Appearances, interpreter requests and access restrictions cascade sharing from the case. Accommodation requests and internal notes don't.
  - The court module's roles don't change.
- **The app.**
  - The Court Case form gets an **Access** tab, with access restrictions and interpreter requests, and an internal notes grid. Each user sees only the notes they can read.
  - The foundation's Hearing form gets appearances and interpreter requests.
  - The Court Party form gets Notice Role, Address Confidential, In Custody and Custody Facility.
  - The site map gets an **Access** group, with Interpreter Requests, Accommodation Requests and Access Restrictions. Appearances go under Hearings, and Internal Notes under Record.
  - Appeals' site map gets the same tables (question 7).
- **Sample data**, from the library's acceptance tests:
  - Johnson v. Chen's June 3 trial:
    - Chen asks on May 20 for a Mandarin interpreter for her witness. The coordinator books a certified interpreter and confirms on May 27.
    - Johnson appears by video and checks in at 9:52. Chen and her witness appear in person.
    - On the morning of the trial, Chen phones to ask for a seat near the witness stand because of her hearing, and the coordinator grants it before the case is called.
  - In the custody case:
    - An order seals the child's school counseling records, filed as Exhibit C, so only the parties and the court may see them.
    - The judge has a note for the next hearing.
  - In the protection order case, Elena Varga's address is confidential, and her confidential information form is restricted by rule.
  - In the guardianship, Harold Becker's capacity declaration is confidential by rule.
  - In the estate, Thomas Albright's heirs have the Required notice role.

## Build order

1. In APP BASE - CORE: add Language with its sample data, the contact's two columns, and Telephone. Raise the Revision and upgrade Core in APP BASE - FEATURES, APP BASE - FOUNDATION and APP BASE - DOMAINS.
2. In APP BASE - FOUNDATION: add Masked, the party's two columns, the five tables with their choices, forms, views and access team, the new role and the flows. Raise the Revision to 1.0.0.4 and install it as managed in APP BASE - DOMAINS.
3. In APP BASE - DOMAINS: add the court module's two columns, its forms, the Access tab and site map, Appeals' site map, and sample data.
4. Update the `DESIGN.md` files and changelogs, rerun the courts and adjudication crosswalks, add checks to `check_roles.py`, and update the backlog and docs site. The checks cover:
   - a clerk who can't see an accommodation request they didn't take;
   - a supervisor who can't read a judge's note;
   - a note reader who can.

## Later rounds

- **Fourth round, assignment and appointment** (question 1): standing recusals and the assignment rule, case groups, and panels for appointed counsel, guardians ad litem and mediators.
- **Core:** address history, with when an address stopped working and why.
- **Shared patterns:** fees and fee waivers first, then letters (which bring reminders, and notices that honor each party's notice role and confidential address), retention, AI suggestions and quality reviews.
