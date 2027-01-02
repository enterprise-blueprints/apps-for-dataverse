# Columns: Facilities Maintenance and Fleet

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [The design](facilities-maintenance-and-fleet.md) · [Property foundation and Asset Management columns](property-columns.md) · [Core's columns](core-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers the rest of step 10 in the build order: two new modules on the [Property foundation](property-columns.md). That's 16 tables and 236 columns, with 24 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds, with no new tables.** All the rounds of both modules are here.
- **Most of the work is in the foundation.** The request, the work order and the deferral are on the [other page](property-columns.md#the-property-foundation-work-orders).
- **A take-home approval can name a position,** because [federal rules](https://www.gsa.gov/policy-regulations/policy/motor-vehicle-management-policy/motor-vehicle-policy-customer-guide) allow that for jobs that change hands often. It also keeps the date it was reported.
- **An open recall keeps a vehicle out of the pool** until it's fixed or someone accepts the risk in writing, with Core's Risk Acceptance.
- **Some details stay out on purpose:** home addresses, license numbers, full card numbers and where a vehicle goes all day.

**How to read it:** the marks mean what they do on the [other page](property-columns.md#in-short). **R** is required, and **P** is a person or an account, or details that identify one. Nothing is marked **M**, because neither module exists today. Each table starts with who owns it and [what its name shows](property-columns.md#what-a-name-shows). A part has the same owner as its parent unless it says otherwise.

## Facilities Maintenance: first round

### Maintenance Crew

**The maintenance office's team owns it.**

**Name:** a title, such as "Electric shop".

| Column | Type | Notes |
| --- | --- | --- |
| Maintenance Trades, R | Maintenance Trade, several allowed | |
| Organization Unit, R | Lookup | |
| Lead Person, P | Lookup to Contact | |
| Crew Team | Lookup to Team | Who a work order gets assigned to |
| Phone | Phone | |
| After Hours Phone | Phone | |
| Working Hours | Text | |

A many-to-many link to Location lists the places it covers.

### Maintenance Response Target

**The agency owns it.** A flow copies the dates to the work order, so changing a target doesn't change old work.

**Name:** a title, such as "Emergency".

| Column | Type | Notes |
| --- | --- | --- |
| Priority, R | Core's choice | |
| Maintenance Trade | Choice | Empty when it covers every trade |
| Respond Within Hours, R | Whole number | |
| Finish Within Hours, R | Whole number | |
| Counts Weekends And Holidays, R | Yes or no | Reports say which |
| Effective Start Date, R; Effective End Date | Date | |

## Facilities Maintenance: second round

### Building Assessment

**The person in charge of the assessment owns it.**

**Name:** parts. The building and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Real Property, R | Lookup | |
| Assessment Date, R | Date | |
| Building Assessment Kind, R | New choice | Full, Part Of The Building, Update From Records |
| Assessed By Person, Assessed By Account, P | Lookups | |
| Asset Condition, R | Choice | Overall |
| Replacement Cost, R | Money | |
| Cost Of Needs | Money | Worked out from the needs still open |
| Needs Percent | Decimal | Worked out. The cost of the needs, over the cost to replace the building. |
| Summary | Long text | |
| Next Due Date, R | Date | Utah expects one at least every five years |
| Building Assessment Status, R | New choice | Planned, In Progress, Being Checked, Accepted |
| Accepted By, P | Lookup to User | |
| Accepted Date | Date | |
| Document | Lookup to Core's Document | |

### Building Need

**The facilities planner owns it.** It outlives the assessment that found it, so the next one updates it and doesn't start again.

**Name:** a title, such as "Replace the roof".

| Column | Type | Notes |
| --- | --- | --- |
| Real Property, R | Lookup | |
| Building Assessment | Lookup | The one that found it. Empty when a technician did. |
| Location | Lookup to Core's Location | |
| Asset | Lookup | |
| Building System, R | New choice | Roof, Outside Walls And Windows, Structure, Heating And Cooling, Plumbing, Electrical, Fire And Life Safety, Elevators, Inside Finishes, Site And Grounds, Access For People With Disabilities, Other |
| Description, R | Long text | |
| What Could Go Wrong | Long text | |
| Building Need Urgency, R | New choice | Now, Within A Year, Two To Five Years, Later |
| Is Required By Law, R | Yes or no | |
| Estimated Cost, R | Money | |
| Estimate Date, R | Date | |
| Rank | Whole number | |
| Planned Year | Whole number | |
| Funding Source | Lookup to Core's Funding Source | |
| Work Order | Lookup | One of these two fixes it |
| Organization Initiative | Lookup to Core's Organization Initiative | A project |
| Building Need Status, R | New choice | Open, Planned, Paid For, Fixed, No Longer Needed |
| Closed Date | Date | |

## Fleet: first round

### Vehicle

**The fleet office's team owns it.** It has only what a vehicle has. The make, model, cost, location, office and driver are on the asset and its assignment.

**Name:** parts. The unit number and the model.

| Column | Type | Notes |
| --- | --- | --- |
| Asset, R | Lookup | One vehicle for each asset |
| Unit Number, R | Text | |
| Vehicle Identification Number, R | Text | No two alike |
| Model Year, R | Whole number | |
| Fuel Type, R | New choice, Vehicle Fuel Type | Gasoline, Diesel, Hybrid, Plug-In Hybrid, Electric, Natural Gas Or Propane, Other |
| Seats | Whole number | |
| Weight Rating | Whole number | Heavier ones have more rules |
| Tank Size | Decimal | To question an odd fuel purchase |
| Plate Number | Text | |
| Plate State | Lookup to State or Province | |
| Registration End Date | Date | |
| Unmarked Reason | Long text | A hidden column, for a vehicle that doesn't show it's the government's |
| Vehicle Use, R | New choice | One Person, One Office, Shared |
| Mileage Allotment | Whole number | Miles a year |
| Billing Code | Text | |
| Replaces Vehicle | Lookup to Vehicle | |
| Safety Hold | Yes or no | Worked out from recalls and failed checks. It can't be reserved. |
| Recalls Checked Date | Date | |
| Tracking Device Number | Text | |

### Authorized Driver

**The fleet office's team owns it.** The driver can see their own.

**Name:** parts. The person's name. This is the one table where a lookup has to show it, because staff pick a driver by name. Only the fleet office, the driver and their supervisor can open the row.

| Column | Type | Notes |
| --- | --- | --- |
| Driver Person, R, P | Lookup to Contact | |
| Organization Unit, R | Lookup | |
| Credential Assignment | Lookup to Core's Credential Assignment | The license, and when it ends |
| License Checked Date | Date | |
| License Checked By, P | Lookup to User | |
| License Check Result | New choice | Allowed, Allowed With Limits, Not Allowed |
| Next Check Due Date, R | Date | |
| Driving Limits | Long text | |
| Rules Signed Date | Date | |
| Driver Status, R | New choice | Waiting, Allowed, Suspended, Ended |
| Suspended Reason | Long text | |
| Start Date, End Date | Date | |

A many-to-many link to Asset Type lists the kinds they may drive.

### Take-Home Approval

**The driver's supervisor owns it until it's sent.** Then the fleet office does. It ends on its date, and renewing it is a new row.

**Name:** a number. It's nobody's business who takes a vehicle home.

| Column | Type | Notes |
| --- | --- | --- |
| Take-Home Number, R | Text, numbered automatically | |
| Authorized Driver | Lookup | One of these two is filled in |
| Position Description, P | Text | The job's title and number, when people in it change often |
| Vehicle | Lookup | Empty when any will do |
| Take-Home Reason, R | New choice | Field Work, Emergency, Danger, Pressing Need, On Call, Law Enforcement, Home Is The Duty Station, Other |
| Justification, R | Long text | |
| Legal Authority | Lookup | |
| Is Out Of Area, R | Yes or no | Never the address |
| One Way Miles | Whole number | |
| Start Date, R; End Date, R | Date | |
| Extends Take-Home Approval | Lookup to Take-Home Approval | |
| The approval | Four columns | Core's Signing Authority can say who may |
| Outside Report Date | Date | When the agency told Congress, or whoever has to know |
| Ended Early Date | Date | |

### Vehicle Recall

**The fleet office's team owns it.** One row is one recall on one vehicle.

**Name:** parts. The unit number and the recall's number.

| Column | Type | Notes |
| --- | --- | --- |
| Vehicle, R | Lookup | |
| Recall Number, R | Text | |
| Description, R | Long text | |
| Do Not Drive, R | Yes or no | |
| Found Date, R | Date | |
| Fix Is Available | Yes or no | |
| Work Order | Lookup | |
| Fixed Date | Date | |
| Risk Acceptance | Lookup to Core's Risk Acceptance | To use it before it's fixed |
| Vehicle Recall Status, R | New choice | Open, Waiting For Fix, Fixed, Doesn't Apply |

### Vehicle Review

**The office that uses the vehicle owns it,** then the fleet manager decides. A flow makes one a year, and works out the numbers.

**Name:** parts. The unit number and the end of the period.

| Column | Type | Notes |
| --- | --- | --- |
| Vehicle, R | Lookup | |
| Period Start Date, R; Period End Date, R | Date | |
| Miles Driven | Whole number | Worked out from the accepted readings |
| Days Used | Whole number | Worked out, for shared vehicles |
| Least Miles Expected | Whole number | Copied from the type, then locked |
| Is Under Limit | Yes or no | Worked out |
| Upkeep Cost, Fuel Cost | Money | Worked out |
| Cost Per Mile | Money | Worked out |
| Days Out Of Service | Whole number | Worked out |
| Is Critical | Yes or no | Kept whatever its use, such as for storms |
| Reason To Keep | Long text | Required when it's under the limit |
| Answered By Person, P | Lookup to Contact | |
| Answered Date | Date | |
| Vehicle Review Decision | New choice | Keep, Share It, Move To Another Office, Replace, Dispose |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Decision Notes | Long text | |

## Fleet: second round

### Motor Pool

**The office that runs it owns it.**

**Name:** a title, such as "Capitol garage".

| Column | Type | Notes |
| --- | --- | --- |
| Location, R | Lookup to Core's Location | |
| Organization Unit, R | Lookup | |
| Contact Person, P | Lookup to Contact | |
| Phone | Phone | |
| Opening Hours, R | Text | |
| Pickup Instructions | Long text | Never a door or key code |
| Longest Reservation Days | Whole number | |
| Cancel Before Hours | Whole number | |

### Vehicle Reservation

**The person who reserved it owns it.** The motor pool can read and change it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Reservation Number, R | Text, numbered automatically | |
| Motor Pool, R | Lookup | |
| Reserved By Person, R, P | Lookup to Contact | |
| Authorized Driver, R | Lookup | |
| Organization Unit, R | Lookup | |
| Billing Code | Text | |
| Trip Purpose, R | Long text | |
| Destination | Text | |
| Start Date Time, R; End Date Time, R | Date and time | |
| Asset Type | Lookup | The kind they want |
| Seats Needed | Whole number | |
| Special Request | Long text | |
| Vehicle | Lookup | A flow or the motor pool fills it in |
| Vehicle Reservation Status, R | New choice | Asked, Confirmed, Picked Up, Returned, Canceled, Didn't Show Up, Couldn't Fill |
| Not Filled Reason | New choice | None Free, None Of That Kind, Driver Not Allowed, Other |
| Canceled Date Time | Date and time | |

**Two people can't get the same vehicle,** because one flow hands them out, one at a time. Someone at the motor pool who types over it gets a warning, not a stop.

### Vehicle Trip

**The driver owns it.** After they return it, the motor pool does.

**Name:** parts. The unit number and the start date.

| Column | Type | Notes |
| --- | --- | --- |
| Vehicle, R | Lookup | |
| Vehicle Reservation | Lookup | Empty for an assigned vehicle |
| Authorized Driver, R | Lookup | |
| Start Date Time, R; End Date Time | Date and time | |
| Start Miles, R; End Miles | Whole number | A flow makes a meter reading from each |
| Miles Driven | Whole number | Worked out |
| Is Out Of Area | Yes or no | |
| Has Problem | Yes or no | Asked when it comes back |
| Problem Description | Long text | |
| Maintenance Request | Lookup | What the problem led to |
| Vehicle Trip Status, R | New choice | Out, Returned, Needs A Look, Checked |
| Checked By, P | Lookup to User | |
| Correction Reason | Long text | |

### Vehicle Accident

**The fleet office's team owns it. Few people can open it.** What happened, when and where are in Core's Safety Incident.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Accident Number, R | Text, numbered automatically | |
| Safety Incident, R | Lookup to Core's Safety Incident | |
| Vehicle, R | Lookup | |
| Authorized Driver | Lookup | Empty when it was parked |
| Vehicle Trip | Lookup | |
| Police Agency, Police Report Number | Text | |
| Citation Given | Yes or no | |
| Damage Description, R | Long text | |
| Damage Estimate | Money | |
| Can Be Driven, R | Yes or no | |
| Work Order | Lookup | The repair |
| Accident Fault | New choice | Our Driver, Someone Else, Both, No One, Couldn't Tell |
| Fault Decided By, P | Lookup to User | |
| Fault Decision Date | Date | |
| Other Insurer Name, Other Insurer Claim Number | Text | |
| Agency Loss | Lookup to Core's Agency Loss | The cost, the deductible, our insurer's number and what came back *Changed January 1, 2027.* It replaces Our Claim Number, Deductible and Amount Recovered. |
| Internal Charge | Lookup | What the office pays |
| Vehicle Accident Status, R | New choice | Reported, Under Review, Being Repaired, Waiting On Claim, Closed |

**The other driver stays out.** A claim, and everyone in it, belongs in Legal Matters.

## Fleet: third round

### Fuel Access

**The fleet office's team owns it.** One row is one card, code or key.

**Name:** parts. Its kind and last four digits.

| Column | Type | Notes |
| --- | --- | --- |
| Fuel Access Kind, R | New choice | Card, Driver Code, Key |
| Last Four Digits, R | Text | Never the whole number, and never the code |
| Provider Account, P | Lookup to Account | The card company |
| Vehicle | Lookup | At least one of these two is filled in |
| Holder Person, P | Lookup to Contact | |
| Organization Unit, R | Lookup | |
| Limit Per Day | Money | |
| Issued Date, R | Date | |
| Last Used Date | Date | Worked out |
| Fuel Access Status, R | New choice | On, Being Turned Off, Off, Lost |
| Turned Off Date | Date | When the provider confirmed it |
| Turn Off Reason | New choice, Fuel Access Turn Off Reason | Person Left, Vehicle Gone, Lost Or Stolen, Misuse, Not Needed |
| Item Held | Lookup to Core's Item Held | Worked out, when a person holds it |

### Fuel Purchase

**The fleet office's team owns it.** It comes from the card company's file, and electric charging fits too.

**Name:** parts. The unit number and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Provider Reference Number, R | Text | The same one twice is turned away |
| Fuel Access, R | Lookup | |
| Vehicle | Lookup | |
| Purchase Date Time, R | Date and time | |
| Station Name, Station City | Text | |
| Station State | Lookup to State or Province | |
| Fuel Type, R | Choice | |
| Quantity, R | Decimal | |
| Quantity Unit, R | New choice | Gallons, Kilowatt-Hours |
| Amount, R | Money | |
| Miles Typed In | Whole number | A flow makes a meter reading from it |
| Miles Per Unit | Decimal | Worked out |
| Fuel Questions | New choice, several allowed | More Than The Tank, Wrong Fuel, No Miles, Miles Don't Fit, Too Many In A Day, Off Hours, Vehicle Was Elsewhere |
| Fuel Review Status, R | New choice | Not Needed, Waiting, Explained, Referred |
| Reviewed By, P | Lookup to User | |
| Reviewed Date | Date | |
| Review Notes | Long text | |

### Vehicle Rate

**The agency owns it.** A new rate is a new row, so old bills still add up.

**Name:** a title, such as "Sedan, by the day".

| Column | Type | Notes |
| --- | --- | --- |
| Asset Type | Lookup | One of these two is filled in |
| Vehicle | Lookup | For a rate worked out for one vehicle |
| Vehicle Rate Kind, R | New choice | Month, Day, Half Day, Mile, Late Cancellation, Didn't Show Up |
| Amount, R | Money | |
| Included Miles | Whole number | |
| Extra Mile Amount | Money | |
| Vehicle Cost Part, Upkeep Part, Insurance Part, Overhead Part | Money | What the amount is made of |
| How It Was Worked Out | Long text | |
| The approval | Four columns | |
| Effective Start Date, R; Effective End Date | Date | |

## Links and columns these modules add

| Table | Gains |
| --- | --- |
| Asset Type, in the Property foundation | From Fleet: Is Vehicle Type, Least Miles A Year, Replacement Age Years, Replacement Miles |
| Work Order, in the Property foundation | From Facilities Maintenance: Maintenance Crew, and the Financial foundation's Contract |
| Vehicle | Motor Pool, in Fleet's second round |

**Both modules need the Property foundation.** Facilities Maintenance also needs the [Financial foundation](financial-columns.md#the-financial-foundation), for contracts with outside shops, as the design says. Neither needs the other.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Driving a vehicle home](https://www.gsa.gov/policy-regulations/policy/motor-vehicle-management-policy/motor-vehicle-policy-customer-guide):** the person's name and title, the reason, and how long | Yes |
| A position instead of a person, for jobs that change hands often | Yes. Added by this test. |
| Two years for field work, 15 days for most others, then up to 90 more | Yes. A flow checks the dates. |
| Only the agency head approves, and can't hand that on | Partly. The app checks who may sign. It can't tell whether they should have been given that power. |
| A report to Congress within 60 days, then each quarter | Yes. The date was added by this test. |
| **Unmarked vehicles:** a written reason | Yes. Added by this test. |
| A list of every plate and the vehicle it's on | Yes. A lost plate gets a loss report only if the plate is an asset. |
| A reason for each vehicle that's under the limit, and a list of critical ones | Yes. The second part was added by this test. |
| **[Florida](https://www.flsenate.gov/Laws/Statutes/2025/287.17):** 10,000 miles a year to be assigned a vehicle, not counting the drive to work, or a yearly reason | Partly. The review has the miles and the reason. Nothing takes the drive to work back out, except by hand. |
| **[Utah](https://dfcm.utah.gov/wp-content/uploads/Facility-Maintenance-Standards-2026.pdf):** a building check at least every five years | Yes |
| Certificates for elevators and boilers | Partly. The test is planned work, and the certificate is a document on it. Nothing shows when one runs out. |

**And against what auditors and buyers asked for:**

| What they asked for | This design |
| --- | --- |
| [Vermont](https://www.bgs.state.vt.us/pca/bids/pdf/RFI%20Fleet%20Management%20System.pdf): one record for each vehicle, with its driver, office, billing code and mileage allotment | Yes. The last was added by this test. |
| A history of where it parks, and its billing codes and allotments over time | Partly. Assignments keep the driver and office. The other three show only today's, plus Dataverse's change history. |
| Rates kept with their parts and dates | Yes. The parts were added by this test. |
| Changing many rates at once | Yes, in Excel |
| No double bookings, and a count of requests that couldn't be filled | Yes for the second. The first depends on one flow, and hasn't been tried. |
| Fixing wrong miles without holding up the driver | Yes |
| Estimates, approvals, and a flag on repairs to a vehicle that's leaving | Yes. The flag is a flow. |
| Fuel questions that don't accuse anyone | Yes |
| Comparing the pool with paying people for their own car | Partly. It's a report, and it needs the travel rate from [Travel](time-and-travel.md). |
| A key cabinet with changing codes | No. It stays outside. |
| [The Justice Department](https://oig.justice.gov/sites/default/files/reports/26-072.pdf): open recalls and overdue service | Yes |
| [Salt Lake County](https://www.saltlakecounty.gov/globalassets/1-site-files/auditor/audit-services-division/audit-reports/2026/fleet-management-audit-report_final.pdf): days used as well as miles, and out-of-county use on file | Yes. Both were added by this test. |
| [Denver](https://denvergov.org/files/assets/public/v/2/auditor/documents/audit-services/audit-reports/2026/fleet-management-follow-up_may-2026.pdf): fuel access turned off when people leave | Yes |
| [Cleveland Public Library](https://cpl.org/wp-content/uploads/rfp-2025_11_05-CMMS_WOMS.pdf): targets for each priority, and calls after hours | Yes. The after-hours phone was added by this test. |
| Its contractors' insurance certificates | No. That belongs with the contract. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Response Target becomes Maintenance Response Target | Any module could have one |
| A take-home approval can name a position | Federal rules allow it |
| The license is a credential, not columns on the driver | The design says to reuse Core's Credential Assignment. The driver's row keeps only the checks. |
| Building Need can start without an assessment | Technicians find things too |
| A trip can happen without a reservation | Assigned vehicles make trips |

## Decisions

Every decision is approved.

1. **Build Facilities Maintenance's four tables with these columns.** *Approved.*
2. **Build Fleet's 12 tables with these columns.** *Approved.*
3. **Add four columns to Asset Type from Fleet,** and two lookups to Work Order from Facilities Maintenance. *Approved.*
4. **Keep four things out:** home addresses, license numbers, full card numbers, and where a vehicle goes. *Approved.* Vermont wants to compare the fuel stop with the vehicle's location. Its tracking system can do that and send back only the question.
5. **Let one flow hand out shared vehicles.** *Approved.* The other choice is a plug-in that refuses the save. It's safer, and it's code we'd have to keep up.
6. **Leave three histories to Dataverse's change log:** parking place, billing code and mileage allotment. *Approved.* A table would make them easier to report on, and only Vermont asks.
7. **Show the driver's name in Authorized Driver's name column.** *Approved.* It's an exception to the [rule on names](property-columns.md#what-a-name-shows).
8. **Add the 24 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** Try the flow that hands out vehicles first, with several people asking at once.
- **Daily inspection reports for heavy trucks.** Federal rules [ask drivers for them](https://www.law.cornell.edu/cfr/text/49/396.11), and I don't know which government fleets that covers. The trip has one question about problems, not a checklist.
- **Tax on driving a vehicle home.** Payroll may need the days, and nothing here counts them.
- **Where recall notices come from.** Someone types them for now.
- **What each card company's file looks like.**
- **Whether hiding the unmarked reason is enough.** Its being filled in at all says something.
- **Forms, views, roles and flows.** Those come with the build.
