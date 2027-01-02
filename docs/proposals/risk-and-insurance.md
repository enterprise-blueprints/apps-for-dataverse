# Design: Risk and insurance

[Backlog](../backlog.md) · [What agencies are buying](what-agencies-are-buying.md) · [Workplace safety](workplace-safety.md) · [Correspondence and Legal matters](correspondence-and-legal-matters.md) · [Facilities maintenance and Fleet](facilities-maintenance-and-fleet.md) · [Build order](patterns-and-build-order.md) · [List of domains](../domain-list.md)

**Written January 1, 2027.** **The maintainer approved the domain and every [decision](#decisions) the same day.** Nothing here is built. The [columns](risk-and-insurance-columns.md) are written and waiting for decisions.

**Risk and insurance** is the work of a small office that buys the agency's insurance, keeps the list of what's insured, tells insurers when something happens, and gets money back. Handling a claim stays where it is: lawsuits and claims in Legal Matters, injuries in Workplace Safety, crashes in Fleet.

## In short

- **One new record in Core: Agency Loss.** It says what one claim or one piece of damage cost the agency. Five approved designs each keep part of that today, and nobody can add them up.
- **That solves the hard part.** Domain modules can't point to each other. Each one points to the loss in Core, and so does the insurance.
- **One new module of 10 tables, in three rounds:** policies and claims on them, then property and money to get back, then other people's insurance.
- **Telling the insurer on time matters most.** A Maryland county lost its coverage on a $1.6 million judgment because its insurer heard about the case after the verdict.
- **It never pays anyone.** Payments go through the finance system or the outside firm that handles claims.

## What the rules say

| Topic | The rule |
| --- | --- |
| Insurance after federal disaster aid | An agency that takes FEMA's money to repair a building must [get insurance and keep it](https://www.law.cornell.edu/cfr/text/44/206.253), for the life of the repair or the building, whichever is shorter. If it didn't, FEMA won't pay for that building after the next disaster. Costs of $5,000 or less are exempt. |
| Flood | The flood insurance has to [match the amount of aid](https://www.law.cornell.edu/cfr/text/44/206.252) |
| Yearly financial notes | In [Washington's version](https://sao.wa.gov/bars-annual-filing/bars-gaap-manual/reporting/notes-financial-statements/note-x-risk-management) of the national accounting rules, a local government says whether coverage dropped from last year, and whether settlements passed its coverage in any of the last three years. If it keeps some risk itself, it shows what it owed on claims at the start of the year, what was added, what changed on older claims, what was paid, and what's left. |
| What property is worth | Oregon agencies [give the state's risk office](https://oregon.public.law/statutes/ors_278.011) the facts it asks for. Values are what it costs to replace the property today, without the land. |

**The yearly note is the rule that shapes the design most.** It needs to know what a claim looked like on the last day of each year. If the system only keeps today's numbers, nobody can rebuild that later.

## What goes wrong

**The insurer hears too late.** In 1997 a man told [Prince George's County, Maryland](https://caselaw.findlaw.com/court/md-court-of-appeals/1194608.html) that he had a $50 million claim over a police beating. The county covered the first $1 million itself, and its insurance pool covered more. It told the pool in April 2000, ten days after the jury's verdict. The judgment was $1,597,670, and in 2005 the state's highest court said the pool could refuse to pay.

**Buildings are missing from the list.** [North Carolina's auditor](https://www.auditor.nc.gov/documents/reports/performance/per-2011-7280-0/open) compared two state lists in 2011. 406 buildings, worth more than $65 million to replace, weren't on the insurance list. Another 113, worth over $158 million, were on the insurance list and not on the other one.

**Required insurance lapses.** The [Inspector General that oversees FEMA](https://www.oversight.gov/sites/default/files/oig-reports/OIG-18-12-Nov17.pdf) found seven cases in five years where a government or nonprofit hadn't kept enough of the insurance its disaster aid required. They put $133.1 million in question.

**Nobody checks other people's insurance.** [Las Vegas](https://files.lasvegasnevada.gov/city-audits/2020-2021-Citywide-Audit-Management-Controls-Over-Insurance-Cert.pdf) asks for proof of insurance with many permits, licenses and contracts. Ten departments checked their own, for more than 2,400 of them. A 2020 audit found that eight had no written steps, four of the eight that kept a list didn't record when coverage ends, and none kept a record of the check. Of 28 staff who handled the certificates, 25 had no training.

**Claims payments are an easy place to steal or slip.** [San Antonio](https://www.sa.gov/files/assets/main/v/1/oca/documents/audit-reports/au18-016.pdf) found a fake invoice attached to a real claim, and then about $30,000 in suspected theft. In [the City of Corpus Christi](https://corpuschristitx.gov/media/5jrlsl2t/ctyaud-reports-fy2015-au14-007.pdf), claims staff printed their own checks. Six cleared the bank with no trace in the claims system.

## What agencies ask for

I read three requests in full for their requirements. [The comparison page](what-agencies-are-buying.md#the-gap-risk-and-insurance) has the other four.

| Who | What they want | This design |
| --- | --- | --- |
| [Port of Corpus Christi, 2023](https://media.governmentnavigator.com/media/bid/1700516644_11-20-2023_23-505A.pdf) | Several claims from one incident | Yes |
| | 29 policies: renewals, premiums, limits, conditions, fees, and a warning before one ends | Yes |
| | How much of a policy's limit is used up | Yes |
| | 192 properties and 95 vehicles, tied to policies and claims | Yes, with the [link to assets typed](#decisions) |
| | Proof of insurance from about 300 others, with about 1,500 lines of coverage, by kind of risk | Yes. Reading the certificates automatically is not. |
| | A bill to whoever is at fault | Yes |
| | The total cost of risk, which it doesn't work out today | Mostly. Staff costs have no place. |
| | Forecasts and simulations | No |
| [San Mateo County, 2024](https://media.governmentnavigator.com/media/bid/1727385945_2024-09-26_2024-RFP-00264.pdf) | One place for claims of every kind, and a check for duplicates | Yes for the costs. Each claim's own work stays in its module. |
| | Incidents that become claims | Yes, from Core's Safety Incident |
| | Employee medical records | No, on purpose |
| [East Bay Municipal Utility District, 2025](https://media.governmentnavigator.com/media/bid/1750187742_6_17_2025-Risk_Management_Information_System_%28RMIS%29_Replacement_Project.pdf) | Claims brought in on a schedule from the firms that handle them | Yes. The import needs building for each firm. |
| | Every claim as it stood on a chosen date | Yes, for each date someone saved |
| | Money to get back: letters, reminders, how long it took, how much came in | Yes |
| | Site inspections | In Workplace Safety |

**An agency that wants one screen to run claims from start to finish won't get it here.** This module brings the money and the insurance together. The claim itself is worked where the experts are, or by an outside firm.

## Core: one record for what it cost

**Agency Loss** is what one claim or one piece of damage cost the agency:

- its own number, the kind of loss, the date, and the office whose budget it touches
- the Safety Incident it came from, if there was one
- who's handling it, and their number for it
- what's been paid, what's set aside, what the insurer paid, and what came back
- the date those amounts were true, and where they came from
- whether it's open

**It holds no story, no claimant and no medical detail.** Those stay with the claim.

| Who needs it | What they keep today |
| --- | --- |
| [Legal Matters](correspondence-and-legal-columns.md#legal-claim) | A claim's amount set aside, and a settlement's amount |
| [Workplace Safety](workplace-safety-columns.md#injury-claim) | An injury claim's medical, wage and other costs, with a date |
| [Fleet](facilities-and-fleet-columns.md#vehicle-accident) | A crash's estimate, deductible, claim number and money recovered |
| [Asset Management](property-columns.md) | A lost item's value and insurance claim number |
| [Disaster Recovery](emergency-and-recovery-columns.md#insurance-recovery) | What insurance paid toward a damaged building |

**It passes [both tests](patterns-and-build-order.md#how-i-decided).** Five domains need the same few fields. And the gain is real: a total by office and by kind, which the port and the water district both want.

**One loss can have no incident.** A contract dispute or a firing can cost a lot, and nobody was hurt and nothing broke. That's why the insurance can't simply point to the Safety Incident.

**One incident can have several losses.** When a city truck hits a car, there's a claim from the driver, an injured employee and a damaged truck. Each one is a loss, and they share the incident.

**Who writes the amounts:** the module that handles the claim does, through a flow, and nobody else can change them. When no module handles it, the risk office types or imports them.

### What the other approach would cost

| Choice | For | Against |
| --- | --- | --- |
| **Agency Loss in Core** | Works with any mix of modules, and with none | One more table in Core, and small changes to five approved designs |
| Keep the loss in this module, and have flows fill it | Core stays smaller | Each module's flow would write another module's table, which [our rules](../design-conventions.md#handoffs-between-domains) don't allow |
| Put insurance columns on every claim | No new table | Five copies, and nobody can add them up |

## The module, in three rounds

The module goes in `financial/`. Its first round needs only Core.

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Insurance Policy | One policy for one period, from an insurer or a pool: its number, dates, premium and fees, the broker, the one it renews, and the one it sits on top of |
| 1 | Policy Coverage | One kind of coverage on it, such as property or auto: the limit for each event, the limit for the whole period, what the agency pays first, and when the insurer has to be told |
| 1 | Insurance Claim | One claim the agency makes on one policy for one event: when it has to be reported, when it was, the insurer's number, its answer, and what it paid |
| 1 | Insurance Claim Loss | One loss on that claim, and how much of the payment belongs to it |
| 1 | Loss Valuation | One loss's amounts on one date, kept and never changed |
| 2 | Insured Item | One building, vehicle or piece of equipment: what it would cost to replace, when and how that was worked out, and any promise to keep it insured |
| 2 | Policy Item | One item on one policy, with the value the insurer was given |
| 2 | Loss Recovery | One effort to get money back: from whom, the demand, the follow-ups and the result |
| 3 | Coverage Requirement | The coverage one kind of work has to carry, such as construction or a food stand: the kind, the smallest limit, and whether the agency has to be named on the policy |
| 3 | Insurance Check | One required coverage from one outside party: whether it came, who checked it, what was wrong, and why it was waived |

**Why a claim on a policy is apart from a loss.** An insurer counts by event. Three people hurt in one crash can be one claim on the policy, with one deductible. The agency counts by person and by office. Insurance Claim Loss joins the two.

**Why an item is apart from its place on a policy.** The building lasts for decades and the policy for a year. Keeping both shows what the insurer was told each year.

**Reused, not rebuilt:**

- **What happened** is Core's [Safety Incident](workplace-safety.md#core-one-record-for-what-happened).
- **A risk, and the work to reduce it,** are Core's Risk Item and [Corrective Action](internal-controls.md#core-one-record-for-fixing-what-was-found).
- **The certificate itself** is Core's [Financial Assurance](core-columns.md#financial-assurance), with one row for each coverage.
- **Money someone agrees to pay back, or is ordered to,** is a Debt in [Fees and Debts](fees-and-debts-columns.md#debt). Loss Recovery covers the part before that, when they're still arguing.
- **Another office asking the risk office to look at a certificate** uses Core's Review Request.
- **Insurers, brokers, pools and claims firms** are Accounts.

## Rules to build in

1. **Work out when the insurer has to be told, and warn early.** Check every loss against its coverage whenever an amount changes. A demand counts too, and not only the amount set aside. That's what the Maryland county missed.
2. **Show the losses nobody has matched to a policy.** "Not covered" has to be someone's answer, with a reason.
3. **Save every open loss on the last day of the fiscal year,** and whenever someone asks. A saved row never changes.
4. **Ask about insurance when a building is added or closed.** A flow watches Core's Location and gives the risk office a task.
5. **Show each item's date of value,** and list the ones that are old or have none.
6. **A promise to keep insurance outlives the policy.** Warn when a renewal leaves out an item that FEMA or a lender requires.
7. **Add up what's left of a policy's limit** from what the insurer paid, and never let anyone type it.
8. **The person who enters a loss can't also close it** when it's over an amount the agency sets.
9. **Record who checked a certificate and what was wrong with it.** "Received" isn't the same as "good enough".
10. **Remind people before proof of insurance ends,** and tell the office that holds the permit or contract.
11. **Warn about a likely duplicate:** the same incident, date and kind of loss.

## Who sees what

| Record | Who |
| --- | --- |
| Agency Loss | The risk office, and the person handling the claim |
| The amount set aside | The risk office and the lawyers only, in a [hidden column](../design-conventions.md#rules-and-worked-out-values). The other side would like to know it. So totals that include it are hidden too. |
| Insurance Policy, Policy Coverage and the property list | The risk office. Policy limits can shape what someone asks for. |
| Loss Recovery | The risk office, and the lawyers when it goes to court |
| Coverage Requirement | Everyone |
| Insurance Check | The risk office, and the office that holds the permit or contract |

**Totals can give a person away.** An office of six with one injury claim isn't anonymous. Reports for managers should leave out the kind of loss when an office has only a few.

## What it changes in approved designs

None of these tables is built, so the changes cost little now.

| Design | Change |
| --- | --- |
| Fleet, Vehicle Accident | Add Agency Loss. Drop Our Claim Number, Deductible and Amount Recovered, which move to the loss. |
| Asset Management, Asset Loss Report | Add Agency Loss. Drop Insurance Claim Number. |
| Legal Matters, Legal Claim | Add Agency Loss, hidden. A flow sends the amounts. |
| Workplace Safety, Injury Claim | Add Agency Loss, hidden. A flow sends the amounts. |
| Disaster Recovery, Damage Item | Add Agency Loss. Insurance Recovery stays as it is, because FEMA counts insurance by project. |
| Core, Financial Assurance | Add the kind of coverage, whether the agency is named on the policy, who checked it and when |

**An agency without this module still gains.** Core's Agency Loss alone gives Fleet and Asset Management one place for what came back.

**In the build order:** I'd build Agency Loss in step 9, next to Safety Incident, so Legal Matters and Fleet start with it. The module would be step 21, and could come any time after step 9. Its second round needs Fees and Debts, which is step 2.

## What the module wouldn't do

- **Pay claims, or print checks.** San Antonio and the City of Corpus Christi show why.
- **Decide or pay workers' compensation,** or send forms to a state.
- **Work out what claims will cost in the future.** An actuary does that. This gives them clean history.
- **Split the premium among departments.** The finance system does that. A report can show the basis.
- **Employee health and life insurance,** which is [Benefits Enrollment](projects-and-benefits.md).
- **Read certificates automatically.**

## What the library should cover

The domain is new to the library. People: the risk manager, the claims coordinator, the office where the loss happened, the agency's lawyer, the broker, the insurer or pool, and the outside claims firm.

| Process | Steps |
| --- | --- |
| Buy and renew | Update the property list, get quotes, choose, record the terms, set the reminders |
| Record a loss | Hear about it, match it to an incident, find the coverage, set money aside |
| Tell the insurer | Check whether it has to be told, send notice, answer questions, record the decision |
| Get money back | Find who's responsible, send the demand, follow up, agree or hand it over |
| Close the year | Save every open loss, compare with last year, give finance the numbers |
| Check others' insurance | Say what's needed, collect it, check it, chase what's missing, watch for lapses |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put Agency Loss in Core.** *Approved.* The other choice is [a copy in each module](#what-the-other-approach-would-cost).
2. **Change the five approved designs and Financial Assurance** as [listed above](#what-it-changes-in-approved-designs). *Approved,* before any of them is built.
3. **Build one module of 10 tables in three rounds,** in `financial/`. *Approved.* An agency with few certificates can stop after the second round.
4. **Keep the amounts in the hands of whoever handles the claim.** *Approved.* The risk office can't correct them, so it has to ask.
5. **Type the asset's number instead of linking to the Property foundation.** *Approved,* because a three-person risk office shouldn't have to install 12 tables of asset records. The cost is real: nothing checks the insurance list against the asset list by itself, apart from buildings in Core's Location. North Carolina's 406 buildings show what that can miss.
6. **Keep payments out.** *Approved.*
7. **Build Agency Loss in step 9 and the module as step 21.** *Approved.*

## What hasn't been checked

- **Whether the amount set aside has to be given to the other side,** or released under a public records law. That's a question for a lawyer, and it varies by state.
- **When insurers have to be told.** I read one court case and no policies. Each policy has its own terms, and some states make the insurer show that the delay hurt it.
- **The national accounting rules themselves.** I read Washington's guidance, not the standard.
- **How outside claims firms send their data.** Each import would be different.
- **Federal agencies.** I found no federal request, and didn't look into how they insure. This is written for state and local governments.
- **The requests that only appeared in listings.** Four of the seven weren't read.
- **Nothing was tried in Dataverse,** including keeping the amount set aside out of totals.
