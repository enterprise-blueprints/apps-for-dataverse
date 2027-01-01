# Columns: Grants Received, Interagency Agreements and disaster help

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [The approved design](money-in-and-out.md) · [Financial columns](financial-columns.md) · [Public services columns](public-services-columns.md) · [Emergency and recovery columns](emergency-and-recovery-columns.md) · [Core's columns](core-columns.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** The maintainer approved its [decisions](#decisions) the same day. Nothing here is built. It covers what was left of the [money design](money-in-and-out.md): two modules in step 5 of the build order, and two tables for Public Benefits in step 8. That's 10 tables and 187 columns, with 19 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **Much of this design already has columns.** Disbursement, Award Received, Reimbursement Claim, Core's Agreement and Disaster Recovery were all approved with other pages.
- **The approved design holds, with one table added.** Agreement Party lists everyone in an agreement, because some have more than two sides.
- **Reports to a funder use Core's Required Report.** The design used action items, but Core gained a better table since then.
- **Nobody types what was spent.** It adds up from the finance system's postings.
- **The same donated hour or dollar can't count twice.** The record asks, and a flow looks for repeats.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **The approval** means [the usual four columns](property-columns.md#in-short).

No module covers any of this today, so nothing moves. Each table starts with who owns it and [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

**What each needs:** Grants Received needs the Financial foundation. Interagency Agreements needs Core and Fees and Debts. Neither needs the other.

## Grants Received: first round

### Award Requirement

**The person who has to meet it owns it.** One row is one thing the funder expects.

**Name:** a title, such as "Quarterly performance report".

| Column | Type | Notes |
| --- | --- | --- |
| Award Received, R | Lookup, in the Financial foundation | |
| Award Requirement Kind, R | New choice | Performance Report, Financial Report, Agency's Share, Buying Rules, Pay Or Time Records, Equipment, Wording On Signs, Passing Money On, Closing, Special Condition, Other |
| What They Expect, R | Long text | |
| Where It Says So | Text | The section of the award |
| How Often, R | Core's Schedule Frequency | |
| Repeats From Date | Date | |
| Days After The Period | Whole number | 30 or 90, for most federal reports |
| Repeats Until Date | Date | |
| Proof Needed | Long text | |
| Applies To Groups We Fund, R | Yes or no | They have to be told |
| Organization Unit | Lookup | |
| Award Requirement Status, R | New choice | Not Started, On Track, At Risk, Met, Waived |
| Waived Reason | Long text | |
| Last Checked Date | Date | |

**A flow opens the next report** in Core's Required Report. That table already has the due date, the approval, the day it was sent and the document. Other requirements open an action item.

### Award Cost Line

**The person who manages the award owns it.** One row is one line of the budget the funder approved.

**Name:** a title, such as "Equipment, year 1".

| Column | Type | Notes |
| --- | --- | --- |
| Award Received, R | Lookup, in the Financial foundation | |
| Award Cost Kind, R | New choice | Pay, Benefits, Travel, Equipment, Supplies, Contracts, Building, Money Passed On, Other Direct, Indirect |
| Financial Classification | Lookup | |
| Period Start Date, Period End Date | Date | Many awards have a budget for each year |
| First Amount, R | Money | Locked when the award is active |
| Approved Amount, R | Money | After any changes |
| Agency Share Amount | Money | |
| Brought Forward Amount | Money | Left from the period before |
| Brought Forward Agreed Date | Date | When the funder has to say yes |
| Spent Amount | Money | Worked out from postings |
| Left Amount | Money | Worked out |
| May Move Without Asking Percent | Decimal | |
| Cost Line Notes | Long text | |

## Grants Received: second round

### Award Application

**The person writing it owns it.** One row is one grant the agency might apply for.

**Name:** a title, such as "Bridge repair, 2027".

| Column | Type | Notes |
| --- | --- | --- |
| Funder Account, R, P | Lookup to Account | |
| Opportunity Number | Text | The funder's own |
| Assistance Listing Number | Text | The federal program's number |
| Opportunity URL | Link | |
| Organization Unit, R | Lookup | |
| What It's For, R | Long text | |
| Strategic Goal | Lookup to Core's Strategic Goal | |
| Amount Asked | Money | |
| Agency Share Needed | Money | |
| Where The Share Comes From | Long text | |
| Staff It Would Take | Long text | To apply, and to run it |
| Costs After It Ends | Long text | |
| Other Money For The Same Thing | Long text | A funder needs to know |
| Opened Date | Date | |
| Application Due Date Time, R | Date and time | |
| Asked To Apply Date | Date | The clock for our own review |
| The approval | Four columns | Before anyone applies |
| Formal Decision | Lookup to Core's Formal Decision | When a council has to agree |
| Sent Date | Date | |
| Funder Reference Number | Text | |
| Document | Lookup to Core's Document | The application as sent |
| Award Application Result, R | New choice | Looking At It, Not Applying, Writing, Sent, Won, Lost, Withdrawn |
| Result Date | Date | |
| What We Learned | Long text | From the funder's comments |
| Award Received | Lookup, in the Financial foundation | |

### Award Match

**The person who manages the award owns it.** One row is money or donated work that counts toward the agency's share.

**Name:** parts. The kind and the date. It never names a volunteer.

| Column | Type | Notes |
| --- | --- | --- |
| Award Received, R | Lookup, in the Financial foundation | |
| Award Cost Line | Lookup | |
| Award Match Kind, R | New choice | Our Money, Our Staff Time, Volunteer Time, Another Group's Staff, Donated Goods, Donated Space, Donated Land Or Building, Indirect Costs We Didn't Charge |
| Given By Account, P | Lookup to Account | |
| Given By Name, P | Text | |
| Match Start Date, R; Match End Date | Date | |
| Hours | Decimal | |
| Hourly Rate | Money | What similar work pays here |
| Match Amount, R | Money | |
| How It Was Valued, R | Long text | |
| Financial Posting | Lookup, in the Financial foundation | For our own money. No two rows can share one. |
| Paid With Federal Money, R | Yes or no | It usually can't count |
| Counted On Another Award, R | Yes or no | It can't count |
| Document | Lookup to Core's Document | Sign-in sheets, receipts or an appraisal |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Reimbursement Claim | Lookup, in the Financial foundation | The claim that reported it |
| Award Match Status, R | New choice | Promised, Received, Checked, Reported, Refused |
| Refused Reason | Long text | |

### Award Change

**The person who manages the award owns it.** One row is one change, asked for or told to us.

**Name:** parts. The award's number and the change's number.

| Column | Type | Notes |
| --- | --- | --- |
| Award Received, R | Lookup, in the Financial foundation | |
| Change Number, R | Whole number | |
| Award Change Kind, R | New choice | More Time, More Money, Less Money, Move Money, New Scope, New Key Person, New Group To Fund, Bring Money Forward, Early End, Other |
| Who Asked, R | New choice | We Did, The Funder Did |
| What Changes, R | Long text | |
| Reason, R | Long text | |
| From Cost Line, To Cost Line | Lookup to Award Cost Line | For moving money |
| Change Amount | Money | |
| New End Date | Date | |
| Needs The Funder's Yes, R | Yes or no | |
| Ask By Date | Date | Worked out. Ten days before a federal award ends, for more time. |
| The approval | Four columns | Ours, before it's sent |
| Sent Date | Date | |
| Award Change Answer | New choice | Waiting, Yes, Partly, No, Not Needed |
| Answered Date | Date | |
| Answer Notes | Long text | |
| Document | Lookup to Core's Document | |
| Applied Date | Date | When a flow updated the award and its lines |

## Interagency Agreements

The agreement itself is in [Core](money-in-and-out.md#what-changes-in-cores-agreement). An order or an amendment is another agreement, with a parent.

### Agreement Party

**New since the design. The person responsible for the agreement owns it.**

**Name:** parts. The account's name and its part.

| Column | Type | Notes |
| --- | --- | --- |
| Agreement, R | Lookup to Core's Agreement | |
| Account, R, P | Lookup to Account | |
| Agreement Party Part, R | New choice | Gives The Service, Gets The Service, Equal Partner, Runs It For Everyone, Holds The Money |
| Share Percent | Decimal | Of the cost |
| Contact Person, P | Lookup to Contact | |
| Signer Name, Signer Title, P | Text | As signed |
| Signed Date | Date | |
| Approved By Their Board Date | Date | |
| Start Date, End Date | Date | When one joins late or leaves |
| Notice Given Date | Date | When one says it's leaving |

**An agreement can't be Active** until every party that's still in it has a signed date. A flow checks.

### Agreement Funding

**The person responsible for the agreement owns it.** One row is money set aside for one agreement, from one fund.

**Name:** parts. The agreement's number and the fund.

| Column | Type | Notes |
| --- | --- | --- |
| Agreement, R | Lookup to Core's Agreement | Usually the order |
| Money Direction, R | New choice | We Pay, They Pay Us |
| Funding Source, R | Lookup to Core's Funding Source | |
| Financial Classification | Lookup | |
| Funding Amount, R | Money | The most that can be billed |
| Funding Confirmation | Lookup to Core's Funding Confirmation | The money was there |
| Commit By Date | Date | |
| Bill By Date | Date | |
| Paid Ahead Amount | Money | |
| Paid Ahead Reason | Long text | |
| Billed Amount | Money | Worked out from the bills |
| Left Amount | Money | Worked out |
| Paid Ahead Left | Money | Worked out |
| Amount To Release | Money | |
| Released Date | Date | |
| Finance Reference Number | Text | |
| Agreement Funding Status, R | New choice | Planned, Set Aside, Used Up, Released, Closed |

### Agreement Bill

**The person who has to confirm the work owns it.** One row is one bill, in either direction.

**Name:** parts. The agreement's number and the bill's number.

| Column | Type | Notes |
| --- | --- | --- |
| Agreement, R | Lookup to Core's Agreement | |
| Agreement Funding | Lookup | |
| Money Direction, R | The choice above | |
| Other Party Account, R, P | Lookup to Account | |
| Bill Number, R | Text | |
| Bill Date, R | Date | |
| Period Start Date, Period End Date, R | Date | |
| Estimated Amount | Money | What they were told to expect |
| Bill Amount, R | Money | |
| How It Was Worked Out, R | Long text | Hours, rates or the share |
| Source Document | Lookup to Core's Document | The numbers behind it |
| Uses Money Paid Ahead, R | Yes or no | |
| Work Was Done | New choice | Waiting, Yes, Partly, No |
| Work Checked By, P | Lookup to User | |
| Work Checked Date | Date | |
| Work Check Notes | Long text | What they compared |
| The approval | Four columns | Never the person who checked the work |
| Due Date | Date | |
| Disbursement | Lookup to Core's Disbursement | When we pay |
| Debt | Lookup, in Fees and Debts | When they pay us |
| Dispute Reason | Long text | |
| Corrects Bill | Lookup to Agreement Bill | |
| Agreement Bill Status, R | New choice | Draft, Waiting For Check, Approved, Sent, Paid, Disputed, Canceled |

**A bill can't be approved before someone checks the work.** That's a server rule. A flow warns when a bill goes over the funding, or over the estimate.

## Help for people after a disaster: two tables in Public Benefits

**A program adds these when it needs them.** The filing's own staff can see them, and nobody else.

### Loss Item

The person deciding the case owns it. One row is one thing lost or damaged, or one bill.

**Name:** parts. The kind and its number on the filing. It doesn't say what was lost.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Issue, R | Lookup | |
| Household Member | Lookup | Whose it was. Blank when it's everyone's. |
| Loss Kind, R | New choice | Home, Belongings, Vehicle, Place To Stay, Moving Or Storage, Medical Or Dental, Funeral, Lost Pay, Counseling, Other |
| Loss Details, R | Long text | In their words |
| Loss Date, R | Date | |
| Own Or Rent | New choice | Owns, Rents, Borrowed, Doesn't Apply |
| Can't Live There | Yes or no | For a home |
| Needed For A Disability | Yes or no | Such as a ramp |
| Amount Asked | Money | |
| Checked Date | Date | |
| Checked How | New choice | Visit, Photos Or Video, Papers, Phone Call |
| Checked By, P | Lookup to User | |
| Allowed Amount | Money | |
| Allowed Reason | Long text | |
| Other Help Amount | Money | Worked out |
| Still Uncovered | Money | Worked out, and never less than zero |
| Benefit Evidence | Lookup | |

### Other Help

The person deciding the case owns it. One row is what one source paid, or might pay, for one loss. A payment that covers two losses gets two rows.

**Name:** parts. The kind of source and the answer.

| Column | Type | Notes |
| --- | --- | --- |
| Loss Item, R | Lookup | |
| Help Source Kind, R | New choice | Insurance, Federal Agency, State Or Local Agency, Charity, Employer, Lawsuit Or Settlement, Person Who Caused It, Other |
| Source Account, P | Lookup to Account | |
| Source Name, P | Text | |
| Claim Or Policy Number, P | Text | |
| Asked Date | Date | |
| Help Answer, R | New choice | Not Asked Yet, Waiting, Paid, Partly Paid, Refused, Can't Ask |
| Answered Date | Date | |
| Expected Amount | Money | |
| Paid Amount | Money | For this loss only |
| Paid Date | Date | |
| For The Same Loss, R | Yes or no | Only the same loss takes money off |
| Late Through No Fault Of Theirs | Yes or no | Help can start while insurance is late |
| Late Reason | Long text | |
| Benefit Evidence | Lookup | The refusal or the payment letter |
| Debt | Lookup, in Fees and Debts | When money has to come back |

**When a late payment comes in,** a flow works the numbers out again. If the person was paid twice for one loss, it asks staff whether to open a debt. It never opens one by itself.

## Links and columns these add

| Table | Gains |
| --- | --- |
| Award Received, in the Financial foundation | Award Year, Program Cluster Name, Reviewed Before Accepting Date, Formal Decision, Other Money For The Same Thing, Spent Amount, Money Received Amount, All Closed Date |
| Reimbursement Claim, in the Financial foundation | Award Cost Line, Program Income Amount, Is Paid Ahead |
| Financial Posting, in the Financial foundation | Award Cost Line |
| Required Report, in Core | Award Received, Award Requirement |
| Agreement, in Core | How It Ends, What Happens To Property, Filed With, Filed Date, Why This Agency, How Costs Are Set, Next Cost Check Date, Treasury Agreement Number, Closed Out Date *Changed January 1, 2027:* built in Core with the table. |
| Benefit Filing, in Public Benefits | Emergency |
| Benefit Issue, in Public Benefits | Promise To Repay Date |

That's 25 columns. Spent Amount and Money Received Amount are worked out from postings and claims.

**Each layer adds only what it can see.** Core holds the agreement's new columns. The foundation adds the report's link to an award. Grants Received adds the lookups to its own tables, because nothing below it can point up.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Every federal award](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-302.xml)** with its program, number, year and funder, and spending against the budget | Yes. The year was added by this test. |
| **[The yearly schedule](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-510.xml)** by program and by cluster, with what was passed on | Yes, as a report. The cluster was added by this test. |
| **[Reports](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-329.xml)** due 30 days after a quarter, or 90 after a year | Yes |
| **[Spend program income](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-305.xml)** before asking for more | Yes. Added by this test. |
| **[The agency's share](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-306.xml):** provable, needed, in the budget, and not counted twice or paid by another federal award | Yes |
| A volunteer's hour at the rate for similar work | Yes |
| **[Ask first](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-308.xml)** before changing the scope, a key person or the end date | Yes |
| A request for more time at least 10 days before the end | Yes. Added by this test. |
| **[Closing](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-344.xml):** every report in 120 days, and unspent money sent back | Mostly. Money sent back is a disbursement, and nothing links the two. |
| **[Washington's agreements](https://app.leg.wa.gov/RCW/default.aspx?cite=39.34.030)** say how long, how it's paid for, how it ends, and what happens to property | Yes. The last two were added by this test. |
| [Filed or posted online](https://app.leg.wa.gov/RCW/default.aspx?cite=39.34.040) before they take effect | Yes |
| **[Federal orders](https://www.law.cornell.edu/uscode/text/31/1535)** need a finding that it's in the government's interest, and not cheaper elsewhere | Yes. Added by this test. |
| Money not used in time is released | Yes |
| **[FEMA's help](https://www.govinfo.gov/content/pkg/CFR-2025-title44-vol1/xml/CFR-2025-title44-vol1-sec206-113.xml)** waits for insurance to refuse, pay or run late | Yes |
| **[Nobody is paid twice](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap68-subchapIII-sec5155.htm)** for one loss, and the person agrees to repay | Yes. The date they agreed was added by this test. |
| **[60 days to appeal](https://www.govinfo.gov/content/pkg/CFR-2025-title44-vol1/xml/CFR-2025-title44-vol1-sec206-115.xml)** | Yes, with Core's Decision Appeal |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Ramsey County, Minnesota](https://www.oversight.gov/sites/default/files/documents/reports/2026-07/26-068.pdf): an award left off the yearly list, and overlapping money the funder wasn't told about | Yes |
| [Prince William County, Virginia](https://www.pwcva.gov/assets/2026-12/PWC%2012152026%20FINAL%20Grants%20Management.pdf): payroll charged to a grant twice | Partly. A flow can flag two matching postings. The finance system has to fix them. |
| Money carried into the next year, asked for in writing | Yes. Added by this test. |
| [Palo Alto, California](https://www.paloaltoonline.com/news/2025/02/03/audit-palo-alto-falls-short-on-tracking-grants/): awards accepted without the checklist | Yes |
| [San Diego](https://www.sandiego.gov/sites/default/files/2025-02/performance-audit-of-the-city-s-grants-program.pdf): applications that went out without the city's approval first, and no central list | Yes |
| The same audit: nobody tracked how long approval took | Yes. The start date was added by this test. |
| Lessons from applications that lost | Yes. Added by this test. |
| [The Railroad Retirement Board](https://rrb.gov/sites/default/files/2025-04/Audit%20Report%20%2025-04.pdf): agreements without signatures, and no list | Yes |
| Five agreements billed past their funding | Yes, with a warning |
| Advance payments that nobody tracked | Yes. Added by this test. |
| Customers not told when a bill passed the estimate | Yes, with a warning. Added by this test. |
| [Salt Lake County's clerk](https://www.saltlakecounty.gov/globalassets/1-site-files/auditor/audit-services-division/audit-reports/2026/clerks-office-interlocal-follow-up_final.pdf): cities billed less than elections cost, with weak records behind the numbers | Yes. How It Was Worked Out is required. |
| [Salt Lake County's attorney](https://www.saltlakecounty.gov/globalassets/1-site-files/auditor/audit-services-division/audit-reports/2026/da-sl-city-interlocal-agreement-report_final.pdf): little on file about how a fee was set | Yes. Added by this test. |
| [Charleston, South Carolina, 2025](https://www.charleston-sc.gov/DocumentCenter/View/38534): a search for grants to apply for, by email | No. Grants.gov and paid services do that. |
| The same request: past applications by subject or department, with notes | Mostly. By department, and not by subject. |
| [Idaho, 2023](https://www.sco.idaho.gov/Documents/RFP%20Grant%20Solutions%20Mngmt%20System/Idaho%20RFP%202023-01%20GMS%20Software%20Solution.pdf): track the federal award and the match | Yes. The rest of that request is about giving grants. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| A new table, Agreement Party | Some agreements have three or more sides, and each one signs |
| Reports are in Core's Required Report | It was approved after the design, for every module that owes a report |
| Four Grants Received tables have new names | Each starts with "Award", as our naming rule asks |
| Other Help belongs to one loss | Only help for the same loss takes money off |

Approved Cost Line became Award Cost Line. Funding Application became Award Application, which also keeps it apart from a Grant Application someone sends us. Match Contribution became Award Match, and Award Amendment became Award Change.

## Library changes

None of these three parts is in the library yet. Their outlines gain five things:

| Part | Add |
| --- | --- |
| Grants received | Lessons from an application that lost |
| Grants received | Money carried into the next period |
| Interagency agreements | Everyone in the agreement, with their own signature |
| Interagency agreements | Money paid ahead, and the estimate beside each bill |
| Benefit claims | Losses, and other help for each one |

## Decisions

Every decision is approved.

1. **Build Grants Received's first round,** two tables. *Approved.*
2. **Build its second round,** three tables. *Approved.*
3. **Use Core's Required Report for reports to funders.** *Approved.* This changes the approved design, which used action items.
4. **Build Interagency Agreements,** with Agreement Funding and Agreement Bill. *Approved.*
5. **Add Agreement Party.** *Approved.* This changes the approved design.
6. **Refuse to approve a bill** until someone has checked the work. *Approved.*
7. **Add Loss Item and Other Help** to Public Benefits, when a program needs them. *Approved.*
8. **Never open a debt against a disaster survivor without a person deciding.** *Approved.*
9. **Add the 25 columns to other tables.** *Approved.*
10. **Add the 19 new choices,** and give four tables the names above. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.** Seven tables here have names made from other columns.
- **How postings arrive.** Everything that's worked out here depends on that, and it's [still undecided](financial.md#decisions).
- **Finding the same cost on two awards.** Two postings with the same amount and date can both be right. The flow can only ask.
- **Austin's audit of agreements.** I've only read a news report about it. Baltimore County's request for grants software refused to load, and so did an audit in Dallas.
- **A request for software to manage agreements.** I still haven't found one, so that half is tested only against audits and laws.
- **Federal agencies' own forms.** I read one agency's questions and answers about Treasury's system, and not its data standard.
- **Victim compensation.** The loss kinds cover it on paper. Nobody has tested it against a state's program.
- **Forms, views, roles and flows.** Those come with the build.
