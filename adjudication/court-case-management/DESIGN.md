# Court Case Management: design notes

[Design conventions](../../docs/design-conventions.md) · [Crosswalk with the library](../../docs/crosswalks/courts.md) · [First round proposal](../../docs/proposals/court-case-management-first-round.md) · [Second round proposal](../../docs/proposals/court-case-management-second-round.md) · [Third round proposal](../../docs/proposals/court-case-management-third-round.md) · [Adjudication Foundation](../../foundation/adjudication/DESIGN.md) · [Library domain](https://enterprise-blueprints.github.io/#courts)

Notes for anyone implementing or extending this module. Court Case Management serves state and local trial courts. Its first round follows a civil case, such as a small claims or landlord-tenant case, from service on the other side through a default or a judgment to enforcing the judgment. Its second round adds family and probate cases: protection orders and their entry in the state registry, mediation with safety screening, and the reports and bonds the court requires of guardians, conservators and personal representatives.

The module builds on the [Adjudication Foundation](../../foundation/adjudication/DESIGN.md), which holds the case and its type, parties and representatives, filings, the docket, deadlines, the calendar, hearings, motions, orders, decisions and judge assignments. [Appeals](../appeals/DESIGN.md) builds on the same foundation for appeals boards. Court Case Management adds what trial courts need and boards don't. Access and the record come in the third round.

## What Court Case Management adds

### Columns on the foundation's Adjudication Case

| Column | Type | What it holds |
| --- | --- | --- |
| Track (`appbase_Track`) | Choice | Streamlined, General or Complex: the caseflow track that sets the case's schedule |
| Track Assigned Date (`appbase_TrackAssignedDate`) | Date only | When the case was put on its track |
| Amount Demanded (`appbase_AmountDemanded`) | Currency | What the plaintiff asks for, which sets the civil case class and the filing fee |
| Next Event Date (`appbase_NextEventDate`) | Date only | The next scheduled hearing or open deadline. Two flows keep it current. |
| Decedent (`appbase_Decedent`) | Lookup to Contact | For a probate estate, the person whose estate it is |
| Date Of Death (`appbase_DateOfDeath`) | Date only | When the decedent died |
| Estate Value (`appbase_EstateValue`) | Currency | The estate's value from the latest inventory or accounting. The examiner checks the bond against it. |

### Columns on the foundation's Decision

A judgment is a decision of type Judgment or Default Decision, so it keeps the decision's drafts, signature and versions. These columns hold what a court needs after it's signed.

| Column | Type | What it holds |
| --- | --- | --- |
| Entered Date (`appbase_EnteredDate`) | Date only | When the clerk entered the judgment. The case counts as disposed of from this date. |
| Notice Of Entry Date (`appbase_NoticeOfEntryDate`) | Date only | When notice of entry was served. The time for post-judgment motions runs from it. |
| Enforcement Stayed Until (`appbase_EnforcementStayedUntil`) | Date only | No writ issues before it, such as during the appeal period for a small claims judgment |
| Expiration Date (`appbase_ExpirationDate`) | Date only | When the judgment can no longer be enforced unless it's renewed |
| Renewed Date (`appbase_RenewedDate`) | Date only | When it was renewed |

### Columns on the foundation's Case Party

A guardian, conservator or personal representative is a party with that role. The party's Start Date is the appointment date, from which the first report is due.

| Column | Type | What it holds |
| --- | --- | --- |
| Appointment Order (`appbase_AppointmentOrder`) | Lookup to Case Order | The order that appointed them |
| Letters Issued Date (`appbase_LettersIssuedDate`) | Date only | When the clerk issued letters, the document that proves their authority |
| In Custody (`appbase_InCustody`) | Core's Yes or No | Whether the party is held in a jail, prison or detention center, and needs a transport order or a remote appearance |
| Custody Facility (`appbase_CustodyFacility`) | Lookup to Account | Where the party is held |

Because the module adds columns to them, Adjudication Case, Case Party and Decision stay in its solution as tables with only those columns, and Motion stays in it with only the Motions Under Submission view.

### Tables

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_CourtService` | Service | One attempt to serve papers on a party, and its proof |
| `appbase_CourtDefaultRequest` | Default Request | A party's request for a default against a party who didn't respond, with the military status check and the ruling |
| `appbase_CourtDisposition` | Disposition | The end of one claim as to one party |
| `appbase_CourtJudgmentAward` | Judgment Award | One thing a judgment awards: who owes whom money, possession or another thing |
| `appbase_CourtWrit` | Writ | A writ to enforce an award, and the levying officer's return |
| `appbase_CourtProtectionOrder` | Protection Order | One signed protection order, with the parties it names and its entry in the state registry |
| `appbase_CourtMediation` | Mediation | One referral of a case to a court mediator, with its safety screening and result |
| `appbase_CourtFiduciaryReport` | Fiduciary Report | An inventory, accounting or report a fiduciary owes the court, and the examiner's check of it |
| `appbase_CourtBond` | Bond | A fiduciary's bond, or its waiver |

```
Adjudication Case ─┬─ Service ─────────── Deadline (foundation)
                   ├─ Default Request ─┘
                   ├─ Disposition ─── Claim (Filing), Party, Judgment
                   ├─ Decision ─────── Judgment Award ─── Writ
                   ├─ Writ
                   ├─ Protection Order ─── Case Order, Protected and Restrained Party, Service
                   ├─ Mediation ────────── Protection Order (often in another case), Agreement Order
                   ├─ Fiduciary Report ─── Fiduciary (Case Party), Deadline (foundation)
                   ├─ Bond ─────────────── Fiduciary (Case Party), Surety (Account)
                   └─ Condition (foundation) ─── Case Order, Responsible Party
```

**Service.** Each attempt is its own record, so a failed attempt stays when the next one succeeds. A served attempt points to the filed proof of service and to the party's response deadline. Person Served names who the papers were left with for substituted service.

**Default Request.** A party who doesn't respond in time can be defaulted. The request records the service it relies on, the defaulting party's military status from the Defense Department's report, and the date of the declaration of military status, which federal law requires before a default against a person. The ruling is Entered, Returned (with the reason, so the party can fix it), Denied or Set Aside.

**Disposition.** A case ends claim by claim: a complaint can be decided against one defendant and dismissed against another. Each disposition records one claim (the complaint, cross-complaint or petition) as to one party, how it ended, in whose favor, and the order or judgment that ended it. A disposition with no claim ends the whole case. A set-aside default is replaced by a new disposition that points to the one it replaces. Disposition Type is the foundation's, including Stricken, which this module added.

**Judgment Award.** A judgment can award money to one party, possession to another and costs to both. Each award names the creditor and debtor parties, the principal and costs, any installment terms, and whether it's been satisfied. Writs are issued against an award, not against the judgment.

**Writ.** A writ of execution, possession or earnings withholding goes to a levying officer, such as the sheriff's civil division, and comes back with what was collected. A debtor's claim of exemption holds the return for a hearing, and the ruling uses the foundation's Adjudication Result.

**Protection Order.** Each temporary order, final order, renewal and change is a separate Case Order of type Protection Order, and each gets its own protection order record. It names the protected and restrained parties, anyone else the order covers, its terms, whether firearms are prohibited, when it was issued, served and expires, and its entry in the state registry: when it was sent and confirmed, the registry's number, the second person who checked the entry, and when it was cleared. A new order points to the one it replaces, which becomes Replaced, so the records show each entry the registry had. Most protection orders are their own case, separate from the family's custody or divorce case.

**Mediation.** A referral records the kind of dispute, the order that made it and the mediator, who is a contact. A flow flags it with any protection order in effect between the parties, in this case or another, before the mediator meets them. The mediator records the safety screening, whether a protected party asked to be mediated separately, the session and the result. A written agreement is a filing, and the order approving it is a Case Order. Assigning mediators from a roster by rotation, skipping anyone with a conflict, comes with the third round's panels for appointed counsel.

**Conditions.** What an order requires a party to do, such as a parenting class by August 1, is the foundation's Condition, one for each party. The Court Case form lists them, and the foundation's Conditions Past Due view is the judge's list.

**Fiduciary Report.** Each inventory, accounting, guardian's report or plan a fiduciary owes is a record with its due date, from the order that appointed them. A flow keeps a foundation Deadline of type Report for each one, so the case's next event date includes it. When it's filed, the probate examiner checks it against the last one, such as an accounting's opening balance against the last closing balance, records a finding (Ready To Approve, Needs Correction or Refer To Judge) and notes, and the judge approves it by order.

**Bond.** A fiduciary's bond records what the order required and what was filed, the surety and the bond number, or that the bond was waived or replaced by a cash deposit or blocked account. An increase, decrease or new surety is a new bond that replaces the last, which becomes Replaced, so the bond's history shows each amount with its dates. The examiner compares the bond with the estate's value from each inventory and accounting.

### Choices

| Choice | Values |
| --- | --- |
| Court Case Track (`appbase_courtcasetrack`) | Streamlined, General, Complex |
| Court Service Method (`appbase_courtservicemethod`) | Personal, Substituted, Mail, Mail With Acknowledgment, Certified Mail, Posting, Publication, Electronic |
| Court Service Status (`appbase_courtservicestatus`) | Attempted, Served, Not Served, Quashed |
| Court Military Status (`appbase_courtmilitarystatus`) | Not On Active Duty, On Active Duty, Unknown |
| Court Default Ruling (`appbase_courtdefaultruling`) | Entered, Returned, Denied, Set Aside |
| Court Award Type (`appbase_courtawardtype`) | Money, Possession Of Real Property, Possession Of Personal Property, Injunction, Other |
| Court Award Status (`appbase_courtawardstatus`) | Unpaid, Partially Satisfied, Satisfied, Vacated |
| Court Writ Type (`appbase_courtwrittype`) | Execution, Possession Of Real Property, Possession Of Personal Property, Earnings Withholding, Other |
| Court Writ Status (`appbase_courtwritstatus`) | Requested, Issued, Returned Satisfied, Returned Unsatisfied, Recalled, Expired |
| Court Protection Type (`appbase_courtprotectiontype`) | Domestic Violence, Civil Harassment, Stalking, Sexual Assault, Elder Or Dependent Adult Abuse, Workplace Violence |
| Court Order Stage (`appbase_courtorderstage`) | Emergency, Temporary, Final |
| Court Protection Order Status (`appbase_courtprotectionorderstatus`) | In Effect, Replaced, Expired, Dismissed |
| Court Mediation Type (`appbase_courtmediationtype`) | Custody And Visitation, Financial, Civil, Small Claims, Landlord Tenant, Probate, Other |
| Court Mediation Result (`appbase_courtmediationresult`) | Full Agreement, Partial Agreement, No Agreement, Not Held, Ended For Safety |
| Court Mediation Status (`appbase_courtmediationstatus`) | Referred, Screened, Scheduled, Completed, Cancelled |
| Court Report Type (`appbase_courtreporttype`) | Inventory, Accounting, Final Accounting, Guardian Report, Guardianship Plan, Conservatorship Plan, Other |
| Court Examiner Finding (`appbase_courtexaminerfinding`) | Ready To Approve, Needs Correction, Refer To Judge |
| Court Report Status (`appbase_courtreportstatus`) | Not Filed, Filed, Examined, Approved, Correction Ordered, Waived |
| Court Bond Kind (`appbase_courtbondkind`) | Surety Bond, Cash Deposit, Blocked Account, Waived |
| Court Bond Status (`appbase_courtbondstatus`) | Ordered, In Effect, Replaced, Released |

Values run in one series from 147130000. The module also uses Core's Yes or No and Schedule Frequency, and the foundation's Disposition Type and Adjudication Result.

## People

Parties, creditors, debtors and fiduciaries are the foundation's Case Party records, so every person behind them is a contact or account. A service's Server, a mediation's Mediator and an estate's Decedent are contacts, and a writ's Levying Officer and a bond's Surety are accounts. Three lookups point to a user, because they record an app user's own action ([the convention's exception](../../docs/design-conventions.md#the-exception-users-acting-in-the-app)): a default request's Ruled By, the clerk or judge who acted; a protection order's Entry Checked By, the second person who checked the registry entry; and a fiduciary report's Examined By, the probate examiner.

## Who sees a case

Service, default requests, dispositions, writs, protection orders, mediations, fiduciary reports and bonds look up the case, and judgment awards look up the judgment. Those relationships cascade Share, Unshare and Reparent, so the case's Adjudication Case Team sees them, as it sees the foundation's records.

A mediator is usually on the custody case's team, but the protection order the flow flags is often in the protection order case. So Court - Mediator reads protection orders across the business unit. Dataverse adds a user to a case's team only when their roles hold every right the team gives, so the role also has User-depth Write on cases: a mediator can edit a case whose team they're on, but not its parties, filings or orders. A protected person's address stays off the record: their party is marked Address Confidential, its service address is a substitute, and the address the court must keep goes in a confidential filing restricted by rule. The foundation's accommodation requests and internal notes don't share with the case team at all; see its design notes.

## Flows

All nine use Core's Dataverse connection reference, so they run once a connection is picked and they're turned on.

- **Court - Set the Response Deadline When Papers Are Served.** When a service becomes Served and has no response deadline yet, it creates an open Response deadline for the party served, due the case type's Response Period Days after the served date (30 when the case type has none), and links it to the service. Rules that add days for the method, such as for service by mail, differ by state, so the clerk adjusts the due date and the rule's wording when one applies.
- **Court - Update the Next Event Date When a Hearing Changes** and **Court - Update the Next Event Date When a Deadline Changes.** Each sets the case's Next Event Date to the earliest of its scheduled hearings and its open or extended deadlines still to come, or clears it when there's none. A flow can only start from one table, so there are two. Next Event Date doesn't move when a date passes on its own, so a case whose next event is in the past shows up, with the blank ones, in **Open Cases With No Next Event**.
- **Court - Set the Case's Disposition When Its Last Claim Is Disposed Of.** When a disposition with a type is added or changed, it checks the case's claims: its active Complaint and Petition filings. Once each has an active disposition, or a disposition names no claim, it sets the case's Disposition Type and Disposition Date from that disposition. It leaves Case Status to the clerk.

- **Court - Flag a Mediation When the Parties Have a Protection Order.** When a mediation is referred, it looks for a protection order in effect, in any case, whose protected or restrained party is a person who is also a party to the mediation's case, and fills the mediation's Protection Order with the latest one.
- **Court - Keep a Fiduciary Report's Deadline Current.** It creates a Report deadline for each new report, links it, moves it when the due date changes, and marks it met when the report is filed.
- **Court - Mark a Bond Replaced When a New One Is Filed** and **Court - Mark a Protection Order Replaced When a New One Is Issued.** When a record that replaces another is in effect, each sets the old one's status to Replaced and changes nothing else. The clerk still clears a replaced protection order from the registry.
- **Court - Copy the Service Date to a Protection Order.** When a service becomes Served, it copies the date to each protection order linked to it. When a protection order is linked to a service that was already served, the clerk enters the date.

Docket entries for service, defaults, judgments and writs are entered by hand for now, using the foundation's entry types Service Recorded, Default Entered, Judgment Entered and Writ Issued.

## Views for the caseflow manager

| View | Table | Shows |
| --- | --- | --- |
| Open Cases With No Next Event | Adjudication Case | Open cases (no disposition date) whose next event is blank or past: the inactive list |
| Served Cases Past The Response Deadline | Adjudication Case | Open cases with an open Response deadline that has passed: candidates for a default |
| Motions Under Submission | Motion | Motions submitted for decision and still pending or under advisement, oldest first |
| Protection Orders Not Confirmed By The Registry | Protection Order | Orders in effect with no registry confirmation yet |
| Protection Orders Expiring In 30 Days | Protection Order | Orders in effect that expire in the next 30 days |
| Mediations Flagged For Safety | Mediation | Mediations with a protection order between the parties or a safety concern from the screening |
| Conditions Past Due | Condition (foundation) | Open conditions whose due date has passed: the judge's list |
| Fiduciary Reports Due In 15 Days | Fiduciary Report | Reports not yet filed that are due soon |
| Overdue Fiduciary Reports | Fiduciary Report | Reports not filed by their due date, which go to the judge |
| Reports Waiting For The Examiner | Fiduciary Report | Filed reports not yet examined, oldest first |
| Bonds Ordered But Not Filed | Bond | Bonds the court ordered that the fiduciary hasn't filed |

## Security roles

| Role | For |
| --- | --- |
| Court - Clerk | Records service, default requests, dispositions, judgment awards, writs, protection orders, mediation referrals, fiduciary reports and bonds. Held with Adjudication - Docket Clerk. |
| Court - Judge | Reads service, writs, protection orders, mediations and bonds, rules on default requests, approves fiduciary reports, and records dispositions and the awards a judgment makes. Held with Adjudication - Adjudicator. |
| Court - Supervisor | Every Court Case Management record across the business unit, including Delete, Assign and Share. Held with Adjudication - Supervisor. |
| Court - Mediator | Works on the mediations they're assigned, and reads the case, its parties, filings and orders through the case team, and protection orders across the business unit. Can edit a case whose team it's on, which joining the team requires. Held with Core - User, without a foundation role. |
| Court - Probate Examiner | Examines fiduciary reports and records bonds in every case in the business unit, and reads the cases, parties, filings, orders and deadlines they need. Held with Core - User. |

The foundation's roles cover the third round's appearances, interpreter and accommodation requests, access restrictions and internal notes, and its Adjudication - Access Coordinator role books interpreters and arranges accommodations; the court roles don't change.

Staff roles work at User depth and reach a case through its team. The proposal had two roles, with judges reading court records through the case team, but sharing only gives a user access their roles already allow at some depth, so judges need a court role of their own. The foundation's roles cover Deadline and Condition. The mediator and examiner roles carry their own reads of the foundation's tables, because neither holds a foundation role.

## The app

The Court Case Management app shows the foundation's tables next to the module's own, along with Core's Action Items. It opens cases in the **Court Case** form, parties in the **Court Party** form and decisions in the **Court Judgment** form, which the module adds to the foundation's tables. The Court Case form adds the caseflow track and next event, and tabs for service, deadlines and defaults; for the family's protection orders, mediations and conditions; for the estate, fiduciary reports and bonds; and for the judgment's dispositions, awards and writs. The Court Party form adds a fiduciary's appointment and letters, with their reports, bonds and conditions. The Court Case form's Access tab lists the case's access restrictions, interpreter requests and internal notes, and the Court Party form adds the party's notice role, confidential address and custody. The site map has Family, Probate and Access groups, with interpreter requests, accommodation requests and access restrictions under Access, Appearances under Calendar, and Conditions and Internal Notes under Record. The Court Judgment form adds entry and enforcement dates, awards and dispositions.

## Sample data

The sample data builds on the foundation's Johnson v. Chen, a small claims case over a damaged fence. It adds the case's track and amount demanded; personal service on Linda Chen by a process server, with its proof and her response deadline, met by her answer; the judgment's entry and enforcement dates; the disposition of the complaint as to Chen; the award of $1,800 and $75 in costs; and the writ of execution the sheriff's civil division returned satisfied.

A second case, Sharma v. Wilson, shows a default: a failed first attempt at service, substituted service, a missed response deadline, a default request with the military status check, a default judgment of $3,200 and costs payable at $200 a month, and its docket entries. It loads after the foundation's sample data and Core's, which holds the process server and the sheriff's civil division.

The family and probate cases follow the library's acceptance tests, with their own case types and Core's new Family and Probate divisions:

- **Varga v. Varga**, a protection order case. The temporary restraining order is signed at 3 p.m., sent to the registry at 3:20 and confirmed at 3:25, and served two days later. After the hearing, a three-year order replaces it, and the temporary order's entry is cleared.
- **In re the Marriage of Varga**, the custody case between the same parents, related to the first. Its mediation is flagged with the protection order, screened, and held in separate sessions. The order after the case management conference requires each parent to finish a parenting class by August 1: Elena Varga's certificate arrives in July, and Mark Varga's condition is still open, so it's on the judge's list.
- **Guardianship of Harold Becker.** His daughter is appointed March 1, owes a first report by April 30 and files nothing, so the report and its deadline are overdue.
- **Estate of Thomas Albright.** The inventory values the estate at $410,000 against a $250,000 bond. The examiner refers it to the judge, the judge orders the bond increased, and the new bond filed in September replaces the old one.

The third round, from its [proposal](../../docs/proposals/court-case-management-third-round.md), adds participation and confidentiality to the same cases:

- In the custody case, an order seals Lily Varga's school counseling records, filed as Exhibit C, so only the parties, their attorneys and the court may see them, and the judge has a note for the next hearing.
- In the protection order case, Elena Varga's address is confidential, and her confidential information form is restricted by rule.
- In the guardianship, Harold Becker's capacity declaration is confidential by rule.
- In the estate, Grace Albright and her brother Daniel, an heir, have the Required notice role.

The foundation's sample data adds Johnson v. Chen's trial: a certified Mandarin interpreter for Chen's witness, booked May 22 and confirmed May 27; Johnson appearing by video and checking in at 9:52; and Chen's request by phone that morning for a seat near the witness stand, granted before the case was called.

## Later rounds

- **Fourth round, assignment and appointment:** standing recusals and the rule that made an assignment, case groups with a lead case, and panels for appointed counsel, guardians ad litem and mediators, with each member's bar status and conflicts. Mediation screenings stay with the case team until then.
- **Shared patterns:** fees and fee waivers first, then letters (which bring reminders to parties and fiduciaries), retention, AI suggestions and quality reviews, as Shared features or Core records that every domain can use.
- **Flows:** docket entries written by flows when service is recorded or a judgment is entered.
