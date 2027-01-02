# Columns: Risk and Insurance

[Backlog](../backlog.md) · [Risk and insurance design](risk-and-insurance.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Core's columns](core-columns.md) · [Fees and Debts columns](fees-and-debts-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** **Waiting for the maintainer's [decisions](#decisions).** Nothing here is built. It covers Core's Agency Loss, which would come in step 9, and all three rounds of the module, which would be step 21. That's 11 tables and 195 columns, with 19 new choices.

## In short

- **The approved design holds.** All 11 tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **Agency Loss comes first.** Step 9 needs it, so it can be approved apart from the rest.
- **Each amount has one writer.** The table says which module fills in each one.
- **What's set aside is hidden,** and so is any total that would give it away.
- **The day the insurer has to be told is worked out,** from the terms on each coverage.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **Hidden** means column security, so only the risk office and the lawyers see it.

## Core: Agency Loss

**Whoever handles the claim owns it.** When no module does, the risk office's team does. Only the owner, the risk office and people they share it with can open it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Loss Number, R | Text, numbered automatically | |
| Agency Loss Kind, R | New choice | Injury To The Public, Damage To Others' Property, Employee Injury, Damage To Our Vehicle, Damage To Our Property, Missing Or Stolen Property, Employment, Contract, Civil Rights, Other |
| Loss Date, R | Date | When it happened, or started |
| Reported Date, R | Date | When the agency first heard. An insurer's deadline can start here. |
| Organization Unit, R | Lookup | Whose budget it touches |
| Safety Incident | Lookup to Core's Safety Incident | Empty for a contract or a firing |
| Handler Account | Lookup to Account | The outside firm, if one handles it |
| Handler Claim Number | Text | Their number |
| Source Module | Text | Worked out |
| Source Record Number | Text | The claim's number there, and never a name |
| Amount Asked | Money | What the other side wants |
| Paid Amount | Money | So far |
| Reserve Amount | Money, hidden | What's set aside for the rest |
| Expected Total | Money, hidden | Worked out. Paid plus set aside. |
| Deductible Amount | Money | What we pay before the insurer does |
| Insurer Account | Lookup to Account | |
| Insurer Claim Number | Text | |
| Insurer Paid Amount | Money | |
| Recovered Amount | Money | From whoever caused it |
| Cost To Us | Money | Worked out. Paid, less what the insurer paid and what came back. |
| Amounts As Of Date | Date | Required with any amount |
| Duplicate Of Loss | Lookup to Agency Loss | Totals leave this row out |
| Agency Loss Status, R | New choice | Open, Closed, Reopened, Duplicate |
| Closed By, P | Lookup to User | |
| Closed Date | Date | |

**Who fills in the amounts:**

| Amounts | Filled in by |
| --- | --- |
| Asked, paid and set aside | The module that handles the claim. Otherwise, the risk office. |
| Deductible, insurer, its number and what it paid | Risk and Insurance, when it's installed. Otherwise, the module that handles the claim. |
| Recovered | The same |

**A loss can't close while anything is set aside.** And when Expected Total is over an amount the agency chooses, the person who entered the loss can't close it.

## First round: policies and claims

Four tables. It needs only Core.

### Insurance Policy

**The risk office owns it.** One row is one policy for one period, so a renewal is a new row.

**Name:** a title, such as "Excess liability, 2027".

| Column | Type | Notes |
| --- | --- | --- |
| Policy Number, R | Text | The insurer's |
| Insurance Policy Kind, R | New choice | Bought Policy, Shared Pool, State Fund |
| Insurer Account, R | Lookup to Account | The pool, when it's a pool |
| Broker Account | Lookup to Account | |
| Start Date, End Date, R | Date | |
| Renews Policy | Lookup to Insurance Policy | |
| Sits Above Policy | Lookup to Insurance Policy | This one pays after that one runs out |
| Premium Amount | Money | |
| Other Charges | Money | Fees and taxes |
| Funding Source | Lookup to Core's Funding Source | |
| How To Tell The Insurer, R | Long text | The address, and what to send |
| Insurer Contact Person, P | Lookup to Contact | |
| Policy Conditions | Long text | What the agency has to do to stay covered |
| What's Left Out | Long text | |
| Renewal Start Date | Date | When to begin work on the next one |
| Renewal Answer | New choice | Not Decided, Renew, Change Insurer, Let It End |
| Renewal Reason | Long text | Required for the last two |
| The approval | Four columns | Before it's bought |
| Document | Lookup to Core's Document | The policy |
| Insurance Policy Status, R | New choice | Being Quoted, Active, Ended, Canceled |
| Canceled Date | Date | |

### Policy Coverage

**The risk office owns it.** One row is one kind of coverage on one policy.

**Name:** parts. The policy and the kind.

| Column | Type | Notes |
| --- | --- | --- |
| Insurance Policy, R | Lookup | |
| Insurance Coverage Kind, R | New choice in Core | General Liability, Auto, Property, Flood, Earthquake, Workers' Compensation, Professional, Employment, Police, Cyber, Crime, Liquor, Equipment, Other |
| Coverage Description | Long text | |
| Covered When, R | New choice | It Happened During The Policy, The Claim Came During The Policy |
| Earliest Loss Date | Date | For the second kind. Anything older isn't covered. |
| Limit Each Event | Money | |
| Limit For The Period | Money | |
| What We Pay First | Money | For each event |
| What We Pay First Percent | Decimal | Some flood and wind coverage uses a share of the value |
| Most We Pay First In A Period | Money | |
| Legal Costs Use Up The Limit, R | Yes or no | |
| Tell Insurer Within Days, R | Whole number | From the day the agency heard |
| Tell Insurer At Percent, R | Decimal | The share of What We Pay First that means they have to know |
| Always Tell For | New choice, several allowed | Death, Serious Injury, Lawsuit, Police Action, Any Claim |
| Used Amount | Money | Worked out from what the insurer paid |
| Amount Left | Money | Worked out. Empty when there's no limit for the period. |

### Insurance Claim

**The person in the risk office working on it owns it.** One row is one claim on one coverage for one event. When two layers have to be told, that's two rows.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Insurance Claim Number, R | Text, numbered automatically | Ours |
| Policy Coverage, R | Lookup | |
| Safety Incident | Lookup to Core's Safety Incident | |
| Event Date, R | Date | |
| Event Description, R | Long text | No names or medical details |
| Tell Insurer By Date, R | Date | Worked out from the coverage |
| Told Insurer Date Time | Date and time | |
| Told How | Core's Method Of Contact | |
| Late Reason | Long text | Required when it's told late |
| Insurer Confirmed Date | Date | When they said they got it |
| Insurer Claim Number | Text | |
| Adjuster Person, P | Lookup to Contact | |
| Insurer Decision, R | New choice | Waiting, Accepted, Accepted With Conditions, Accepted In Part, Refused |
| Insurer Decision Date | Date | |
| Insurer Decision Reason | Long text | |
| We Disagree | Yes or no | |
| Disagreement Notes | Long text | |
| Proof Due Date, Proof Sent Date | Date | Some policies want a signed statement of the loss |
| Sue By Date | Date | The last day to take the insurer to court |
| Deductible Amount | Money | For the whole event |
| Expected Amount | Money | |
| Insurer Paid Amount | Money | Worked out from its losses |
| Document | Lookup to Core's Document | The notice that was sent |
| Insurance Claim Status, R | New choice | To Be Told, Told, Open, Closed, Not Needed |
| Closed Date | Date | |

**A flow makes the row** when a loss reaches the point where the insurer has to know. So a late one shows before anybody has done anything.

### Insurance Claim Loss

**The risk office owns it.** One row is one loss on one claim.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Insurance Claim, R | Lookup | |
| Agency Loss, R | Lookup to Core's Agency Loss | |
| Deductible Share | Money | The part of the deductible that falls on this loss |
| Insurer Paid Amount | Money | So far |
| Last Paid Date | Date | |

### Loss Valuation

**The risk office's team owns it.** A flow saves one for every open loss on the last day of the fiscal year, for every loss that closed during it, and whenever someone asks. **Nobody can change one.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Agency Loss, R | Lookup to Core's Agency Loss | |
| Valuation Date, R | Date | |
| Valuation Reason, R | New choice | Year End, Someone Asked, Brought In From Outside |
| Fiscal Period | Lookup to Core's Fiscal Period | |
| Organization Unit Name, R | Text | Copied, because offices change |
| Agency Loss Kind, R | The choice above | Copied |
| Paid Amount, R | Money | |
| Reserve Amount | Money, hidden | |
| Expected Total | Money, hidden | |
| Insurer Paid Amount, Recovered Amount | Money | |
| Agency Loss Status, R | The choice above | On that date |

## Second round: property, and money to get back

Three tables. It needs Fees and Debts.

### Insured Item

**The risk office owns it.** One row is one building, vehicle or thing. What's inside a building is its own row.

**Name:** a title, such as "North library" or "North library, contents".

| Column | Type | Notes |
| --- | --- | --- |
| Insured Item Kind, R | New choice | Building, Contents, Other Structure, Vehicle, Equipment, Art Or Collection, Other |
| Organization Unit, R | Lookup | |
| Location | Lookup to Core's Location | A building needs one |
| Asset Number | Text | Typed, from the asset system |
| Replacement Value | Money | Without the land. Required once it's on a policy. |
| Value Basis | New choice | Appraisal, Raised By An Index, What It Cost, An Estimate |
| Value Date | Date | |
| Next Value Date | Date | |
| Year Built | Whole number | |
| Floor Area | Whole number | |
| Construction Kind | New choice | Wood, Masonry, Steel, Concrete, Mixed, Other |
| Has Sprinklers | Yes or no | |
| In Flood Area | Core's Yes No Not Checked | |
| Must Be Insured, R | Yes or no | Someone was promised it would be |
| Required By Account | Lookup to Account | Such as FEMA or a lender |
| Required Reference | Text | The grant, project or loan number |
| Required Coverage Kinds | Insurance Coverage Kind, several allowed | |
| Required Amount | Money | |
| Required Until Date | Date | Empty when it lasts as long as the building |
| Not Insured Reason | Long text | Required when it's in use and on no policy |
| Start Date, End Date | Date | |
| Last Checked Date | Date | When the office confirmed it's still right |
| Insured Item Status, R | New choice | In Use, Not In Use, Gone |

**Two promises on one building don't fit.** The stricter one goes here and the other in a note. That's rare enough to start with.

### Policy Item

**The risk office owns it.** One row is one item on one policy.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Insurance Policy, R | Lookup | |
| Insured Item, R | Lookup | |
| Reported Value, R | Money | What the insurer was told. Copied, and locked once the policy is active. |
| Insurer Item Number | Text | |
| Added Date, R | Date | |
| Removed Date | Date | |

### Loss Recovery

**The person working on it owns it.** One row is one effort to get money from one party.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Recovery Number, R | Text, numbered automatically | |
| Agency Loss, R | Lookup to Core's Agency Loss | |
| Responsible Person, Responsible Account, P | Lookups | |
| Other Insurer Account | Lookup to Account | |
| Other Insurer Claim Number | Text | |
| Why They Owe, R | Long text | |
| Amount Asked | Money | |
| Demand Sent Date | Date | |
| Reply Due Date | Date | |
| Last Contact Date | Date | |
| Next Follow Up Date | Date | |
| Sue By Date | Date | |
| Sent To Lawyers Date | Date | |
| Agreed Amount | Money | |
| Agreed Date | Date | |
| Less Than Asked Reason | Long text | Required when it's less |
| Debt | Lookup to Debt, in Fees and Debts | Made once they agree, or a court orders it |
| Received Amount | Money | Worked out from the debt |
| The approval | Four columns | To take less, or to give up |
| Loss Recovery Status, R | New choice | Looking Into It, Demand Sent, Talking, With The Lawyers, Agreed, Closed |
| Loss Recovery Result | New choice | Paid, Partly Paid, Not Their Fault, Couldn't Find Them, Too Small To Chase, Ran Out Of Time |

**It can't close without a result.** "Ran Out Of Time" counts on a report of its own.

## Third round: other people's insurance

Two tables.

### Coverage Requirement

**The agency owns it, and everyone reads it.** A new limit is a new row with new dates.

**Name:** a title, such as "Food stand, general liability".

| Column | Type | Notes |
| --- | --- | --- |
| Requirement Group, R | Text | Groups the rows for one kind of work, such as "Food stand" |
| Insurance Coverage Kind, R | Choice in Core | |
| Smallest Limit Each Event | Money | |
| Smallest Limit For The Period | Money | |
| Must Name The Agency, R | Yes or no | As someone the policy also covers |
| Must Give Up Claims On Us, R | Yes or no | Their insurer can't come after the agency |
| Proof Due Days Before | Whole number | Before the work or the event starts |
| Legal Authority | Lookup | |
| Effective Start Date, R; Effective End Date | Date | |

### Insurance Check

**The person checking owns it, and a team does until someone takes it.** One row is one required coverage, from one party, for one thing.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Check Number, R | Text, numbered automatically | |
| Coverage Requirement, R | Lookup | |
| Covered Person, Covered Account, P | Lookups | |
| Organization Unit, R | Lookup | The office that holds the permit, lease or contract |
| What It's For, R | Text | |
| Source Module | Text | |
| Source Record Number | Text | The permit's or contract's number |
| Needed By Date, R | Date | |
| Needed Until Date | Date | When the work ends |
| Financial Assurance | Lookup to Core's Financial Assurance | The proof |
| Insurance Check Result, R | New choice | Waiting, Good, Not Good Enough, Waived, Ran Out |
| What's Wrong | Long text | Required for Not Good Enough. They'll read it. |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Waiver Reason | Long text | |
| The approval | Four columns | For a waiver. Never the person who checked. |
| Last Reminded Date | Date | |

**"Good" needs a proof that lasts** until Needed Until Date. Otherwise it goes back to Waiting when the proof ends.

## Links and columns these add

| Table | Gains | Drops |
| --- | --- | --- |
| Agency Loss, in Core | From this module: Insurance Answer (Not Checked, Covered, Less Than We Pay First, Not Covered), Insurance Answer Reason, Insurance Answered By, Insurance Answered Date | |
| [Financial Assurance](core-columns.md#financial-assurance), in Core | Insurance Coverage Kind, Names The Agency, Checked By, Checked Date | |
| [Vehicle Accident](facilities-and-fleet-columns.md#vehicle-accident) | Agency Loss | Our Claim Number, Deductible, Amount Recovered |
| [Asset Loss Report](property-columns.md#asset-loss-report) | Agency Loss | Insurance Claim Number |
| [Legal Claim](correspondence-and-legal-columns.md#legal-claim) | Agency Loss, hidden | |
| [Injury Claim](workplace-safety-columns.md#injury-claim) | Agency Loss, hidden. Reserve Amount, hidden. | |
| [Damage Item](emergency-and-recovery-columns.md#damage-item) | Agency Loss | |

**What each flow sends:** a legal claim sends the amount asked and set aside, and what the agency paid on its settlement. An injury claim sends its three costs added together, and never which was which. A crash sends the repair's cost.

## Tested against real cases

| What happened, or what was asked | This design |
| --- | --- |
| **[Prince George's County](https://caselaw.findlaw.com/court/md-court-of-appeals/1194608.html):** the pool heard after the verdict | Yes. A $50 million demand passes the share on the excess coverage the day it's typed in, and a claim on the pool appears with a date. |
| **[FEMA's rule](https://www.law.cornell.edu/cfr/text/44/206.253):** keep the insurance for the life of the repair | Yes. Required Until Date was added by this test. |
| **[North Carolina](https://www.auditor.nc.gov/documents/reports/performance/per-2011-7280-0/open):** missing values, worked out in different ways | Yes. Each has a date and a basis. |
| Buildings on one list and not the other | Partly. Core's locations are compared. Typed asset numbers need a report. |
| **[Las Vegas](https://files.lasvegasnevada.gov/city-audits/2020-2021-Citywide-Audit-Management-Controls-Over-Insurance-Cert.pdf):** no record that anyone checked, no dates, no amounts, and certificates nobody could match to an office | Yes. What It's For was added by this test. |
| **[Washington's yearly note](https://sao.wa.gov/bars-annual-filing/bars-gaap-manual/reporting/notes-financial-statements/note-x-risk-management):** what was owed at the start, new claims, changes, payments, and what's left | Yes, by comparing two year ends. Valuing losses that closed during the year was added by this test. |
| Settlements above coverage in the last three years | Mostly. Paid is compared with the limit. Someone has to look at layers. |
| **[Port of Corpus Christi](https://media.governmentnavigator.com/media/bid/1700516644_11-20-2023_23-505A.pdf):** how much of a limit is used, a duplicate warning, rules by kind of work | Yes |
| **[East Bay](https://media.governmentnavigator.com/media/bid/1750187742_6_17_2025-Risk_Management_Information_System_%28RMIS%29_Replacement_Project.pdf):** contact history and reminders on money to get back | Yes. Next Follow Up Date was added by this test. Each call is on the timeline. |
| **[San Antonio](https://www.sa.gov/files/assets/main/v/1/oca/documents/audit-reports/au18-016.pdf):** watch the total paid on each claim | Partly. The total shows. Each payment is in the finance system. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Agency Loss also holds the insurer, its number and the deductible | Fleet and Asset Management give those up, and they'd have nowhere to put them without this module |
| Injury Claim gains a hidden Reserve Amount | The outside firm reports it, and a loss without it looks too cheap |
| The kinds of coverage are a choice in Core | Financial Assurance uses them too |
| Each loss gets an insurance answer, with who gave it | The design asked for the rule, and this is where it's kept |

## Library changes

The domain isn't in the library yet. Its [outline](risk-and-insurance.md#what-the-library-should-cover) gains three things:

| Process | Add |
| --- | --- |
| Tell the insurer | Every layer that has to know, not only the first |
| Buy and renew | Whether it covers what happened in the period, or claims that arrive in it |
| Close the year | Losses that closed during the year, too |

## Decisions

These wait for the maintainer.

1. **Add Agency Loss to Core** with these columns, in step 9. I recommend it, and it's the one to settle first.
2. **Make the changes to the [five approved designs](#links-and-columns-these-add) and Financial Assurance.** I recommend it.
3. **Build the first round** with these columns. I recommend it.
4. **Build the second round.** I recommend it.
5. **Build the third round.** I recommend it.
6. **Add a hidden Reserve Amount to Injury Claim.** I recommend it. The other choice is to leave it with the outside firm, and accept totals that are too low.
7. **Put Insurance Coverage Kind in Core, and add the other new choices.** I recommend it.

## What hasn't been checked

- **Nothing was tried in Dataverse,** including whether a flow can save thousands of valuations in one night.
- **The terms on a real policy.** The coverage columns come from what agencies asked for and one court case. An insurance broker should read this page.
- **Whether a share of what the agency pays first is the right test** for every policy. Some name their own.
- **How often one building has two promises to insure it.**
- **Forms, views, roles and flows.** Those come with the build.
