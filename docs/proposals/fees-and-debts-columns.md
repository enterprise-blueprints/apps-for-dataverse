# Columns: Fees and Debts

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [The approved design](public-services.md#fees-and-debts) · [What courts added](time-and-travel.md#what-changes-in-fees-and-debts) · [Columns for step 1 and Public Records](public-records-columns.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day.** Nothing here is built. With the [Public Records columns](public-records-columns.md), it completes step 2 of the build order.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **Seven tables, as approved.** Debt Person, for debts several people owe together, still waits for Public Benefits. *Added December 31, 2026:* its [columns](public-services-columns.md#debt-person) are approved.
- **Every change to a balance is its own row.** Nobody types a balance, and nobody edits or deletes a row. A mistake gets a second row that reverses it.
- **Each row says which part of the debt it changes.** Federal rules [set the order](https://www.govinfo.gov/content/pkg/CFR-2025-title31-vol3/xml/CFR-2025-title31-vol3-sec901-9.xml) a payment covers penalties, costs, interest and then the debt itself. One total can't show that.
- **Two names change:** Account Entry becomes Balance Entry, and Payment becomes Payment Received.
- **Public Records needs only part of this.** Collecting overdue debts can come later.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account. "New choice" means a list we'd add.

## What the rules ask for

| Rule | What it means here |
| --- | --- |
| [Washington's records law](https://app.leg.wa.gov/RCW/default.aspx?cite=42.56.120) lets an agency add up different charges: 15 cents a page, five cents for every four files, ten cents a gigabyte. It can ask for a 10 percent deposit. | One fee has several charges, each with its own unit |
| [Federal records rules](https://www.govinfo.gov/content/pkg/CFR-2025-title28-vol1/xml/CFR-2025-title28-vol1-sec16-10.xml) at the Justice Department give most people 100 pages and two search hours free, and drop a fee of $25 or less. Above $25, the person agrees in writing to an amount before work goes on. | Free amounts, a floor, and the most they'll pay |
| [Federal debt rules](https://www.govinfo.gov/content/pkg/CFR-2025-title31-vol3/xml/CFR-2025-title31-vol3-sec901-9.xml) fix the interest rate for the life of the debt, and don't charge interest on interest. | The rate is copied to the debt, and interest is kept apart |
| [Food assistance rules](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol4/xml/CFR-2025-title7-vol4-sec273-18.xml) let a state reduce a debt, then bring that part back if the person stops paying. A debt waiting for a hearing isn't overdue. | Reducing isn't the same as waiving, and a debt can be on hold |

## The tables

### Fee Schedule Item

The agency owns it, and everyone reads it. A price change is a new row with new dates.

| Column | Type | Notes |
| --- | --- | --- |
| Schedule Name, R | Text | Groups the items for one kind of work, such as Public Records |
| Charge Unit, R | New choice | Flat, Page, Hour, File, Gigabyte, Item, Percent, Actual Cost |
| Unit Size | Whole number | Four, when the price is for every four files |
| Unit Amount | Currency | Blank for a percentage or the actual cost |
| Percent | Decimal | For a charge based on something else, such as a building's value |
| Free Quantity | Decimal | Such as 100 pages |
| Maximum Amount | Currency | |
| Organization Unit | Lookup to Organization Unit | When an office has its own price |
| Funding Source | Lookup to Core's Funding Source | Where the money goes. Added in step 3, when Core gets that table. |
| Withdrawal Refund Percent | Decimal | How much comes back when someone withdraws |
| Legal Authority | Lookup to Legal Authority | |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Fee

A user or team owns it.

| Column | Type | Notes |
| --- | --- | --- |
| Bill To Name, P | Text | As typed, for the bill and the receipt |
| Bill To Person, P | Lookup to Contact | Optional, as the [rule for people](people.md#what-the-record-keeps-for-itself) says |
| Bill To Account | Lookup to Account | Optional |
| Organization Unit | Lookup to Organization Unit | The office that charges it |
| Estimated Amount | Currency | |
| Estimate Date | Date | |
| Agreed Amount | Currency | The most they said they'd pay |
| Agreed Date | Date | |
| Deposit Amount | Currency | |
| Deposit Due Date | Date | |
| Billed Date | Date | |
| Period Start Date, Period End Date | Date | For a monthly or yearly fee, or part of a term |
| Bill Sent To, P | Text | The address used, copied and locked |
| Due Date | Date | |
| Fee Status, R | New choice | Estimated, Waiting For Agreement, Billed, Paid, Waived, Dropped, Moved To Debt |
| Drop Reason | Long text | Such as a missed deadline |
| Dropped Date | Date | |
| Payment Order | Whole number | Lower ones get paid first |
| Debt | Lookup to Debt | The debt it became, if nobody paid |
| Balance | Currency | Worked out from the entries |

*Added January 1, 2027,* by [Recreation](recreation-columns.md#links-and-columns-these-add): links to Class Enrollment, Space Rental and Recreation Pass. [Event Management](event-management-columns.md#links-and-columns-these-add) adds links to Event Participant and Event Entry.

### Debt

A user or team owns it. Someone who owes money has rights and duties, so this one uses a real contact or business.

| Column | Type | Notes |
| --- | --- | --- |
| Debtor Person, P | Lookup to Contact | One of these two is filled in |
| Debtor Account | Lookup to Account | |
| Debt Type, R | New choice | Benefit Overpayment, Salary Overpayment, Disallowed Cost, Fine Or Penalty, Lost Or Damaged Property, Unpaid Advance, Unpaid Fee, Unpaid Premium, Rent, Services Billed, Restitution, Other |
| Debt Cause | New choice | Debtor's Mistake, Agency's Mistake, Intentional, Not Applicable |
| Debt Reason, R | Long text | Why it's owed, in words the debtor reads |
| Period Start Date, Period End Date | Date | The months it covers |
| Original Amount, R | Currency | |
| Legal Authority | Lookup to Legal Authority | |
| Organization Unit | Lookup to Organization Unit | |
| Owed To Person, P | Lookup to Contact | Both blank when it's owed to the agency |
| Owed To Account | Lookup to Account | |
| Demand Date | Date | When the first notice went out |
| Demand Sent To, P | Text | The address used, copied and locked |
| Due Date | Date | |
| Overdue Date | Date | Set by a flow. Stays blank while the debt is on hold. |
| Interest Rate | Decimal | Copied on the day interest starts, then locked |
| Dispute Date | Date | |
| Hold Reason | New choice | Appeal, Waiver Request, Bankruptcy, Dispute, Court, Other |
| Hold Start Date, Hold End Date | Date | |
| Referred To Account | Lookup to Account | The Treasury or a collection agency |
| Referred Date | Date | |
| Payment Order | Whole number | Lower ones get paid first |
| Debt Status, R | New choice | New, Notice Sent, On A Plan, Overdue, On Hold, Referred, Closed |
| Close Reason | New choice, Debt Close Reason | Paid, Waived, Settled For Less, Written Off, Not Owed |
| Closed Date | Date | |
| Principal Balance, Interest Balance, Penalty Balance, Cost Balance | Currency | Worked out from the entries |
| Balance | Currency | The four added together |

### Payment Received

A user or team owns it. It never holds a card or bank number.

| Column | Type | Notes |
| --- | --- | --- |
| Received Date Time, R | Date and time | |
| Payment Amount, R | Currency | |
| Payment Method, R | New choice, Received Payment Method | Cash, Check, Card, Bank Transfer, Money Order, Held From Benefits, Held From Pay, Treasury Offset, Other |
| Payer Name, P | Text | As the payment service or the check gives it. It may not be the person who owes. |
| Payer Person, P | Lookup to Contact | Optional |
| Payer Account | Lookup to Account | Optional |
| Service Reference | Text | The payment service's number, or the check number |
| Receipt Number | Text, numbered automatically | |
| Payment Status, R | New choice, Received Payment Status | Received, Returned, Refunded |
| Returned Date | Date | When a check bounced or a card was disputed |
| Return Reason | Text | |
| Unapplied Amount | Currency | What hasn't been put toward anything yet. Worked out. |

### Balance Entry

A user or team owns it. A row is never changed once it's saved.

| Column | Type | Notes |
| --- | --- | --- |
| Fee | Lookup to Fee | One of these two is filled in |
| Debt | Lookup to Debt | |
| Entry Type, R | New choice | Charge, Payment, Offset, Refund, Waiver, Reduction, Reinstatement, Write Off, Reversal |
| Balance Part, R | New choice | Principal, Interest, Penalty, Cost |
| Entry Date, R | Date | |
| Entry Amount, R | Currency | Always a positive number |
| Balance Change | Currency | The same amount, with a minus sign when it lowers the balance. A flow sets it. |
| Payment Received | Lookup to Payment Received | For a payment, an offset or a refund |
| Fee Schedule Item | Lookup to Fee Schedule Item | For a charge |
| Quantity | Decimal | Such as 240 pages |
| Unit Amount | Currency | Copied from the schedule that day |
| Waiver Request | Lookup to Waiver Request | For a waiver |
| Reverses Entry | Lookup to Balance Entry | The mistake or bounced payment it undoes |
| Finance Reference Number | Text | The finance system's number |
| Refund Returned Date | Date | When a refund check comes back in the mail |
| Entry Reason | Long text | Required for a reduction, a write-off or a reversal |

### Repayment Plan

| Column | Type | Notes |
| --- | --- | --- |
| Debt, R | Lookup to Debt | |
| Plan Type, R | New choice | Equal Payments, Held From Benefits, Held From Pay |
| Installment Amount | Currency | |
| Percent Held | Decimal | When it's a share of pay or benefits |
| Payment Frequency | Core's Schedule Frequency | |
| Start Date, R | Date | |
| Next Payment Date | Date | Set by a flow |
| Agreed Date | Date | When the debtor signed |
| Document | Lookup to Core's Document | The signed agreement |
| Approval Status | Core's Approval Status | |
| Approved By, P | Lookup to User | |
| Approval Date | Date | |
| Plan Status, R | New choice | Proposed, Active, Finished, Missed Payments, Ended |
| Ended Date | Date | |

### Waiver Request

| Column | Type | Notes |
| --- | --- | --- |
| Fee | Lookup to Fee | One of these two is filled in |
| Debt | Lookup to Debt | |
| Requested Date, R | Date | |
| Request Reason, R | Long text | As the person wrote it |
| Amount Asked | Currency | Blank means all of it |
| Decision Status, R | Core's Item Decision Status | |
| Amount Waived | Currency | |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Decision Reason | Long text | |

*Added January 1, 2027,* by [Recreation](recreation-columns.md#links-and-columns-these-add): a hidden link to Recreation Aid Award, because it shows that a family got help.

## Why it works this way

**Why Balance Entry?** In Dataverse, an Account is a business. "Account Entry" sounds like a note about a company. Payment Received is there because the approved [Disbursement](money-in-and-out.md#core-money-going-out) is money going out, and Financial Management has a Payment table today.

**How one payment covers two fees.** Someone sends a $100 check for a $60 fee and a $40 fee. That's one Payment Received and two Balance Entries. If the check bounces, two more entries reverse them, and nothing is erased.

**How a bill adds up.** A fee for 240 pages has one charge: 140 pages at 15 cents, after 100 free. A thumb drive is a second charge. No separate table of bill lines is needed.

**Reduction and waiver aren't the same.** A waiver answers a request and is final. A reduction is the agency's choice, and it can be reinstated.

**How balances get worked out needs a decision when it's built.** Dataverse can add up rows with a rollup column, but [on its own that updates once an hour at most](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/define-rollup-fields). Someone at a counter can press Recalculate, and a flow could do it after each entry. I'd test both.

## Rules to build in

1. **Nobody waives, reduces or writes off money they recorded.**
2. **A payment can't be applied for more than it was.**
3. **A charge can't be added to a closed fee or debt.**
4. **Interest, penalties and late dates stop** while a debt is on hold.
5. **No records go out while a fee is unpaid,** unless the track allows it.

## What to build first

| Part | Tables | When |
| --- | --- | --- |
| For Public Records | Fee Schedule Item, Fee, Payment Received, Balance Entry, Waiver Request | Step 2 |
| For money owed | Debt, Repayment Plan | Step 2 too, without the flows for interest and overdue dates |
| Collecting | Interest, penalties, overdue dates, referral | When the first module that needs them is built |

**The tables come together because Balance Entry points to both.** The harder part is the timing, and it can probably wait for Contract Administration and Grants in step 5. The one to watch is step 4, where Investigations can send a [recovery](oversight.md) here to be collected.

**Public Records needs three more columns** on its Records Request Track, because the floor and the deposit differ by law:

| Column | Type | Notes |
| --- | --- | --- |
| No Fee Below | Currency | $25 at the Justice Department |
| Deposit Percent | Decimal | 10 in Washington |
| Deposit Above | Currency | The Justice Department can ask for one over $250 |

It also adds a lookup to the request on Fee.

## Tested against real requirements

**[Tulsa's 2023 request for proposals](https://www.cityoftulsa.org/media/23210/rfp-24-913-plus-addendum-2.pdf)** has a section on payments:

| What it asks for | This design |
| --- | --- |
| A fee schedule staff can change, and typing over a fee by hand | Yes |
| An estimate, a part payment, then a final bill that's higher or lower | Yes |
| One payment for several requests | Yes |
| Receipts with numbers | Yes, the number. The receipt itself is a letter template. |
| Marking people who haven't paid | Yes, through the fee's status and balance |
| Charging for time spent, from time tracking | Later, with Core's Time Entry |
| Paying online | Later, with a portal and a payment service |

**Alabama's requirements** for its food assistance system ask for more: taking a share from each month's benefits, telling people their balance each month, and saying when a debt should be written off. The columns can hold all three. The flows come with Public Benefits.

## Decisions

The maintainer agreed to all seven as recommended on December 30, 2026.

1. **Add the seven tables** with these columns. *Approved.*
2. **Rename Account Entry to Balance Entry, and Payment to Payment Received.** *Approved.*
3. **Never change or delete an entry.** Reverse it. *Approved.*
4. **Record which part of a debt each entry changes.** *Approved.*
5. **Keep a bill's charges as entries,** with no separate table. *Approved.*
6. **Add three columns to the Records Request Track.** *Approved.*
7. **Leave interest, penalties and overdue dates for later,** with the columns ready. *Approved.*

## What hasn't been checked

- **The library** now has the payment, the part of a balance and the fee schedule, and says Balance Entry too. The change is published, as of December 30, 2026.
- **Free amounts by kind of requester.** Federal law gives commercial requesters no free pages. The library puts a fee category on its schedule item. Here, an agency would keep a separate schedule for each category, using Schedule Name. That needs a try with real prices.
- **Balances.** Nobody has tried a rollup column or a flow on these tables.
- **How to stop edits to an entry.** Leaving Write and Delete out of the roles should do most of it, but an administrator could still change one.
- **Accounting rules.** An agency's finance system stays the official record, and I haven't checked what auditors would want from this one.
- **State rules on debt.** I read the federal ones, and Washington's on records fees.
