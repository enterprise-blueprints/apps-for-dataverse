# Design: Facilities maintenance and Fleet

[Backlog](../backlog.md) · [Agency property](agency-property.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 30, 2026.** Nothing here is built. *Added December 31, 2026:* the columns are written and wait for review, for [the foundation](property-columns.md) and [both modules](facilities-and-fleet-columns.md). Both domains are new to the library. The apps have a start in Asset Management, which has service records, inspection requirements and costs. The [Agency property design](agency-property.md) said to design these two before building the asset, and this page does that.

- **Facilities maintenance** keeps buildings and their equipment working: requests, repairs and planned upkeep.
- **Fleet** looks after vehicles: who drives them, how much they're used, their upkeep and when to replace them.

## In short

- **Both do the same kind of work.** Someone reports a problem or a date comes up, someone does the work, and it costs money. So the work order goes in the Property foundation.
- **The foundation grows from two tables to 12.** One of them, Asset Assignment, moves there from Asset Management, because Fleet needs it too.
- **Facilities Maintenance needs only four tables of its own,** and Fleet needs 13.
- **The clearest gap is upkeep that gets put off without a reason.** Each delay becomes a record that says why and who allowed it.
- **Stockrooms stay out for now.** That's a real gap, because agencies ask for them.

## What the rules say

### Buildings

I found no single national rule. States set their own. [Utah's standards for 2026](https://dfcm.utah.gov/wp-content/uploads/Facility-Maintenance-Standards-2026.pdf) are the most detailed I read:

- Log every repair request promptly, with its date, category, priority, crew, cost and finish date.
- Explain any work order older than 30 days.
- Put boilers, air handlers and similar equipment on a planned schedule, and record the work, even when a contractor does it.
- Check the condition of every building that gets state money at least every five years.

### Vehicles

| Topic | Federal rule | States |
| --- | --- | --- |
| How many | Keep a [written method](https://public-inspection.federalregister.gov/2025-22915.pdf) for deciding the size of the fleet. [GSA's guide](https://www.gsa.gov/policy-regulations/policy/motor-vehicle-management-policy/motor-vehicle-policy-customer-guide) says to study it at least every five years. | [Florida](https://www.flsenate.gov/Laws/Statutes/2025/287.17) assigns a vehicle to one person only if they'll drive 10,000 miles a year for work, unless the agency head justifies it each year. Law enforcement has its own rule. |
| Driving it home | The agency head approves it in writing. It lasts up to two years for field work and 15 days for most other reasons, with extensions of up to 90 days. | Florida bars commuting, with a few exceptions |
| Records | Keep each vehicle's costs and use from purchase to disposal, including cost per mile | [Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=43.19.622) sets one policy for all state vehicles |
| Misuse | At least [a month's suspension](https://www.law.cornell.edu/uscode/text/31/1349) without pay for willful misuse | Varies |

**The federal vehicle rules were rewritten in December 2025.** I used the new text, because older copies are still online.

## What goes wrong

**Planned upkeep gets put off, and nobody says why.** [Virginia's Inspector General](https://www.osig.virginia.gov/media/governorvirginiagov/office-of-the-state-inspector-general/pdf/Facilities-Maintenance-Audit-Report.pdf) found 1,659 planned work orders still open in June 2024. It tested 70 that were at least six months old. All had been deferred, one of them four times, and none had a reason on file.

**Nobody knows the size of the problem.** Texas's building agency has cited a repair backlog of [over $1 billion](https://sao.texas.gov/Reports/Main/27-008.pdf), but has no recent check of its buildings' condition. Most states [don't have a full central list](https://www.ncsl.org/fiscal/beyond-the-backlog-exploring-maintenance-policy-for-state-owned-facilities) of the buildings they own.

**Vehicles go without safety work.** The Justice Department's [Inspector General](https://oig.justice.gov/sites/default/files/reports/26-072.pdf) looked at 27 vehicles in 2026. Four had an open safety recall, one for more than five years. Thirteen were overdue for service.

**Vehicles sit.** In [Salt Lake County](https://www.saltlakecounty.gov/globalassets/1-site-files/auditor/audit-services-division/audit-reports/2026/fleet-management-audit-report_final.pdf), seven of the 11 shared vehicles weren't used at all in 2025. Of 147 other vehicles, 80 were driven less than the county's 6,000-mile mark. Many offices had good reasons, but few wrote them down.

**The numbers are wrong.** All 34 vehicles tested in Salt Lake County had an odometer reading that didn't match the monthly report. In [Scottsdale](https://www.scottsdaleaz.gov/docs/default-source/scottsdaleaz/auditor/2026-reports/fleet-maintenance-audit-2603.pdf?sfvrsn=c5047a62_1), the fleet office reported that 3.4 percent of repairs took five days or more. The auditor worked it out as 17.1 percent, counting weekends.

**Work for other offices doesn't get billed.** Virginia's inspectors tested 14 special jobs, and six weren't billed when the work was done. Another $88,585, for jobs billed between 2011 and 2019, still hadn't been collected.

**Fuel access outlives the job.** [Denver's auditor](https://denvergov.org/files/assets/public/v/2/auditor/documents/audit-services/audit-reports/2026/fleet-management-follow-up_may-2026.pdf) compared the city's list of approved fuel users with people who had left by January 2025. Of 8,496 users, 1,539 no longer worked there.

## What agencies ask for

| Who | What they want |
| --- | --- |
| [Cleveland Public Library, 2025](https://cpl.org/wp-content/uploads/rfp-2025_11_05-CMMS_WOMS.pdf) | A request form for all staff, work orders with checklists, plans by date or meter, parts, contractors, safety steps, and a phone app that works offline |
| [San Francisco's schools, 2026](https://media.governmentnavigator.com/media/bid/1785173716_07-27-2026_RFP_No._SFUSD-PD-FY27-86.pdf) | Work orders from a phone, warnings about duplicate requests, parts, and what each asset costs to maintain |
| [Tracy, California, 2025](https://media.governmentnavigator.com/media/bid/1747958116_5_22_2025-Procurement_and_Implementation_of_a_Computerized_Maintenance_Management_System_(CMMS)_Solution.pdf) | One system for buildings, streets, water mains and signs, tied to its maps. It keeps its separate fleet system. |
| [Vermont, 2026](https://www.bgs.state.vt.us/pca/bids/pdf/RFI%20Fleet%20Management%20System.pdf) | One record per vehicle: leases to departments, shared vehicles to reserve, service by outside shops, recalls, accidents, fuel, replacement and monthly billing |

**Vermont's is the best guide to Fleet.** It has about 700 vehicles and does no repairs itself. It asks vendors for information and isn't a purchase yet.

**Tracy's is a warning.** A city with streets and pipes needs maps, and it may already have a fleet system it likes. This design suits an agency that looks after buildings and a modest fleet.

## What the library should cover

**Facilities maintenance.** People: the person who reports a problem, the coordinator, the technician, the crew lead, the building manager and the contractor.

| Process | Steps |
| --- | --- |
| Fix a problem | Report it, check for duplicates, set the priority, assign it, do the work, check it, tell the person who reported it |
| Plan upkeep | List the equipment, set what's due and when, create the work, do it or defer it with a reason |
| Check a building's condition | Inspect it, list what it needs, estimate the cost, rank it, ask for money |

**Fleet.** People: the fleet manager, the driver, the department's coordinator, the approver, and the shop.

| Process | Steps |
| --- | --- |
| Assign a vehicle | Show the need, approve it, check the driver, hand it over, take it back |
| Share vehicles | Reserve, pick up, return, record the miles |
| Keep it safe | Report a problem, schedule service, act on recalls, handle an accident |
| Review the fleet | Compare use with the limit, justify, then keep, share, replace or dispose |
| Pay for it | Bring in fuel and repair costs, question odd ones, bill departments |

**What stays out of both:**

- **Buying and disposing,** in Agency property.
- **Leases, space and floor plans,** in Real property and space.
- **Large construction,** in Capital projects. A building's list of needs feeds it.
- **A resident's report of a pothole,** in Community service requests. It can become a work order.
- **Claims after an accident,** in [Legal matters](correspondence-and-legal-matters.md).

## The Property foundation grows

The [test for a foundation](patterns-and-build-order.md#how-i-decided) is two modules working on the same record. These pass it.

| Record | What it holds | Where it comes from |
| --- | --- | --- |
| Asset, Asset Type | As [already approved](agency-property.md#a-property-foundation), with the extra columns below | Approved |
| Asset Assignment | Who has it: a person, an office or a contractor, and from when | Moved from Asset Management |
| Maintenance Plan | What upkeep a type or one asset needs, how often by days, meter or season, whether the law requires it, and whether it can wait | Asset Inspection Requirement and Asset Service Type, merged |
| Maintenance Plan Step | One thing to do or check | New |
| Maintenance Request | What's wrong, where, who said so, and what they were told | New |
| Work Order | One job, on an asset or at a place: the kind, priority, who does it, the due date, what it's waiting for, and who checked it | Asset Service Record, reworked |
| Work Order Check | The result of one step | New |
| Work Order Cost | One cost: a part, an outside shop or a rental, with the invoice. *Changed December 30, 2026:* the agency's own labor comes from Core's [Time Entry](time-and-travel.md#core-hours-worked). | Asset Cost Entry |
| Maintenance Deferral | One delay: the reason, who allowed it and the new date | New |
| Meter Reading | Miles or hours on a date, where the number came from, and any correction | New |
| Internal Charge | What one office owes another for work or a vehicle, its billing code, and when it was sent and settled | New |

**Asset needs a few more columns:** how critical it is, when the warranty ends, its latest meter reading, when it's due for replacement, the cost to replace it, and since when it's been out of service.

*Changed December 30, 2026:* [Real Property](places-and-public-comment.md#the-records) joins them, which makes 13.

**That settles the four tables that were waiting.** All four become part of the foundation, and none stays in Asset Management.

**A work order needs an asset or a place, not both.** A leaking roof has a place and no asset. Core's Location already nests, so a room can sit in a building. Real property can add more about buildings later.

**It's a large foundation, so build it in parts.** The asset tables come with Asset Management, and the work order tables with Facilities Maintenance.

## Facilities Maintenance, in two rounds

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Maintenance Crew | One shop or crew: its trade, its lead, and the places it covers |
| 1 | Response Target | How soon to respond and to finish, for each priority |
| 2 | Building Assessment | One check of a building's condition: who did it, when, the cost to replace the building, and when the next is due |
| 2 | Building Need | One thing it found: the estimate, how urgent, the year planned, and the work order or project that fixed it *Changed December 30, 2026:* it points to Core's [Organization Initiative](table-review.md#one-link-to-fix), not to a project in another module. |

The first round is mostly an app over the foundation: a form anyone can use, a board for the coordinator, and a short list for the technician.

## Fleet, in three rounds

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Vehicle | What only a vehicle has: identification number, plate, make, fuel, seats and class. Each one has an asset. |
| 1 | Vehicle Class | A size or kind: the least it should be used, and the age and miles for replacement *Changed December 30, 2026:* dropped. Fleet adds these columns to the foundation's [Asset Type](table-review.md#tables-a-shared-one-already-covers). |
| 1 | Authorized Driver | Who may drive, which classes, and when their license was last checked |
| 1 | Take-Home Approval | Who may take one home, why, who approved it, and when it ends |
| 1 | Vehicle Recall | One recall on one vehicle, and the work order that fixed it |
| 1 | Vehicle Review | A year's use against the limit, the reason to keep it, and the decision |
| 2 | Motor Pool | One place with shared vehicles: its hours and how to get the keys |
| 2 | Vehicle Reservation | Who wants a vehicle, when, what for, and which one they got |
| 2 | Vehicle Trip | Miles out and back, the driver, and any problem on return |
| 2 | Vehicle Accident | The damage, the police report, the repair and any claim. *Changed December 30, 2026:* what happened is in Core's [Safety Incident](workplace-safety.md#core-one-record-for-what-happened), which this looks up. |
| 3 | Fuel Access | One card or code: the person or vehicle, its limits, and when it was turned off |
| 3 | Fuel Purchase | One purchase from the card company's file: gallons, cost, miles, and the result of any review |
| 3 | Vehicle Rate | What a department pays by month, day or mile, and from when |

**Why is Vehicle its own table?** The foundation's asset would otherwise carry a dozen columns that a desk never uses. Work orders, assignments and readings still point to the asset.

## Rules to build in

1. **No deferral without a reason,** and none at all when the plan says it can't wait. Flag anything deferred twice.
2. **The person who did the work doesn't confirm it's finished.** Allow one person to do both in a small office, as a setting.
3. **Ask for a note after 30 days open.** The number is a setting.
4. **Create planned work ahead of time,** from the calendar or the meter, whichever comes first.
5. **Reject a meter reading that goes backward,** and flag one that jumps. Keep the old number when someone corrects it.
6. **Work out every total from the records.** Say whether weekends count.
7. **Take a vehicle with an open safety recall out of the pool** until it's fixed or the fleet manager accepts the risk in writing.
8. **End a take-home approval on its date.** Renewing it is a new approval.
9. **Ask for a use review each year,** and keep the reason when a vehicle under the limit stays.
10. **Turn off fuel access when a person leaves.** It writes an [Item Held](agency-property.md#how-the-clearance-list-learns-what-someone-holds), so the clearance list shows it.
11. **Treat an odd fuel purchase as a question, not a finding.** Vermont asks for exactly that.

**Who sees what:** anyone can report a problem and follow their own request. Drivers see their own vehicle, trips and approvals. Accident records and license checks stay with the fleet office. No record holds a home address: "parked at home" is enough.

**Reused, not rebuilt:**

- **Contracts with outside shops:** the Financial foundation's Contract, through a lookup the module adds.
- **Licenses and trade certificates:** Core's Credential Assignment.
- **Costs after a storm:** Core's [Emergency](emergency-management.md#core-one-new-table), on the work order cost.
- **Misconduct:** a referral.

## What these modules wouldn't do

- **Run a stockroom.** A part is only a cost on a work order. Cleveland wants stock levels and reorder points, and San Francisco wants to track parts and tools. Agency property left supplies out too, so I'd add Supplies and stockrooms to the list of domains instead of building it twice.
- **Draw maps** of streets, pipes and signs.
- **Track vehicles by satellite.** It takes the mileage from whatever system does. Where staff go all day is private, and nobody here needs it stored.
- **Read sensors or control heating.**
- **Post to the ledger.** Internal charges go to the finance system as a file.
- **Promise offline work.** Dataverse's phone app has an offline mode, and nobody has tried it here. Technicians in basements will need it.
- **Give the public a website.** Residents' reports come through Community service requests.

## What it does to the patterns and the build order

- **A third shape for deadlines: one that moves many times.** Keep a record for each move, with the reason. Today's rule covers a date that moves once and a clock that stops.
- **Work done for another office** might come up again in IT services. Internal Charge stays in the Property foundation until then. *Changed December 30, 2026:* [IT services](it-services.md) doesn't need it, so it stays.
- **Step 10 gets three parts:** the asset tables with Asset Management, the work order tables with Facilities Maintenance, then Fleet.
- **Asset Management drops to 13 tables,** because Asset Assignment moves down.

## Library changes

| Change | Why |
| --- | --- |
| Add both domains, as outlined above | They don't exist |
| Share the asset, the work order and the maintenance plan between them and Agency property | One record, three domains |
| Add Supplies and stockrooms to the backlog | Two designs have now left it out |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put work orders, plans, requests and readings in the Property foundation.** *Approved.* The other choice is a copy in each module.
2. **Move Asset Assignment there too.** *Approved.* This changes the approved Agency property design.
3. **Merge the four waiting tables into the foundation's.** *Approved.*
4. **Build two modules,** Facilities Maintenance and Fleet, not one. *Approved.*
5. **Make Vehicle its own table in Fleet,** tied to an asset. *Approved.*
6. **Keep a record for every deferral,** and make it a rule for other designs. *Approved.*
7. **Put Internal Charge in the foundation.** *Approved.*
8. **Leave stockrooms out,** and add Supplies and stockrooms to both lists of domains at priority 3. *Approved.*
9. **Leave maps, satellite tracking and sensors out.** *Approved.*
10. **Split step 10 of the build order** into Asset Management, Facilities Maintenance and Fleet, in that order. *Approved.*

## What hasn't been checked

- **Offline use and scanning on a phone.** Nothing was tried in Dataverse.
- **Whether creating planned work from both dates and meters needs a plug-in.** A nightly flow may be enough.
- **Where recall notices come from,** and whether a free source can be read automatically.
- **Federal safety rules for heavy trucks,** such as daily inspection reports, and which government fleets they cover.
- **Building rules beyond Utah's,** including elevator and boiler certificates.
- **A federal building maintenance system.** All three building requests came from local agencies.
