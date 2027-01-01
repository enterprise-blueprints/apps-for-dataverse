# Columns: Real Property and Capital Projects

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Real property and capital projects design](places-and-public-comment.md#real-property) · [Property foundation columns](property-columns.md) · [Facilities and Fleet columns](facilities-and-fleet-columns.md) · [Financial columns](financial-columns.md) · [Projects columns](projects-columns.md) · [Core's columns](core-columns.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** The maintainer approved its [decisions](#decisions) the same day. Nothing here is built. It covers the last part of step 10 in the build order: two modules, each in two rounds. That's 15 tables and 330 columns, with 28 new choices. The land and buildings themselves are in the Property foundation's [Real Property](property-columns.md#real-property), and a project's estimates are in Core's [Initiative Estimate](core-columns.md#initiative-estimate). Both are already approved.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design mostly holds.** Its 12 tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **Three tables are new,** and each answers something an auditor or a federal rule found missing: Lease Charge, Property Appraisal and Change Order Cost.
- **A lease is still Core's Agreement.** These tables hold what a lease covers, what it costs and which dates matter.
- **Nobody types a project's growth.** It's worked out from the first estimate, which never changes.
- **Moving people out of their homes isn't covered.** A purchase can say that people have to move, and the rest needs its own design.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **The approval** means [the usual four columns](property-columns.md#in-short).

No module covers this today, so nothing moves. A user or team owns every table. Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

**What each module needs:** Real Property needs the Property foundation and Fees and Debts. Capital Projects needs the Property and Financial foundations. Neither needs the other.

## Real Property: first round

### Lease Space

**The office that manages leases owns it.** One row is one property, or part of one, under one lease. It works both ways, for space we rent and space we rent out.

**Name:** parts. The property and the agreement's number.

| Column | Type | Notes |
| --- | --- | --- |
| Agreement, R | Lookup to Core's Agreement | The lease. It has the other side, the dates and who pays. |
| Real Property, R | Lookup | |
| Location | Lookup to Core's Location | The floor or room, when it isn't the whole property |
| Space Size, R | Decimal | |
| Size Unit, R | The same choice as on Real Property | |
| Allowed Use, R | Long text | What the lease says it's for |
| Market Rent | Money | For a year |
| Market Rent Basis | Long text | Where the number came from |
| Market Rent Date | Date | |
| Below Market Reason | Long text | Required when the rent is lower |
| The approval | Four columns | For rent below market |
| Utilities Paid By, R | New choice | Landlord, Tenant, Shared |
| Upkeep Done By, R | The same choice | |
| Parking Spaces | Whole number | |
| Can Be Sublet | Yes or no | |
| Move In Date | Date | |
| Condition At Move In | Long text | |
| Handed Back Date | Date | |
| Condition When Handed Back | Long text | |

### Lease Charge

**New.** The office that manages leases owns it. One row is one kind of charge under one lease, such as rent, heat or a share of the property tax. In [Toronto](https://www.toronto.ca/legdocs/mmis/2018/au/bgrd/backgroundfile-117934.pdf), auditors looked at 45 leases. On 22 of them, the city never worked out, billed or collected the extra charges.

**Name:** parts. The kind and the agreement's number.

| Column | Type | Notes |
| --- | --- | --- |
| Agreement, R | Lookup to Core's Agreement | |
| Lease Charge Kind, R | New choice | Rent, Share Of Sales, Utilities, Property Tax, Upkeep, Parking, Insurance, Other |
| How It's Worked Out, R | Long text | In the lease's own terms |
| Charge Amount | Money | Empty when it changes every time |
| Charged How Often, R | Core's Schedule Frequency | |
| Charge Start Date, R; Charge End Date | Date | |
| Next Worked Out By Date, R | Date | It goes on the office's list when it's near |
| Last Worked Out Date | Date | |
| Last Amount | Money | |
| Last Checked By, P | Lookup to User | |
| Replaces Lease Charge | Lookup to Lease Charge | The amount before an increase |

**A new rent is a new row.** The old one ends and stays, so anyone can see what was owed in any month.

### Lease Date

The office that manages leases owns it. One row is one date that matters.

**Name:** parts. The kind and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Agreement, R | Lookup to Core's Agreement | |
| Lease Date Kind, R | New choice | New Rent, Rent Review, Option To Renew, Last Day To Give Notice, Promised Work Due, Proof Of Insurance Due, Lease Ends, Other |
| Key Date, R | Date | |
| Start Work By Date, R | Date | Early enough to decide |
| What Has To Happen, R | Long text | |
| Who Has To Act, R | New choice | Us, Them, Both |
| Responsible User, R, P | Lookup to User | On our side |
| Value | Money | Such as improvements the tenant promised |
| Lease Date Result, R | New choice | Waiting, Done, Chose Not To, Missed |
| Result Date | Date | |
| Result Notes | Long text | |
| Supporting Document | Lookup to Core's Document | The proof |

**A lease can't just run out.** When Lease Ends passes with no new agreement, a flow sets the lease to Expired But Still In Effect, and it stays on the list. Toronto had 350 of those, and [Berkeley](https://berkeleyca.gov/sites/default/files/legislative-body-meeting-attachments/2025-01-27%20Agenda%20Committee%20Draft%20Item%2006%202009%20Leases%20Audit%20Follow-Up%20-%20Rev.pdf) had more than 20.

### Space Assignment

The office that runs the building owns it. One row is one office or tenant using one space.

**Name:** parts. The property and who uses it.

| Column | Type | Notes |
| --- | --- | --- |
| Real Property, R | Lookup | |
| Location | Lookup to Core's Location | The floor or room |
| Organization Unit | Lookup | One of these two is filled in |
| Tenant Account, P | Lookup to Account | |
| Agreement | Lookup to Core's Agreement | For a tenant |
| Space Use, R | New choice | Offices, Public Counter, Meeting Rooms, Storage, Shop, Laboratory, Parking, Empty, Other |
| Space Size, R | Decimal | |
| Size Unit, R | The same choice as on Real Property | |
| People Assigned | Whole number | |
| Desks | Whole number | |
| Is Shared, R | Yes or no | |
| Yearly Charge | Money | When offices pay for their space |
| Assigned From Date, R; Assigned Until Date | Date | |
| Last Checked Date | Date | |

## Real Property: second round

### Space Request

**The office that plans space owns it,** once it's sent. The person who asked can read it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, R | Text, numbered automatically | |
| Requested By, R, P | Lookup to User | |
| Organization Unit, R | Lookup | |
| Requested Date, R | Date | |
| Space Request Kind, R | New choice | New Space, More Space, Less Space, Move, Renew A Lease, Leave |
| Why, R | Long text | |
| People Who Need It | Whole number | |
| Size Needed | Decimal | |
| Size Unit | The same choice | |
| Where | Long text | |
| Access Needs | Long text | |
| Needed By Date, R | Date | |
| Sharing Checked Date | Date | Could another office nearby share? |
| Sharing Answer | Long text | |
| Choices Compared | Long text | Lease, buy, build or stay, with costs |
| Estimated Yearly Cost | Money | |
| Funding Source | Lookup | |
| Outside Approval Needed, R | Yes or no | Some leases need the budget office |
| Outside Approval Date | Date | |
| The approval | Four columns | |
| Space Request Answer, R | New choice | Waiting, Yes, Yes With Changes, No, Withdrawn |
| Answer Reason | Long text | |
| Agreement | Lookup to Core's Agreement | What it led to |
| Organization Initiative | Lookup to Core's Organization Initiative | Or a project to build it |
| Closed Date | Date | |

### Property Purchase

**The person buying it owns it,** and only the real estate team and the approvers can open it. What the agency would pay can't get out early.

**Name:** a number, so nobody can tell which parcel it is.

| Column | Type | Notes |
| --- | --- | --- |
| Purchase Number, R | Text, numbered automatically | |
| Subject Site, R | Lookup to Core's Subject Site | |
| Organization Initiative | Lookup to Core's Organization Initiative | The project it's for |
| Real Property | Lookup | Made once it's bought |
| Purchase Interest, R | New choice | Full Ownership, Permanent Easement, Use For A While, Other |
| Is Part Of A Parcel, R | Yes or no | |
| Leftover Piece Offered | Yes or no | When what's left is no use to the owner |
| Owner Person, Owner Account, P | Lookups | |
| Owner's Representative, P | Text | |
| Uses Federal Money, R | Yes or no | |
| Funding Source | Lookup | |
| Owner Told Date | Date | In writing, with their rights |
| Fair Amount, Fair Amount Date | Money, date | Never below the appraisal it rests on |
| Fair Amount Set By, P | Lookup to User | Never the appraiser |
| Offer Date | Date | |
| Offer Amount | Money | |
| Offer Explained Date | Date | When the owner got the reasons in writing |
| Owner's Answer | Long text | |
| Agreed Price | Money | |
| Why It's Above The Offer | Long text | Required when it is |
| The approval | Four columns | |
| Court Case Number | Text | When the agency takes it through a court |
| Court Filed Date | Date | |
| Court Deposit Amount | Money | |
| Title Checked Date | Date | |
| Pollution Checked Date | Date | |
| People Have To Move, R | Yes or no | See [what isn't covered](#what-hasnt-been-checked) |
| Paid Date | Date | Before the owner has to leave |
| Ours From Date | Date | |
| Recording Number | Text | The county's |
| Deed | Lookup to Core's Document | |
| Property Purchase Status, R | New choice | Looking, Appraising, Offered, Agreed, In Court, Bought, Dropped |

### Property Appraisal

**New.** The real estate team owns it, with the same limits as a purchase. One row is one opinion of what a property is worth. The federal rule wants [each one reviewed and marked](https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol1/xml/CFR-2025-title49-vol1-sec24-104.xml), so a purchase can have several.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Appraisal Number, R | Text, numbered automatically | |
| Property Purchase | Lookup | One of these three is filled in |
| Property Disposal | Lookup | |
| Lease Space | Lookup | For a market rent |
| Appraisal Kind, R | New choice | Full Appraisal, Simple Estimate, Rent Study |
| Why Not A Full One | Long text | Required for a simple estimate |
| Appraiser Account, P | Lookup to Account | |
| Appraiser Name, R, P | Text | |
| No Interest Confirmed, R | Yes or no | The appraiser has no stake in the property |
| Owner Invited Date | Date | To walk through with the appraiser |
| Value Date | Date | The day the value is for |
| Value | Money | |
| Effect On The Rest | Money | What a partial purchase does to what's left |
| Reviewed By, P | Lookup to Contact | Often an outside reviewer |
| Reviewed Date | Date | |
| Appraisal Review Result, R | New choice | Waiting, Recommended, Accepted, Not Accepted |
| Review Notes | Long text | |
| Replaces Appraisal | Lookup to Property Appraisal | When time or new facts make one stale |
| Document | Lookup to Core's Document | |

### Property Disposal

The real estate team owns it. One row is one property leaving.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Disposal Number, R | Text, numbered automatically | |
| Real Property, R | Lookup | |
| Property Disposal Kind, R | New choice | Undecided, Sale, Transfer, Trade, Gift For Public Use, Torn Down |
| Why It's Not Needed, R | Long text | |
| Not Needed Decided By, P | Lookup to User | |
| Not Needed Date | Date | |
| Other Agencies Asked Date | Date | |
| Other Agencies Answer By Date | Date | |
| Public Offer Date | Date | |
| Public Offer End Date | Date | |
| Who Asked For It | Long text | |
| Federal Share Percent | Decimal | Copied from the property, and locked |
| Funder Asked Date | Date | Required when there's a federal share |
| Funder Answer Date | Date | |
| Funder Answer | New choice | Keep It And Pay, Sell It And Pay, Hand Over The Title |
| Amount Owed To Funder | Money | |
| Funder Paid Date | Date | |
| Asking Price | Money | |
| Sale Price | Money | |
| Selling Costs | Money | They come off before the funder's share |
| Below Value Reason | Long text | |
| Promised Use | Long text | What a new owner agreed to use it for |
| If They Stop | Long text | What the deed says happens |
| Next Promise Check Date | Date | |
| Formal Decision | Lookup to Core's Formal Decision | The council's or board's vote |
| The approval | Four columns | |
| New Owner Person, New Owner Account, P | Lookups | |
| Handed Over Date | Date | |
| Recording Number | Text | |
| Document | Lookup to Core's Document | The deed |
| Property Disposal Status, R | New choice | Being Checked, Offered, Agreed, Gone, Kept After All |

**With a federal share, nothing can be agreed** until the funder has answered.

## Capital Projects: first round

Three tables. Estimates are in Core, and contracts, change orders and invoices are in the Financial foundation.

### Capital Project

**The project manager owns it.** All staff can read it. One row is one project, from the first idea to the last payment.

**Name:** a title, such as "Main Library roof".

| Column | Type | Notes |
| --- | --- | --- |
| Capital Project Number, R | Text | The agency's own, or numbered automatically |
| Organization Initiative, R | Lookup to Core's Organization Initiative | It has the goals, the parent and the estimates |
| Capital Project Kind, R | New choice | New Building, Renovation, Street Or Sidewalk, Bridge, Water Or Sewer, Park, Land, Equipment, Other |
| Capital Project Status, R | New choice | Proposed, Approved, Under Way, Paused, Finished, Canceled |
| Status Reason | Long text | Required for Paused and Canceled |
| Organization Unit, R | Lookup | The office it's for |
| Delivery Organization Unit | Lookup | The office that builds it |
| Project Manager, P | Lookup to User | |
| Construction Manager Person, P | Lookup to Contact | Sometimes an outside firm's |
| Real Property | Lookup | |
| Subject Site | Lookup to Core's Subject Site | |
| Where It Is | Text | For a street or a pipe |
| Scope, R | Long text | |
| Why It Was Chosen, R | Long text | |
| Priority Score | Decimal | |
| Is Required By Law, R | Yes or no | |
| First Year In The Plan | Lookup to Core's Fiscal Period | |
| Building Method | New choice | Design Then Bid, One Team Designs And Builds, Construction Manager, Our Own Crews, Other |
| Set Aside For Surprises | Money | |
| Approved Funding, Spent So Far | Money | Worked out |
| Current Phase | Lookup to Capital Project Phase | Worked out |
| Project Health | Core's Item Health Status | |
| Emergency | Lookup to Core's Emergency | |
| Is Public, R | Yes or no | |
| Public Description | Long text | |
| Mostly Done Date | Date | When people can use it |
| Accepted By, P | Lookup to User | |
| Accepted Date | Date | |
| Warranty End Date | Date | |
| Final Drawings | Lookup to Core's Document | What was really built |
| Property Record Updated Date | Date | Required to finish |

The first and latest cost and finish date, and how far each has slipped, show from [Organization Initiative](core-columns.md#changes-to-tables-already-in-core). *Moved there January 1, 2027.*

**It can't be Finished** while a punch list item is open, the final drawings are missing, or the property's own record hasn't been updated.

### Capital Project Funding

The project manager owns it. One row is one source's share. The design called it Project Funding.

**Name:** parts. The project and the source.

| Column | Type | Notes |
| --- | --- | --- |
| Capital Project, R | Lookup | |
| Funding Source, R | Lookup to Core's Funding Source | |
| Award Received | Lookup | When it's a grant |
| Capital Project Phase | Lookup | When it only pays for one |
| Capital Funding Status, R | New choice | Hoped For, Asked For, Approved, Used Up, Ran Out Of Time, Lost |
| Planned Amount, R | Money | |
| Approved Amount | Money | |
| Approved Date | Date | |
| What It Can Pay For, R | Long text | |
| Our Share Required | Money | |
| Commit By Date | Date | The last day to sign for it |
| Spend By Date | Date | The last day to spend it |
| Committed So Far, Spent So Far, Left | Money | Worked out from the Financial foundation's postings |
| Is At Risk | Yes or no | Worked out from the dates and what's left |
| Funding Notes | Long text | |

**Money only counts once it's approved.** A project's plan shows the gap between its latest cost and its approved funding.

### Capital Project Phase

The project manager owns it.

**Name:** a title, such as "Design".

| Column | Type | Notes |
| --- | --- | --- |
| Capital Project, R | Lookup | |
| Capital Phase Kind, R | New choice | Planning, Design, Bidding, Building, Closeout |
| Sort Order, R | Whole number | |
| First Planned Start Date, First Planned End Date | Date | Copied when it's approved, and locked |
| Planned Start Date, Planned End Date, R | Date | |
| Actual Start Date, Actual End Date | Date | |
| Days Late | Whole number | Worked out from the first planned date |
| Delay Reason | New choice | Design Changed, Site Was Different, Utility Company, Permits, Money, Contractor, Weather, Bidding, Other |
| Delay Explanation | Long text | |
| Phase Budget | Money | |
| What Has To Be True, R | Long text | Before it can start |
| Design Percent Done | Decimal | |
| Early Bid Reason | Long text | Required to bid before the design is finished |
| The approval | Four columns | To start the phase |
| Capital Phase Status, R | New choice | Waiting, Under Way, Finished, Skipped |

**Bidding before the design is done takes a reason and an approval.** In [Oakland](https://www.oaklandauditor.com/wp-content/uploads/2026/08/20260819-Capital-Improvement-Project-Financial-Management-Audit.pdf), some projects went out early so their funds wouldn't be lost. Auditors judged that better planning could have avoided five of 92 change orders.

## Capital Projects: second round

### Site Daily Report

**Whoever wrote it owns it.** One row is one day on one contract, from one side. A flow makes the contractor's rows ahead of time, so a missing one shows as late.

**Name:** parts. The date and who it's from.

| Column | Type | Notes |
| --- | --- | --- |
| Capital Project, R | Lookup | |
| Contract, R | Lookup | |
| Report Date, R | Date | The day it's about |
| Daily Report From, R | New choice | Our Inspector, Contractor |
| Report Due Date, R | Date | |
| Received Date | Date | |
| Is Report Late | Yes or no | Worked out |
| No Work That Day | Yes or no | |
| Weather | Text | |
| Workers On Site | Whole number | |
| Crews And Equipment | Long text | |
| Work Done | Long text | |
| Deliveries | Long text | |
| Problems | Long text | |
| Contract Modification | Lookup | When some of the work is extra |
| Extra Work Hours | Decimal | |
| Extra Work Materials | Long text | |
| Safety Incident | Lookup to Core's Safety Incident | |
| Signed By Name, P | Text | |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Differs From Ours | Long text | Where the two sides' reports don't match |
| Photos | Lookup to Core's Document | |

**Extra work paid by the hour needs a report for that day.** Without one, the cost can't be marked as checked. Some of Oakland's came six months late.

### Contractor Question

**Whoever has to answer next owns it.** One row is one question, or one drawing or sample to approve.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Question Number, R | Text, numbered automatically | |
| Capital Project, R | Lookup | |
| Contract, R | Lookup | |
| Contractor Question Kind, R | New choice | Question, Drawing Or Sample To Approve, Something To Substitute, Other |
| Plan Section | Text | The page or paragraph it's about |
| Question Text, R | Long text | |
| Asked By Name, P | Text | |
| Asked Date, R | Date | |
| Due Date, R | Date | |
| Waiting On Account, P | Lookup to Account | Such as the outside designer |
| Contractor Question Answer, R | New choice | Waiting, Answered, Approved, Approved With Notes, Send Again, No |
| Answer Text | Long text | |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |
| Is Answer Late | Yes or no | Worked out |
| Changes The Cost, Changes The Time | Yes or no | |
| Contract Modification | Lookup | The change it led to |
| Earlier Question | Lookup to Contractor Question | The one it was sent again for |
| Document | Lookup to Core's Document | |

### Change Order Cost

**New.** The person who checks the change order owns it. One row is one part of its price. Oakland [overpaid $35,086](https://www.oaklandauditor.com/wp-content/uploads/2026/08/20260819-Capital-Improvement-Project-Financial-Management-Audit.pdf) on seven of 46 projects, because markups were wrong or added twice.

**Name:** parts. The modification's number and the kind of cost.

| Column | Type | Notes |
| --- | --- | --- |
| Contract Modification, R | Lookup | |
| Change Order Cost Kind, R | New choice | Labor, Materials, Equipment, Subcontractor, Other, Credit |
| Cost Description, R | Long text | |
| Subcontractor Name, P | Text | |
| Cost Before Markup, R | Money | |
| Markup Allowed Percent, R | Decimal | From the contract. A rate that drops after a set amount takes two rows. |
| Markup Charged Percent, R | Decimal | |
| Cost With Markup | Money | Worked out from the allowed rate |
| Amount Asked For, R | Money | |
| Difference | Money | Worked out |
| Supporting Document | Lookup to Core's Document | The bill or time sheets |
| Cost Checked By, P | Lookup to User | Never the person who agreed on the price |
| Cost Checked Date | Date | |
| Check Notes | Long text | |

**A change order can't be signed** while a cost is unchecked, or while a difference has no note.

### Punch List Item

**Whoever has to act next owns it.**

**Name:** a title, such as "Door sticks in room 210".

| Column | Type | Notes |
| --- | --- | --- |
| Capital Project, R | Lookup | |
| Contract, R | Lookup | |
| Location | Lookup to Core's Location | |
| Where Exactly | Text | |
| Description, R | Long text | |
| Found By, P | Lookup to User | |
| Found Date, R | Date | |
| Before People Move In, R | Yes or no | |
| Fix By Date, R | Date | |
| Fixed Date | Date | |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Check Result | Core's Pass Fail Status | |
| Amount Held Back | Money | |
| Punch List Status, R | New choice | Open, Fixed, Accepted, Dropped |
| Drop Reason | Long text | |
| Photo | Lookup to Core's Document | |

## Links and columns these add

| Table | Gains | Why |
| --- | --- | --- |
| Real Property, in the foundation | First Construction Cost, Renovation Total, Size In Use | Washington's yearly list wants the first two. The last shows empty space. |
| Financial Assurance, in Core | Agreement | A tenant's insurance or deposit |
| Fee, in Fees and Debts | Lease Charge | Rent we're owed |
| Disbursement, in Core | Lease Charge, Property Purchase | Rent we pay, and land we buy |
| Contract, in the Financial foundation | Capital Project, Held Money Due Date | Washington gives an agency 60 days to pay what it held back |
| Contract Modification, in the Financial foundation | Change Order Cause, Could Have Been Avoided | In New York City, auditors couldn't tell why costs grew without reading each project's files |

That's 11 columns. **Change Order Cause** is a new choice: Plans Were Wrong, Site Was Different, We Asked, Contractor Asked, Utility Company, New Rule, Other.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[A yearly list of state buildings](https://app.leg.wa.gov/RCW/default.aspx?cite=43.82.150):** owner, place, type, condition, use, size, and what it cost to build and renovate | Yes. The two costs were added by this test. |
| **[Sharing space](https://app.leg.wa.gov/RCW/default.aspx?cite=43.82.010):** check whether offices nearby could share before each new lease or renewal | Yes. Added by this test. |
| Charge each office its share | Yes, with Yearly Charge. Added by this test. |
| **[Budget office approval](https://app.leg.wa.gov/RCW/default.aspx?cite=43.82.035)** for leases over $1 million a year | Yes. Added by this test. The limit is a setting. |
| **[Buying with federal money](https://www.govinfo.gov/content/pkg/CFR-2024-title49-vol1/xml/CFR-2024-title49-vol1-sec24-102.xml):** tell the owner, appraise, offer at least that much, and explain it in writing | Yes. Offer Explained Date was added by this test. |
| The appraiser has no stake and doesn't negotiate | Partly. It records the first. A rule stops the appraiser from setting the amount. |
| A reason and approval for paying more than the offer | Yes. Added by this test. |
| Offer to buy a leftover piece that's no use to the owner | Yes. Added by this test. |
| Pay before the owner has to leave | Yes. The two dates are compared. |
| **[A review of every appraisal](https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol1/xml/CFR-2025-title49-vol1-sec24-104.xml)** | Yes, with the new table |
| **[90 days' notice](https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol1/xml/CFR-2025-title49-vol1-sec24-203.xml)** for anyone who has to move, and help moving | No. Only that someone has to move. |
| **[Giving up property bought with a federal award](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-311.xml):** ask first, and three possible answers | Yes. The answers were added by this test. |
| Selling costs come off before the funder's share | Yes. Added by this test. |
| **[Property given away for public use](https://app.leg.wa.gov/RCW/default.aspx?cite=39.33.015):** the use, and what happens if it stops | Yes. Added by this test. |
| **[Money held back](https://app.leg.wa.gov/RCW/default.aspx?cite=60.28.011):** up to 5%, paid within 60 days after the work is done | Yes. The due date was added by this test. |
| **[A six-year plan](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70A.070)** for public buildings and where the money comes from | Yes, as a report. It needs an inventory and a forecast, too, and the forecast isn't here. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Toronto](https://www.toronto.ca/legdocs/mmis/2018/au/bgrd/backgroundfile-117934.pdf): $4.5 million in rent and costs never billed | Yes, with the new table |
| No proof for $14.1 million of work that tenants promised | Yes, with Promised Work Due. Added by this test. |
| Nothing kept to show how the rent was set on 11 of 24 commercial leases | Yes. Market Rent Basis was added by this test. |
| [Berkeley](https://berkeleyca.gov/sites/default/files/legislative-body-meeting-attachments/2025-01-27%20Agenda%20Committee%20Draft%20Item%2006%202009%20Leases%20Audit%20Follow-Up%20-%20Rev.pdf): rent as low as $1 a year, and no list of who pays below market | Yes |
| A building the city didn't know it owned | Partly. Last Checked Date helps, and nobody can list what they've forgotten. |
| [New York City](https://comptroller.nyc.gov/wp-content/uploads/2026/02/SE23-073A.pdf): the first estimate gets replaced | Yes, in Core |
| [Oakland](https://www.oaklandauditor.com/wp-content/uploads/2026/08/20260819-Capital-Improvement-Project-Financial-Management-Audit.pdf): no single list of capital projects | Yes |
| Logs missing or out of date on 11 of 13 projects | Yes |
| A change order that staff forgot, then issued again | Partly. They're all in one list, and nothing spots a duplicate. |
| Invoices that took 47 days on average | Yes, in the Financial foundation |
| [Philadelphia, 2026](https://www.phila.gov/media/20260326132807/rfi-pwd-oit-capital-program-management-information-system-20260326.pdf): score ideas, and bundle them into projects | Mostly. An idea is a project that's Proposed. Several needs can point to one project. |
| Several funding sources on one contract and its orders | Yes, through contract lines |
| Progress on each contract item, by location | Partly. By item, and not by location. |
| Drawings, reviews and permits | Partly. Nothing tracks permits the project needs. |
| [Washington State, 2024](https://des.wa.gov/sites/default/files/2024-02/FPS-asset-management-software-RFI.pdf): a change followed from question to change order | Yes. Added by this test. |
| Checklists for closing out | Partly. Three things block finishing, and the rest is text. |
| Tasks with planned and real dates | Partly. Phases have them. The contractor's schedule is a document. |
| Floor plans, parking lots and a portal for tenants | No |

## Where this differs from the design

| Change | Why |
| --- | --- |
| A new table, Lease Charge | Toronto never worked out the extra charges |
| A new table, Property Appraisal | Each one has to be reviewed, and there can be several |
| A new table, Change Order Cost | Oakland overpaid on markups |
| Project Funding becomes Capital Project Funding | So it isn't taken for a part of Projects and Portfolios |
| An idea is a capital project that's Proposed | Philadelphia asks for ideas and scores, and a second table would copy most of this one |
| Purchases and appraisals are closed to other staff | A price that gets out early costs the public money |

## Library changes

Neither domain is in the library yet. Their outlines gain six things:

| Domain | Add |
| --- | --- |
| Real property | Each charge under a lease, and when it was last worked out |
| Real property | Work a tenant promised, and its proof |
| Real property | A review of each appraisal |
| Capital projects | A reason to bid early |
| Capital projects | Checking markups before a change order is signed |
| Capital projects | Updating the property's record before a project closes |

## Decisions

Every decision is approved.

1. **Build Real Property's first round,** four tables, with these columns. *Approved.*
2. **Build its second round,** four tables. *Approved.*
3. **Add Lease Charge.** *Approved.* This changes the approved design.
4. **Add Property Appraisal.** *Approved.* This changes the approved design.
5. **Keep purchases and appraisals closed** to everyone but the real estate team and approvers. *Approved.*
6. **Build Capital Projects' first round,** three tables, and its second, four tables. *Approved.*
7. **Add Change Order Cost.** *Approved.* This changes the approved design. It's more typing on every change order.
8. **Treat an idea as a proposed project,** with no table of its own. *Approved.*
9. **Need a reason and an approval to bid before the design is done.** *Approved.*
10. **Leave out moving people from their homes,** and design it when an agency needs it. *Approved.* An agency that buys homes with federal money would need it from the start.
11. **Add the 11 columns to other tables.** *Approved.*
12. **Add the 28 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.** Seven tables here have names made from other columns, and that hasn't been tested.
- **Moving people.** The federal rules cover notices, payments, advice and appeals. I read only the part on notices.
- **Wage rules on public works.** Contractors often have to send weekly payrolls for federal projects. That belongs with contracts, and nothing here covers it.
- **Lease accounting.** I still haven't read the standards for reporting leases in financial statements.
- **Selling rules.** I read the federal award rule and one Washington law. Most states set an order for who gets offered property first.
- **A procurement for lease software.** Washington's request has five lines on it.
- **Forms, views, roles and flows.** Those come with the build.
