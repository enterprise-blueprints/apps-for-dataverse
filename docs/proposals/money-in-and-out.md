# Design: Grants received, Interagency agreements and Disaster recovery

[Backlog](../backlog.md) · [The remaining domains](remaining-domains.md) · [Financial](financial.md) · [Time and travel](time-and-travel.md) · [Public services](public-services.md) · [Emergency management](emergency-management.md) · [Shared patterns and build order](patterns-and-build-order.md) · [List of domains](../domain-list.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day.** Nothing here is built. This is the second of the four groups in [the remaining domains](remaining-domains.md#what-to-design-next). It also settles how the modules ask for money to be paid out, and checks victim compensation against that.

*Added January 1, 2027:* the [columns for Grants Received, Interagency Agreements and disaster help](money-in-and-out-columns.md) are written and wait for review.

## In short

- **Core gets one record for money going out, the Disbursement.** Five approved designs each made their own. One record means one connection to the finance system.
- **An award the agency receives needs more than a fund.** Award Received and Reimbursement Claim go in the Financial foundation, because giving grants, receiving them and disaster recovery all need them.
- **Core's Agreement does most of the work for agreements between agencies.** It needs a few columns and types. The Interagency Agreements module adds only two tables.
- **Disaster assistance is two jobs.** Rebuilding the agency's own property is a new module, Disaster Recovery. Helping people and families is a benefit program, so it goes in Public Benefits.
- **A household stays in Public Benefits.** Nothing here needs to share it.

## Core: money going out

**Disbursement** is one amount to pay one person or business.

| Column | What it holds |
| --- | --- |
| Paid To | The person or business that gets the money |
| On Behalf Of | The person it's for, when that's someone else |
| Amount, Reason | How much, and what for |
| Funding Source, Classification | Which fund, and which kind of spending. A payment from two funds gets two rows, as with a [funding confirmation](financial.md#core-three-records). |
| Due Date | When it has to be paid |
| Approval Status, Approved By, Approval Date | Who agreed to pay |
| Payment Status | Ready, sent to finance, paid, returned or canceled |
| Finance Reference, Paid Date | What the finance system said back |
| Replaces | The returned payment this one takes the place of |

**It passes the test for sharing.** These approved designs need the same fields:

| Design | What asks for the money | What changes |
| --- | --- | --- |
| Contract Administration | Invoice | Keeps the invoice. The payment is a disbursement. |
| Grants | Payment Request | Keeps the request, and the check against the budget line |
| Legal Matters | Settlement | Keeps the approval and the release. The payment waits for both. |
| Travel and Expenses | Expense Report | Loses its payment date, method and reference |
| Public Benefits | Award | Benefit Payment goes away. Disbursement replaces it. |

**What's gained is one way out.** The finance system gets one file of payments that are ready, and sends back one file of what happened. It also becomes possible to list everything paid to one person or company, and to spot the same bill paid twice.

**It isn't a Financial Posting.** A posting is what the finance system says was spent, and budgets add those up. A posting can point to the disbursement behind it, so nothing gets counted twice.

**It never holds a bank account number.** Those stay in the finance system, with the payee's number there.

**It works for victims too.** A state program pays for [medical care, lost wages and funerals](https://www.law.cornell.edu/uscode/text/34/20102), and the money may go to a hospital or a funeral home. That's why the record has both Paid To and On Behalf Of. Court restitution fits as well: the court collects it with [Fees and Debts](time-and-travel.md#what-changes-in-fees-and-debts), then pays the victim with a disbursement.

## Grants received

### What the rules say

- **Know every award.** The agency has to [identify each federal award](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-302.xml) it received and spent, and compare spending with the budget for each.
- **List them once a year.** The audit needs [a schedule of everything spent](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-510.xml) from federal awards.
- **Report on time.** [Performance reports](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-329.xml) come at least once a year. The last one is due 120 days after the award ends, or 90 for money passed down from another recipient.
- **Ask to be paid back.** When the funder reimburses costs, it has [30 days to pay](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-305.xml) after a proper request.
- **Count the agency's own share once.** The same money or donated work [can't count toward two awards](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-306.xml).
- **Pass the details on.** Anyone the agency funds has to be told [the federal award number and dates](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-332.xml).

### What goes wrong

- **An award gets left off the list.** [Ramsey County, Minnesota](https://www.oversight.gov/sites/default/files/documents/reports/2026-07/26-068.pdf) left $636,179 of federal spending out of its fiscal 2024 schedule. It also didn't tell the funder about overlapping money for the same equipment.
- **Costs get charged twice.** [Prince William County, Virginia](https://www.pwcva.gov/assets/2026-12/PWC%2012152026%20FINAL%20Grants%20Management.pdf) posted the same payroll to a grant twice, on two occasions. One wasn't fixed for four months.
- **Nobody reviews an award before accepting it.** In Palo Alto, California, project managers hadn't filled in the checklist for 11 of 15 grants, according to [a news report on the city's audit](https://www.paloaltoonline.com/news/2025/02/03/audit-palo-alto-falls-short-on-tracking-grants/).

### Two tables in the Financial foundation

| Table | What it holds |
| --- | --- |
| Award Received | One grant or other award to the agency: who gave it, its number, the federal program number, any organization it passed through, the amount, the dates, the agency's share, and the fund it's spent from |
| Reimbursement Claim | One request for that money: the period, the costs, when it was sent, how much came back and when |

**Why not only a Funding Source?** The [Financial design](financial.md#core-three-records) said a grant the agency receives is one. It still is, for spending. But a fund has no award number, no end date for reports and no share to match. So the award points to its fund, and everyone else keeps pointing to the fund.

**Why the foundation?** Three modules need them. Grants Received manages the award. Grants points a new award to the federal one it came from. Disaster Recovery claims costs against one.

### The Grants Received module

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Award Requirement | One thing the funder expects: what, how often, the proof, and who's responsible |
| 1 | Approved Cost Line | One line of the approved budget, and what's been spent on it |
| 2 | Funding Application | A grant the agency might apply for: the due date, the share it would have to pay, who agreed to apply, and the result |
| 2 | Match Contribution | Money or donated work counted toward the agency's share, with its value and proof |
| 2 | Award Amendment | A new end date, moved money or a changed scope, and who approved it |

**Reports are Action Items** with a due date and an owner, as [already decided](remaining-domains.md#what-id-leave-alone). A requirement opens the next one.

**Spending isn't typed in.** Hours come from Core's Time Entry, and other costs from postings. That way the same payroll can't be entered twice by hand.

**The yearly schedule is a report,** built from awards and postings. It should also list funds that look federal and have no award.

## Interagency agreements

### What the rules say

- **Federal agencies** can order from each other [when the money is there](https://www.law.cornell.edu/uscode/text/31/1535) and it's in the government's interest. Money the other agency didn't commit in time has to be released. All of them have to move these orders to [Treasury's G-Invoicing](https://www.gpo.gov/docs/default-source/g-invoicing/gpo-g-invoicing-faqs-june-2026.pdf), which splits them into general terms and orders.
- **Washington's local governments** have to state [the purpose, the length, the money and how it ends](https://app.leg.wa.gov/RCW/default.aspx?cite=39.34.030). They also have to [file the agreement or list it online](https://app.leg.wa.gov/RCW/default.aspx?cite=39.34.040) before it takes effect.

### What goes wrong

- **Nobody has a list.** An audit of Austin, Texas found only six of 25 agreements in the city's systems, [as reported in 2021](https://austinmonitor.com/stories/2021/08/city-not-tracking-its-interlocal-agreements/). An audit of the federal [Railroad Retirement Board](https://rrb.gov/sites/default/files/2025-04/Audit%20Report%20%2025-04.pdf) found no catalog either.
- **They aren't signed.** Of 96 agreements tested at the board, 20 were missing a signature.
- **Bills get paid unchecked.** For 81 of those 96, the files didn't show well enough that the office responsible had checked the bill against the work.

### What changes in Core's Agreement

| Change | What it does |
| --- | --- |
| **Who Pays:** we do, they do, or nobody | Tells a paid agreement from a promise to cooperate |
| **Responsible Person,** a user, and **Next Review** | Someone owns it, and it comes up before it ends |
| **Our Signature Date, Their Signature Date** | An agreement can't be active without both |
| **Legal Authority** | The law that allows it, from Core's list |
| **Public Link** | Where it's filed or posted |
| **New types:** Interagency Agreement, Order, Amendment, Mutual Aid, Data Sharing | An order or an amendment is an agreement with a parent, the way an order points to its [contract](financial.md#the-financial-foundation) |

**Every module that uses an agreement gets these,** including mutual aid in Emergency Management and system connections in System Authorization. The result is one list of agreements, which is what Austin and the board were missing.

### The Interagency Agreements module

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Agreement Funding | Money set aside for one agreement: the fund, the amount, when it runs out, and what has to be given back |
| 1 | Agreement Bill | One bill, in either direction: the period, the amount, and who confirmed the work was done |

**A bill the agency pays becomes a disbursement. A bill it sends becomes a debt** in Fees and Debts, owed by the other agency. So the module needs Core and that feature, and no foundation.

**It doesn't replace G-Invoicing.** A federal agency would keep its number from there on the agreement and the order.

## Disaster recovery

### Two jobs

| Job | Who it helps | Where it goes |
| --- | --- | --- |
| Rebuild roads, buildings and equipment, and get paid back | The agency itself | A new module, Disaster Recovery |
| Give people money after a disaster | People and families | Public Benefits |

The people, the rules and the privacy are different. The two jobs share the [Emergency](emergency-management.md#core-one-new-table) in Core, so costs still add up by disaster.

### Rebuilding: what the rules say

- **Ask fast.** A local government has [30 days to ask, and 60 days to report its damage](https://www.govinfo.gov/content/pkg/CFR-2025-title44-vol1/xml/CFR-2025-title44-vol1-sec206-202.xml) after its first real meeting with FEMA.
- **One worksheet for each project,** with its scope and an estimate.
- **Finish on time.** Debris and emergency work get [six months, and permanent work gets 18](https://www.govinfo.gov/content/pkg/CFR-2025-title44-vol1/xml/CFR-2025-title44-vol1-sec206-204.xml). Each can be extended. If the agency doesn't finish by the last approved date, that project may get nothing.
- **Large projects account for every cost.** Small ones are [paid on the estimate](https://www.govinfo.gov/content/pkg/CFR-2025-title44-vol1/xml/CFR-2025-title44-vol1-sec206-205.xml).

**What goes wrong:** after Hurricane Irma, [the Polk County, Florida school board](https://www.oversight.gov/sites/default/files/oig-reports/OIG-20-50-Jul20.pdf) couldn't support $46,168 in spoiled food and vaccines it had claimed. It also used wrong hourly rates for its own staff, and had nothing to back up its insurance estimate.

### The Disaster Recovery module

It goes in `safety/`, next to Emergency Management, and needs the Financial foundation. *Added December 31, 2026:* its [columns](emergency-and-recovery-columns.md#disaster-recovery-first-round) are approved.

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Damage Item | One damaged thing: where, what happened, photos, a first estimate, and when it was reported |
| 1 | Recovery Project | One worksheet: its scope, category, estimate, size, the share that's paid, the deadline and its status |
| 1 | Recovery Cost | One cost: the agency's own labor or equipment, supplies, a contractor, mutual aid or donated work, with the proof |
| 1 | Insurance Recovery | One policy's payment for one loss: expected, received, and applied to which project |
| 2 | Project Change | A new scope, a cost overrun or more time, with the reason and the answer. *Changed December 30, 2026:* an approved one adds an [Initiative Estimate](projects-and-benefits.md#core-one-table-for-estimates) in Core. |

**Rules to build in:**

1. **A cost without proof can't go on a claim.**
2. **Labor comes from Time Entry,** at the rate payroll gave.
3. **Take insurance off first.** A project can't close while an expected payment is still open.
4. **Warn before a deadline.** The number of days and months are data.

**A project is its own table here.** It points to Core's Organization Initiative, [as a capital project does](places-and-public-comment.md#a-project-cores-organization-initiative), so costs for both add up.

### Helping people: two more tables in Public Benefits

FEMA's aid to a family depends on [what insurance paid or refused](https://www.govinfo.gov/content/pkg/CFR-2025-title44-vol1/xml/CFR-2025-title44-vol1-sec206-113.xml). Someone paid twice for the same loss [has to give the money back](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap68-subchapIII-sec5155.htm). They have [60 days to appeal](https://www.govinfo.gov/content/pkg/CFR-2025-title44-vol1/xml/CFR-2025-title44-vol1-sec206-115.xml).

| Table | What it holds |
| --- | --- |
| Loss Item | One thing lost or damaged, or one bill, and its value |
| Other Help | What insurance, a charity or another agency paid or might pay for that loss |

The rest is there already: the application, the household, the proof, the decision, Core's Decision Appeal, and a debt for money that has to come back.

**Victim compensation looks like the same work.** A person applies, lists losses, says what insurance paid, and gets a decision. So it could be a program in Public Benefits, too. The [last group](remaining-domains.md#what-to-design-next) checks its services side.

## Tested against what agencies ask for

| Who asked | What they want | This design |
| --- | --- | --- |
| [Hill County, Texas, 2025](https://newtools.cira.state.tx.us/upload/page/7607/docs/2025/HC%20RFP%20Disaster%20Mgmt%20Svcs.pdf) | A list of damaged structures, scopes and estimates, insurance tracked to avoid double payment, and money asked for against money received | Meets it |
| Hill County, Texas | Help filing appeals with FEMA | Doesn't meet it. An appeal the agency files has no record yet. |
| [Buncombe County, North Carolina](https://buncombecounty.org/common/purchasing/Recovery%20Contractor%20RFP.pdf) | Track the county's own labor, equipment, supplies, donated services, mutual aid and contractors | Meets it. Each is a kind of recovery cost. |
| [Cambridge, Massachusetts, 2023](https://www.bidnetdirect.com/massachusetts/solicitations/closed-bids/statewide/Federal-Grants-Management-Software/42946038303) | A place for the groups it funds to sign in, with flexible forms and workflows | Not here. That's the Grants module and a portal. |

**This test is thin.** Hill and Buncombe wanted consultants, not software. I found no request for software to manage agreements between agencies.

## What it changes

| Where | Change |
| --- | --- |
| Step 5, Financial foundation | Goes from eight first-round tables to 10. Core gets Disbursement first. |
| Step 5, after Grants | Adds Grants Received, then Interagency Agreements |
| Step 7, Travel and Expenses | Uses Disbursement |
| Step 8, Public Benefits | Loses Benefit Payment, and gains Loss Item and Other Help when a disaster program needs them |
| Step 9, Legal Matters | Uses Disbursement for settlements |
| Step 11, Emergency Management | Adds Disaster Recovery after its first round |
| The library | One record for money going out, shared by Contracts, Grants and Benefit claims. Three new domains. Losses and other help in Benefit claims. |

**What the public would need online:** apply for disaster help, list losses and other help, see the decision and the payment, and appeal. A company would want to see whether its invoice was paid.

## Decisions

The maintainer agreed to all 11 as recommended on December 30, 2026.

1. **Add Disbursement to Core,** and use it in all five designs. *Approved.*
2. **Never store bank account numbers.** *Approved.*
3. **Put Award Received and Reimbursement Claim in the Financial foundation.** *Approved.*
4. **Add a Grants Received module** of five tables, in two rounds. *Approved.*
5. **Take grant spending from hours and postings,** and don't let anyone type it. *Approved.*
6. **Add the columns and types to Core's Agreement.** Orders and amendments are agreements with a parent. *Approved.*
7. **Add an Interagency Agreements module** of two tables. *Approved.*
8. **Split disaster assistance in two:** a Disaster Recovery module of five tables, and aid to people in Public Benefits. *Approved.*
9. **Add Loss Item and Other Help to Public Benefits.** *Approved.*
10. **Keep the household in Public Benefits.** *Approved.*
11. **Send payments out as one file and take the results back as another.** How that works with a real finance system stays open until someone tries it. *Approved.*

## What hasn't been checked

- **The columns.** They come for review before anything is built.
- **A state's side of disaster money.** A state passes FEMA's money to its cities and counties. The Grants module might do that, but I haven't tested it.
- **FEMA's current guide.** I read the regulations. The details are in a program guide that FEMA updates more often.
- **HUD's disaster grants,** which have rules of their own.
- **Who can see what.** A family's losses are private, and so are settlement payments. A list of everything paid to one person needs care before anyone gets it.
- **Two findings come from news reports,** in Austin and Palo Alto. I didn't read those audits themselves.
