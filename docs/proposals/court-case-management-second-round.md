# Proposal: Court Case Management, second round

[Court case management crosswalk](../crosswalks/courts.md) · [Backlog](../backlog.md) · [Design conventions](../design-conventions.md) · [First round](court-case-management-first-round.md)

**Proposed and built December 23, 2026.** The maintainer approved this proposal as written. What was built is in [Court Case Management's design notes](../../adjudication/court-case-management/DESIGN.md). It differs in two ways, both in Court - Mediator. The role reads protection orders across the business unit, not only through the case team, because the order a mediation flags is usually in the separate protection order case. And it can edit a case whose team it's on, because Dataverse adds a user to a case's team only when their roles hold every right the team gives, Write included.

This proposal adds family and probate cases to [Court Case Management](../../adjudication/court-case-management/DESIGN.md). It covers the five library records the [crosswalk](../crosswalks/courts.md) left for the second round: protection orders, mediation, conditions, fiduciary reports and bonds (`req.protection`, `req.mediation`, `req.conditions`, `req.fiduciary`, `req.bond`), and the library's processes Mediate the dispute, Decide and enter judgment (sending a protection order to the registry) and Supervise an estate or guardianship.

A family case and a probate case use the same foundation records as a civil one: the case, parties, filings, hearings, orders and deadlines. This round adds one table and a few choice values to the foundation, four tables to the module, and a few columns the module adds to the foundation's case and party.

## Questions for the maintainer

1. **Condition goes in the foundation and replaces the order's compliance columns.** An order often sets several conditions, for different parties, such as a parenting class for each parent and a document to file before the hearing. The foundation's Case Order tracks only one, with Compliance Details, Compliance Due Date, Compliance Status and Responsible Party. Administrative boards set conditions too, such as the terms of a license probation, so a new Condition table goes in the foundation, and those four columns come off Case Order. This is a breaking change, but nothing is released and Appeals doesn't use the columns. The alternative is a Condition table in the court module that leaves the order's columns in place.
2. **A protection order is its own table that points to the signed order.** Each temporary order, final order, renewal and change is a separate Case Order, and each one goes to the state registry. So each gets its own Protection Order record with the protected and restrained parties, the registry's confirmation and the second person's check. A new one points to the one it replaces. The alternative is to add these columns to Case Order, as the first round did for judgments on Decision, but most orders aren't protection orders, and the registry fields would sit empty on all of them.
3. **Fiduciaries are case parties with new roles.** A guardian, conservator or personal representative is a Case Party with a new role, and the module adds the appointing order and the date the court issued letters (the document that proves their authority). The decedent is a column on the case, as in the library, because a person who has died isn't a party. New Party Role values: Protected Party, Minor Child, Person Under Guardianship, Guardian, Conservator, Personal Representative and Interested Person.
4. **The mediator roster waits for the third round.** The library wants mediators assigned from a roster by a rule that skips anyone with a conflict. That's the same shape as the appointed counsel panels (`req.appoint`) in the third round, so both come together then. Until then a mediation's Mediator is a Contact, like a process server. The library's short survey after each session is left out.
5. **Two new roles:** **Court - Mediator** works on the mediations they're assigned and reads what the referral carries, and **Court - Probate Examiner** examines fiduciary reports and bonds across the business unit.
6. **Left for the third round:** a party's notice role and custody status, keeping a protected person's address and a mediation's screening confidential (with access restrictions and sealing), and reminders to parties and fiduciaries (with the letters shared pattern). Until then, views show what's coming due.

## How to read the tables

As in the [first round](court-case-management-first-round.md#how-to-read-the-tables): schema names follow the [naming convention](../design-conventions.md#column-types), every table also has `appbase_Name`, its owner and Dataverse's own status, and "New choice" means a global choice in that solution, with its values under [Choices](#choices).

## Changes to the Adjudication foundation

Solution `appbase_adjudicationfoundation`, in `foundation/adjudication`, built in APP BASE - FOUNDATION and installed as managed in APP BASE - DOMAINS.

### New values in existing choices

| Choice | New values |
| --- | --- |
| `appbase_adjudicationpartyrole` | Protected Party, Minor Child, Person Under Guardianship, Guardian, Conservator, Personal Representative, Interested Person |
| `appbase_adjudicationordertype` | Protection Order, Custody Order, Appointment Order, before Other |
| `appbase_adjudicationdeadlinetype` | Review, before Other: a date the court must look at the case again, such as a minor ward's eighteenth birthday |

Appeals doesn't use the new values. "Protective Order" in Order Type stays: it's a discovery order that limits how information is used, which is different from a protection order against abuse.

### Condition

`appbase_AdjudicationCondition`, user-owned, under the case. Something an order requires a party to do, such as a parenting class, a program or a document to file before a hearing (`req.conditions`). It stays open until the court records that it was met or excused.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Case Order | `appbase_CaseOrder` | Lookup to Case Order | Required. The order that sets it |
| Responsible Party | `appbase_ResponsibleParty` | Lookup to Case Party | Required. One condition for each party who must meet it |
| Condition Type | `appbase_ConditionType` | New choice | Class Or Program, Counseling Or Treatment, Document To File, Payment, Firearm Relinquishment, Supervised Visitation, Testing, Community Service, Other |
| Requirement | `appbase_Requirement` | Multiple lines of text | What the party must do, in the order's words |
| Provider | `appbase_Provider` | Lookup to Account | The program or agency that reports on it |
| Due Date | `appbase_DueDate` | Date only | |
| Met Date | `appbase_MetDate` | Date only | |
| Proof Filing | `appbase_ProofFiling` | Lookup to Filing | The certificate or provider's report |
| Condition Status | `appbase_ConditionStatus` | New choice | Open, Met, Excused, Not Met |
| Outcome Notes | `appbase_OutcomeNotes` | Multiple lines of text | What the provider reported, or why it was excused |

### Columns removed from Case Order

Compliance Details (`appbase_ComplianceDetails`), Compliance Due Date (`appbase_ComplianceDueDate`), Compliance Status (`appbase_ComplianceStatus`) and Responsible Party (`appbase_ResponsibleParty`), in the order `docs/building.md` sets for removals. The foundation's sample orders that use them become conditions. Core's Compliance Status choice stays, because other modules use it.

## Court Case Management

Solution `appbase_courtcasemanagement`, in `adjudication/court-case-management`, built in APP BASE - DOMAINS. Its new choice values run on from 147130042.

### Columns Court Case Management adds to Adjudication Case

For a probate estate (`req.bond`).

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Decedent | `appbase_Decedent` | Lookup to Contact | The person whose estate it is |
| Date Of Death | `appbase_DateOfDeath` | Date only | |
| Estate Value | `appbase_EstateValue` | Currency | The value from the latest inventory or accounting. The examiner checks the bond against it. |

### Columns Court Case Management adds to Case Party

For a fiduciary (`req.fiduciary`). The party's Start Date is the appointment date, from which the first report is due.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Appointment Order | `appbase_AppointmentOrder` | Lookup to Case Order | The order that appointed the guardian, conservator or personal representative |
| Letters Issued Date | `appbase_LettersIssuedDate` | Date only | When the clerk issued letters, the document that proves their authority |

### Protection Order

`appbase_CourtProtectionOrder`, user-owned, under the case. One signed protection order with the parties it names, and its entry in the state registry (`req.protection`). The clerk sends it the day it's signed, a second person checks the entry, and a dismissed order is cleared from the registry.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Case Order | `appbase_CaseOrder` | Lookup to Case Order | Required. The signed order |
| Protection Type | `appbase_ProtectionType` | New choice | Domestic Violence, Civil Harassment, Stalking, Sexual Assault, Elder Or Dependent Adult Abuse, Workplace Violence |
| Order Stage | `appbase_OrderStage` | New choice | Emergency, Temporary, Final |
| Protected Party | `appbase_ProtectedParty` | Lookup to Case Party | Required |
| Restrained Party | `appbase_RestrainedParty` | Lookup to Case Party | Required |
| Other Protected Persons | `appbase_OtherProtectedPersons` | Multiple lines of text | Children and household members the order also covers |
| Terms | `appbase_Terms` | Multiple lines of text | Such as no contact, stay away 100 yards or move out |
| Firearms Prohibited | `appbase_FirearmsProhibited` | Core's `appbase_yesno` | The registry's firearms flag |
| Issued Date Time | `appbase_IssuedDateTime` | Date and time | Required. The time matters for the same-day measure |
| Expiration Date | `appbase_ExpirationDate` | Date only | A temporary order usually expires at the hearing |
| Service | `appbase_Service` | Lookup to Service | Service on the restrained party |
| Served Date | `appbase_ServedDate` | Date only | A flow copies it from the service |
| Registry Sent Date Time | `appbase_RegistrySentDateTime` | Date and time | |
| Registry Confirmed Date Time | `appbase_RegistryConfirmedDateTime` | Date and time | |
| Registry Number | `appbase_RegistryNumber` | Text | The registry's number for the entry |
| Entry Checked By | `appbase_EntryCheckedBy` | Lookup to User | The second person who checked the entry |
| Registry Cleared Date Time | `appbase_RegistryClearedDateTime` | Date and time | When a dismissed or replaced order was cleared |
| Replaces Protection Order | `appbase_ReplacesProtectionOrder` | Lookup to Protection Order | A final order replaces the temporary one, and a renewal or change replaces the order before it |
| Protection Order Status | `appbase_ProtectionOrderStatus` | New choice | In Effect, Replaced, Expired, Dismissed |

### Mediation

`appbase_CourtMediation`, user-owned, under the case. One referral of a case to a court mediator, with its safety screening and result (`req.mediation`, `req.agreement`). A flow flags it when the parties have a protection order, in this case or another, so the mediator knows before meeting them.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Mediation Type | `appbase_MediationType` | New choice | Custody And Visitation, Financial, Civil, Small Claims, Landlord Tenant, Probate, Other |
| Referred Date | `appbase_ReferredDate` | Date only | Required |
| Referral Order | `appbase_ReferralOrder` | Lookup to Case Order | When an order made the referral |
| Mediator | `appbase_Mediator` | Lookup to Contact | |
| Protection Order | `appbase_ProtectionOrder` | Lookup to Protection Order | An order in effect between the parties. The flow fills it |
| Screened Date | `appbase_ScreenedDate` | Date only | When the mediator screened each party separately |
| Safety Concern | `appbase_SafetyConcern` | Core's `appbase_yesno` | |
| Separate Sessions Requested | `appbase_SeparateSessionsRequested` | Core's `appbase_yesno` | A protected party who asks is mediated separately and at a separate time |
| Separate Sessions | `appbase_SeparateSessions` | Core's `appbase_yesno` | |
| Session Date Time | `appbase_SessionDateTime` | Date and time | |
| Mediation Result | `appbase_MediationResult` | New choice | Full Agreement, Partial Agreement, No Agreement, Not Held, Ended For Safety |
| Agreement Filing | `appbase_AgreementFiling` | Lookup to Filing | The written agreement |
| Agreement Order | `appbase_AgreementOrder` | Lookup to Case Order | The order that approves it |
| Completed Date | `appbase_CompletedDate` | Date only | |
| Mediation Status | `appbase_MediationStatus` | New choice | Referred, Screened, Scheduled, Completed, Cancelled |

### Fiduciary Report

`appbase_CourtFiduciaryReport`, user-owned, under the case. An inventory, accounting or report a guardian, conservator or personal representative owes the court, and the examiner's check of it (`req.fiduciary`). A flow keeps a foundation Deadline for each report, so the case's next event date and the deadline views include it.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Fiduciary | `appbase_Fiduciary` | Lookup to Case Party | Required |
| Report Type | `appbase_ReportType` | New choice | Inventory, Accounting, Final Accounting, Guardian Report, Guardianship Plan, Conservatorship Plan, Other |
| Period Start Date | `appbase_PeriodStartDate` | Date only | For an accounting or annual report |
| Period End Date | `appbase_PeriodEndDate` | Date only | |
| Due Date | `appbase_DueDate` | Date only | Required |
| Deadline | `appbase_Deadline` | Lookup to Deadline | The flow creates it |
| Filed Date | `appbase_FiledDate` | Date only | |
| Filing | `appbase_Filing` | Lookup to Filing | The filed report |
| Estate Value | `appbase_EstateValue` | Currency | An inventory's total |
| Opening Balance | `appbase_OpeningBalance` | Currency | An accounting's opening balance should match the last one's closing balance |
| Closing Balance | `appbase_ClosingBalance` | Currency | |
| Examined By | `appbase_ExaminedBy` | Lookup to User | The probate examiner |
| Examined Date | `appbase_ExaminedDate` | Date only | |
| Examiner Finding | `appbase_ExaminerFinding` | New choice | Ready To Approve, Needs Correction, Refer To Judge |
| Examiner Notes | `appbase_ExaminerNotes` | Multiple lines of text | What's missing or wrong, such as a balance that doesn't match or a bond that no longer covers the estate |
| Approved Date | `appbase_ApprovedDate` | Date only | |
| Approval Order | `appbase_ApprovalOrder` | Lookup to Case Order | |
| Report Status | `appbase_ReportStatus` | New choice | Not Filed, Filed, Examined, Approved, Correction Ordered, Waived |

### Bond

`appbase_CourtBond`, user-owned, under the case. A fiduciary's bond, or its waiver (`req.bond`). An increase, decrease or new surety is a new record that replaces the last, so the bond's history shows each amount with its dates.

| Column | Schema name | Type | Notes |
| --- | --- | --- | --- |
| Adjudication Case | `appbase_AdjudicationCase` | Lookup to Adjudication Case | Required |
| Fiduciary | `appbase_Fiduciary` | Lookup to Case Party | Required |
| Bond Kind | `appbase_BondKind` | New choice | Surety Bond, Cash Deposit, Blocked Account, Waived |
| Required Amount | `appbase_RequiredAmount` | Currency | What the order requires |
| Amount | `appbase_Amount` | Currency | What was filed |
| Surety | `appbase_Surety` | Lookup to Account | The surety company |
| Bond Number | `appbase_BondNumber` | Text | |
| Ordering Order | `appbase_OrderingOrder` | Lookup to Case Order | The order that set, changed or waived it |
| Filed Date | `appbase_FiledDate` | Date only | |
| Filing | `appbase_Filing` | Lookup to Filing | |
| Released Date | `appbase_ReleasedDate` | Date only | |
| Replaces Bond | `appbase_ReplacesBond` | Lookup to Bond | |
| Bond Status | `appbase_BondStatus` | New choice | Ordered, In Effect, Replaced, Released |

## Choices

Every value list is proposed.

**Adjudication foundation**, from 147130204:

| Choice | Used by | Values |
| --- | --- | --- |
| `appbase_adjudicationconditiontype` | Condition | Class Or Program, Counseling Or Treatment, Document To File, Payment, Firearm Relinquishment, Supervised Visitation, Testing, Community Service, Other |
| `appbase_adjudicationconditionstatus` | Condition | Open, Met, Excused, Not Met |

**Court Case Management**, from 147130042:

| Choice | Used by | Values |
| --- | --- | --- |
| `appbase_courtprotectiontype` | Protection Order | Domestic Violence, Civil Harassment, Stalking, Sexual Assault, Elder Or Dependent Adult Abuse, Workplace Violence |
| `appbase_courtorderstage` | Protection Order | Emergency, Temporary, Final |
| `appbase_courtprotectionorderstatus` | Protection Order | In Effect, Replaced, Expired, Dismissed |
| `appbase_courtmediationtype` | Mediation | Custody And Visitation, Financial, Civil, Small Claims, Landlord Tenant, Probate, Other |
| `appbase_courtmediationresult` | Mediation | Full Agreement, Partial Agreement, No Agreement, Not Held, Ended For Safety |
| `appbase_courtmediationstatus` | Mediation | Referred, Screened, Scheduled, Completed, Cancelled |
| `appbase_courtreporttype` | Fiduciary Report | Inventory, Accounting, Final Accounting, Guardian Report, Guardianship Plan, Conservatorship Plan, Other |
| `appbase_courtexaminerfinding` | Fiduciary Report | Ready To Approve, Needs Correction, Refer To Judge |
| `appbase_courtreportstatus` | Fiduciary Report | Not Filed, Filed, Examined, Approved, Correction Ordered, Waived |
| `appbase_courtbondkind` | Bond | Surety Bond, Cash Deposit, Blocked Account, Waived |
| `appbase_courtbondstatus` | Bond | Ordered, In Effect, Replaced, Released |

**Reused:** Core's `appbase_yesno`.

## Around the tables

- **Flows**, all using Core's Dataverse connection reference and off until the maintainer picks a connection:
  - **Court - Flag a Mediation When the Parties Have a Protection Order.** When a mediation is created, it looks for a protection order in effect whose protected or restrained person is a party to the case, in this case or any other, and fills the mediation's Protection Order.
  - **Court - Keep a Fiduciary Report's Deadline Current.** It creates a Report deadline for each new report, moves it when the due date changes, and marks it met when the report is filed.
  - **Court - Mark a Bond Replaced When a New One Is Filed**, and **Court - Mark a Protection Order Replaced When a New One Is Issued**. Each sets only the old record's status, so the old record keeps its amounts and dates.
  - **Court - Copy the Service Date to a Protection Order**, when its service is recorded as served.
- **Views.** Protection orders not yet confirmed by the registry, protection orders expiring in 30 days, mediations flagged for safety, conditions past due (the judge's list, in the foundation), fiduciary reports due in 15 days, overdue fiduciary reports, reports waiting for the examiner, and bonds ordered but not filed.
- **Security roles.**
  - The foundation's roles get Condition as they have Deadline: Docket Clerk and Adjudicator work on it at User depth, and Supervisor across the business unit.
  - **Court - Clerk** works on protection orders, mediations, fiduciary reports and bonds at User depth. **Court - Judge** reads them all and writes fiduciary reports, to approve them. **Court - Supervisor** gets every new table across the business unit.
  - The new **Court - Mediator** role works on mediations at User depth and reads the case, its parties, filings, orders and protection orders through the case team. It's a mediator's only role, so it carries those foundation reads itself.
  - The new **Court - Probate Examiner** role reads and writes fiduciary reports and bonds across the business unit, and reads cases, parties, filings, orders and deadlines there, because an examiner checks every probate case in the court.
  - The new tables cascade sharing from the case, so the case team reaches them.
- **The app.** The Court Case form gets a **Family** tab, with protection orders, mediations and conditions, and a **Probate** tab, with the decedent, estate value, fiduciary reports and bonds. The site map gets **Family** and **Probate** groups, and Conditions goes under Record. Each new table gets a main form, a quick create form and views.
- **Sample data**, from the library's acceptance tests:
  - A temporary protection order signed at 3 p.m., sent to the registry at 3:20 and confirmed at 3:25, then replaced by a final order after the hearing.
  - A custody case between the same parents, linked to the protection order case. Its mediation is flagged and held in separate sessions, and the custody order requires both parents to finish a parenting class by August 1. One certificate arrives in July, and the other parent's condition is on the judge's list on August 2.
  - A guardianship of an adult whose guardian was appointed March 1 and owes a first report by April 30, which isn't filed.
  - An estate whose inventory values it at $410,000 against a $250,000 bond. The examiner refers it to the judge, and the bond is increased in September, so its history shows both amounts.

## Build order

1. In APP BASE - FOUNDATION: add the new choice values and the Condition table with its form, views and roles. Move the sample orders' compliance to conditions, take the four compliance columns off Case Order's form, import, then delete them. Raise the Revision to 1.0.0.3 and install it as managed in APP BASE - DOMAINS.
2. In APP BASE - DOMAINS: add the module's columns on the case and party, its four tables, choices, flows, roles, forms, views, the app's new tabs and groups, and sample data.
3. Update both `DESIGN.md` files and changelogs, rerun the courts and adjudication crosswalks, add the new roles to `check_roles.py`, and update the backlog and docs site.
4. In the library, add what the module adds that its records lack, such as the registry number and cleared date, a bond's required amount, and a report's opening and closing balances.

## Later rounds

- **Third round, access and the record:** interpreter and accommodation requests, appearances, a party's notice role and custody status, access restrictions and sealing (including protected persons' addresses and mediation screenings), internal notes, standing recusals, case groups, and rosters for appointed counsel and mediators.
- **Shared patterns:** fees and fee waivers first, then letters (which bring reminders to parties and fiduciaries), retention, AI suggestions and quality reviews.
