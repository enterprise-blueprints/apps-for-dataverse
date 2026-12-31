# Design: Agency property

[Backlog](../backlog.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Nothing here is built. *Added December 31, 2026:* its [columns](property-columns.md) are written and wait for review. The domain is new to the library. The apps have the Asset Management module, which was released before the library had anything to compare it with. This page covers what the rules say, what goes wrong, what the library should cover and how the module should change.

**Agency property** means equipment and other things an agency can move: laptops, radios, lab instruments, weapons, furniture, vehicles. It follows each one from the day it arrives to the day it leaves. Land and buildings are a separate domain, Real property and space.

## In short

- **The module covers most of an item's life,** but it skips the parts auditors write about: approving a move, looking into a loss, and showing who agreed to a disposal.
- **Separations gets its answer.** A small record in Core, Item Held, says what each person has to give back. Neither module needs the other.
- **The asset itself should move to a Property foundation,** because Fleet and Facilities maintenance will work on the same record. I'd design those two before building this one.
- **Three rounds:** know what you have and who has it, count it and chase what's missing, then let it go properly.
- **Accounting stays in the finance system,** including depreciation.

## What the rules say

| Topic | Federal | States and grants |
| --- | --- | --- |
| What to track | Property that lasts [two years or more](https://gsa.gov/node/130748) and is worth tracking. Each agency sets its own dollar limit. | [Washington](https://ofm.wa.gov/wp-content/uploads/2026/05/30.40.pdf) also tracks "small and attractive" items: every weapon and, unless the agency has its own policy, laptops, tablets and phones from $300. [Minnesota](https://mn.gov/admin/assets/Property%20Management%20Reporting%20and%20Accountability%20Policy_tcm36-764431.pdf) has a similar list. |
| How often to count | [Every year](https://www.law.cornell.edu/uscode/text/40/524) for the most valuable property, and "on a regular basis" for the rest | Every year in [North Carolina](https://www.ncosc.gov/state-agency-resources/statewide-policy-directory/10216-statewide-accounting-policy-physical-inventory), and every two years in Minnesota |
| Who counts | Not checked | In North Carolina, someone who doesn't hold, receive or record the property |
| Loss or theft | Each agency has its own steps. Veterans Affairs allows [60 days](https://www.vaoig.gov/sites/default/files/reports/2026-06/vaoig-25-02834-142_final.pdf). | Minnesota wants police told if it isn't found in five business days, and a report within 30 days. Washington tells the [state auditor](https://ofm.wa.gov/wp-content/uploads/2026/05/70.75.pdf) at once. |
| Taking it off site | Not checked | Minnesota needs a supervisor's approval, and a signed agreement or a tracking system |
| Letting it go | [In order](https://www.govinfo.gov/content/pkg/FR-2025-12-16/html/2025-22915.htm): offer it inside the agency, then to other federal agencies, then for donation, then for public sale. Property with no commercial value can leave at any step, with a written finding. | [Texas](https://fmx.cpa.texas.gov/fmx/pubs/spaproc/ch2/2_19.php) offers it to state agencies, local governments and approved groups before the public. Unsold computers go to schools or prisons. [Georgia](https://doas.ga.gov/surplus-property/disposal-methods) gives eligible groups five business days. |
| Wiping data | The [old disposal rules](https://www.law.cornell.edu/cfr/text/41/102-35.30) required it, and I couldn't find it in the new ones. The national standards institute has [a guide](https://csrc.nist.gov/pubs/sp/800/88/r2/final). | Required in Washington and Minnesota |

**The federal disposal rules were rewritten in December 2025.** The [length of the screening period](https://www.law.cornell.edu/cfr/text/41/102-36.50) is now up to the General Services Administration (GSA). So the days have to be data.

**Equipment bought with a federal grant has [its own rules](https://www.law.cornell.edu/cfr/text/2/200.313):**

- The record needs the award number, who holds title, the federal share of the cost, and the location, use and condition.
- Someone counts it at least every two years, and compares the count with the records.
- Every loss, damage or theft is investigated.
- When an item worth more than $10,000 is sold or kept, the federal agency can be owed its share.

States follow their own laws instead. Cities, counties, schools and nonprofits follow these.

## What goes wrong

**Things aren't where the record says.** [Veterans Affairs' Inspector General](https://www.vaoig.gov/sites/default/files/reports/2026-06/vaoig-25-02834-142_final.pdf) estimated in June 2026 that 41 percent of the equipment at three medical facilities was somewhere else. At least 1,100 items, worth $8.7 million or more, couldn't be found.

**Losses are noticed and then dropped.** The same report found that West Los Angeles had finished none of its 91 loss reports. The [Texas State Auditor](https://sao.texas.gov/Reports/Main/26-029.pdf) found 15 laptops at one college that were reported missing a year earlier. Nobody had looked into them, and the records still called them active.

**Disposals aren't approved.** At another of the Texas colleges, 56 of 60 disposals had no form or no approval.

**People leave without a check.** That college couldn't show that equipment came back for 5 of 10 people who had left.

**New things never reach the records.** At the [University of Texas at El Paso](https://www.utsystem.edu/sites/default/files/documents/ut-system-reports/2026/utep-keck-center-inventory-report/utep-keck-center-inventory-report.pdf), 20 laptops and a drone bought with federal money had tags on them but weren't in the inventory system.

**Nobody counts.** [Harford County's schools](https://ola.maryland.gov/umbraco/Api/ReportFile/ViewReport?fileId=6a907de6fd57d1c9c3e9a331) in Maryland have about 53,000 devices, and don't count them. Auditors have said so since 2008. A [Florida school district](https://www.flauditor.gov/pages/pdf_files/2026-126.pdf) couldn't show a count for two years, and blamed staff shortages.

## What agencies ask for

This part is thin. I found few requests for proposals that spell out what a property system must do, so the design rests more on the rules and the audits.

| Who | What they want |
| --- | --- |
| [Roseville City School District, California, 2018](https://www.rcsdk8.org/sites/main/files/file-attachments/rfp_19-900_fixed_asset_inventory__asset_management_system.pdf) | The fullest list: a tag, a funding code, who has it, where it has been, many items on one purchase order, warranties, disposal, and scanning with a phone |
| [Union City, New Jersey, 2026](https://www.ucnj.com/Notices/View?id=3004) | A one-time count, with tags, building, floor, room, cost, life and depreciation |
| [A Georgia agency, 2026](https://rfpplanet.com/sys-6476/government-property-management-inventory-s) | Tracking of all property and supplies, linked to its finance and purchasing systems. I read a summary, not the request. |
| [Williamson County, Texas, 2026](https://media.governmentnavigator.com/media/bid/1768416641_1_14_2026-26RFP14.pdf) | Mostly work orders for roads, buildings and parks. That's Facilities maintenance. |

## What the library should cover

People: the property officer, the custodian who answers for one office's property, the person who has the item, whoever counts, whoever approves disposal, and the central surplus office.

| Process | Steps |
| --- | --- |
| Receive | Check what arrived against the order, tag it, record it, say who paid |
| Assign | Hand it to a person, an office or a contractor, and get their signature |
| Move | Ask, approve, move, and have the new custodian accept it |
| Count | Freeze the list, count, compare, fix the records, sign |
| Handle a loss | Search, report, investigate, decide who's responsible, approve the write-off |
| Let it go | Declare it unneeded, offer it in order, wipe it, approve, hand it over, close the record |

**What stays out:**

- **Land, buildings and space,** in Real property and space.
- **Repairs, inspections and fuel,** in Facilities maintenance and Fleet.
- **Supplies that get used up,** such as medicine and paper. They're counted by quantity, not one by one.
- **Evidence and found property.** Investigations has its own custody record for evidence.
- **Software licenses,** in IT services.

## How the clearance list learns what someone holds

The [Separations design](separations-and-retirement.md#separations-first-round-everyone-who-leaves) left this open. It asked whether Asset Management should depend on the Workforce foundation. **I'd say no.** An agency shouldn't have to install HR tables to count laptops. It also wouldn't help with badges or system accounts, or with contractors, who have no personnel action.

**Instead, add Item Held to Core.** Each row is one thing one person has to give back or have turned off:

- the person
- the kind of thing: equipment, badge, key, account or other
- a short description, and its number in the module it came from
- the office that takes it back
- when they got it, the date to return it by, and the date it came back
- the status: held, returned, missing or excused

| Step | Who does it |
| --- | --- |
| 1. Someone gets a laptop | Asset Management adds an Item Held |
| 2. They give notice | Separations makes a clearance item for each open row, and sets the date to return it by |
| 3. They hand it in | Asset Management ends the assignment and closes the row |
| 4. They don't | The row is marked missing, and the custodian opens a loss report |

**It passes the [test for sharing](../design-conventions.md#shared-patterns).** Three modules would fill it with the same columns: Asset Management for equipment, IT Service Management for accounts, and Personnel Security for badges until Facility security exists. Separations gains one list to read. A contract's closeout could read it too.

**It repeats a little of what each module knows, so it can fall out of step.** Only flows should write it, and a nightly check should compare the two sides. Separations still adds its standard list, for things no module tracks.

**It shows what someone holds, and nothing more.** HR sees that a person has a laptop, not the asset's record. The description should stay plain for anything sensitive.

## A Property foundation

Fleet and Facilities maintenance are on the list as their own domains. A vehicle is an asset with a driver and a mileage. A boiler is an asset with a repair history. All three modules need the same record, and domain modules can't depend on each other.

| Record | What it holds | Where it comes from |
| --- | --- | --- |
| Asset | One item: its number, tag, type, serial number, condition, status, location, custodian, who holds it now, cost, who has title, and the larger item it belongs to | Asset, without its duplicate columns |
| Asset Type | A kind of item, with parent types: whether to track it below the dollar limit, how often to count it, how long it lasts, and whether it can store data | Asset Type and Asset Category, merged |

*Changed December 30, 2026:* the [Facilities maintenance and Fleet design](facilities-maintenance-and-fleet.md#the-property-foundation-grows) is approved. It adds ten tables here, for 12 in all. One is Asset Assignment, which moves from Asset Management. It also adds a few columns to the asset, and settles the four tables below.

**Four tables wait:** Asset Service Record, Asset Service Type, Asset Inspection Requirement and Asset Cost Entry. They're about upkeep, so the Facilities maintenance and Fleet designs should decide where they go.

**That's why I'd design those two before building this.** Otherwise the asset gets built once and reworked twice.

IT Service Management could use the foundation later, to tie a system to the servers it runs on.

## Asset Management, in three rounds

| Round | Record | What it holds | Where it comes from |
| --- | --- | --- | --- |
| 1 | Asset Acquisition | How a group of items arrived: the order or contract, the supplier, who received and checked them, and the warranty | Kept |
| 1 | Asset Funding | One fund's share of an item: Core's fund, the award number, the amount and the percentage | New. It replaces a text column. |
| 1 | Asset Assignment | Who has it: a person, an office or a contractor, from when, whether it can leave the site, and when they signed for it | Kept, with contractors and signatures |
| 1 | Property Custodian | Who answers for one office's or place's property, from when, and by whose appointment | New |
| 1 | Asset Request | A request to move, transfer, take off site or turn in: why, who approved, and who accepted | New |
| 1 | Asset Request Item | One item on that request | New |
| 1 | Asset Custody Event | The history of who had it and where | Kept, but flows write it |
| 2 | Physical Inventory | One count: its scope, the date the list was frozen, who counted, and who signed the result | Asset Audit, renamed |
| 2 | Inventory Line | One item: what the record said, what was found, and how a difference was settled | Asset Audit Item, renamed |
| 2 | Loss Report | A loss, theft or serious damage: when it was noticed, the search, the police report, the finding, who's responsible, and the approval to write it off | New |
| 2 | Loss Report Item | One item on that report, whether it held private data, and whether it turned up | New |
| 3 | Disposal | One group of items leaving: why, how, who approved, who took them, and what they paid | Asset Disposition, reworked |
| 3 | Disposal Item | One item in it: its value, how its data was wiped and by whom, whether the tag came off, and any share owed on a grant | New |
| 3 | Disposal Offer | One round of offering it: to whom, from when to when, and who asked for it | New |

That's 14 tables in the module, two in the foundation and one in Core. *Changed December 30, 2026:* 13 in the module, because Asset Assignment [moves to the foundation](facilities-maintenance-and-fleet.md#the-property-foundation-grows).

**One table goes.** Asset Owner keeps a dated history of who owns an item. Nearly everything belongs to the agency, so title becomes columns on the asset, with a return date for leases and loans.

**Two get new names.** "Audit" already means something else in the Audits domain, and the rules call this a physical inventory.

**Rules to build in:**

1. **Record it before it goes out.** An item can't be assigned without a number, a type and a custodian.
2. **A move isn't finished until the new custodian accepts it.** Until then the old one still answers for it.
3. **Freeze the list when a count starts,** and work out the totals from the lines. Today someone types them.
4. **Turn a missing line into a loss report,** with a due date. The item's status changes when the report opens, not when it closes.
5. **Flag a count done by the custodian of the same property.** North Carolina forbids it, and Veterans Affairs relies on it, so it's a setting.
6. **Block a disposal** until it's approved, any data is wiped, and each required offer has run its days. A written finding of no value can skip the offers.
7. **Check the grant first.** If a federal award paid for an item, ask whether the agency needs instructions, and record the share owed.
8. **Don't let one person approve their own request, loss or disposal.**
9. **Never store a home address.** "Off site" is enough.

**Roles come first.** The module has none today. It needs a property officer, a custodian, someone who counts, an approver, and employees who see only what they hold.

**Reused, not rebuilt:**

- **The fund:** Core's Funding Source, once it moves there.
- **What someone owes for a loss:** the Debt in [Fees and Debts](public-services.md#fees-and-debts).
- **Possible misconduct:** a referral, as [other handoffs](../design-conventions.md) work.
- **Property a contractor holds:** Core's Agreement on the assignment. The contractor's duties stay in Contract Administration.
- **Yearly counts and reminders:** Process Automation.

## What the module wouldn't do

- **Work out depreciation.** Roseville, Union City and Washington all list it, but the finance system owns those numbers. The asset keeps its cost, start date and useful life, plus its number in the finance system. The depreciation method column goes.
- **Read radio tags or run a scanner.** It stores the barcode. Scanning with a phone needs testing first.
- **Run auctions or report to GSA.** It records the offer and the result.
- **Take supplies in and out of a stockroom.**
- **Give the public a website.** Local governments and nonprofits could browse surplus and ask for items, and contractors could confirm what they hold. Both go on the [list for portals](../backlog.md#portals).

## What it does to the patterns and the build order

- **A new pattern: what someone has to give back.** Item Held answers it.
- **Request with items** gets two more cases, the asset request and the loss report. It stays a rule.
- **Build Item Held in [step 7](patterns-and-build-order.md#a-build-order), with Separations.** Accounts and badges can fill it before equipment does.
- **Add step 10: the Property foundation, then Asset Management.** It needs the fund, which arrives in step 3, and Fees and Debts, from step 2.
- **Design Facilities maintenance and Fleet before step 10.** They're priority 2 and 3, so this moves them up a little. *Changed December 30, 2026:* [done](facilities-maintenance-and-fleet.md), and step 10 now has three parts.

## Library changes

| Change | Why |
| --- | --- |
| Add the domain, as outlined above | It doesn't exist |
| Separations: build the checklist from one shared list of what the employee holds | Today it comes from separate property, card and account records |
| Contract administration: check that list when a contract closes | It says property and badges came back, but not how anyone knows |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put Item Held in Core,** so Separations learns what someone holds without depending on Asset Management. *Approved.* It closes [decision 8](separations-and-retirement.md) of the Separations design.
2. **Keep Asset Management off the Workforce foundation.** *Approved.*
3. **Create a Property foundation** for Asset and Asset Type. *Approved.*
4. **Design Facilities maintenance and Fleet before building,** and leave the four upkeep tables alone until then. *Approved.*
5. **Merge Asset Category into Asset Type.** *Approved.*
6. **Drop Asset Owner,** and keep title on the asset. *Approved.*
7. **Rename the audit tables** to Physical Inventory and Inventory Line. *Approved.*
8. **Add requests, custodians and funding shares** in round 1. *Approved.*
9. **Add the loss report** in round 2. *Approved.*
10. **Rework disposal as a group of items with rounds of offers** in round 3. *Approved.*
11. **Leave depreciation to the finance system.** *Approved.* Three of the sources list it, so some agencies will ask.
12. **Add the foundation and the module as step 10** of the build order. *Approved.*

## What hasn't been checked

- **What agencies ask for, in detail.** Roseville's list is from 2018. Requests from San Mateo and Contra Costa counties in California looked useful, but their sites wouldn't let me read them.
- **Which federal rule now requires wiping data before disposal.** It may sit with the security rules instead.
- **Weapons.** Federal and state rules on tracking them go further than this page.
- **Property the agency lends to contractors.** I skimmed the federal rules and didn't compare them with Contract Administration's tables.
- **Surplus rules beyond Texas, Georgia, Washington and Minnesota.**
- **How well flows can keep Item Held in step.** Nothing was tried in Dataverse.
- **Whether anyone uses the released module.** The project assumes nobody does, so tables can move.
