# Design: Rulemaking, Planning and zoning, Real property and Capital projects

[Backlog](../backlog.md) · [The remaining domains](remaining-domains.md) · [Regulatory](regulatory.md) · [Boards](boards-and-commissions.md) · [Financial](financial.md) · [Money in and out](money-in-and-out.md) · [Agency property](agency-property.md) · [Facilities maintenance and Fleet](facilities-maintenance-and-fleet.md) · [Shared patterns and build order](patterns-and-build-order.md) · [List of domains](../domain-list.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day.** Nothing here is built. This is the third of the four groups in [the remaining domains](remaining-domains.md#what-to-design-next). It also settles where a site lives, where public comments live, and what stands for a project.

*Added December 31, 2026:* the [columns for Notice and Comment, Rulemaking, and Planning and Zoning](notice-rulemaking-zoning-columns.md) are written and wait for review.

## In short

- **Sites move to Core,** with who owns or runs them. Modules in four areas need them.
- **Public notices and comments become a small shared feature.** This changes a decision approved earlier today, which put them in the Regulatory foundation. An agency that only pays benefits makes rules, too, and shouldn't have to install tables for inspections and violations.
- **Zoning is mostly Regulatory work.** The foundation already has the application, the approval and its conditions, so the module adds only five tables.
- **A project is Core's Organization Initiative.** Capital Projects and Disaster Recovery each keep their own details and point to it.
- **Bonds and insurance get one table in Core.** Four domains now need the same fields.

## Shared records

### Sites: move to Core

*Changed December 30, 2026:* its name is now [Subject Site](core-review.md#three-names-clash), because Power Pages has a table called Site.

**Site** is one place that isn't necessarily the agency's: its address, parcel number, map point, use, and the larger parcel it came from. **Site Party** says who owns, runs or works on it, and from when to when.

| Who needs it | What for |
| --- | --- |
| Licensing, Permits, Inspections | Already approved, as Regulated Site |
| Planning and zoning | The land a case is about |
| Real property | The parcel under a building, or one the agency wants to buy |
| Disaster aid, in Public Benefits | The damaged home |

**There are three kinds of place,** and each answers a different question:

| Record | The question |
| --- | --- |
| Core's Location | Where are our people and things? |
| Core's Site | Which place outside the agency is this about? |
| Real Property, below | What land and buildings do we own or lease? |

**A pothole isn't a site.** New York City's [311 requests](https://data.cityofnewyork.us/api/views/erm2-nwe9.json) can be at an address, an intersection, a park or a highway ramp. A request keeps its own address and map point, and points to a site only when there is one.

### Public notice and comments: a shared feature

| Table | What it holds |
| --- | --- |
| Public Notice | What's proposed, in plain words, when comments open and close, the hearing, and where to read the documents |
| Notice Delivery | One way of telling people: a newspaper ad, a mailing, a sign or a web page. It has the first and last day it can run, the day it ran, and the proof. |
| Public Comment | One comment, written or spoken: who sent it, when, and whether it came in time |
| Comment Topic | One point that several comments make, and the agency's answer. One comment can raise several. |

**Why is delivery its own table?** In 2023, Prince William County, Virginia booked a newspaper ad for a hearing on a data center project. The newspaper asked the clerk to confirm it by 3:00 the next day. Nobody did, so the ad didn't run, and the hearing went ahead anyway. A [state appeals court](https://www.vacourts.gov/opinions/opncavwp/1592254.pdf) later held that the rezonings were void from the start, and [the county has changed its zoning maps back](https://www.pwcva.gov/department/planning-office/pw-digital-gateway).

**Why a topic?** Washington agencies have to [answer comments by subject](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.325). A thousand copies of one letter need one answer.

**Why a feature?** Permits, zoning, rulemaking and environmental review all need it. Budgets and strategic plans may want comments as well. In the Regulatory foundation, each of those would bring 15 other tables along. What's gained by sharing is one list of everything that's open for comment.

### Bonds and insurance: one table in Core

**Financial Assurance** is one bond, insurance policy, letter of credit or deposit: the kind, the amount, who issued it, its number, who it covers, and when it ends.

Licensing already had this table. Permits needs it for unfinished sidewalks, Capital Projects for contractors, and Real Property for tenants. [Earlier today](remaining-domains.md#decisions) the advice was to keep it in each module and look again here. Now four domains need the same fields, and one reminder can cover everything about to lapse.

**Bail isn't one of these.** It has its own rules, so it stays with the courts.

### A project: Core's Organization Initiative

It has a budget, dates, a manager and a parent already. So it's the shared project, and each module adds its own details:

| Module | Its own record |
| --- | --- |
| Capital Projects | Capital Project, below |
| Disaster Recovery | [Recovery Project](money-in-and-out.md#the-disaster-recovery-module), which is a claim for money. The rebuilding can be a capital project. |
| Project Tracking | Project, for software and office work |

**A permit applicant's project isn't one of these.** It belongs to the applicant, so Permit Project stays as it is.

## Rulemaking

### What the rules say, and what goes wrong

- **Washington** needs [20 days' notice](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.320) before the hearing. A proposal that isn't adopted [within 180 days](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.335) counts as withdrawn. The agency keeps [an official file](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.370) with every notice, comment and study.
- **Federal agencies** [publish a notice, take comments and explain the final rule](https://www.law.cornell.edu/uscode/text/5/553).
- **Rules never get written.** [Vermont's auditor](https://vermontbiz.com/node/227368) looked at laws passed from 2018 to 2022. Agencies typically missed the deadlines, and some never proposed the rule at all. A rule for dangerous dams was among the late ones.
- **Old rules don't get reviewed on time.** In [Arizona](https://azauditor.gov/sites/default/files/2024-09/24-107_Report_1.pdf), a state council didn't properly send the 90-day reminder for five of 30 reviews checked.

### The module

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Rule Project | One rule to make, change or repeal: the law that calls for it, whether it's required, the deadline, the stage, and the last day to adopt it |
| 1 | Rule Text | One version of the wording, what changed since the last one, and why |
| 2 | Rule Petition | Someone asking for a rule, the answer, and when it was due |
| 2 | Rule Impact Study | What the rule would cost, and for whom |
| 2 | Existing Rule Review | One regular look at a rule in force: when it's due, and whether to keep it |

**Open a project the day a law passes,** even if nobody has started. That's the list Vermont didn't have.

**An adopted rule goes in Core's Legal Authority,** the one list of rules, the same way [a directive does](policy-and-directives.md). Reviews by lawyers and budget staff are Core's Review Request. The official file is a report, built from the project's records.

## Planning and zoning

### What goes wrong

- **Nobody checks the conditions.** In [Nashville](https://filetransfer.nashville.gov/Portals/0/SiteContent/InternalAudit/docs/FY2019/20190612_Development_Conditions_Audit_Report.pdf), the council's conditions weren't always in the system inspectors use. Some didn't say who had to pay for the work.
- **Permits run out unnoticed.** [Norfolk, Virginia](https://www.norfolk.gov/DocumentCenter/View/98848/Conditional-Use-Permit-Audit) had no formal way to track expired conditional use permits. For eight of 15 applications checked, auditors found no evidence that the fee was collected.
- **Notice goes wrong,** as in Prince William County.

### The Regulatory foundation does most of it

| Need | What covers it |
| --- | --- |
| The application, its due date and its pauses | Regulatory Application, Application Pause |
| The approval, and when it runs out | Authorization |
| Conditions | Authorization Condition |
| Notice, comments | The new shared feature |
| The board's or council's vote | Core's [Formal Decision and Public Body](boards-and-commissions.md#core-one-new-table-and-a-wider-one) |
| Fees, appeals | Fees and Debts, Core's Decision Appeal |

**Authorization Condition needs four more columns:** the site, what sets it off, who pays, and who confirms it. The site matters because a condition [can stay with the land](https://www.loudoun.gov/DocumentCenter/View/131284) when it's sold. Then an inspector sees every open condition on the place in front of them.

### The module

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Zone | One zone and the rules for it |
| 1 | Site Zoning | Which zone a site is in, from when to when, and the ordinance behind it |
| 1 | Staff Report | The staff's advice on one case, its version, and when it was published |
| 1 | Approval Finding | One test the law sets, and why the case meets it or doesn't |
| 2 | Older Use | A use that was legal before the rules changed, and what would end it |

**Rules to build in:**

1. **A hearing can't go ahead** until every required notice delivery has its date and proof.
2. **Zoning changes are dated rows, never overwritten.** When a court throws one out, as in Prince William County, the earlier zone comes back.

## Real property

### What the rules say, and what goes wrong

- **Keep a list.** Washington needs [the owner, place, type, condition, use and size](https://app.leg.wa.gov/RCW/default.aspx?cite=43.82.150) of every state building, owned or leased, updated each year.
- **Buy fairly.** With federal money, an agency usually has to [get an appraisal and offer at least that much](https://www.govinfo.gov/content/pkg/CFR-2024-title49-vol1/xml/CFR-2024-title49-vol1-sec24-102.xml).
- **Ask before selling** land [bought with a federal award](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-311.xml).
- **Leases run out and rent goes unbilled.** [Toronto](https://www.toronto.ca/legdocs/mmis/2018/au/bgrd/backgroundfile-117934.pdf) had 350 expired leases with the tenants still there, and $4.5 million in rent and costs it hadn't billed. [Berkeley, California](https://berkeleyca.gov/sites/default/files/legislative-body-meeting-attachments/2025-01-27%20Agenda%20Committee%20Draft%20Item%2006%202009%20Leases%20Audit%20Follow-Up%20-%20Rev.pdf) had more than 20, and at one time didn't know it owned a building.

### The records

**Real Property** goes in the Property foundation: one piece of land, building or structure, with its location, site, size, condition, use, cost, whether it's owned or leased, and any federal share. Facilities Maintenance, Capital Projects and this module all work on it. That makes 13 tables in the foundation.

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Lease Space | Which property a lease covers, how much of it, and what it's for |
| 1 | Lease Date | One date that matters: a new rent, an option to renew, or the last day to give notice |
| 1 | Space Assignment | Which office uses a space, how much, and from when |
| 2 | Space Request | What an office needs, and the answer |
| 2 | Property Purchase | One property to buy: the owner, the appraisal, the offer and the closing |
| 2 | Property Disposal | One property to give up: who was offered it, the approval, the price and the sale |

**The lease is Core's Agreement,** which already has the type and [gains the next review and who pays](money-in-and-out.md#what-changes-in-cores-agreement). It needs one more status, Expired but Occupied. Rent the agency is owed goes in Fees and Debts. Rent it pays is a Disbursement.

**Leasing public land fits here as a later round.** It uses the same property, agreement and dates, and adds bids and royalties. I'd keep it as its own domain in the library.

## Capital projects

### What goes wrong

- **The first estimate disappears.** [New York City's construction department](https://comptroller.nyc.gov/wp-content/uploads/2026/02/SE23-073A.pdf) replaces a project's first cost estimate with each new one. So it can't say how many projects went over. Auditors checked 18, and 12 cost more than planned.
- **Records are scattered.** [Oakland, California](https://www.oaklandauditor.com/wp-content/uploads/2026/08/20260819-Capital-Improvement-Project-Financial-Management-Audit.pdf) uses several tools for its projects, including spreadsheets. Auditors found $35,086 in overpaid change orders on seven of the 46 projects they reviewed.
- **Deadlines on the money drive the work.** Oakland sent some projects out to bid before they were fully designed, so the funds wouldn't be lost.

### The module

It needs the Property and Financial foundations.

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Capital Project | One project: the initiative, the property, the phase, the manager, and why it was chosen |
| 1 | Project Estimate | The cost and finish date as they stood on one day, and why they changed. **Never overwritten.** *Changed December 30, 2026:* it's Core's [Initiative Estimate](projects-and-benefits.md#core-one-table-for-estimates). |
| 1 | Project Funding | One source's share, what it can be used for, and the last day to spend it |
| 1 | Project Phase | Planning, design, bidding, building or closeout, with planned and real dates *Changed December 30, 2026:* named [Capital Project Phase](table-review.md#names-used-twice). |
| 2 | Site Daily Report | One day on the job: the weather, the crews, the work done and any problem |
| 2 | Contractor Question | One question or drawing to approve, who has it, and when the answer is due |
| 2 | Punch List Item | One thing to finish or fix before the agency accepts the work |

**Two contract tables should move down.** Contract Modification and Invoice are in the Contract Administration module, where Capital Projects can't see them. A change order is a modification, and a contractor's pay request is an invoice. So both belong in the Financial foundation, which goes from 10 tables to 12.

**Money held back** until the work is done, [up to 5% in Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=60.28.011), is a column on the invoice.

**The multi-year plan is a report** of projects, estimates and funding by year. It grows out of the [building needs](facilities-maintenance-and-fleet.md) that Facilities Maintenance finds.

## The three domains to check

| Domain | What I found |
| --- | --- |
| Environmental and historic review | Fits. It uses the notice and comment feature, sites and Review Requests. It adds its own records for alternatives and effects. |
| Public land leases | Fits in Real Property, as a later round |
| Community service requests (311) | Fits without a module of its own. Public Contact takes the call and the Property foundation has the work order. The place is a point on a map, so it needs nothing from Site. |

## Tested against what agencies ask for

| Who asked | What they want | This design |
| --- | --- | --- |
| [Malibu, California](https://www.malibucity.org/DocumentCenter/View/30673) | Dates for each kind of hearing notice, public comments, and conditions that carry over to later permits | Meets it |
| Malibu | Find every owner within 500 feet and print labels | Doesn't meet it. That takes a mapping system. The list can be attached to the notice delivery. |
| [Loudoun County, Virginia](https://www.loudoun.gov/DocumentCenter/View/131284) | Track each promise a landowner made, through plan review, inspection and the release of the bond | Meets it, with the condition's new columns and Financial Assurance |
| [Philadelphia, 2026](https://www.phila.gov/media/20260326132807/rfi-pwd-oit-capital-program-management-information-system-20260326.pdf) | Several funding sources on one contract, change orders, progress payments, and spending from the finance system | Mostly. How the finance system connects is still open. |
| [Washington State, 2024](https://des.wa.gov/sites/default/files/2024-02/FPS-asset-management-software-RFI.pdf) | Project budgets, funding, schedules and leases | Meets it |
| Washington State | Floor plans linked to drawing software | Doesn't meet it |
| [Minnesota, 2017](https://revisor.mn.gov/static/office/meetings/1-3-2018/Appendix%20B-Functional%20and%20Nonfunctional%20Requirements.ffca06db3989.pdf) | Kinds of rulemaking, the law behind each rule, hearings that get canceled, and requests for a hearing | Mostly. Counting requests for a hearing needs a column on the comment. |

## What it changes

| Where | Change |
| --- | --- |
| Core | Gains Site, Site Party and Financial Assurance |
| Shared features | One more, Notice and Comment, with four tables |
| Step 5, Financial foundation | Gains Contract Modification and Invoice, for 12 tables |
| Step 6, Regulatory foundation | Goes from 19 tables to 15. Planning and Zoning follows Permits. |
| Step 10, Property foundation | Gains Real Property, for 13 tables. Real Property and Capital Projects follow it. |
| Rulemaking | Can come any time after Notice and Comment. It needs no foundation. |
| Licensing | Financial Assurance moves to Core |
| The library | Four new domains, a shared record for sites, and one for public notices and comments |

**What the public would need online:** see what's open for comment, send a comment, follow a zoning case or a capital project, and ask for a rule. Contractors would send pay requests and questions.

## Decisions

The maintainer agreed to all 11 as recommended on December 30, 2026.

1. **Move Site and Site Party to Core.** *Approved.*
2. **Make public notice and comments a shared feature** of four tables, instead of part of the Regulatory foundation. *Approved.* It changes a decision approved today.
3. **Hold a hearing only when every required notice has its proof.** *Approved.*
4. **Put Financial Assurance in Core.** *Approved.* It also changes a decision approved today.
5. **Use Core's Organization Initiative as the shared project.** *Approved.*
6. **Add a Rulemaking module** of five tables, in a new `regulatory/` folder with the other Regulatory modules. *Approved.*
7. **Add a Planning and Zoning module** of five tables, and four columns to Authorization Condition. *Approved.*
8. **Add Real Property to the Property foundation, and a module of six tables.** Leases stay in Core's Agreement, and public land leases come later. *Approved.*
9. **Add a Capital Projects module** of seven tables. *Approved.* *Changed December 30, 2026:* six, because the estimate is in Core.
10. **Never overwrite an estimate.** *Approved.*
11. **Move Contract Modification and Invoice to the Financial foundation.** *Approved.*

## What hasn't been checked

- **The columns.** They come for review before anything is built. *Added December 31, 2026:* the [columns for Real Property and Capital Projects](real-property-and-capital-projects-columns.md) are approved.
- **Maps.** Zoning staff work on maps all day, and these modules only keep a parcel number and a point. An agency would need its mapping system alongside.
- **Lease accounting.** Governments have to report leases in a set way in their financial statements. I haven't read those rules, and the finance system may do it.
- **Moving people out.** Buying a home for a road means helping the family move, with its own federal rules. The design doesn't cover it.
- **Whether Core is getting too big.** Three more tables here follow several others this week. Before step 1, it's worth listing everything headed for Core and checking it once.
- **The Virginia case may not be over.** One developer [appealed to the state's supreme court](https://technical.ly/civics/digital-gateway-data-center-battle-virginia-supreme-court/) in May 2026. I didn't find how that ended.
