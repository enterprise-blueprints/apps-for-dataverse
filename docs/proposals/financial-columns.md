# Columns: Financial foundation, Contracts and Acquisition

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Financial design](financial.md) · [Money in and out](money-in-and-out.md) · [Grants and Budget columns](grants-and-budget-columns.md) · [Core's columns](core-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers the first half of step 5 in the build order: the Financial foundation, and the first rounds of Contract Administration and Acquisition. That's 34 tables and 475 columns. [Grants and Budget](grants-and-budget-columns.md) have their own page.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design mostly holds.** Four tables are new, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **An invoice gets lines, and a delivery gets a record.** Federal rules ask for the item, quantity and price on each invoice. They also let a delivery start the payment clock.
- **Prices live apart from proposals.** Evaluators who aren't allowed to see prices can then open the rest.
- **Each evaluator is listed,** with what they may see and their signed conflict declaration.
- **Totals are worked out, never typed.** A contract's value comes from its modifications, and what's spent comes from the finance system.
- **An approval points to a user.** Today it points to a contact, so the app can't check who signed in.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account. **M** means the column exists today, sometimes under another name. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. A user or team owns every table here.

## The Financial foundation

Thirteen tables, two more than approved. An item, a line or a receipt has the same owner as its parent, unless its table says otherwise. Whoever makes an eligibility check owns it.

### Allotment

New. One program's share of a fund for a year. **The budget office owns it.** A change is another row, so the rows add up to today's limit.

| Column | Type | Notes |
| --- | --- | --- |
| Allotment Type, R | New choice | First Amount, Increase, Decrease |
| Funding Source, R | Lookup | |
| Fiscal Period, R | Lookup | |
| Program | Lookup | |
| Organization Unit | Lookup | One of these two is filled in |
| Financial Classification | Lookup | Blank when the limit covers every kind of spending |
| Allotment Amount, R | Money | Less than zero for a decrease |
| Changes Allotment | Lookup | The first amount that this row changes |
| Change Reason | Long text | Required for a change |
| Issued By, R, P | Lookup to User | |
| Issued Date, R | Date | |
| Available Until Date | Date | |
| Document | Lookup to Core's Document | |

### Financial Posting

New. It replaces Financial Commitment, which had 23 columns. One amount from the finance system. **The finance office's team owns it.** Nobody edits a posting; a wrong one is reversed by another.

| Column | Type | Notes |
| --- | --- | --- |
| Posting Type, R | New choice | Set Aside, Committed, Paid |
| Posting Amount, R | Money | Less than zero for a refund or a reversal |
| Posting Date, R | Date | |
| Fiscal Period, R | Lookup | |
| Funding Source, R | Lookup | |
| Financial Classification, M | Lookup | |
| Program | Lookup | |
| Organization Unit, M | Lookup | |
| Allotment | Lookup | The first amount, not a change to it |
| Purchase Request | Lookup | |
| Contract, M | Lookup | |
| Award Received | Lookup | When a grant pays for it |
| Disbursement | Lookup to Core's Disbursement | |
| Finance Reference Number | Text | No two postings from the finance system can share one, so loading a file twice adds nothing |
| Posting Origin, R | New choice | Finance System, Typed By Staff |
| Reverses Posting | Lookup | |

**These columns work whichever way postings arrive.** That's still [undecided](financial.md#decisions).

### Purchase Request

It has 20 columns today. **The person asking owns it until they submit it.** Then the purchasing team does, and the app shares it back.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, R, M | Text | |
| Organization Unit, R, M | Lookup | |
| Program | Lookup | |
| Requested By, R, P, M | Lookup to User | A contact today |
| Purpose, R, M | Long text | |
| Statement Of Work | Long text | |
| Document | Lookup to Core's Document | The full statement of work |
| Estimated Cost, R, M | Money | Worked out when there are items |
| Estimate Basis | Long text | How they arrived at it |
| Suggested Vendors, M | Long text | Replaces one Preferred Vendor |
| Helped By Account, P | Lookup to Account | A contractor that helped write the request. It usually can't compete. |
| Needed By Date, M | Date | |
| Delivery Location, M | Lookup | |
| Priority, M | Core's Priority | |
| Depends On Funds, R | Yes or no | Next year's money isn't approved yet |
| Submitted Date, M | Date | |
| Found Complete Date | Date | The purchasing clock starts here |
| Return Reason | Long text | |
| The approval, M | Four columns | |
| Purchase Request Status, R, M | New choice | Draft, Submitted, Returned, Approved, With Purchasing, Filled, Canceled |
| Contract | Lookup | What filled it |

**Funding Source goes,** because each fund gets its own Funding Confirmation.

### Purchase Request Item

| Column | Type | Notes |
| --- | --- | --- |
| Purchase Request, R, M | Lookup | |
| Line Number, R, M | Whole number | |
| Item Description, R, M | Long text | |
| Procurement Item Type, M | Choice, moved as it is | |
| Product, M | Lookup | |
| Quantity, R, M | Decimal | |
| Unit Of Issue, M | Core's Unit Of Issue | |
| Estimated Unit Price, M | Money | |
| Estimated Line Total, M | Money | Worked out |
| Financial Classification, M | Lookup | |
| Needed By Date, M | Date | |

### Contract

It has 33 columns today. It also covers orders, purchase orders and blanket agreements. **The contracting office's team owns it,** because a contract outlasts the person who signed it. The Contracting Officer is a named column.

| Column | Type | Notes |
| --- | --- | --- |
| Contract Number, R, M | Text | |
| Contract Kind, R, M | New choice | Contract, Purchase Order, Order Under A Contract, Blanket Agreement, Contract For Later Orders |
| Pricing Structure, M | Choice, moved as it is | Today's Contract Type mixes this with the kind |
| Parent Contract, M | Lookup | What an order was placed under |
| Contractor Account, R, P, M | Lookup to Account | |
| Contractor Contact, P, M | Lookup to Contact | |
| Organization Unit, R, M | Lookup | The office that signs |
| Program | Lookup | |
| Served Organization Unit | Lookup | The office the work is for |
| Contracting Officer, R, P, M | Lookup to User | A contact today |
| Description, M | Long text | |
| Place Of Performance, M | Lookup to Location | |
| Award Date, M | Date | |
| Start Date, R, M | Date | |
| End Date, R, M | Date | As changed so far |
| Latest End Date | Date | If every option is used |
| First Value, M | Money | Copied when it's signed, then locked |
| Current Value | Money | Worked out from modifications |
| Contract Ceiling | Money | The most it can ever reach |
| Committed Amount, Paid Amount, M | Money | Worked out from postings |
| Invoiced Amount, M | Money | Worked out from invoices |
| Payment Days, R | Whole number | 30, unless the contract says otherwise |
| Held Back Percent | Decimal | Money kept until the work is done |
| Depends On Funds | Yes or no | |
| Funds Notice Date | Date | When the contractor was told the money had come |
| Signing Authority | Lookup to Core's Signing Authority | |
| Signed Date | Date | |
| Contractor Signed By, P | Lookup to Contact | |
| Contractor Signed Date | Date | |
| Contract Status, R, M | New choice | Draft, Active, Work Stopped, Work Finished, Ended Early, Closed, Canceled |
| Work Finished Date | Date | Closeout starts here |
| Closeout Due Date | Date | |
| Closed Date | Date | |
| Emergency | Lookup to Core's Emergency | |
| Publicly Reported Date | Date | Sent to the government's public list of contracts |
| Document | Lookup to Core's Document | |

### Contract Line

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R, M | Lookup | |
| Line Number, R, M | Text | |
| Line Description, R, M | Long text | |
| Contract Line Type, M | Choice, moved as it is | |
| Product, M | Lookup | |
| Quantity, M | Decimal | |
| Unit Of Issue, M | Core's Unit Of Issue | |
| Unit Price, M | Money | |
| Line Total, M | Money | |
| Start Date, End Date, M | Date | |
| Financial Classification, M | Lookup | |
| Funding Source, M | Lookup | |
| Is Optional | Yes or no | Not part of the contract until its option is used |
| Accepted Quantity, M | Decimal | Worked out from receipts |
| Purchase Request Item | Lookup | |

### Contract Receipt

**New, and not in the design.** One delivery, or one piece of finished work. **Whoever received it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R | Lookup | |
| Contract Line | Lookup | |
| Received Date, R | Date | |
| Quantity Received | Decimal | |
| Received By, R, P | Lookup to User | |
| Acceptance Status, R | Core's Item Acceptance Status | |
| Accepted Quantity | Decimal | |
| Accepted By, P | Lookup to User | |
| Accepted Date | Date | |
| Rejection Reason | Long text | |
| Document | Lookup to Core's Document | The delivery slip |

### Contract Modification

It's Contract Amendment today, with 18 columns. **Whoever prepares it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R, M | Lookup | |
| Modification Number, R, M | Text | |
| Modification Type, R, M | Choice, moved and changed | Today's seven, and Stop Work and Start Work Again |
| Asked For By, R | New choice | Agency, Contractor |
| Requested Date | Date | |
| Change Reason, R, M | Long text | |
| Changed Work Start Date | Date | Work that began before anyone signed is a problem to settle |
| Contractor Must Sign, R | Yes or no | |
| Value Change, M | Money | |
| New End Date, M | Date | |
| Contract Value After, M | Money | Worked out, then locked |
| Effective Date, R, M | Date | |
| The approval, M | Four columns | |
| Signing Authority | Lookup to Core's Signing Authority | Checked against the contract's new total |
| Signed Date, M | Date | |
| Contractor Signed By, P | Lookup to Contact | |
| Contractor Signed Date | Date | |
| Contract Modification Status, R, M | New choice | Draft, In Review, With The Contractor, Signed, Canceled |
| Publicly Reported Date | Date | |
| Document | Lookup to Core's Document | |

### Invoice

It's Payment today, with 22 columns. The payment itself becomes Core's Disbursement. **Whoever has to check it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R, M | Lookup | |
| Invoice Number, R, M | Text | The contractor's own. The same number twice on one contract is a warning. |
| Invoice Date, R, M | Date | |
| Received Date, R | Date | |
| Period Start Date, Period End Date | Date | |
| Invoice Amount, R, M | Money | |
| Held Back Amount | Money | |
| Approved Amount | Money | It can be less |
| Interest Amount | Money | For paying late |
| Is Final | Yes or no | |
| Work Accepted Date | Date | Copied from the last receipt, or set by whoever accepts a service |
| Due Date | Date | Counted from the later of the two dates above |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| The approval, M | Four columns | |
| Returned Date | Date | |
| Return Reason | Long text | |
| Replaces Invoice | Lookup | The one that was returned |
| Invoice Status, R, M | New choice | Received, Checking, Returned, Approved, Paid, Canceled |
| Document | Lookup to Core's Document | |

### Invoice Line

**New, and not in the design.**

| Column | Type | Notes |
| --- | --- | --- |
| Invoice, R | Lookup | |
| Contract Line | Lookup | |
| Line Description, R | Long text | As billed |
| Quantity Billed | Decimal | |
| Unit Price Billed | Money | Checked against the contract line |
| Line Amount, R | Money | |
| Approved Amount | Money | |
| Difference Reason | Long text | |

### Eligibility Check

New. One look at whether a company or a grantee can get an award. It goes out of date, so each check is a new row.

| Column | Type | Notes |
| --- | --- | --- |
| Checked Account, P | Lookup to Account | |
| Checked Person, P | Lookup to Contact | Some grants go to a person |
| Eligibility Check Type, R | New choice | Registration, Barred From Awards, Money Owed, License, Tax Status, Other |
| Checked Source, R | Text | Such as SAM.gov |
| Checked By, R, P | Lookup to User | |
| Checked Date, R | Date | |
| Eligibility Result, R | New choice | No Problem, Problem Found, Not Found |
| Check Details | Long text | |
| Valid Until Date | Date | |
| Contract | Lookup | |
| Document | Lookup to Core's Document | |

### Award Received

New. One grant or other award to the agency. **The person who manages it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Award Number, R | Text | The funder's own |
| Funder Account, R, P | Lookup to Account | Who the agency reports to |
| First Funder Account, P | Lookup to Account | When the money passed through another agency |
| First Award Number | Text | The federal number, when that happened |
| First Award Date | Date | |
| Assistance Listing Number | Text | The federal program's number |
| Funding Source, R | Lookup | The fund it's spent from |
| Program | Lookup | |
| Organization Unit, R | Lookup | |
| Award Purpose, R | Long text | |
| Award Amount, R | Money | |
| Agency Share Amount | Money | What the agency has to add |
| Indirect Cost Percent | Decimal | |
| Is Research | Yes or no | The yearly list has to say |
| Award Payment Method | New choice | Paid In Advance, Paid Back, Both |
| Award Date | Date | |
| Start Date, End Date, R | Date | |
| Final Report Due Date | Date | 120 days after it ends, or 90 for passed-on money |
| Accepted By, P | Lookup to User | |
| Accepted Date | Date | |
| Award Received Status, R | New choice | Offered, Active, Closing, Closed, Turned Down, Ended Early |
| Emergency | Lookup to Core's Emergency | |
| Document | Lookup to Core's Document | |

### Reimbursement Claim

New. One request for that money.

| Column | Type | Notes |
| --- | --- | --- |
| Award Received, R | Lookup | |
| Claim Number, R | Text | |
| Period Start Date, Period End Date, R | Date | |
| Claimed Amount, R | Money | |
| Agency Share Amount | Money | What the agency spent of its own |
| Is Final | Yes or no | |
| Due Date | Date | |
| The approval | Four columns | |
| Sent Date | Date | |
| Funder Question | Long text | |
| Received Amount | Money | |
| Received Date | Date | |
| Refused Amount | Money | |
| Refused Reason | Long text | |
| Claim Status, R | New choice | Draft, Approved, Sent, Questioned, Paid, Partly Paid, Refused |
| Funder Reference Number | Text | |
| Document | Lookup to Core's Document | |

### What the foundation adds to other tables

These 7 columns aren't in the count above.

| Table | New columns |
| --- | --- |
| Account | Unique Entity ID, Is Small Business, Small Business Checked Date |
| Core's Funding Confirmation | Purchase Request, Contract Modification |
| Core's Disbursement | Invoice |
| Core's Financial Assurance | Contract, for a contractor's bond |

## Contract Administration: first round

Eight tables. It needs Process Automation too, for [closeout's task list](patterns-and-build-order.md#checklists). Every part belongs to the same team as the contract, unless its table says otherwise.

### Oversight Designation

Who watches the contract for the contracting officer. The federal name is contracting officer's representative.

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R | Lookup | |
| Designated User, R, P | Lookup to User | A flow shares the contract with them, and stops when it ends |
| Designation Type, R | New choice | Main, Backup, Technical |
| Allowed Duties, R | Long text | |
| Limits, R | Long text | |
| Start Date, R | Date | |
| End Date, R | Date | |
| Certification Expiration Date | Date | |
| Agreed By Supervisor, P | Lookup to User | |
| Agreed Date | Date | |
| Conflict Declaration | Lookup to Core's Conflict Declaration | Signed first |
| Signed By, P | Lookup to User | |
| Signed Date | Date | |
| Contractor Told Date | Date | |
| Ended Early Date | Date | |
| End Reason | Long text | |
| Replaces Designation | Lookup | |
| Document | Lookup to Core's Document | |

### Contract Performance Standard

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R | Lookup | |
| Contract Line | Lookup | |
| Required Result, R | Long text | |
| Measure, R | Long text | |
| Acceptable Level, R | Text | |
| Check Method, R | New choice, Performance Check Method | Check Everything, Random Sample, On A Schedule, Customer Complaints, Contractor's Own Report |
| Check Frequency | Text | |
| Payment Effect | Long text | What's paid or taken off |
| Is Active, R | Yes or no | |

### Contract Performance Check

**The person who did it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R | Lookup | |
| Contract Performance Standard | Lookup | |
| Contract Deliverable | Lookup | |
| Checked By, R, P | Lookup to User | |
| Checked Date, R | Date | |
| Period Start Date, Period End Date | Date | |
| Sample Details | Long text | |
| Check Findings, R | Long text | |
| Check Result, R | Core's Pass Fail Status | |
| Document | Lookup to Core's Document | |

### Contract Performance Issue

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R | Lookup | |
| Contract Performance Check | Lookup | |
| Issue Description, R | Long text | |
| Issue Severity | Core's Degree | |
| Raised By, R, P | Lookup to User | |
| Raised Date, R | Date | |
| Issue Stage, R | New choice | Talked About, Written Notice, Asked For A Plan, Last Warning, Sent To Lawyers, Settled |
| Contractor Plan | Long text | |
| Settled Date | Date | |
| Issue Outcome | New choice | Fixed, Price Lowered, Contract Ended, Not A Problem, Other |
| Outcome Details | Long text | |

### Contract Issue Step

| Column | Type | Notes |
| --- | --- | --- |
| Contract Performance Issue, R | Lookup | |
| Issue Stage, R | The choice above | |
| Step Date, R | Date | |
| Step Details, R | Long text | |
| Taken By, R, P | Lookup to User | |
| Response Due Date | Date | |
| Contractor Response | Long text | |
| Response Date | Date | |
| Document | Lookup to Core's Document | The letter |

### Contract Deliverable

It has 15 columns today.

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R, M | Lookup | |
| Contract Line | Lookup | |
| Deliverable Number, M | Text | |
| Contract Deliverable Type, M | Choice, moved as it is | |
| Description, M | Long text | |
| Acceptance Criteria, M | Long text | |
| Is Critical, M | Yes or no | |
| Due Date, R, M | Date | |
| Submitted Date, M | Date | |
| Reviewed By, P, M | Lookup to User | A contact today |
| Acceptance Status, R, M | Core's Item Acceptance Status | |
| Decision Date, M | Date | Replaces Accepted Date and Rejected Date |
| Review Comments, M | Long text | |
| Document, M | Lookup to Core's Document | |

### Contract Milestone

It has 11 columns today.

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R, M | Lookup | |
| Contract Milestone Type, M | Choice, moved as it is | |
| Completion Criteria, M | Long text | |
| Is Critical, M | Yes or no | |
| Target Date, R, M | Date | |
| Actual Date, M | Date | |
| Milestone Status, R, M | Core's Milestone Status | |
| Payment Amount, M | Money | What's due when it's met. Today it's a yes or no. |
| Responsible User, Responsible Contact, P, M | Lookups | Someone here, or at the contractor |

### Contract Option

New. The decision to extend.

| Column | Type | Notes |
| --- | --- | --- |
| Contract, R | Lookup | |
| Option Number, R | Text | |
| Option Start Date, Option End Date, R | Date | |
| Option Price | Money | |
| Notice Due Date, R | Date | The last day to tell the contractor |
| Still Needed | Yes or no | |
| Work Was Acceptable | Yes or no | |
| Is Best Offer | Yes or no | |
| Best Offer Basis | Long text | |
| Eligibility Check | Lookup | The contractor isn't barred |
| Option Decision, R | New choice | Waiting, Use It, Let It Go |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Contract Modification | Lookup | What put it into effect |

## Acquisition: first round

Thirteen tables, two more than approved. **Each acquisition gets a team,** as [each investigation does](oversight-audits-ethics-columns.md#who-sees-what). Parts have the same owner as the acquisition, unless their table says otherwise.

### Acquisition

It's Procurement Package today, with 20 columns. **The contract specialist owns it.** A [Purchase Request](#purchase-request) gets a lookup to it, so one purchase can fill several requests.

| Column | Type | Notes |
| --- | --- | --- |
| Acquisition Number, R, M | Text | |
| Organization Unit, R, M | Lookup | |
| Buying Method, R, M | New choice | Sealed Bids, Proposals, Quotes, Order Under A Contract, One Source, Emergency, Small Purchase. Replaces two choices. |
| Parent Contract | Lookup | What an order would go under |
| Estimated Value, R, M | Money | |
| Needed By Date | Date | |
| Contracting Officer, R, P, M | Lookup to User | A contact today |
| Product Service Code, Industry Code | Text | |
| Set Aside Type, M | New choice | None, Small Business, Disadvantaged, Women Owned, Veteran Owned, Local Program, Other. A yes or no today. |
| Vendors Asked | Long text | How a small buy or an order was competed |
| No Competition Reason | Long text | |
| No Competition Approved By, P | Lookup to User | |
| No Competition Approval Date | Date | |
| No Competition Posted Date | Date | |
| Acquisition Status, R, M | New choice | Requested, Planning, Solicited, Evaluating, Awarded, Protested, Handed Over, Canceled |
| Award Date, M | Date | |
| Contract, M | Lookup | |
| Vendors Told Date | Date | |
| Cancel Reason | Long text | |
| Emergency | Lookup to Core's Emergency | |

### Market Research

| Column | Type | Notes |
| --- | --- | --- |
| Acquisition, R | Lookup | |
| Sources Checked, R | Long text | |
| Available In The Market, R | Yes or no | It can be bought as sold to the public |
| Small Business Findings | Long text | |
| Existing Contracts | Long text | Ones that could be used |
| Past Prices | Long text | |
| Market Risks | Long text | |
| Research Conclusion, R | Long text | |
| Completed By, P | Lookup to User | |
| Completed Date | Date | |
| Document | Lookup to Core's Document | |

**The small business office's advice is a Review Request.**

### Acquisition Plan

| Column | Type | Notes |
| --- | --- | --- |
| Acquisition, R | Lookup | |
| Pricing Structure, R | The foundation's choice | |
| Competition Plan, R | Long text | |
| Award Basis, R | New choice | Lowest Price, Best Value, Qualifications First |
| Evaluation Approach, R | Long text | |
| Evaluators See Prices, R | Yes or no | |
| Discussions Planned | Yes or no | |
| Plan Risks | Long text | |
| Solicitation Target Date, Award Target Date | Date | |
| The approval | Four columns | |
| Document | Lookup to Core's Document | |

### Solicitation

| Column | Type | Notes |
| --- | --- | --- |
| Acquisition, R | Lookup | |
| Solicitation Number, R | Text | |
| Notice Posted Date | Date | |
| Issued Date | Date | |
| Questions Due Date | Date | |
| Closing Date Time, R | Date and time | As changed by the last amendment |
| Minimum Qualifications | Long text | |
| Factor Importance | Long text | How price compares with the rest |
| Public URL | Text | |
| Solicitation Status, R | New choice | Draft, In Review, Open, Closed, Canceled |
| Document | Lookup to Core's Document | |

### Solicitation Amendment

| Column | Type | Notes |
| --- | --- | --- |
| Solicitation, R | Lookup | |
| Amendment Number, R | Text | |
| Amendment Changes, R | Long text | |
| Issued By, P | Lookup to User | |
| Issued Date | Date | It's locked from here on |
| New Closing Date Time | Date and time | |
| Document | Lookup to Core's Document | |

### Vendor Question

| Column | Type | Notes |
| --- | --- | --- |
| Solicitation, R | Lookup | |
| Asked By Organization | Text | As typed, and never shown with the answer |
| Asked By Account, P | Lookup to Account | |
| Asked Date, R | Date | |
| Question Text, R | Long text | |
| Answer Text | Long text | |
| Answered By, P | Lookup to User | |
| Posted Date | Date | Everyone gets the answer |
| Solicitation Amendment | Lookup | When the answer changed something |

### Evaluation Factor

It can't change once an evaluator starts.

| Column | Type | Notes |
| --- | --- | --- |
| Solicitation, R | Lookup | |
| Factor Description, R | Long text | |
| Parent Factor | Lookup | |
| Factor Type, R | New choice | Scored, Rated, Pass Or Fail, Price |
| Factor Weight, Largest Score | Decimal | Blank when it's rated in words |
| Sort Order | Whole number | |

### Evaluation Team Member

**New, and not in the design.**

| Column | Type | Notes |
| --- | --- | --- |
| Acquisition, R | Lookup | |
| Team Member, R, P | Lookup to User | |
| Evaluation Role, R | New choice | Chair, Evaluator, Price Analyst, Advisor, Deciding Official |
| May See Prices, R | Yes or no | |
| Conflict Declaration | Lookup to Core's Conflict Declaration | They get no access until it's signed |
| Start Date, R | Date | |
| End Date | Date | |

### Proposal

One offer, bid or quote. **Nobody outside the team sees it, even after the award.**

| Column | Type | Notes |
| --- | --- | --- |
| Solicitation | Lookup | Blank for a small buy with no solicitation |
| Acquisition, R | Lookup | |
| Offeror Name, R, P | Text | As typed |
| Offeror Account, P | Lookup to Account | |
| Received Date Time, R | Date and time | |
| Is Late | Yes or no | |
| Late Decision Reason | Long text | |
| Meets Requirements | Core's Pass Fail Status | |
| Amendments Acknowledged | Yes or no | |
| Still Being Considered | Yes or no | |
| Reason Dropped | Long text | |
| Offeror Told Date | Date | |
| Proposal Status, R | New choice | Received, Rejected, Evaluated, Dropped, Selected, Not Selected, Withdrawn |
| Document | Lookup to Core's Document | |

### Proposal Price

**New, and not in the design.** One price from one offeror, for each round. It isn't shared along with the proposal. Only members who may see prices get it.

| Column | Type | Notes |
| --- | --- | --- |
| Proposal, R | Lookup | |
| Price Round, R | New choice | First, Revised, Final |
| Offered Price, R | Money | |
| Received Date, R | Date | |
| Expected Cost | Money | What the agency thinks it would really cost |
| Is Reasonable | Yes or no | |
| Price Analysis | Long text | |
| Analyzed By, P | Lookup to User | |
| Document | Lookup to Core's Document | The price volume |

### Evaluation Finding

**The evaluator who wrote it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Proposal, R | Lookup | |
| Evaluation Factor, R | Lookup | |
| Finding Type, R | New choice | Strength, Weakness, Serious Weakness, Failure, Risk, Score Or Rating |
| Finding Text, R | Long text | |
| Proposal Page | Text | |
| Finding Score | Decimal | |
| Finding Rating | Text | |
| Evaluator, R, P | Lookup to User | |
| Is Team Result, R | Yes or no | What the team agreed for this factor |

### Selection Decision

**The deciding official owns it.** A new decision after a protest is a new row.

| Column | Type | Notes |
| --- | --- | --- |
| Acquisition, R | Lookup | |
| Selected Proposal | Lookup | Blank when nobody was chosen |
| Comparison, R | Long text | |
| Reason Worth The Price | Long text | |
| Decided By, R, P | Lookup to User | |
| Decision Date | Date | It's locked from here on |
| Replaces Decision | Lookup | |
| Document | Lookup to Core's Document | |

### Responsibility Determination

Whether the winner can do the work.

| Column | Type | Notes |
| --- | --- | --- |
| Proposal, R | Lookup | |
| Offeror Account, R, P | Lookup to Account | |
| Has Money, Has Capacity, Good Past Work, Good Conduct | Core's Pass Fail Status | One for each test |
| Determination Basis, R | Long text | |
| Can Do The Work, R | Yes or no | |
| Decided By, R, P | Lookup to User | |
| Decision Date, R | Date | |
| Document | Lookup to Core's Document | |

**Its registration and exclusion checks are Eligibility Checks,** which get a lookup to the proposal.

### What the two modules add to other tables

These 5 columns aren't in the count either.

| Table | New columns |
| --- | --- |
| Core's Conflict Declaration | Contract, Acquisition |
| Core's Review Request | Acquisition |
| The foundation's Purchase Request | Acquisition |
| The foundation's Eligibility Check | Proposal |

## Who sees what

| Who | How they get in |
| --- | --- |
| Someone who asked for a purchase | Their own request, shared back to read |
| The person watching a contract | A flow shares the contract and its parts with them for as long as they're designated |
| Purchasing and finance | Roles that cover their office |
| Evaluators | The acquisition's team, once their conflict declaration is signed. Prices only if they may see them. |
| Everyone else in the agency | Contracts, but not invoices, issues or anything from a purchase that's under way |
| Vendors and contractors | Nothing yet. Bids, questions and invoices online need [a portal](portals.md). |

**The price rule hasn't been tried.** It needs a relationship that doesn't pass on sharing. The [access test](access-test.md) covered ones that do.

## Tested against real rules

| What it asks for | This design |
| --- | --- |
| **[What a proper invoice has](https://www.govinfo.gov/content/pkg/CFR-2026-title5-vol3/xml/CFR-2026-title5-vol3-sec1315-9.xml):** contract, dates, and each line's price and quantity. It also asks for a receiving report with quantities, dates and who accepted. | Meets it. **Invoice Line and Contract Receipt came from here.** Tax and bank numbers stay in the finance system. |
| **[When a federal payment is due](https://www.govinfo.gov/content/pkg/CFR-2026-title5-vol3/xml/CFR-2026-title5-vol3-sec1315-4.xml):** usually 30 days after the invoice arrives or the work is accepted. If nobody accepts it, the clock can start seven days after delivery. A bad invoice goes back within seven days. | Meets it. A flow works out the date. |
| **[Using an option](https://www.govinfo.gov/content/pkg/CFR-2025-title48-vol1/xml/CFR-2025-title48-vol1-sec17-207.xml):** seven findings, a written determination and notice on time | Meets most of it. The money is a Funding Confirmation. Whether the option was advertised, and what past ratings said, go in the basis. |
| **[Naming someone to watch a contract](https://www.govinfo.gov/content/pkg/CFR-2025-title48-vol1/xml/CFR-2025-title48-vol1-sec1-602-2.xml):** in writing, with duties, limits and dates, and a copy to the contractor | Meets it |
| **[Changing a contract](https://www.govinfo.gov/content/pkg/CFR-2025-title48-vol1/xml/CFR-2025-title48-vol1-sec43-103.xml):** with both signatures, or only the agency's | Meets it |
| **[Evaluating proposals](https://www.govinfo.gov/content/pkg/CFR-2025-title48-vol1/xml/CFR-2025-title48-vol1-sec15-305.xml):** only on the published factors, by any rating method. The agency decides whether technical evaluators see costs. | Meets it. **Proposal Price and Evaluation Team Member came from here.** |
| **[Whether a company can do the work](https://www.govinfo.gov/content/pkg/CFR-2025-title48-vol1/xml/CFR-2025-title48-vol1-sec9-104-1.xml):** seven tests | Meets it. The schedule and the equipment both count as capacity. |
| **[Closing a contract](https://www.govinfo.gov/content/pkg/CFR-2025-title48-vol1/xml/CFR-2025-title48-vol1-sec4-804-1.xml):** within 6, 20 or 36 months, and never during a lawsuit or an appeal | Meets most of it. A lawsuit is a required closeout task that stays open. |
| **[Washington State's bids](https://app.leg.wa.gov/RCW/default.aspx?cite=39.26.160):** lowest price or best value, a last round of offers, and rejecting every bid | Meets it. **Price Round came from here.** |
| **[Washington State's one-source contracts](https://app.leg.wa.gov/RCW/default.aspx?cite=39.26.140):** posted at least 15 working days before they start, with a reason and approval | Meets it. **The posted date came from here.** |
| **[Washington State's public works](https://app.leg.wa.gov/RCW/default.aspx?cite=60.28.011):** up to 5% held back, or a bond in its place | Meets it |

**The federal purchasing rules are being rewritten.** [One tracker](https://www.aframesolutions.com/far-overhaul-tracker) said on December 23, 2026 that no part was final. I tested against the rules as published in October 2025, and agencies already use some of the new text. Check again before building.

## Where this differs from the design

| Design | What I'd do instead | Why |
| --- | --- | --- |
| Quantities received are a column on the contract line | Add Contract Receipt | One line can arrive in several deliveries, each accepted by someone |
| Prices are checked on the invoice as a whole | Add Invoice Line | An invoice bills several items |
| The price is on the proposal | Add Proposal Price | Whoever can open a proposal would see it |
| Evaluators are only named on their findings | Add Evaluation Team Member | Access has to start before the first finding, and end |
| Performance Standard, Check and Issue, and Issue Step | Put Contract in front | The short names could be taken for a person's performance |

**The totals:** the foundation has 13 tables instead of 11, Contract Administration has eight as approved, and Acquisition has 13 instead of 11.

## Library changes

The [design's list](financial.md#library-changes) still stands, except the signing authority, which is there now. These columns add four.

*Added December 30, 2026:* these are written in the library, in format 0.53.0, and published. The eligibility check is shared too.

| Domain | Add |
| --- | --- |
| Contract administration | A delivery, and lines on the contract and the invoice |
| Contract administration | Money held back until the work is done |
| Acquisition | The price as its own record, and who may see it |
| Acquisition | The members of the evaluation team, not only their declarations |

## Decisions

Every decision is approved.

1. **Build the foundation's tables with these columns.** *Approved.*
2. **Add Invoice Line and Contract Receipt** to the foundation. *Approved.*
3. **Keep every change to an allotment as its own row.** *Approved.*
4. **Work out every total,** and never let anyone type one. *Approved.* It follows the [approved rule](financial.md#rules-to-build-in).
5. **Build Contract Administration's eight tables** with these columns and names. *Approved.*
6. **Build Acquisition's tables, and add Proposal Price and Evaluation Team Member.** *Approved.*
7. **Give each acquisition one team,** and share prices separately. *Approved.*
8. **Add the 29 new choices.** The foundation gets the ones its tables use, and the rest stay in their module. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** Test sharing a proposal without its price first.
- **How postings arrive.** [That's still open](financial.md#decisions), and nobody has tried a real finance system's file.
- **No new procurement test.** The library tested its own model against Kern County, the Treasury and Arkansas, among others. These columns were tested against rules.
- **Other states.** Only Washington's purchasing law was read for this page.
- **Second rounds:** ratings, disallowed costs, debriefings and protests.
- **Forms, views, roles and flows.** Those come with the build.
