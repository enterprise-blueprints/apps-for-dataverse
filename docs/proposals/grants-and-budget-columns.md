# Columns: Grants and Budget

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Financial design](financial.md) · [Foundation, Contracts and Acquisition columns](financial-columns.md) · [Core's columns](core-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers the second half of step 5 in the build order: the first rounds of Grants and Budget. That's 20 tables and 283 columns. Both modules sit on the [Financial foundation](financial-columns.md#the-financial-foundation), which comes first.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design mostly holds.** One table is new, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **A funding opportunity lists the documents it needs.** Each application then gets its own checklist from that list.
- **An outside reviewer can be a contact.** Grant reviewers often don't work for the agency.
- **Each budget cost line has its own year,** because many states budget two years at a time.
- **Budget has no place for expected revenue.** Washington State's law asks for it by fund. I'd add a table in the second round.
- **Every Grants table starts with "Grant", except Funding Opportunity.** Names like Payment Request and Progress Report could belong to anyone.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account. **M** means the column exists today, sometimes under another name. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. A user or team owns every table here.

## Grants: first round

Thirteen tables, one more than approved. There's no module today, so all of it is new. Parts have the same owner as their parent, unless their table says otherwise.

### Funding Opportunity

**The grants officer owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Opportunity Number, R | Text | |
| Program, R | Lookup | |
| Organization Unit, R | Lookup | |
| Legal Authority | Lookup | |
| Assistance Listing Number | Text | The federal program's number |
| Award Received | Lookup | When the money comes from another agency's grant |
| Opportunity Type, R | New choice | Open To All, Limited, By Formula, Named By Law, Renewal |
| Opportunity Summary, R | Long text | |
| Who Can Apply, R | Long text | |
| Available Amount, R | Money | |
| Expected Awards | Whole number | |
| Smallest Award, Largest Award | Money | |
| Match Percent | Decimal | What the applicant has to add |
| Posted Date | Date | |
| Questions Due Date | Date | |
| Closing Date Time, R | Date and time | |
| Short Notice Reason | Long text | Federal rules expect at least 60 days |
| Expected Award Date | Date | |
| The approval | Four columns | |
| Opportunity Status, R | New choice | Draft, In Review, Open, Closed, Awarded, Canceled |
| Public URL | Text | |
| Emergency | Lookup to Core's Emergency | |
| Document | Lookup to Core's Document | |

### Grant Criterion

It can't change once a reviewer starts.

| Column | Type | Notes |
| --- | --- | --- |
| Funding Opportunity, R | Lookup | |
| Criterion Description, R | Long text | |
| Largest Score, R | Decimal | |
| Criterion Weight | Decimal | |
| Sort Order | Whole number | |

### Grant Document Requirement

**New, and not in the design.**

| Column | Type | Notes |
| --- | --- | --- |
| Funding Opportunity, R | Lookup | |
| Document Description, R | Long text | |
| Is Required, R | Yes or no | |
| Blank Form | Lookup to Core's Document | |
| Sort Order | Whole number | |

### Grant Application

**The grants specialist owns it.** It keeps what the applicant typed, and staff match the account.

| Column | Type | Notes |
| --- | --- | --- |
| Funding Opportunity, R | Lookup | |
| Application Number, R | Text | |
| Organization Name, P | Text | Blank when a person applies |
| Unique Entity ID | Text | |
| Contact First Name, Contact Last Name, R, P | Text | |
| Contact Email, Contact Phone, P | Text | |
| Applicant Account, P | Lookup to Account | |
| Applicant Person, P | Lookup to Contact | |
| Project Summary, R | Long text | |
| Requested Amount, R | Money | |
| Match Amount | Money | |
| Project Start Date, Project End Date | Date | |
| Received Date Time, R | Date and time | |
| Is Late | Yes or no | |
| Meets Requirements | Core's Pass Fail Status | |
| Screened By, P | Lookup to User | |
| Screened Date | Date | |
| Screening Notes | Long text | |
| Average Score | Decimal | Worked out |
| Application Rank | Whole number | Worked out |
| Decision Status | Core's Item Decision Status | |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Decision Reason | Long text | Required when it doesn't follow the ranking |
| Applicant Told Date | Date | |
| Grant Application Status, R | New choice | Received, Missing Documents, Ready For Review, In Review, Reviewed, Selected, Not Funded, Withdrawn |

**A senior official's look before an award is a Review Request.** The [proposed federal rule](financial.md#rules-that-are-changing) would require one.

### Grant Document

| Column | Type | Notes |
| --- | --- | --- |
| Grant Application, R | Lookup | |
| Grant Document Requirement | Lookup | |
| Document | Lookup to Core's Document | Blank until it arrives |
| Received Date | Date | |
| Acceptance Status, R | Core's Item Acceptance Status | |
| Document Problem | Long text | |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |

### Grant Application Review

**The reviewer owns it, or the specialist does when the reviewer has no account.** Reviewers can't see each other's until all are in.

| Column | Type | Notes |
| --- | --- | --- |
| Grant Application, R | Lookup | |
| Reviewer, P | Lookup to User | |
| Reviewer Person, P | Lookup to Contact | Someone from outside, with no account |
| Conflict Declaration | Lookup to Core's Conflict Declaration | Signed before they can open the application |
| Assigned Date, R | Date | |
| Due Date | Date | |
| Overall Comments | Long text | |
| Total Score | Decimal | Worked out |
| Submitted Date | Date | It's locked from here on |
| Grant Review Status, R | New choice | Assigned, In Progress, Submitted, Excused |

### Grant Criterion Score

| Column | Type | Notes |
| --- | --- | --- |
| Grant Application Review, R | Lookup | |
| Grant Criterion, R | Lookup | |
| Criterion Score, R | Decimal | |
| Score Reason, R | Long text | |
| Application Page | Text | |

### Grant Risk Review

One look at how likely an applicant is to have trouble. It can be done again during the award.

| Column | Type | Notes |
| --- | --- | --- |
| Grant Application, R | Lookup | |
| Grant Award | Lookup | For a later review |
| Money Risk, Systems Risk, Past Work Risk, Audit Risk, Ability Risk, R | Core's Degree | One for each thing the federal rule lists |
| Risk Notes, R | Long text | |
| Overall Risk, R | Core's Degree | |
| Monitoring Level, R | New choice | Usual, More, Close |
| Suggested Conditions | Long text | |
| Reviewed By, R, P | Lookup to User | |
| Reviewed Date, R | Date | |
| Next Review Date | Date | |

**Registration and exclusion checks are the foundation's Eligibility Checks,** which get a lookup to the application.

### Grant Award

**The grants office's team owns it,** and so do its parts. The specialist who works a payment request or a report owns that one while it's open.

| Column | Type | Notes |
| --- | --- | --- |
| Award Number, R | Text | |
| Grant Application | Lookup | Blank when a law names the recipient |
| Recipient Account, Recipient Person, P | Lookups | |
| Organization Unit, R | Lookup | |
| Program, R | Lookup | |
| Grants Officer, R, P | Lookup to User | |
| Award Received | Lookup | The federal award it's passed on from |
| Grant Award Type, R | New choice | Grant, Cooperative Agreement, Passed-On Award, Other |
| Award Purpose, R | Long text | |
| First Amount, R | Money | Copied when it's signed, then locked |
| Current Amount | Money | Worked out from its budget lines |
| Committed Amount, Paid Amount | Money | Worked out from postings |
| Match Amount | Money | |
| Indirect Cost Percent | Decimal | |
| Is Research | Yes or no | |
| Start Date, End Date, R | Date | |
| Budget Period Start Date, Budget Period End Date | Date | |
| Payment Method, R | The foundation's Award Payment Method | |
| Report Frequency, R | New choice | Every Quarter, Twice A Year, Once A Year, Only At The End |
| Monitoring Level | The choice above | |
| Signing Authority | Lookup to Core's Signing Authority | |
| Signed Date | Date | |
| Recipient Signed By, P | Lookup to Contact | |
| Recipient Signed Date | Date | |
| Payments On Hold, R | Yes or no | |
| Hold Reason | Long text | |
| Recipient Told Date | Date | They hear about a hold before it starts |
| Grant Award Status, R | New choice | Draft, Offered, Active, Closing, Closed, Ended Early, Turned Down |
| Final Reports Due Date | Date | |
| Closed Date | Date | |
| Publicly Reported Date | Date | |
| Emergency | Lookup to Core's Emergency | |
| Document | Lookup to Core's Document | |

### Grant Budget Line

| Column | Type | Notes |
| --- | --- | --- |
| Grant Award, R | Lookup | |
| Financial Classification | Lookup | |
| Line Description, R | Long text | |
| Approved Amount, R | Money | |
| Match Amount | Money | |
| Is Indirect | Yes or no | |
| Requested Amount | Money | Worked out from payment requests |
| Effective Start Date, R | Date | |
| Effective End Date | Date | When an award change replaced it |

### Grant Goal

| Column | Type | Notes |
| --- | --- | --- |
| Grant Award, R | Lookup | |
| Goal Description, R | Long text | |
| Measure, R | Text | |
| Starting Value, Target Value, Latest Value | Decimal | |
| Target Date | Date | |
| Latest Value Date | Date | |
| Goal Result | New choice | Met, Partly Met, Not Met |
| Result Reason | Long text | Required for the last two |

### Grant Payment Request

One request for money, against one budget line. A request that covers three lines gets three rows with one number.

| Column | Type | Notes |
| --- | --- | --- |
| Grant Award, R | Lookup | |
| Grant Budget Line, R | Lookup | |
| Request Number, R | Text | |
| Period Start Date, Period End Date, R | Date | |
| Requested Amount, R | Money | |
| Approved Amount | Money | |
| Match Reported | Money | |
| Is Advance, R | Yes or no | |
| Is Final | Yes or no | |
| Received Date, R | Date | |
| Due Date | Date | 30 days later, when costs are paid back |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| The approval | Four columns | |
| Return Reason | Long text | |
| Grant Payment Status, R | New choice | Received, Checking, Returned, On Hold, Approved, Paid |
| Document | Lookup to Core's Document | |

### Grant Progress Report

A flow makes each one from the award's report frequency.

| Column | Type | Notes |
| --- | --- | --- |
| Grant Award, R | Lookup | |
| Grant Report Type, R | New choice | Results, Spending, Both, Final |
| Period Start Date, Period End Date, R | Date | |
| Due Date, R | Date | |
| First Due Date | Date | The date first set, copied and locked |
| Received Date | Date | |
| Results Summary | Long text | |
| Problems And Reasons | Long text | Why a goal wasn't met, or a cost went over |
| Spent Amount, Match Amount | Money | For the period |
| Reviewed By, P | Lookup to User | |
| Reviewed Date | Date | |
| Review Comments | Long text | |
| Grant Report Status, R | New choice | Not Due, Late, Received, Sent Back, Accepted, Waived |
| Document | Lookup to Core's Document | |

### What Grants adds to other tables

These 9 columns aren't in the count above.

| Table | New columns |
| --- | --- |
| Core's Conflict Declaration | Funding Opportunity |
| Core's Disbursement | Grant Payment Request |
| Core's Funding Confirmation | Funding Opportunity, Grant Award |
| Core's Review Request | Funding Opportunity, Grant Application |
| The foundation's Eligibility Check | Grant Application, Grant Award |
| The foundation's Financial Posting | Grant Award |

## Budget: first round

Seven tables, as approved. It needs the Workforce foundation as well, for the cost of positions. Parts have the same owner as the request.

### Budget Call

**The budget office owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Fiscal Period, R | Lookup | One year, or two for a state that budgets that way |
| Organization Unit | Lookup | |
| Issued Date | Date | |
| Due Date, R | Date | |
| Instructions, R | Long text | |
| Pay Raise Percent, Benefit Percent, Inflation Percent | Decimal | Used to work out costs |
| Budget Call Status, R | New choice | Draft, Open, Closed |
| Document | Lookup to Core's Document | |

### Budget Request

It's Budget today, with 16 columns. What one program asks for. **The program's budget person owns it until they submit it.** Then an analyst does.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, M | Text | |
| Budget Call, R | Lookup | |
| Fiscal Period, R, M | Lookup | Copied from the call |
| Program, R | Lookup | |
| Organization Unit, R, M | Lookup | |
| Base Amount | Money | Last year's, from postings, then locked |
| Target Amount | Money | The most they were told to ask for |
| Requested Amount, M | Money | Worked out from the current version |
| Final Amount, M | Money | Worked out from the last decision |
| Current Version | Lookup to Budget Request Version | |
| Budget Request Status, R, M | New choice | Drafting, Submitted, Returned, Accepted, Approved By The Agency, With The Deciding Body, Final, Withdrawn |
| Return Reason | Long text | |
| Due Date | Date | |

**The other three totals go.** What's available, committed and spent comes from allotments and postings.

### Budget Request Version

New. One edition of a request. **It's locked once it's submitted.**

| Column | Type | Notes |
| --- | --- | --- |
| Budget Request, R | Lookup | |
| Version Number, R | Whole number | |
| Version Stage, R | New choice | Program Draft, Agency Review, Sent To The Deciding Body, After A Decision, Final |
| Copied From Version | Lookup | |
| Change Summary | Long text | |
| Justification | Rich text | |
| Total Amount | Money | Worked out |
| Submitted By, P | Lookup to User | |
| Submitted Date | Date | |
| Document | Lookup to Core's Document | |

### Requested Budget Change

New. One increase or decrease from last year.

| Column | Type | Notes |
| --- | --- | --- |
| Budget Request, R | Lookup | |
| Part Of Change | Lookup | The larger change it belongs to, when several programs share one |
| Change Justification, R | Long text | |
| Strategic Goal | Lookup to Core's Strategic Goal | |
| Change Amount | Money | Worked out from its cost lines |
| Full Time Equivalent | Decimal | Positions added or cut |
| Is One Time | Yes or no | |
| Change Rank | Whole number | |
| Is Over Target | Yes or no | |
| Over Target Reason | Long text | |
| Effect If Not Funded | Long text | |
| Decision Status | Core's Item Decision Status | |
| Approved Amount | Money | |
| Decision Reason | Long text | |
| Decided By, P | Lookup to User | |

### Budget Cost Line

It's Budget Line Item today, with 14 columns.

| Column | Type | Notes |
| --- | --- | --- |
| Budget Request Version, R, M | Lookup | |
| Requested Budget Change | Lookup | Blank for a line that doesn't change |
| Line Number, R, M | Text | It stays the same in every version, so two can be compared |
| Fiscal Period, R, M | Lookup | Which year, when a budget covers two |
| Organization Unit, M | Lookup | |
| Funding Source, R, M | Lookup | A cost paid from two funds gets two lines |
| Financial Classification, R, M | Lookup | |
| Position | Lookup to the Workforce foundation's Position | |
| Quantity | Decimal | |
| Unit Cost | Money | |
| Line Amount, R, M | Money | |
| Base Amount | Money | Last year's |
| Cost Basis, M | Long text | |

### Budget Question

New.

| Column | Type | Notes |
| --- | --- | --- |
| Budget Request Version, R | Lookup | |
| Budget Cost Line | Lookup | |
| Requested Budget Change | Lookup | |
| Question Text, R | Long text | |
| Asked By, P | Lookup to User | |
| Asked By Organization | Text | When it came from outside, such as a legislature's staff |
| Asked Date, R | Date | |
| Due Date | Date | |
| Answer Text | Long text | |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |

### Budget Decision

New. What a deciding body said. Each body's decision is its own row.

| Column | Type | Notes |
| --- | --- | --- |
| Budget Request, R | Lookup | |
| Deciding Body Type, R | New choice | Budget Office, Chief Executive, Legislature Or Council |
| Public Body | Lookup to Core's Public Body | |
| Decision Date, R | Date | |
| Decided Amount, R | Money | |
| Decision Conditions | Long text | |
| Legal Authority | Lookup | The law or ordinance that passed it |
| Is Final, R | Yes or no | |
| Appeal Due Date | Date | |
| Appeal Sent Date | Date | |
| Appeal Amount | Money | |
| Appeal Reason | Long text | |
| Appeal Result | Core's Item Decision Status | |
| Amount After Appeal | Money | |
| Document | Lookup to Core's Document | |

## Who sees what

| Who | How they get in |
| --- | --- |
| Grant reviewers with an account | A flow shares each application they're assigned, once their conflict declaration is signed |
| Grant reviewers without one | Nothing in Dataverse. The specialist sends the application and enters their scores, until there's [a portal](portals.md). |
| Applicants and recipients | Nothing yet. This needs a portal as well. |
| Grants staff | A role that covers their office |
| Programs asking for money | Their own requests, shared back to read once they're submitted |
| The budget office | Its own role. **A request stays inside the agency until it's published.** |

## Tested against real rules

| What it asks for | This design |
| --- | --- |
| **[Announcing a federal grant](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-204.xml):** the money, the number and size of awards, key dates, and usually 60 days to apply | Meets it. **Smallest and Largest Award came from here.** |
| **[Judging an applicant's risk](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-206.xml):** five things to consider, and a second look at any time | Meets it. **The five risk columns came from here.** |
| **[What an award has to say](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-211.xml):** numbers, dates, both kinds of period, amounts, share, indirect rate and goals | Meets it |
| **[What a state passes on](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-332.xml)** with federal money: 14 facts about the award | Meets it, through Award Received |
| **[Paying a grantee](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-305.xml):** in advance or within 30 days of a request, and held only for a few reasons | Meets it |
| **[Progress reports](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-329.xml):** results against goals for each period, and why any weren't met | Meets most of it. A goal keeps only its latest value, so earlier periods are in the reports. |
| **[Changes that need approval](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-308.xml)** and **[closing an award](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-344.xml)** | Closing fits, with final reports due in 120 days, or 90 for passed-on money. Changes wait for Award Change in the second round. |
| **[Washington State's budget](https://app.leg.wa.gov/RCW/default.aspx?cite=43.88.030):** two years at a time, spending by fund, function and agency, and expected revenue by fund and source | Meets the spending side. **Fiscal Period on each line came from here.** It has no place for revenue. |
| **Nebraska's request for a budget system,** which [the library tested](https://github.com/enterprise-blueprints/enterprise-blueprints.github.io/blob/main/docs/rfi-analysis-budget.md) | **Part Of Change came from here,** because one decision there can cover several programs. It also wants each fund's year-end balance, which needs revenue too. |

**The federal grant rules may change.** [One accounting firm](https://www.bdo.com/insights/industries/nonprofit-education/what-the-continuing-resolution-means-for-ombs-proposed-uniform-guidance-rewrite) says Congress stopped the budget office from finishing its new rule through December 11, 2026. I don't know what has happened since. I tested against the rules as published in January 2025, so check again before building.

## Where this differs from the design

| Design | What I'd do instead | Why |
| --- | --- | --- |
| Application documents, with no list to make them from | Add Grant Document Requirement | Each opportunity asks for different ones |
| Award Criterion, Application Review, Criterion Score, Applicant Risk Review | Grant Criterion, Grant Application Review, Grant Criterion Score, Grant Risk Review | Hiring and Licensing have applications too |
| Award Budget Line, Award Goal, Payment Request, Progress Report | Grant Budget Line, Grant Goal, Grant Payment Request, Grant Progress Report | The same reason |
| Request Version, Requested Change | Budget Request Version, Requested Budget Change | The same reason |
| Budget has no record of revenue | Add Budget Revenue Estimate in the second round | States and cities budget what comes in as well as what goes out |

**The totals:** Grants has 13 tables instead of 12, and Budget has seven as approved.

## Library changes

The [design's list](financial.md#library-changes) still stands. These columns add three.

*Added December 30, 2026:* these are written in the library, in format 0.53.0, and published. Writing them also gave Budget three new requirements: estimating revenue, planning each month's spending and moving money. The tables for those come in [Budget's second round](financial.md#budget-fourth).


| Domain | Add |
| --- | --- |
| Grants | The documents that an opportunity asks for |
| Budget | A fiscal year on each cost line, for two-year budgets |
| Budget | Expected revenue by fund, for states and cities |

## Decisions

Every decision is approved.

1. **Build Grants' tables with these columns,** and start their names with Grant. *Approved.*
2. **Add Grant Document Requirement.** *Approved.*
3. **Let an outside reviewer be a contact,** and have staff enter their scores until there's a portal. *Approved.*
4. **Build Budget's seven tables** with these columns. *Approved.*
5. **Give each cost line its own year.** *Approved.*
6. **Add Budget Revenue Estimate in Budget's second round.** *Approved.*
7. **Add the 16 new choices,** each in its own module. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.**
- **Hiding reviews from each other.** Reviewers can each open the application, so sharing it can't pass on the reviews under it.
- **A state or city grant program's own rules.** Only federal ones were read.
- **Revenue.** One state's law asks for it. Read a city's before designing the table.
- **Second rounds:** award changes, conditions and audit findings in Grants, and spending plans, adjustments and apportionment in Budget.
- **Forms, views, roles and flows.** Those come with the build.
