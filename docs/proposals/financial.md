# Design: Budget, Acquisition, Contract Administration and Grants

[Backlog](../backlog.md) · [Patterns across domains](../patterns.md) · [Domain alignment](domain-alignment.md) · Crosswalks: [Budget](../crosswalks/budget.md), [Acquisition](../crosswalks/acquisition.md), [Contract administration](../crosswalks/contracts.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Decision 11 is still open. Nothing here is built. The library already covers all four domains and has tested each one against procurements. The apps have one module, Financial Management, for the first three and nothing for Grants. So this page is mostly about the apps. Table names are working names.

*Added December 30, 2026:* the columns are approved, in two parts: the [foundation, Contract Administration and Acquisition](financial-columns.md), and [Grants and Budget](grants-and-budget-columns.md). They add five tables to this design.

## In short

- **Financial Management splits into three modules, and Grants becomes a fourth.** That was already decided. This page says what goes where.
- **These modules aren't the accounting system.** They record decisions: who asked, who agreed, and why. The amounts come from the agency's finance system. Today staff would type those totals by hand.
- **Naming a fund belongs in Core.** Nine other solutions, Core included, hold a funding source or cost center as free text, in 18 columns. With the fund in Core, they could all use a lookup.
- **One funding confirmation serves everyone.** The library has someone confirm the money for positions, purchases and contract changes. Grants can use the same record, though the library doesn't ask for it.
- **An order is a contract.** It's changed, invoiced and closed the same way, so it doesn't need its own tables.
- **The biggest hole is choosing the winner.** The module can't record a proposal, a score or the reason for an award.
- **Ten rules in the library promise a record that isn't there.**

## What the module does today

Financial Management has 16 tables and depends only on Core. It follows a commercial purchase from budget to payment. It has no security roles, although vendors' prices would sit in it.

| Domain | Library's own records | With a table | How well they fit |
| --- | --- | --- | --- |
| Budget | 11 | 4 | All in part |
| Acquisition | 16 | 5 | All in part |
| Contract administration | 12 | 5 | Two closely, three in part |
| Grants | 12 | 0 | No module |

## Rules that are changing

The library already says that the federal purchasing rules are being rewritten. A second change isn't there yet:

- **Purchasing.** The government published proposed rules in [June](https://www.federalregister.gov/documents/2026/06/23/2026-12560/federal-acquisition-regulation-revolutionary-federal-acquisition-regulation-overhaul-parts-6-7-10-18) and [September](https://www.federalregister.gov/documents/2026/09/18/2026-19160/federal-acquisition-regulation-revolutionary-federal-acquisition-regulation-overhaul-parts-16-17-and) 2026, in several parts. I found no final rule. Section numbers and some steps will change, so steps and time limits should be data where they can be.
- **Grants.** In May 2026, the Office of Management and Budget (OMB) [proposed new grant rules](https://www.govinfo.gov/content/pkg/FR-2026-05-29/html/2026-10817.htm). A senior appointee would review each discretionary award before it's made, reviewers' scores would only be advice, and an agency could end an award that no longer serves its priorities. I found no final rule for this one either. The design should be able to record a review after scoring, and a reason for ending an award.

## How states and cities differ

| Topic | Federal | State and local |
| --- | --- | --- |
| Who decides the budget | OMB, then Congress | The governor and legislature, or a council. In a Washington city, [any taxpayer can speak](https://app.leg.wa.gov/RCW/default.aspx?cite=35A.33.070) at the budget hearing. |
| Releasing the money | OMB apportions it, and the agency allots it | In Washington State, agencies [send in a spending plan](https://app.leg.wa.gov/RCW/default.aspx?cite=43.88.110) within 45 days of the start of the period or the budget being signed. |
| Moving money during the year | Within limits Congress sets | In a Washington city, the administrator can [move money within a fund](https://app.leg.wa.gov/RCW/default.aspx?cite=35A.33.120). Other changes can take an ordinance. |
| Spending too much | A [legal violation](https://www.law.cornell.edu/uscode/text/31/1341) that has to be reported | [Washington bans it](https://app.leg.wa.gov/RCW/default.aspx?cite=43.88.290) for state staff, whether it's deliberate or careless. |
| Protesting an award | To the agency or the Government Accountability Office (GAO) | In [South Carolina](https://www.scstatehouse.gov/code/t11c035.php), to the chief procurement officer within 15 days, after notice within 7 business days. The award stops until 10 days after the decision, unless the state needs it to go ahead. |
| Passing on federal money | Doesn't apply | A state that gives federal money to others must [judge each one's risk](https://www.law.cornell.edu/cfr/text/2/200.332) and [decide on audit findings within six months](https://www.law.cornell.edu/cfr/text/2/200.521). |

**What this means:** the shape is the same at every level. The names of the deciding bodies, the time limits and the approval levels have to be data.

## Core: three records

| Record | Change | What it holds |
| --- | --- | --- |
| Funding Source | Moved from Financial Management | A fund or appropriation: its code, the years it can be used, who provided it and any limits. A federal grant the agency receives is one too. *Changed December 30, 2026:* the details of a grant received go in [Award Received](money-in-and-out.md#two-tables-in-the-financial-foundation), which points to its fund. |
| Financial Classification | Moved from Financial Management | A code for what the money is spent on, such as an object class or an account |
| Funding Confirmation | New | One answer to "is the money there?": the program, the fund, the amount this year and next, who answered, and whether it's confirmed, confirmed from a date, or declined |

**Why Core, and not the Financial foundation as first planned?** The [earlier decision](domain-alignment.md#2-foundations-one-per-business-area-that-needs-one) put the fund and the classification in the foundation. But the modules that need to name a fund are in Workforce, Operations and Public services too. Each would have to install the Financial foundation just for that.

**Each module links its own request to the confirmation.** A request paid from two funds gets two. This replaces the Funding Check planned for [Positions](positions-and-hiring.md), which would add one column of its own for the staff hours remaining. It also answers the "funds confirmed" question in [Patterns](../patterns.md#candidate-patterns).

## The Financial foundation

| Record | Change | Why more than one module needs it |
| --- | --- | --- |
| Allotment | New | Budget sets each program's limit. A confirmation is checked against it. |
| Financial Posting | Replaces Financial Commitment | One amount from the finance system: set aside, committed by contract or award, or paid. Budget adds them up by program, and Contracts and Grants by contract or award. |
| Purchase Request | Kept, with its missing fields | Acquisition works it. Contracts, and later Asset Management and IT, can raise one. |
| Purchase Request Item | Kept | Goes with it |
| Contract | Kept, reworked | Acquisition awards it and Contracts manages it. It covers contracts, orders and blanket agreements, and an order points to its parent. |
| Contract Line | Kept, with quantities received | What was bought, at what price. It replaces Purchase Order Line. |
| Eligibility Check | New | One look at whether a company or grantee is registered, or barred from awards: when, where and the result. All three award modules do this, and it goes out of date. |
| Signing Authority | New | Who can sign what, up to how much, and until when. It's a federal contracting officer's warrant, or a city manager's limit. *Changed December 30, 2026:* it goes to [Core](table-review.md#two-tables-for-core) instead, because Legal Matters needs it too. That leaves 11 tables here. |

*Changed December 30, 2026:* [Award Received and Reimbursement Claim](money-in-and-out.md#two-tables-in-the-financial-foundation) join them, which makes 10 tables. [Contract Modification and Invoice](places-and-public-comment.md#the-module-2) make it 12. A payment to anyone is Core's [Disbursement](money-in-and-out.md#core-money-going-out).

The table above has eight, and there's one more in the second round: a **Contractor Rating** that shares the final result of an evaluation, so Acquisition can read it without seeing the comments behind it.

**The company itself is an Account.** The foundation adds its federal identifier and whether it's a small business.

**A disallowed cost stays in each module.** Contracts and Grants both decide them, and the two records look alike. But neither module needs to see the other's, and two aren't enough for a pattern. What's owed afterward goes to the shared Fees and Debts feature.

## The modules

### Contract Administration: first

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Oversight Designation | Who watches the contract, their limits, their training and who took over from them |
| 1 | Performance Standard, Performance Check | What good work means, and each check against it |
| 1 | Performance Issue, Issue Step | A problem, and each stage of fixing it with its own date and letter |
| 1 | Contract Deliverable, Contract Milestone | Kept |
| 1 | Invoice | Payment, reworked: received, due, approved, or returned with a reason. The payment itself is a posting. *Changed December 30, 2026:* it [moves to the foundation](places-and-public-comment.md#the-module-2), because capital projects need it. |
| 1 | Contract Modification | Contract Amendment, with who asked, the contractor's signature and the funding confirmation *Changed December 30, 2026:* it moves to the foundation too. |
| 1 | Contract Option | The decision to extend, and the date by which the contractor must be told |
| 2 | Closeout Item | One thing to finish before the contract closes. *Changed December 29, 2026:* it's dropped. Closeout uses [tasks from a standard list](patterns-and-build-order.md#checklists). |
| 2 | Performance Evaluation | Ratings, the contractor's comments and the review of a disagreement |
| 2 | Cost Disallowance | Costs questioned, the notice, the answer and the decision |

### Acquisition: second

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Acquisition | Procurement Package, with the library's eight states and one choice for the way of buying |
| 1 | Market Research, Acquisition Plan | What the market offers, and how the agency will buy |
| 1 | Solicitation, Solicitation Amendment, Vendor Question | What was asked for, each change, and each question with its answer |
| 1 | Evaluation Factor | One thing offers are judged on, and how much it counts |
| 1 | Proposal | One offer or quote, when it arrived, its price and where it stands |
| 1 | Evaluation Finding | One evaluator's strength or weakness for one factor, with the page it's on |
| 1 | Selection Decision | Which offer won, and why it's worth its price |
| 1 | Responsibility Determination | Whether the winner can do the work, and what that rests on |
| 2 | Debriefing | What a losing vendor was told, and when |
| 2 | Protest | Where it was filed, what it claims, whether work stopped, and how it ended |

**Purchase Order and Purchase Order Line go.** A purchase order becomes a Contract with its own type. How a small buy was competed stays on the acquisition.

### Grants: third

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Funding Opportunity, Award Criterion | The call, its dates, and what applications are scored on |
| 1 | Grant Application, Application Document | The request, and each document it needs *Changed December 30, 2026:* the second is named [Grant Document](table-review.md#names-used-twice). |
| 1 | Application Review, Criterion Score | One reviewer's work, and each score with its reason |
| 1 | Applicant Risk Review | The risk level, and what it means for oversight. Its registration check is an Eligibility Check. |
| 1 | Grant Award, Award Budget Line, Award Goal | What was given, how it can be spent, and what it should achieve |
| 1 | Payment Request | One request for money, against a budget line |
| 1 | Progress Report | Results and spending for a period |
| 2 | Award Change | A new end date, moved money or an ending, with who approved it and why |
| 2 | Award Condition | A condition or penalty, what would lift it, and the recipient's objection |
| 2 | Award Audit Finding | A finding, the agency's decision within six months, and the fix |

### Budget: fourth

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Budget Call | The year's instructions, dates and assumptions |
| 1 | Budget Request, Request Version | Budget, reworked: what a program asks for, and each edition of it |
| 1 | Requested Change | One increase or decrease, its reason, its rank and its positions |
| 1 | Budget Cost Line | Budget Line Item, with a quantity, a unit cost and the change it belongs to |
| 1 | Budget Question | One question about one line, and its answer |
| 1 | Budget Decision | The amount set by OMB, a governor or a council, with conditions and any appeal |
| 2 | Spending Plan Line, Spending Review | What a program expects to spend each month, and why it differed |
| 2 | Budget Adjustment | Money moved during the year, who had to approve it, and the ordinance or law if there was one |
| 2 | Apportionment | The federal release of funds |
| 2 | Funding Violation | Spending over a legal limit, and how it was reported |

**Budget also needs the Workforce foundation,** for the cost of positions. That was already decided.

**Why this order.** Contract administration is the best match, so it proves the foundation soonest. Acquisition then feeds it. Grants comes next, because every level of government gives them and the apps have nothing. Budget is the weakest match, and until it's built, staff can enter allotments directly. Financial Management goes away once Budget is done.

## Rules to build in

1. **Security roles come first.** An evaluator sees only the offers they're scoring, and price only where the plan allows. A losing vendor's offer stays private after the award.
2. **Nobody types a total.** What's committed, paid and left is worked out from postings. Without a connection to the finance system, staff enter the postings.
3. **Check the signer's limit** against the contract's new total, not only against the change.
4. **Confirm the money before signing,** or record which exception applies.
5. **Keep every edition.** An approved budget request, solicitation or award is never overwritten.
6. **A protest stops the clock,** and says who can lift that and why. A stop that's missed can undo the award.
7. **Start closeout the day the work is finished,** with a due date for the kind of contract.

## Library changes

*Added December 30, 2026:* everything on this list is written in the library, in format 0.53.0, and not published yet. One part differs: a closeout item is a task there, as the [patterns review](patterns-and-build-order.md) suggests. OMB's grant rules are still a proposal, so the library says so and follows the rules in force.

**Ten rules promise a record that isn't there.** The pattern is the one Positions and Hiring showed: a rule says "each", and one field has to hold them all.

| Domain | Add | Why |
| --- | --- | --- |
| Budget | A review question | Each question is "tied to the line it is about". |
| Budget | A spending plan | Every month compares spending with a plan that no record holds. |
| Budget | A monthly review | The analyst records a reason for each large difference. |
| Acquisition, Contracts | A signing authority | Both check a warrant's limit before a signature. |
| Acquisition | An evaluation factor | Findings point to a factor by name only. |
| Contracts | A closeout item | Closeout works from a checklist. |
| Contracts | A step on a performance issue | "Each stage keeps its dates and its letter." |
| Grants | An award budget line | Each payment is checked against its approved line. |
| Grants | An award goal | Closeout pairs each goal with its result. |
| Grants | An application document | The workspace lists each expected document and whether it arrived. |

**Other changes:**

| Domain | Change | Why |
| --- | --- | --- |
| Grants | Say that OMB proposed new rules in May 2026 | They'd change who decides on an award and how one can be ended. |
| Contracts, Acquisition | Add lines to the contract and the purchase request | An invoice is compared with the contract's prices. |
| Contracts | Add the milestone | The app has it, and payments can depend on one. |
| Budget | Add moving money during the year | It's ordinary work for a state or city, and only an allotment's change is covered. |
| Budget | Widen the OMB decision to any deciding body | A governor or a council plays the same part. |
| Acquisition, Contracts, Grants, Positions | Share the funding confirmation and the eligibility check | Acquisition, Contracts and Positions confirm funds. Acquisition, Contracts and Grants check whether a company is barred. |

## What it does to the patterns

| Pattern | What Financial adds |
| --- | --- |
| Funds confirmed | Settled: one record in Core |
| Request with items | A purchase request, which already works this way |
| Checklist from a standard list | Two more: closeout, and an application's documents |
| Rules held as data | Approval limits, closeout deadlines and protest deadlines |
| Challenge outside the domain | Not a third case for a shared appeal. A protest is filed by a losing vendor against someone else's award, it stops the work, and the agency has to send in its file. |
| **Scoring against criteria** (new) | Acquisition, Grants and Hiring each have reviewers who score against published criteria and explain why. The shape is the same, but nobody needs to see another module's scores. |

## Decisions

Every decision is approved except 11, which is undecided. The columns still go to the maintainer for review before anything is built.

1. **Put Funding Source and Financial Classification in Core,** instead of the Financial foundation. *Approved.* It changes an earlier decision.
2. **Add one Funding Confirmation to Core,** and use it in place of Positions' Funding Check. *Approved.*
3. **Take amounts from the finance system as postings,** and drop Financial Commitment and the typed totals. *Approved.*
4. **Treat orders as contracts,** and drop Purchase Order and its lines. *Approved.*
5. **Put the purchase request in the foundation.** *Approved.*
6. **Add Eligibility Check and Signing Authority to the foundation.** *Approved.*
7. **Keep disallowed costs in each module.** *Approved.*
8. **Build Contract Administration, then Acquisition, Grants and Budget.** *Approved.*
9. **Add security roles before anything else in each module.** *Approved.*
10. **Keep the shared appeal question open until Public services.** *Approved.* Benefit claims and Public records both have appeals, so they're the likeliest third case.
11. **Decide how postings arrive.** *Undecided.* It depends on each agency's finance system. A file import would suit the most agencies, but nobody has tried one here.

## What hasn't been checked

- **No new procurement test.** The library's tests cover its own model, not these tables.
- **State and local rules come from Washington and South Carolina.** Arizona's and Tennessee's protest rules couldn't be read at their source, so they aren't used.
- **The proposed grant rule was read in part:** its summary and the sections on review and termination.
- **Whether the proposed rules are final** was checked in the Federal Register on December 29, 2026. Check again before building Grants or Acquisition.
- **The 18 free text columns** weren't checked for what people would type in them, because no agency uses the modules yet.
