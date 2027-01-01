# Columns: IT services

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [IT services design](it-services.md) · [Technology foundation and System Authorization columns](system-authorization-columns.md) · [Core's columns](core-columns.md) · [Staff without a license](staff-without-a-license.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 17 in the build order: all three rounds of IT Service Management. That's 12 tables and 217 columns, with 21 new choices. The systems, changes and connections it works on are in the [Technology foundation](system-authorization-columns.md#the-technology-foundation).

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** All twelve tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **Core's Item Held tells IT when someone leaves.** IT services can't see the Separations module. So Separations writes a return date on each thing the person holds, as [already approved](agency-property.md#how-the-clearance-list-learns-what-someone-holds), and IT reads it there.
- **A job change needs the same message.** Item Held gains one column for it. Auditors found access left on after a transfer, too.
- **An access review starts from the system's own list of accounts.** Starting from our records would never find the accounts nobody recorded.
- **Not every account belongs to a person.** A shared or automatic account needs someone who answers for it, and that changes hands when they leave.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means it's in IT Service Management today, sometimes under another name, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

A user or team owns every table here, except the ones marked as the agency's. Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

## First round: requests and access

Five tables. It needs Core and the Technology foundation.

### IT Catalog Item

**The agency owns it.** Everyone can read it, so it never says how to reach a sensitive system.

**Name:** a title, such as "Laptop" or "Payroll access".

| Column | Type | Notes |
| --- | --- | --- |
| Catalog Item Code, M | Text | |
| Short Description, R, M | Text | |
| Description, M | Long text | |
| IT Catalog Item Category, R, M | Choice, moved as it is | |
| IT Catalog Item Type, M | Choice, moved as it is | |
| Parent IT Catalog Item, M | Lookup | |
| Organization Unit, R, M | Lookup | The office that delivers it |
| Item Contact Person, P, M | Lookup to Contact | Service Owner today |
| IT System, M | Lookup | |
| IT Entitlement | Lookup | The access it gives |
| Software License | Lookup, from round 2 | |
| Who Can Ask, R | New choice | Anyone, Supervisors, Listed Offices |
| Who Approves, R | New choice | Nobody, Supervisor, System Owner, Named Person |
| Approver Person, P, M | Lookup to Contact | For Named Person |
| Needs Security Review, R | Yes or no | |
| Questions To Ask | Long text | One on each line |
| Delivery Days, M | Whole number | |
| Delivery Instructions, M | Long text | |
| Unit Cost, M | Money | |
| Documentation URL, Image URL, M | Link | |
| Search Words, M | Text | |
| Publication Status, R, M | Core's choice | |

**Two many-to-many links:** one to the offices that can ask, and one to the items a bundle includes. Asking for "New employee" adds a line for each thing in it.

### IT Request

**The person working on it owns it. A team does until someone takes it.** One row is one request or one reported problem.

**Name:** a number. The summary stays out, because people write private things there.

| Column | Type | Notes |
| --- | --- | --- |
| IT Request Number, R, M | Text, numbered automatically | |
| IT Request Kind, R, M | New choice | Ask For Something, Report A Problem, Ask A Question |
| Request Summary, R | Text | |
| Request Details | Long text | |
| For Person, P, M | Lookup to Contact | One of these two is filled in |
| For Person Name, P | Text | For someone who hasn't started yet |
| Requested By Person, R, P, M | Lookup to Contact | |
| Organization Unit, R, M | Lookup | |
| Location | Lookup to Core's Location | |
| IT System | Lookup | The help desk fills it in |
| Asset Number | Text | The number in Asset Management |
| People Affected | New choice | Just Me, My Team, My Office, The Whole Agency |
| Can Still Work | New choice | Yes, Partly, No |
| Priority, R, M | Core's Priority | The help desk sets it from those two answers |
| Method Of Contact, M | Core's choice | |
| Received Date Time, R, M | Date and time | |
| Needed By Date, M | Date | |
| First Answered Date Time | Date and time | |
| Fixed Date Time, M | Date and time | |
| Solution | Long text | |
| Sent To Security Date | Date | The security office takes over an attack |
| Parent IT Request | Lookup | The main one, when several are the same |
| System Change | Lookup | The change that came from it |
| Fixed Answer, R | New choice | Not Asked, Waiting, Fixed, Not Fixed, No Answer |
| Answer Comment, M | Long text | |
| Satisfaction Rating, M | Whole number | |
| Times Reopened | Whole number | Worked out |
| IT Request Status, R, M | New choice | New, Being Worked On, Paused, Fixed, Closed, Canceled |
| Closed Date, M | Date | |

**Messages and notes use Dataverse's own timeline.** It keeps emails to the person apart from notes the IT office writes for itself.

**"Not Fixed" opens it again.** "No Answer" closes it after a week, and reports count those separately.

### IT Request Item

**Whoever delivers it owns it.** One row is one thing asked for.

**Name:** parts. The request's number and the line.

| Column | Type | Notes |
| --- | --- | --- |
| IT Request, R, M | Lookup | |
| Line Number, R, M | Whole number | |
| IT Catalog Item, M | Lookup | |
| Item Description, M | Long text | Required without a catalog item |
| Quantity, R, M | Whole number | |
| Unit Cost, Total Cost, M | Money | The second is worked out |
| Request Reason, M | Long text | |
| Access Action, M | Choice, moved as it is | Only for access: Grant, Modify, Revoke, Extend, Transfer |
| IT Entitlement, M | Lookup | |
| IT Access Assignment, M | Lookup | The access being changed |
| Access End Date, M | Date | Required for temporary access |
| The approval, M | Four columns | The final yes or no. Nobody approves their own. |
| Delivered By, P, M | Lookup to User | |
| Delivered Date, M | Date | |
| Delivery Notes, M | Long text | |
| Asset Number | Text | The equipment handed over |
| IT Request Item Status, R, M | New choice | Waiting For Approval, Approved, Turned Down, Being Delivered, Delivered, Canceled |

### IT Entitlement

**The team that manages access to the system owns it.** One row is one kind of access. Only IT and the security office read it, as [already decided](ownership.md). Someone asks for it through a catalog item, so they never need to open it.

**Name:** a title, such as "Payroll, view only".

| Column | Type | Notes |
| --- | --- | --- |
| Entitlement Code, M | Text | |
| IT System, R, M | Lookup | |
| IT Entitlement Type, R, M | Choice, moved as it is | |
| What It Allows, R, M | Long text | |
| Directory Group | Text | The group that gives it, when one does |
| Is Administrator Access, R | Yes or no | |
| Access Risk Level, R, M | Core's Severity Level | |
| Approver Person, P, M | Lookup to Contact | |
| Needs Supervisor Approval, R, M | Yes or no | |
| Needs Security Review, R, M | Yes or no | |
| Longest Assignment Days, M | Whole number | |
| Turn Off Within Hours, R | Whole number | The agency's own deadline after someone leaves |
| Review Every Months, R | Whole number | |
| Software License | Lookup, from round 2 | The license it uses up |
| Compliance Requirement, M | Lookup to Core's Compliance Requirement | |
| Is Active, R | Yes or no | |

### IT Access Assignment

**The same team owns it.** One row is one person's access of one kind. It's IT Entitlement Assignment today.

**Name:** a number. It never shows who.

| Column | Type | Notes |
| --- | --- | --- |
| Access Assignment Number, R, M | Text, numbered automatically | |
| IT Entitlement, R, M | Lookup | |
| IT System, R, M | Lookup | Worked out |
| Person, R, P, M | Lookup to Contact | Who has it, or who answers for it |
| Account Kind, R | New choice | One Person's, Shared, Automatic, Emergency |
| Account Name, P, M | Text | |
| IT Request Item, M | Lookup | |
| Approved By Person, P | Lookup to Contact | Copied from the request |
| Approved Date | Date | |
| Start Date, R, M | Date | |
| End Date, M | Date | For temporary access |
| Granted By, P, M | Lookup to User | |
| Item Held | Lookup to Core's Item Held | One for each account. Several rows here can share it. |
| Must Be Off By Date Time | Date and time | Worked out |
| Turned Off Date Time, M | Date and time | When it was really off |
| Turned Off By, P, M | Lookup to User | |
| Turn Off Reason | New choice, IT Access Turn Off Reason | Left, Changed Jobs, Not Needed, End Date Came, Access Review, Security |
| Turn Off Notes, M | Long text | |
| Hours Late | Decimal | Worked out |
| Last Used Date | Date | From the system, when it can say |
| Last Reviewed Date, Next Review Date, M | Date | Worked out |
| Access Assignment Status, R, M | New choice | Active, Paused, Turn It Off, Off |

**How it learns that someone left:**

1. Separations sets Return By Date on each of the person's Items Held to their last day of work.
2. A flow here finds the access that goes with each one, adds the hours allowed, and sets it to "Turn It Off".
3. Someone turns it off and records when. The Item Held is returned only once every row that shares it is off.
4. A shared or automatic account isn't turned off. It gets a new person instead, and a new password.

**A daily check repeats step 2,** in case the first message got lost. Southern University and a Louisiana college both added a nightly job after their audits.

## Second round: reviews and licenses

Three tables.

### Access Review

**The person coordinating it owns it.** One row is one round for one system, or for one person who changed jobs.

**Name:** parts. The number and the system, such as "AR-0031 Payroll". For one person, only the number.

| Column | Type | Notes |
| --- | --- | --- |
| Access Review Number, R | Text, numbered automatically | |
| Access Review Kind, R | New choice | Everyone On A System, Administrators Only, One Person Who Changed Jobs |
| IT System | Lookup | Required for the first two |
| Subject Person, P | Lookup to Contact | Required for the last one |
| Organization Unit | Lookup | When each office reviews its own people |
| Reviewer Person, R, P | Lookup to Contact | |
| List Taken Date | Date | |
| List Came From | Text | The system itself, when it can give one |
| Due Date, R | Date | |
| Item Count, Remove Count, Still On Count | Whole number | Worked out |
| Activity Was Checked | Yes or no | For administrators: someone also looked at what they did |
| Activity Notes | Long text | |
| Second Checker Person, P | Lookup to Contact | IT looks after the office does |
| Second Checked Date | Date | |
| Completed Date | Date | |
| Access Review Status, R | New choice | Planned, Open, Waiting For Removals, Done |
| Document | Lookup to Core's Document | The list, as it came |

**It can't be "Done" while anything marked for removal is still on.**

### Access Review Item

**The same owner as its review.** One row is one account on the list.

**Name:** parts. The review's number and the line.

| Column | Type | Notes |
| --- | --- | --- |
| Access Review, R | Lookup | |
| Line Number, R | Whole number | |
| Account Name, R, P | Text | |
| Person, P | Lookup to Contact | |
| IT Access Assignment | Lookup | |
| Access Seen, R | Text | What they had that day, copied |
| Has No Record, R | Yes or no | Worked out. It's in the system and not in our records. |
| Review Decision, R | New choice | Waiting, Keep, Change, Remove, Don't Know This Person |
| Decision Comment | Long text | |
| Decided By Person, P | Lookup to Contact | Never the person in this row |
| Decision Date | Date | |
| IT Request Item | Lookup | The work that changes it |
| Done Date | Date | Worked out |

### Software License

**The license manager owns it.** One row is one purchase for one period.

**Name:** a title, such as "Acrobat Pro, 2027".

| Column | Type | Notes |
| --- | --- | --- |
| Technology, R | Lookup, in the Technology foundation | |
| License Counted By, R | New choice | Person, Machine, Users At Once, Amount Used, Whole Agency |
| Organization Unit, R | Lookup | The office that pays |
| Vendor Account, P | Lookup to Account | |
| Agreement | Lookup to Core's Agreement | |
| Contract Number | Text | |
| Quantity Bought | Decimal | Required, except for Whole Agency |
| Quantity Assigned | Whole number | Worked out from the access that uses it |
| Quantity Used | Decimal | |
| Used Count Date | Date | |
| Used Count Source | Text | The tool it came from |
| Unit Cost | Money | |
| Yearly Cost, R, M | Money | License Cost on IT Technology today |
| Start Date, R | Date | |
| End Date | Date | |
| Renews By Itself, R | Yes or no | |
| Notice Due Date | Date | The last day to say no |
| Renewal Decision, R | New choice | Not Decided, Keep The Same, Buy Fewer, Buy More, End It |
| Renewal Reason | Long text | |
| Renewal Decided By, P | Lookup to User | |
| Renewal Decision Date | Date | |
| Replaces Software License | Lookup | Last year's |
| Document | Lookup to Core's Document | |

**A flow asks for the decision 90 days before the notice is due,** and shows what was bought next to what's used.

## Third round: promises and outages

Four tables.

### Service Target

**The agency owns it.** A flow copies the dates to the request, so changing a target doesn't change old requests.

**Name:** a title, such as "Critical problem".

| Column | Type | Notes |
| --- | --- | --- |
| IT Request Kind | The choice above | Empty when it covers every kind |
| Priority, R | Core's Priority | |
| IT System | Lookup | Empty when it covers every system |
| Respond Within Hours, R | Whole number | |
| Finish Within Hours, R | Whole number | |
| Counts Weekends And Holidays, R | Yes or no | |
| Effective Start Date, R; Effective End Date | Date | |

### IT Request Pause

**The same owner as its request.** One row is one stop.

**Name:** parts. The request's number and when it stopped.

| Column | Type | Notes |
| --- | --- | --- |
| IT Request, R | Lookup | |
| Pause Reason, R | New choice, IT Request Pause Reason | Waiting For The Person, Waiting For Approval, Waiting For A Company, Waiting For Parts, Planned For Later |
| Stops The Clock, R | Yes or no | A wait for a company usually doesn't |
| Start Date Time, R | Date and time | |
| End Date Time | Date and time | Blank while it's paused |
| Pause Notes | Long text | |

### Service Outage

**The person leading the fix owns it.** One row is one outage.

**Name:** parts. The number and the system, such as "OUT-0017 Payroll".

| Column | Type | Notes |
| --- | --- | --- |
| Outage Number, R | Text, numbered automatically | |
| IT System, R | Lookup | The main one |
| Outage Kind, R | New choice | Down, Slow, Partly Working |
| Was Planned, R | Yes or no | |
| Severity Level, R | Core's Severity Level | |
| Started Date Time, R | Date and time | |
| Noticed Date Time, R | Date and time | |
| Noticed By Kind | New choice | Staff, The Public, A Tool, The Company That Runs It |
| Fixed Date Time | Date and time | |
| Hours Down | Decimal | Worked out |
| Was Longer Than Allowed | Yes or no | Worked out from the system's limit |
| Who Is Affected | Long text | |
| People Affected Count | Whole number | |
| Status Message | Long text | What we're telling people now |
| Status Message Date Time | Date and time | |
| Next Update Date Time | Date and time | |
| Outage Cause | Long text | |
| Caused By System Change | Lookup to System Change | |
| Known Problem | Lookup | |
| Responsible Account, P | Lookup to Account | When a company's service failed |
| Lessons Learned | Long text | |
| Corrective Action | Lookup to Core's Corrective Action | What will stop it from happening again |
| Service Outage Status, R | New choice | Open, Being Watched, Fixed, Reviewed |
| Document | Lookup to Core's Document | |

A many-to-many link lists the other systems that went down. A list beside it shows what connects to this one.

### Known Problem

**The person looking for the cause owns it.** One row is one cause behind many requests.

**Name:** a title, such as "Time sheets print blank pages".

| Column | Type | Notes |
| --- | --- | --- |
| IT System, R | Lookup | |
| Technology | Lookup | |
| Problem Description, R | Long text | |
| Way Around It | Long text | The help desk can send this |
| Problem Cause | Long text | |
| Priority, R | Core's Priority | |
| Found Date, R | Date | |
| Open Request Count | Whole number | Worked out |
| Fixing System Change | Lookup to System Change | |
| Will Not Fix Reason | Long text | |
| Known Problem Status, R | New choice | Looking For The Cause, Cause Known, Being Fixed, Fixed, Won't Fix |
| Closed Date | Date | |

**When it's fixed,** a flow asks each person with an open request whether it works now. It doesn't close them all at once.

## What goes away

| Today | What happens to it |
| --- | --- |
| IT Access Request and its items, and IT Catalog Item Technology | Approved in the [design](it-services.md#it-services-in-three-rounds). Each access request becomes an IT Request, and each item becomes a line. |
| The manager's and the security reviewer's decisions, in six columns | Each opinion is a Review Request |
| Decided By, Decision Date and Decision Status on IT Service Request | Each line has its own yes or no |
| Fulfillment Start Date, Assignment Date, Required Date and Total Estimated Cost on IT Service Request | The first two are in the change history. Needed By Date takes the third, and reports add up the cost. |
| Requires Approval on the catalog and on IT Entitlement | Who Approves, or the two kinds of review, say it |
| Is Orderable, Icon URL and Visibility on the catalog | Publication Status, the image and Who Can Ask say it |
| Access Level and Entitlement Category on IT Entitlement | What It Allows says it better. Both lists mix who has access with what they can do. |
| Is Temporary, Assignment Type and Validation Status on the assignment | The end date, the kind of account and the review say it |
| Seven lists of stages | One status for each table |

## Links and columns these add

| Table | Gains |
| --- | --- |
| Item Held, in Core | Holder Job Changed Date |
| Review Request, in Core | IT Request Item |
| IT Request, in round 3 | Service Target, Respond By Date Time, Finish By Date Time, Paused Hours, Service Outage, Known Problem |

That's 8 columns. **Personnel's flow fills in Holder Job Changed Date** on everything the person holds. Then IT starts a review with the new supervisor, and the badge and property offices can look too.

**A many-to-many link** ties IT Request to the help articles that were used, in Knowledge Management.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Federal account rules](https://csf.tools/reference/nist-sp-800-53/r5/ac/ac-2/):** the kinds of accounts allowed | Yes. Account Kind was added by this test. |
| Someone named to manage accounts, and an approval before each one | Yes |
| The account managers told when someone leaves or changes jobs | Yes, through Item Held. The job change was added by this test. |
| A new password on a shared account when someone leaves the group | Partly. It's a step in the flow, and nothing proves it was done. |
| Accounts reviewed on a schedule | Yes |
| **[Federal rules for people who leave](https://csf.tools/reference/nist-sp-800-53/r5/ps/ps-4/):** access off within the agency's own deadline | Yes. Turn Off Within Hours was added by this test. |
| **[Federal law on licenses](https://www.law.cornell.edu/uscode/text/40/11302):** a list that covers 80 percent of the money spent on them | Yes, if someone types in the purchases. Nothing here works out the 80 percent. |
| **Northern Illinois University's policy:** access off within two days | Yes |
| **Guam Memorial Hospital's policy:** what administrators did gets looked at | Partly. It records that someone looked. Added by this test. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [DeKalb County](https://dekalbcountyga.gov/sites/default/files/2026-07/Final%20Report%20-%20Audit%20of%20Termination%20and%20Transfer%20of%20Employees%20Process-%20Probate%20Court-IA-2022-077-IT.pdf): nobody could say when some access was turned off | Yes. The time is required before a row is off. |
| [Guam Memorial Hospital](https://www.gmha.org/wp-content/uploads/Finance_Folder/Financial_Audit_Reports/FY2026/GMHA-FY25-ML-Final-07.16.2026.pdf): the office should review first, then IT | Yes. The second checker was added by this test. |
| DeKalb again: people who had left and were on no list at all | Yes, with Has No Record. Added by this test. |
| [A Louisiana college](https://lla.la.gov/publicreports.nsf/0/db541040f9efdf98862587f2005b1ddb/$file/00026012a.pdf): HR held back the last day, so IT never knew | Yes, if Separations sends the last day worked and not the day the paperwork ends |
| [San Diego](https://www.sandiego.gov/sites/default/files/21-013_audit_of_it_service_delivery_effectiveness.pdf): problems closed without being fully fixed | Yes, with Fixed Answer and Times Reopened |
| [Rocky Mount, North Carolina](https://www.auditor.nc.gov/documents/reports/infosystems/isa-2026-558/open): changes nobody approved or noticed | Partly. System Change can record one found afterward. It can't spot one. |
| [Ann Arbor](https://www.a2gov.org/media/b2gno2i0/rfp_26-38_document.pdf): a page where staff see their own and their team's requests | No. It waits for a staff website. |
| A map of how systems relate | Yes, with the foundation's connections |
| [Tampa](https://media.governmentnavigator.com/media/bid/1740774942_2025-02-28_25-P-00113.pdf): a set of tasks for someone joining or leaving | Yes, with a bundle. Added by this test. |
| Limits on who can ask, by department | Yes. Added by this test. |
| A warning near the license limit, or when few are used | Yes |
| A budget check before a purchase gets approved | No. That's in Acquisition. |
| [Los Angeles County](https://media.governmentnavigator.com/media/bid/1746833643_01_RFP_ESMS_5825.docx.pdf): a big outage judged by how many people it hits and how badly | Yes |
| Updates to people during an outage | Partly. It holds the message, and a flow could email it. Added by this test. |
| Closing every request behind one problem at once | No, on purpose. Each person gets asked. |
| [Kentucky's community colleges](https://opportunity-to-bid.kctcsweb.com/storage/735/RFP-0333.pdf): warnings about requests nobody is working on | Yes, in a view |
| One main request with others under it | Yes. Added by this test. |
| Notes the requester can't see | Yes, in the timeline |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Holder Job Changed Date on Item Held | Item Held already [carries the date](agency-property.md#how-the-clearance-list-learns-what-someone-holds) when someone leaves. Nothing told IT about a new job. |
| An access review can cover one person | That's how a new supervisor says what to keep |
| An access review starts from the system's own list | Our records can't show an account nobody recorded |
| An IT request's pause keeps the time of day | Permits and Public Records count days. These targets count hours. |
| Messages to people stay in the timeline | Public Records needed a table, because its messages are legal notices. These aren't. |

## Library changes

The domain isn't in the library yet. Its outline gains four things:

| Process | Add |
| --- | --- |
| Give and remove access | Shared and automatic accounts, and who answers for each |
| Review access | The system's own list, and accounts nobody recorded |
| Manage licenses | The last day to say no, before the renewal date |
| Get help | Asking the person whether it's fixed, before closing |

## Decisions

Every decision is approved.

1. **Build the first round,** five tables, with these columns. *Approved.*
2. **Build the second round,** three tables. *Approved.*
3. **Build the third round,** four tables. *Approved.*
4. **Make Return By Date the last day worked,** for accounts. *Approved.* The approved design has Separations fill it in, and doesn't say with which date.
5. **Add Holder Job Changed Date to Item Held.** *Approved.* This changes approved Core columns.
6. **Start each access review from the system's own list.** *Approved.* Someone has to get that list, and that's more work.
7. **Ask the person before closing a request.** *Approved.* Each one sends an email, so an agency can limit it to problems.
8. **Add the 8 columns to other tables and rounds.** *Approved.*
9. **Add the 21 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** Four modules would pass messages through Item Held, and that's the part to test first.
- **Emailed questions.** The [test](staff-without-a-license.md#a-test-for-you-to-approve-later) hasn't run. Most staff who ask for help won't have a license.
- **Microsoft's own tools.** Entra can review and remove access to the systems it controls. The design says to look at it before round 2, and nobody has.
- **Who sees what someone asked for.** A request for a screen reader says something about the person. Everyone on the help desk could read it.
- **Counting hours.** Working hours differ between offices, and Core's holidays are whole days.
- **The size of it.** Tampa handled 45,000 requests in 2023.
- **Forms, views, roles and flows.** Those come with the build.
