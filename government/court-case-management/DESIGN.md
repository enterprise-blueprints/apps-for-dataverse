# Court Case Management: design notes

[Design conventions](../../docs/design-conventions.md) · [Crosswalk with the library](../../docs/crosswalks/courts.md) · [First round proposal](../../docs/proposals/court-case-management-first-round.md) · [Adjudication Foundation](../../foundation/adjudication/DESIGN.md) · [Library domain](https://enterprise-blueprints.github.io/#courts)

Notes for anyone implementing or extending this module. Court Case Management serves state and local trial courts. Its first round follows a civil case, such as a small claims or landlord-tenant case, from service on the other side through a default or a judgment to enforcing the judgment.

The module builds on the [Adjudication Foundation](../../foundation/adjudication/DESIGN.md), which holds the case and its type, parties and representatives, filings, the docket, deadlines, the calendar, hearings, motions, orders, decisions and judge assignments. [Appeals](../appeals/DESIGN.md) builds on the same foundation for appeals boards. Court Case Management adds what trial courts need and boards don't. Family and probate come in the second round, and access and the record in the third.

## What Court Case Management adds

### Columns on the foundation's Adjudication Case

| Column | Type | What it holds |
| --- | --- | --- |
| Track (`appbase_Track`) | Choice | Streamlined, General or Complex: the caseflow track that sets the case's schedule |
| Track Assigned Date (`appbase_TrackAssignedDate`) | Date only | When the case was put on its track |
| Amount Demanded (`appbase_AmountDemanded`) | Currency | What the plaintiff asks for, which sets the civil case class and the filing fee |
| Next Event Date (`appbase_NextEventDate`) | Date only | The next scheduled hearing or open deadline. Two flows keep it current. |

### Columns on the foundation's Decision

A judgment is a decision of type Judgment or Default Decision, so it keeps the decision's drafts, signature and versions. These columns hold what a court needs after it's signed.

| Column | Type | What it holds |
| --- | --- | --- |
| Entered Date (`appbase_EnteredDate`) | Date only | When the clerk entered the judgment. The case counts as disposed of from this date. |
| Notice Of Entry Date (`appbase_NoticeOfEntryDate`) | Date only | When notice of entry was served. The time for post-judgment motions runs from it. |
| Enforcement Stayed Until (`appbase_EnforcementStayedUntil`) | Date only | No writ issues before it, such as during the appeal period for a small claims judgment |
| Expiration Date (`appbase_ExpirationDate`) | Date only | When the judgment can no longer be enforced unless it's renewed |
| Renewed Date (`appbase_RenewedDate`) | Date only | When it was renewed |

Because the module adds columns to them, Adjudication Case and Decision stay in its solution as tables with only those columns, and Motion stays in it with only the Motions Under Submission view.

### Tables

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_CourtService` | Service | One attempt to serve papers on a party, and its proof |
| `appbase_CourtDefaultRequest` | Default Request | A party's request for a default against a party who didn't respond, with the military status check and the ruling |
| `appbase_CourtDisposition` | Disposition | The end of one claim as to one party |
| `appbase_CourtJudgmentAward` | Judgment Award | One thing a judgment awards: who owes whom money, possession or another thing |
| `appbase_CourtWrit` | Writ | A writ to enforce an award, and the levying officer's return |

```
Adjudication Case ─┬─ Service ─────────── Deadline (foundation)
                   ├─ Default Request ─┘
                   ├─ Disposition ─── Claim (Filing), Party, Judgment
                   ├─ Decision ─────── Judgment Award ─── Writ
                   └─ Writ
```

**Service.** Each attempt is its own record, so a failed attempt stays when the next one succeeds. A served attempt points to the filed proof of service and to the party's response deadline. Person Served names who the papers were left with for substituted service.

**Default Request.** A party who doesn't respond in time can be defaulted. The request records the service it relies on, the defaulting party's military status from the Defense Department's report, and the date of the declaration of military status, which federal law requires before a default against a person. The ruling is Entered, Returned (with the reason, so the party can fix it), Denied or Set Aside.

**Disposition.** A case ends claim by claim: a complaint can be decided against one defendant and dismissed against another. Each disposition records one claim (the complaint, cross-complaint or petition) as to one party, how it ended, in whose favor, and the order or judgment that ended it. A disposition with no claim ends the whole case. A set-aside default is replaced by a new disposition that points to the one it replaces. Disposition Type is the foundation's, including Stricken, which this module added.

**Judgment Award.** A judgment can award money to one party, possession to another and costs to both. Each award names the creditor and debtor parties, the principal and costs, any installment terms, and whether it's been satisfied. Writs are issued against an award, not against the judgment.

**Writ.** A writ of execution, possession or earnings withholding goes to a levying officer, such as the sheriff's civil division, and comes back with what was collected. A debtor's claim of exemption holds the return for a hearing, and the ruling uses the foundation's Adjudication Result.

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

Values run in one series from 147130000. The module also uses Core's Yes or No and Schedule Frequency, and the foundation's Disposition Type and Adjudication Result.

## People

Parties, creditors and debtors are the foundation's Case Party records, so every person behind them is a contact or account. A service's Server is a contact, and a writ's Levying Officer an account. One lookup points to a user, because it records an app user's own action ([the convention's exception](../../docs/design-conventions.md#the-exception-users-acting-in-the-app)): a default request's Ruled By, the clerk or judge who acted.

## Who sees a case

Service, default requests, dispositions and writs look up the case, and judgment awards look up the judgment. Those relationships cascade Share, Unshare and Reparent, so the case's Adjudication Case Team sees them, as it sees the foundation's records.

## Flows

All four use Core's Dataverse connection reference, so they run once a connection is picked and they're turned on.

- **Court - Set the Response Deadline When Papers Are Served.** When a service becomes Served and has no response deadline yet, it creates an open Response deadline for the party served, due the case type's Response Period Days after the served date (30 when the case type has none), and links it to the service. Rules that add days for the method, such as for service by mail, differ by state, so the clerk adjusts the due date and the rule's wording when one applies.
- **Court - Update the Next Event Date When a Hearing Changes** and **Court - Update the Next Event Date When a Deadline Changes.** Each sets the case's Next Event Date to the earliest of its scheduled hearings and its open or extended deadlines still to come, or clears it when there's none. A flow can only start from one table, so there are two. Next Event Date doesn't move when a date passes on its own, so a case whose next event is in the past shows up, with the blank ones, in **Open Cases With No Next Event**.
- **Court - Set the Case's Disposition When Its Last Claim Is Disposed Of.** When a disposition is added or changed, it checks the case's claims: its active Complaint and Petition filings. Once each has an active disposition, or a disposition names no claim, it sets the case's Disposition Type and Disposition Date from that disposition. It leaves Case Status to the clerk.

Docket entries for service, defaults, judgments and writs are entered by hand for now, using the foundation's entry types Service Recorded, Default Entered, Judgment Entered and Writ Issued.

## Views for the caseflow manager

| View | Table | Shows |
| --- | --- | --- |
| Open Cases With No Next Event | Adjudication Case | Open cases (no disposition date) whose next event is blank or past: the inactive list |
| Served Cases Past The Response Deadline | Adjudication Case | Open cases with an open Response deadline that has passed: candidates for a default |
| Motions Under Submission | Motion | Motions submitted for decision and still pending or under advisement, oldest first |

## Security roles

| Role | For |
| --- | --- |
| Court - Clerk | Records service, default requests, dispositions, judgment awards and writs. Held with Adjudication - Docket Clerk. |
| Court - Judge | Reads service and writs, rules on default requests, and records dispositions and the awards a judgment makes. Held with Adjudication - Adjudicator. |
| Court - Supervisor | Every Court Case Management record across the business unit, including Delete, Assign and Share. Held with Adjudication - Supervisor. |

Staff roles work at User depth and reach a case through its team. The proposal had two roles, with judges reading court records through the case team, but sharing only gives a user access their roles already allow at some depth, so judges need a court role of their own. The foundation's roles cover Deadline.

## The app

The Court Case Management app shows the foundation's tables next to the module's own, along with Core's Action Items. It opens cases in the **Court Case** form and decisions in the **Court Judgment** form, which the module adds to the foundation's tables. The Court Case form adds the caseflow track and next event, and tabs for service, deadlines and defaults, and for the judgment's dispositions, awards and writs. The Court Judgment form adds entry and enforcement dates, awards and dispositions.

## Sample data

The sample data builds on the foundation's Johnson v. Chen, a small claims case over a damaged fence. It adds the case's track and amount demanded; personal service on Linda Chen by a process server, with its proof and her response deadline, met by her answer; the judgment's entry and enforcement dates; the disposition of the complaint as to Chen; the award of $1,800 and $75 in costs; and the writ of execution the sheriff's civil division returned satisfied.

A second case, Sharma v. Wilson, shows a default: a failed first attempt at service, substituted service, a missed response deadline, a default request with the military status check, a default judgment of $3,200 and costs payable at $200 a month, and its docket entries. It loads after the foundation's sample data and Core's, which holds the process server and the sheriff's civil division.

## Later rounds

- **Second round, family and probate:** protection orders sent to the state registry, mediation with safety screening, conditions an order sets, fiduciary reports and bonds, and party roles for family and probate cases.
- **Third round, access and the record:** interpreter and accommodation requests, appearances, access restrictions and sealing, internal notes, standing recusals, case groups and appointed counsel.
- **Shared patterns:** fees and fee waivers first, then letters, retention, AI suggestions and quality reviews, as Shared features or Core records that every domain can use.
- **Flows:** docket entries written by flows when service is recorded or a judgment is entered.
