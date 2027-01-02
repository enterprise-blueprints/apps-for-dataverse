# Columns: the Property foundation and Asset Management

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Agency property design](agency-property.md) · [Facilities maintenance and Fleet design](facilities-maintenance-and-fleet.md) · [Facilities and Fleet columns](facilities-and-fleet-columns.md) · [Core's columns](core-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers the first part of step 10 in the build order: the Property foundation, and all three rounds of Asset Management. That's 28 tables and 466 columns, with 37 new choices. [Facilities Maintenance and Fleet](facilities-and-fleet-columns.md) have their own page.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** Every approved table is here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **Testing it against real rules adds two tables.** One lists who gets offered unneeded property, in what order and for how many days. The other keeps each notice about a loss, because the police, the privacy office and the auditor each have their own deadline.
- **Every table says what its name shows.** A lookup shows the name to everyone, so no name here holds a person's name or an accusation.
- **What a repair cost in labor is hidden.** On a job one person did, it would show what they're paid.
- **Nobody types a total or a latest date.** Flows work out the last count, the last meter reading and the number of differences. People type some of those today.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means it's in Asset Management today, sometimes under another name, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

A user or team owns every table here, except the ones marked as the agency's. A part has the same owner as its parent unless it says otherwise.

### What a name shows

Every table also has a Name, and each table below starts by saying what's in it. There are three kinds:

| Kind | Used for | Who fills it in |
| --- | --- | --- |
| **A title** | Lists and lasting things, such as a type or a plan | Someone types it |
| **A number** | Requests, reports and jobs | Dataverse numbers it, and a rule [copies the number to the name](legal-matters-test.md#a-matters-name) |
| **Parts** | Rows that only make sense with their parent, such as one item on a request | A rule puts it together from other columns |

A name never holds a person's name, with two approved exceptions: [Authorized Driver](facilities-and-fleet-columns.md#authorized-driver) and [Board Member](boards-and-commissions-columns.md#board-member).

This is a first try at the [check of name columns](../backlog.md#field-cleanup) in the backlog. *Added January 1, 2027:* the [page for every table](name-columns.md) is approved. It changes two things here. Most numbers don't need the rule, because the name column numbers itself. A table that nothing points to starts with a number, even if it says parts below. Copying a number has been tested. Putting a name together from other records hasn't.

## The Property foundation: assets

These four tables come with Asset Management.

### Asset

**The property office's team owns it.** One row is one item, or one group of identical things, such as 30 chairs. Asset has 31 columns today besides its name, and several say the same thing twice.

**Name:** parts. The asset number and the short description, such as "10432 Laptop". Keep the description plain for a weapon or anything else sensitive.

| Column | Type | Notes |
| --- | --- | --- |
| Asset Number, R, M | Text, numbered automatically | |
| Short Description, R, M | Text | Today's names move here |
| Description, M | Long text | |
| Asset Type, R, M | Lookup to Asset Type | |
| Parent Asset, M | Lookup to Asset | The larger item it belongs to |
| Quantity, R, M | Decimal | Usually 1 |
| Manufacturer, Model | Text | |
| Product, M | Lookup to Core's Product | Related Product today |
| Serial Number, M | Text | Takes Service Tag's values too |
| Barcode, RF Tag, M | Text | What's on the label |
| Label Attached Date | Date | |
| Asset Condition, M | Choice, moved as it is | |
| Asset Status, R, M | Choice, moved with [changes](#choices) | |
| Location, M | Lookup to Core's Location | Where it is now. Replaces two columns. |
| Location Note, M | Text | Never a home address |
| Is Off Site | Yes or no | Worked out from the assignment |
| Organization Unit, R, M | Lookup | The office that uses it |
| Custodian Person, P | Lookup to Contact | Worked out from the office's Property Custodian |
| Current Assignment, M | Lookup to Asset Assignment | Worked out |
| Ownership Type, R, M | Choice, moved as it is | From Asset Owner |
| Title Holder Account, P, M | Lookup to Account | Empty when it's the agency. From Asset Owner. |
| Return To Owner By Date | Date | For a lease or a loan |
| Acquired Date, R, M | Date | Replaces two columns |
| In Service Date, M | Date | |
| Acquisition Cost, M | Money | Unit Cost today |
| Cost Is Estimated | Yes or no | For a gift, or when the invoice is gone |
| Useful Life Years, M | Whole number | Starts from the type |
| Finance System Number | Text | |
| Holds Data, R | Yes or no | Starts from the type |
| Asset Criticality | New choice | Life Safety, Essential, Important, Routine |
| Warranty End Date | Date | |
| Latest Meter Reading | Decimal | Worked out from the last accepted reading |
| Latest Reading Date | Date | Worked out |
| Out Of Service Since Date Time | Date and time | Worked out from the open work order |
| Last Counted Date, M | Date | Worked out from the last count that found it |
| Replacement Due Date | Date | A flow suggests it from the type, and someone can change it |
| Replacement Cost | Money | |
| Disposed Date | Date | Worked out |

### Asset Type

**The agency owns it.** Asset Category's rows move here as parent types. Fleet [adds four columns](facilities-and-fleet-columns.md#links-and-columns-these-modules-add).

**Name:** a title, such as "Laptop".

| Column | Type | Notes |
| --- | --- | --- |
| Parent Asset Type, M | Lookup to Asset Type | |
| Description, M | Long text | |
| Class Code | Text | The state's or the finance system's code |
| Asset Tracking Rule, R, M | New choice | Always, At Or Above A Cost, Not Tracked. A yes or no today. |
| Tracking Cost Limit | Money | Such as $300 for laptops |
| Capitalization Threshold, M | Money | |
| Needs Label, R | Yes or no | |
| Count Every Months | Whole number | |
| Holds Data, R | Yes or no | |
| Default Useful Life Years, M | Whole number | |
| Default Asset Criticality | Asset Criticality | |
| Meter Unit | New choice | Miles, Hours, Cycles. Empty when it has no meter. |

### Asset Assignment

**The office that handed it out owns it.** The person who has it can see it. It moves from Asset Management.

**Name:** parts. The asset number and the start date. The person's name stays out.

| Column | Type | Notes |
| --- | --- | --- |
| Asset, R, M | Lookup to Asset | |
| Assigned To Person, P, M | Lookup to Contact | One of these three is filled in |
| Assigned To Organization Unit, M | Lookup | |
| Assigned To Account, P | Lookup to Account | A contractor |
| Agreement | Lookup to Core's Agreement | What the contractor holds it under |
| Assignment Purpose, M | Long text | |
| Assignment Date, R, M | Date | |
| Expected Return Date, M | Date | |
| Can Leave The Site, R | Yes or no | |
| Off Site Approved By, P | Lookup to User | |
| Off Site Approval Date | Date | |
| Signed Date | Date | When they signed for it |
| Document | Lookup to Core's Document | The signed form |
| Condition When Given, Condition When Returned | Asset Condition | |
| Assignment Status, R, M | Core's choice | |
| Actual Return Date, M | Date | |
| Return Received By, P | Lookup to User | |
| Item Held | Lookup to Core's Item Held | Worked out. A flow writes both. |

### Real Property

**The office that looks after the agency's land and buildings owns it.** One row is a piece of land, a building or a structure.

**Name:** a title, such as "Main Library".

| Column | Type | Notes |
| --- | --- | --- |
| Real Property Number, R | Text, numbered automatically | |
| Real Property Kind, R | New choice | Land, Building, Part Of A Building, Structure |
| Parent Real Property | Lookup to Real Property | Such as the land a building stands on |
| Location, R | Lookup to Core's Location | Rooms are locations inside it |
| Subject Site | Lookup to Core's Subject Site | It has the parcel number |
| Organization Unit, R | Lookup | The office responsible for it |
| Ownership Type, R | Choice | The same one the asset uses |
| Title Holder Account, P | Lookup to Account | Empty when it's the agency |
| Agreement | Lookup to Core's Agreement | The lease |
| Real Property Use, R | New choice | Office, Public Service, Storage, Shop Or Plant, Laboratory, Housing, Park Or Open Space, Road Or Right Of Way, Vacant, Other |
| Size, R | Decimal | |
| Size Unit, R | New choice | Square Feet, Acres, Linear Feet |
| Year Built | Whole number | |
| Asset Condition | Choice | |
| Acquired Date | Date | |
| Acquisition Cost | Money | |
| Replacement Cost | Money | Copied from the last assessment |
| Federal Award Number | Text | |
| Federal Share Percent | Decimal | |
| Finance System Number | Text | |
| Real Property Status, R | New choice | Planned, In Use, Not In Use, Being Given Up, Given Up |
| Last Checked Date | Date | When someone last confirmed this row is right |

## The Property foundation: work orders

These nine tables come with Facilities Maintenance. Fleet uses them too.

### Maintenance Plan

**The office that does the upkeep owns it.** It merges Asset Inspection Requirement and Asset Service Type. A flow works out the next date for each asset from its last work order, so a plan for a type needs no list of assets.

**Name:** a title, such as "Monthly generator test".

| Column | Type | Notes |
| --- | --- | --- |
| Description, M | Long text | |
| Asset Type, M | Lookup to Asset Type | One of these three is filled in |
| Asset, M | Lookup to Asset | |
| Location | Lookup to Core's Location | |
| Work Order Kind, R | New choice | Repair, Planned Upkeep, Inspection Or Test, Installation, Moving Or Setup, Safety Recall, Other |
| Schedule Frequency, M | Core's choice | |
| Every Days, M | Whole number | When the frequency doesn't fit |
| Every Meter Units | Decimal | Whichever comes first |
| Season Start Month, Season End Month | Whole number | No work gets created outside them |
| Counts From, R | New choice | The Due Date, The Day It Was Done |
| Create Days Ahead, R | Whole number | |
| Is Required By Law, R | Yes or no | |
| Legal Authority, M | Lookup | Regulatory Authority today |
| Can Be Deferred, R | Yes or no | |
| Estimated Hours | Decimal | |
| Estimated Cost | Money | |
| Safety Steps | Long text | Such as shutting off the power first |
| Document | Lookup to Core's Document | The manual |
| Effective Start Date, R; Effective End Date | Date | |

### Maintenance Plan Step

**Name:** a title. The thing to do or check, in a few words.

| Column | Type | Notes |
| --- | --- | --- |
| Maintenance Plan, R | Lookup | |
| Step Order, R | Whole number | |
| Instructions | Long text | |
| Check Kind, R | New choice | Done Or Not, Pass Or Fail, Number |
| Lowest Allowed, Highest Allowed | Decimal | For a number |
| Is Required, R | Yes or no | |

### Maintenance Request

**The maintenance coordinator's team owns it.** The person who sent it can read it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, R | Text, numbered automatically | |
| Reported Date Time, R | Date and time | |
| Requested By Person, R, P | Lookup to Contact | |
| Organization Unit | Lookup | |
| Location | Lookup to Core's Location | A location or an asset is filled in |
| Location Note | Text | Such as "by the back door" |
| Asset | Lookup to Asset | |
| What Is Wrong, R | Long text | |
| Someone Could Get Hurt, R | Yes or no | It goes to the top of the list |
| Maintenance Trade | New choice | Electrical, Plumbing, Heating And Cooling, Fire And Life Safety, Security, Elevator, Structure, Grounds, Cleaning, Vehicle, Other. The coordinator sets it. |
| Maintenance Request Status, R | New choice | New, Accepted, Duplicate, Turned Down, Withdrawn, Done |
| Duplicate Of Request | Lookup to Maintenance Request | |
| Work Order | Lookup to Work Order | Several requests can share one |
| Answer | Long text | What the person was told |
| Closed Date | Date | Worked out |

### Work Order

**Whoever does the work next owns it:** the coordinator's team, then the crew or technician, then the person who checks it. It's Asset Service Record today, with 20 columns.

**Name:** parts. The number and the title.

| Column | Type | Notes |
| --- | --- | --- |
| Work Order Number, R | Text, numbered automatically | |
| Work Title, R, M | Text | Today's names move here |
| Description, M | Long text | |
| Work Order Kind, R, M | Choice | The same one a plan uses |
| Maintenance Trade | Choice | |
| Priority, R | Core's choice | |
| Asset, M | Lookup to Asset | An asset or a location, never both |
| Location, M | Lookup to Core's Location | Service Location today |
| Real Property | Lookup | Worked out from the location, to add up a building's costs |
| Maintenance Plan | Lookup | |
| Parent Work Order | Lookup to Work Order | |
| Requested Date Time, R, M | Date and time | |
| Respond By Date Time | Date and time | Worked out from the target, then kept |
| Responded Date Time | Date and time | |
| First Due Date | Date | Copied when the work order is made, then locked |
| Due Date, R | Date | |
| Assigned To Person, P | Lookup to Contact | |
| Service Provider Account, P, M | Lookup to Account | An outside shop |
| Service Provider Contact, P, M | Lookup to Contact | |
| Estimated Cost | Money | |
| The approval | Four columns | When the estimate is over the agency's limit |
| Is Under Warranty | Yes or no | Starts from the asset's warranty date |
| Work Order Status, R, M | New choice | New, Assigned, In Progress, Waiting, Work Done, Finished, Canceled |
| Waiting Reason | New choice | Parts, Outside Shop, Getting In, Money, Approval, Weather, Other |
| Waiting Note | Long text | Asked for after 30 days. The number is a setting. |
| Start Date Time, M | Date and time | |
| Work Done Date Time, M | Date and time | |
| Work Done, M | Long text | |
| Out Of Service Start Date Time, Out Of Service End Date Time | Date and time | The time the asset couldn't be used |
| Expected Return Date Time, M | Date and time | |
| Meter Reading, M | Lookup to Meter Reading | A number today |
| Confirmed By, P | Lookup to User | Not the person who did the work |
| Confirmed Date | Date | |
| Bill To Organization Unit | Lookup | Empty when nobody else pays |
| Hours Worked | Decimal | Worked out from Core's Time Entry |
| Labor Cost | Money, a hidden column | Worked out by a flow. On a small job it shows someone's pay. |
| Other Cost, M | Money | Worked out from the cost rows |

### Work Order Check

**Name:** parts. The step's order and title.

| Column | Type | Notes |
| --- | --- | --- |
| Work Order, R | Lookup | |
| Maintenance Plan Step | Lookup | |
| Step Order, R | Whole number | Copied, so changing the plan doesn't change old work |
| Instructions | Long text | Copied |
| Check Result, R | New choice | Not Checked, Done, Pass, Fail, Doesn't Apply |
| Number Found | Decimal | |
| Notes | Long text | |
| Checked By, P | Lookup to User | |
| Checked Date Time | Date and time | |
| Follow Up Work Order | Lookup to Work Order | What a failed check led to |

### Work Order Cost

It's Asset Cost Entry today. The agency's own labor stays in Core's Time Entry.

**Name:** a title. What was bought, in a few words.

| Column | Type | Notes |
| --- | --- | --- |
| Work Order, R | Lookup | Today a cost points to the asset. Each old cost gets a work order. |
| Work Order Cost Kind, R, M | New choice | Part, Outside Shop, Rental, Fee, Other |
| Description, M | Long text | |
| Quantity | Decimal | |
| Unit Cost | Money | |
| Amount, R, M | Money | |
| Cost Date, R, M | Date | |
| Vendor Account, P, M | Lookup to Account | |
| Invoice Number, M | Text | The same number twice from one vendor is a warning |
| Invoice Checked By, P | Lookup to User | |
| Invoice Checked Date | Date | |
| Adds To Value, M | Yes or no | Capitalizable today |
| Funding Source | Lookup | |
| Financial Classification | Lookup | |
| Emergency | Lookup to Core's Emergency | |

### Maintenance Deferral

**The person who asked for the delay owns it.** It's locked once it's approved. None can be made when the plan says it can't wait.

**Name:** parts. The work order's number and the new date.

| Column | Type | Notes |
| --- | --- | --- |
| Work Order, R | Lookup | |
| Deferral Count | Whole number | Worked out. A second one gets flagged. |
| Old Due Date, R | Date | Copied and locked |
| New Due Date, R | Date | |
| Deferral Reason, R | New choice | No Parts, No Staff, No Money, Can't Get In, Not In Use, Waiting For Larger Project, Other |
| Explanation, R | Long text | |
| What Could Go Wrong | Long text | |
| The approval | Four columns | Not the person who asked |

### Meter Reading

**The office that uses the asset owns it.** An old number is never typed over. A correction is a new row.

**Name:** parts. The asset number and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Asset, R | Lookup | |
| Reading Date Time, R | Date and time | |
| Reading, R | Decimal | In the type's unit |
| Meter Reading Source, R | New choice | Typed In, Work Order, Vehicle Trip, Fuel Purchase, Tracking System |
| Read By Person, P | Lookup to Contact | |
| Meter Was Replaced | Yes or no | So a lower number is right |
| Meter Reading Status, R | New choice | Accepted, Needs A Look, Rejected, Corrected |
| Corrects Meter Reading | Lookup to Meter Reading | |
| Correction Reason | Long text | |

### Internal Charge

**The office that did the work owns it.** It's locked once it's sent, so a fix is a new row.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Internal Charge Number, R | Text, numbered automatically | |
| Providing Organization Unit, R | Lookup | |
| Charged Organization Unit, R | Lookup | |
| Internal Charge Kind, R | New choice | Work, Assigned Vehicle, Shared Vehicle, Fuel, Accident Or Damage, Correction, Other |
| Description, R | Long text | |
| Period Start Date, R; Period End Date, R | Date | |
| Work Order | Lookup | |
| Asset | Lookup | |
| Quantity | Decimal | Such as miles or days |
| Rate Used | Money | Copied and locked |
| Amount, R | Money | Below zero for money back |
| Billing Code, R | Text | Copied and locked |
| Financial Classification | Lookup | |
| Internal Charge Status, R | New choice | Draft, Checked, Sent, Disputed, Settled, Canceled |
| Checked By, P | Lookup to User | |
| Checked Date, Sent Date, Settled Date | Date | |
| Finance Reference Number | Text | |
| Dispute Reason | Long text | |
| Corrects Internal Charge | Lookup to Internal Charge | |

## Asset Management: first round

Six tables. The design's seventh, Asset Assignment, moved to the foundation.

### Asset Acquisition

**The property office's team owns it.** One row is one delivery.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Acquisition Number, R | Text, numbered automatically | |
| Asset Acquisition Type, R, M | Choice, as it is | |
| Supplier Account, P, M | Lookup to Account | Or the giver |
| Purchase Order Number, M | Text | |
| Agreement | Lookup to Core's Agreement | A lease, loan or gift |
| Invoice Number, M | Text | |
| Invoice Date, M | Date | |
| Total Cost, M | Money | |
| Quantity Ordered | Whole number | |
| Quantity Received, R | Whole number | |
| Assets Recorded | Whole number | Worked out. Fewer than were received shows a warning. |
| Received Date, R, M | Date | |
| Received By Person, P, M | Lookup to Contact | |
| Location | Lookup to Core's Location | Where it arrived |
| Checked By, P | Lookup to User | Not the person who received it |
| Checked Date | Date | |
| Problem Found | Long text | Short, damaged or wrong |
| Warranty End Date, M | Date | Copied to each asset |
| Emergency | Lookup to Core's Emergency | |
| Document | Lookup to Core's Document | |

### Asset Funding

One fund's share of one asset. It replaces a text column on the acquisition.

**Name:** parts. The asset number and the fund.

| Column | Type | Notes |
| --- | --- | --- |
| Asset, R | Lookup | |
| Funding Source, R, M | Lookup to Core's Funding Source | Text today |
| Financial Classification | Lookup | |
| Amount, R | Money | |
| Percent Of Cost | Decimal | Worked out |
| Is Federal Money, R | Yes or no | |
| Federal Award Number | Text | |
| Federal Share Percent | Decimal | |
| Awarding Agency Account, P | Lookup to Account | Who to ask before disposal |

### Property Custodian

**The property office's team owns it.** One row is one person answering for one office or place.

**Name:** parts. The office or place, and the start date.

| Column | Type | Notes |
| --- | --- | --- |
| Custodian Person, R, P | Lookup to Contact | |
| Organization Unit | Lookup | At least one of these two is filled in |
| Location | Lookup to Core's Location | |
| Is Backup, R | Yes or no | |
| Appointed By, P | Lookup to User | |
| Document | Lookup to Core's Document | The signed appointment |
| Start Date, R; End Date | Date | |

### Asset Request

**The person who asked owns it until they send it.** Then it goes to the custodian it's coming from, and the one it's going to.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, R | Text, numbered automatically | |
| Asset Request Kind, R | New choice | Move, Give To Another Office, Take Off Site, Turn In |
| Requested By Person, R, P | Lookup to Contact | |
| Request Reason, R | Long text | |
| From Organization Unit, From Location | Lookups | |
| To Organization Unit, To Location | Lookups | |
| To Person, P | Lookup to Contact | |
| Off Site Place Kind | New choice | Home, Travel, Another Agency, Contractor, Event, Other. Never the address. |
| Needed By Date | Date | |
| Return By Date | Date | |
| The approval | Four columns | Not the person who asked |
| Accepted By, P | Lookup to User | The new custodian. The old one answers for it until then. |
| Accepted Date | Date | |
| Refused Reason | Long text | |
| Asset Request Status, R | New choice | Draft, Sent, Approved, On The Way, Accepted, Turned Down, Withdrawn |

### Asset Request Item

**Name:** parts. The request's number and the asset's.

| Column | Type | Notes |
| --- | --- | --- |
| Asset Request, R | Lookup | |
| Asset, R | Lookup | |
| Asset Condition | Choice | On arrival |
| Asset Request Item Result, R | New choice | Waiting, Arrived, Didn't Arrive, Refused |
| Asset Assignment | Lookup | What it led to |
| Notes | Long text | |

### Asset Custody Event

**The property office's team owns it. Only flows write it,** and nobody can change a row. Today people type it.

**Name:** parts. The asset number, what happened and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Asset, R, M | Lookup | |
| Asset Custody Event Type, R, M | Choice, as it is | |
| Event Date Time, R, M | Date and time | |
| From Person, To Person, P, M | Lookups to Contact | |
| From Organization Unit, To Organization Unit, M | Lookups | |
| From Location, To Location, M | Lookups | |
| Asset Assignment | Lookup | |
| Asset Request | Lookup | |
| Recorded By, P, M | Lookup to User | A contact today |
| Notes, M | Long text | Takes Verification Method's values too |

## Asset Management: second round

### Physical Inventory

**The person running the count owns it.** It's Asset Audit today.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Inventory Number, R | Text, numbered automatically | |
| Physical Inventory Kind, R, M | Choice, with [changes](#choices) | Audit Type today |
| Description, M | Long text | |
| Scope Organization Unit, M | Lookup | At least one of these three is filled in |
| Scope Location, M | Lookup | |
| Scope Asset Type | Lookup | |
| Due Date | Date | |
| Start Date, End Date, M | Date | |
| List Frozen Date Time | Date and time | Worked out when the lines are made |
| Counted By Person, P, M | Lookup to Contact | Auditor today |
| Counter Is Custodian | Yes or no | Worked out. A setting says whether it's allowed. |
| Counter Reason | Long text | Why the custodian counted their own property |
| Items Expected, Items Found, Differences, M | Whole number | Worked out from the lines. People type them today. |
| Physical Inventory Status, R, M | New choice | Planned, Counting, Fixing Differences, Ready To Sign, Signed, Canceled |
| Signed By, P | Lookup to User | |
| Signed Date | Date | |
| Document | Lookup to Core's Document | |

### Physical Inventory Line

It's Asset Audit Item today. What was expected is copied when the list freezes, then locked.

**Name:** parts. The count's number and the asset's.

| Column | Type | Notes |
| --- | --- | --- |
| Physical Inventory, R, M | Lookup | |
| Asset, M | Lookup | Empty when an item turns up with no record |
| Item Found Description | Text | For an item with no record |
| Expected Location, Found Location, M | Lookups | |
| Expected Holder Person, Found Holder Person, P, M | Lookups to Contact | |
| Expected Condition, Found Condition, M | Asset Condition | |
| Verification Status, M | Core's choice | Empty until it's counted |
| Asset Discrepancy Type, M | Choice, as it is | |
| Inventory Count Method | New choice | Scanned, Seen, Photo From The Holder, Holder Confirmed |
| Counted By Person, P, M | Lookup to Contact | |
| Counted Date Time, M | Date and time | |
| Finding, M | Long text | |
| Resolution, M | Long text | |
| Resolution Date, M | Date | |
| Asset Loss Report | Lookup | What a missing item led to |

### Asset Loss Report

**The property officer looking into it owns it.** Few people can open it, because it can name someone who's blamed.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Loss Report Number, R | Text, numbered automatically | |
| Asset Loss Kind, R | New choice | Missing, Stolen, Damaged, Destroyed |
| Noticed Date, R | Date | The deadlines start here |
| Reported By Person, R, P | Lookup to Contact | |
| Reported Date, R | Date | |
| Organization Unit, R | Lookup | |
| Last Known Location | Lookup to Core's Location | |
| What Happened, R | Long text | |
| Where They Looked | Long text | |
| Search Finished Date | Date | |
| Finish By Date, R | Date | Such as 60 days |
| Investigated By, P | Lookup to User | Not the custodian |
| Finding | Long text | |
| Loss Responsibility | New choice | No One, Carelessness, On Purpose, Contractor, Couldn't Tell |
| Responsible Person, Responsible Account, P | Lookups | |
| Response From Person | Long text | Their side, before anyone decides |
| Debt | Lookup to Debt, in Fees and Debts | When someone has to pay for it |
| Agency Loss | Lookup to Core's Agency Loss | What it cost, and the insurer's number *Changed January 1, 2027.* It replaces Insurance Claim Number. |
| The approval | Four columns | To write it off. Not the custodian or the person responsible. |
| Asset Loss Report Status, R | New choice | Searching, Looking Into It, Waiting For Approval, Written Off, Found, Closed |
| Closed Date | Date | |

### Asset Loss Report Item

**Name:** parts. The report's number and the asset's.

| Column | Type | Notes |
| --- | --- | --- |
| Asset Loss Report, R | Lookup | |
| Asset, R | Lookup | Its status changes when the report opens |
| Value At Loss | Money | |
| Held Private Data, R | New choice in Core, Yes No Not Sure | Yes, No, Not Sure |
| Data Was Locked | Yes or no | Encrypted, so nobody can read it |
| Asset Loss Item Outcome, R | New choice | Still Missing, Found, Repaired, Written Off |
| Found Date | Date | |
| Found Location | Lookup to Core's Location | |

### Asset Loss Notice

New. One row is one office that has to be told, and by when. A flow adds the usual ones when the report opens.

**Name:** parts. The report's number and who's told.

| Column | Type | Notes |
| --- | --- | --- |
| Asset Loss Report, R | Lookup | |
| Loss Notice Recipient, R | New choice | Police, Privacy Office, State Auditor, Surplus Office, Awarding Agency, Insurer, Human Resources, Agency Head, Other |
| Recipient Account, P | Lookup to Account | |
| Due Date | Date | |
| Sent Date | Date | |
| Sent By, P | Lookup to User | |
| Reference Number | Text | Such as the police report's |
| Not Needed Reason | Long text | |
| Document | Lookup to Core's Document | |

## Asset Management: third round

### Asset Disposal

**The property officer owns it.** It's Asset Disposition today, with one asset on each row. Here it's a group of items leaving together.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Disposal Number, R | Text, numbered automatically | |
| Description, M | Long text | |
| Asset Disposition Reason, R, M | Choice, as it is | |
| Asset Disposition Type, M | Choice, with [changes](#choices) | How it leaves. Filled in once that's known. |
| Declared Unneeded By, P | Lookup to User | |
| Declared Unneeded Date | Date | |
| No Value Finding | Long text | In writing, to skip the offers |
| No Value Found By, P | Lookup to User | |
| No Value Approved By, P | Lookup to User | Someone else, who doesn't answer for the item |
| No Value Approval Date | Date | |
| Outside Authorization Number | Text | When a central office has to agree |
| The approval, M | Four columns | Only Approved By and the date exist today |
| Recipient Person, Recipient Account, P, M | Lookups | |
| Handed Over By, P | Lookup to User | |
| Handed Over Date, M | Date | |
| Sale Price, M | Money | |
| Disposal Cost, M | Money | |
| Proceeds Funding Source | Lookup to Core's Funding Source | Where the money went |
| Finance Reference Number | Text | |
| Environmental Rules Met, M | Yes or no | |
| Asset Disposal Status, R | New choice | Draft, Being Offered, Waiting For Approval, Approved, Handed Over, Closed, Canceled |
| Document | Lookup to Core's Document | The signed receipt |

### Asset Disposal Item

**Name:** parts. The disposal's number and the asset's.

| Column | Type | Notes |
| --- | --- | --- |
| Asset Disposal, R | Lookup | |
| Asset, R, M | Lookup | |
| Asset Condition | Choice | |
| Fair Market Value | Money | |
| Value Basis | Text | How someone worked it out |
| Sale Amount | Money | This item's part of the price |
| Data Wipe Status, R | New choice | Not Needed, Waiting, Wiped, Drive Destroyed. Only yes or no today. |
| Data Wipe Method | Text | |
| Data Wiped By Person, P | Lookup to Contact | |
| Data Wiped Date | Date | |
| Data Wipe Checked By, P, M | Lookup to User | Someone else. Data Sanitization Verified today. |
| Certificate Number, M | Text | Certificate Of Destruction today |
| Label Removed Date | Date | |
| Awarding Agency Asked Date | Date | When federal money paid for it |
| Awarding Agency Answer Date | Date | |
| Awarding Agency Instructions | Long text | |
| Awarding Agency Share | Money | What the agency owes |
| Share Paid Date | Date | |

### Asset Disposal Offer

**Name:** parts. The disposal's number and who it's offered to.

| Column | Type | Notes |
| --- | --- | --- |
| Asset Disposal, R | Lookup | |
| Offer Order, R | Whole number | |
| Disposal Offer Group, R | New choice | This Agency, Other Agencies, Local Governments And Nonprofits, Schools Or Prisons, The Public |
| Asset Disposal Rule | Lookup | The rule it follows |
| Start Date, R; End Date, R | Date | The end is worked out from the rule |
| Asking Price | Money | |
| Listing URL | Link | |
| Requested By Account, P | Lookup to Account | Who wants it |
| Requested By Person, P | Lookup to Contact | |
| Requested Date | Date | |
| Disposal Offer Result, R | New choice | Open, Taken, Nobody Wanted It, Canceled |

### Asset Disposal Rule

New. **The agency owns it.** Each row is one group that has to be asked, and for how long. The approved design says the days have to be data, and gives them no place to live.

**Name:** a title, such as "Offer to state agencies".

| Column | Type | Notes |
| --- | --- | --- |
| Offer Order, R | Whole number | |
| Disposal Offer Group, R | Choice | |
| Days Open, R | Whole number | |
| Counts Business Days, R | Yes or no | |
| Asset Type | Lookup | Empty when it covers everything |
| Lowest Value | Money | Below this, the offer isn't needed |
| Legal Authority | Lookup | |
| Citation Section | Text | |
| Effective Start Date, R; Effective End Date | Date | |

## Choices

**37 new choices.** Three that exist change, and some move:

| Choice | Change |
| --- | --- |
| Asset Status | Gains Installed, for a boiler or a door. Lost / Stolen becomes Missing, because nobody knows which at first. Pending Disposition becomes Pending Disposal. |
| Asset Audit Type | Becomes Physical Inventory Kind. Annual Audit and Regulatory Audit go, and Change Of Custodian joins. |
| Asset Disposition Type | Gains Trade In |
| Asset Condition, Asset Status and Asset Ownership Type | Move to the Property foundation, because its tables use them |

**Two go:** Work Order Cost Kind replaces Asset Cost Type, and nothing uses Asset Depreciation Method. The module also stops using Core's Payment Status and Action Status, which stay for others.

## What goes away

| Today | What happens to it |
| --- | --- |
| Asset Category, Asset Owner, Asset Service Type, Asset Inspection Requirement | Their rows move to Asset Type, Asset and Maintenance Plan, as approved |
| Current Location, Asset Category, Asset Acquired Date Time and Purchased Date on Asset | Each repeats another column |
| Current Owner, Depreciation Method, Estimated Value, Is Disposable, Requires Inspection on Asset | Ownership is on the asset, the finance system does depreciation, and a plan covers inspections. An estimated value moves to the cost, marked as estimated. |
| Is Current on Asset Assignment | The status and return date say it |
| Payment Status on Asset Acquisition | The finance system knows it |
| Compliance Framework on Asset Inspection Requirement | The law is enough |
| Notes on each table | They move to the description, or to the timeline when there isn't one |

## Links and columns these add

| Table | Gains |
| --- | --- |
| Asset | Asset Acquisition, from Asset Management |
| Time Entry, in Core | Work Order, from the Property foundation |
| Disbursement, in Core | Asset Disposal Item, from Asset Management, for the share owed on a grant |

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Federal grants](https://www.law.cornell.edu/cfr/text/2/200.313):** a description, serial number, who paid and the award number, who has title, the date, the cost, the federal share, and the location, use and condition | Yes, except "use". The office and the assignment's purpose come closest. |
| The date it was disposed of, and the price | Yes |
| A count every two years, compared with the records | Yes |
| Every loss investigated, and the awarding agency told when it affects the program | Yes, with the new notice |
| Asking for instructions before disposal, and going ahead after 120 days without them | Yes. A flow can count the days. |
| **[Washington](https://ofm.wa.gov/wp-content/uploads/2026/05/30.40.pdf):** 19 facts about each item | 17 have a place. Depreciation and salvage value stay in the finance system. |
| The maker's name, a class code and the state's approval number for a disposal | Yes. All three were added by this test. |
| Laptops tracked from $300, other computers from $1,000, and weapons always | Yes. The rule and the limit were added by this test. |
| **[Minnesota](https://mn.gov/admin/assets/Property%20Management%20Reporting%20and%20Accountability%20Policy_tcm36-764431.pdf):** a numbered label where it can be done, and no label left on when it goes | Yes. Both dates were added by this test. |
| A supervisor's approval, and a signed agreement, before something leaves the workplace | Yes |
| The privacy office told at once, police after five business days, and a report in 30 days | Yes, with the new notice |
| Things staff bring from home | No. They aren't the agency's. |
| Goods kept in stock, counted every year | No. That's Supplies and stockrooms. |
| **[Georgia](https://doas.ga.gov/surplus-property/disposal-methods):** five business days for eligible groups, then the public | Yes, with the new rule table |
| **[Texas](https://fmx.cpa.texas.gov/fmx/pubs/spaproc/ch2/2_19.php):** state agencies come first, even if someone else asks sooner | Partly. The offer keeps one request, so someone has to hold back a sooner one until the period ends. |
| **[Federal agencies](https://www.govinfo.gov/content/pkg/FR-2025-12-16/html/2025-22915.htm):** a written finding of no value, approved by someone who doesn't answer for the item | Yes. The approval was added by this test. |
| **[Utah](https://dfcm.utah.gov/wp-content/uploads/Facility-Maintenance-Standards-2026.pdf):** eight facts about each repair, including the category, crew, cost and notes | Yes. The category was added by this test. |
| A reason on any work order older than 30 days | Yes |
| Costs for each building, including utilities, custodians and rent | Partly. Repairs add up by building. The rest is in the finance system. |

**And against what auditors and buyers asked for:**

| What they asked for | This design |
| --- | --- |
| [El Paso](https://www.utsystem.edu/sites/default/files/documents/ut-system-reports/2026/utep-keck-center-inventory-report/utep-keck-center-inventory-report.pdf): new items that got a tag but no record | Yes. The two totals on the acquisition were added by this test. |
| [Veterans Affairs](https://www.vaoig.gov/sites/default/files/reports/2026-06/vaoig-25-02834-142_final.pdf): loss reports finished in 60 days | Yes |
| [Virginia](https://www.osig.virginia.gov/media/governorvirginiagov/office-of-the-state-inspector-general/pdf/Facilities-Maintenance-Audit-Report.pdf): a reason for each deferral, and warranties used | Yes. The warranty was added by this test. |
| [Scottsdale](https://www.scottsdaleaz.gov/docs/default-source/scottsdaleaz/auditor/2026-reports/fleet-maintenance-audit-2603.pdf?sfvrsn=c5047a62_1): planned work and repairs measured apart | Yes, by the kind of work order |
| [Roseville](https://www.rcsdk8.org/sites/main/files/file-attachments/rfp_19-900_fixed_asset_inventory__asset_management_system.pdf): a tag, funding codes, the room, the person, and where it's been | Yes |
| Depreciation, book value and the check number | No. The finance system has them. |
| [Cleveland Public Library](https://cpl.org/wp-content/uploads/rfp-2025_11_05-CMMS_WOMS.pdf): safety steps, checklists, and smaller jobs under a larger one | Yes. The safety steps and the parent were added by this test. |
| Its parts stock and offline phone app | No for parts. Offline hasn't been tried. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Asset Loss Notice, new | Each office that's told has its own deadline and reference number |
| Asset Disposal Rule, new | The order and the days differ by state, and changed for federal agencies in 2025 |
| Disposal, Disposal Item and Disposal Offer start with "Asset" | Real property and records are disposed of too |
| Loss Report starts with "Asset", and Inventory Line with "Physical" | The same reason |
| The asset doesn't say who holds it | The assignment does. A copy on the asset would show it to everyone who reads the list. |
| Labor cost is hidden | It can show someone's pay. The [formula column rule](legal-matters-test.md#decisions) means a flow has to fill it in. |
| A count's kinds lose their audit names | An audit is something else, as the design says |

## Decisions

Every decision is approved.

1. **Build the Property foundation's 13 tables with these columns.** *Approved.*
2. **Build Asset Management's 13 approved tables with these columns.** *Approved.*
3. **Add Asset Loss Notice and Asset Disposal Rule.** *Approved.* Without the first, the loss report would need dates and numbers for each office. Without the second, staff would have to remember the days.
4. **Say what each table's name shows,** and keep people's names out of it. *Approved.* I'd make this the rule for every module, once the backlog's check is done.
5. **Hide labor cost on a work order,** and show the hours. *Approved.*
6. **Leave who holds an item off the asset.** *Approved.* People who may see assignments can still see it.
7. **Put "Asset" in front of the loss and disposal tables.** *Approved.*
8. **Add the 37 new choices,** and change the three that exist. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** Test names built from other records first, since 15 of these tables rely on them, and eight more in [Fleet and Facilities Maintenance](facilities-and-fleet-columns.md).
- **Whether a name keeps up when its parts change.** If an asset's description changes, every name that uses it goes stale.
- **Moving the old rows.** Each old cost and service record needs a work order, and I haven't written the steps.
- **Weapons.** Some rules ask for much more than a serial number.
- **Whether hiding labor cost is enough.** Someone who sees the hours and the total bill to another office could work it out.
- **Other states.** The rules come from Washington, Minnesota, Texas, Georgia, Utah and the federal government.
- **Forms, views, roles and flows.** Those come with the build.
