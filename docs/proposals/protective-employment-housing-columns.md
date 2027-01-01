# Columns: Adult Protective Services, Employment Services and Housing

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Human services design](human-services.md) · [The foundation and Service Coordination](human-services-columns.md) · [Core's columns](core-columns.md) · [Regulatory columns](regulatory-columns.md) · [Legal Matters test](legal-matters-test.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers the second half of step 18 in the build order: three modules on top of the [Human Services foundation](human-services-columns.md). That's 16 tables and 290 columns, with 32 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design mostly holds,** and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **The foundation does most of the work.** Cases, visits, plans, referrals, services and waiting lists aren't repeated here.
- **The reporter's name is typed, hidden and never a contact.** Only staff who take reports can see it.
- **A housing stay is one person, not one family.** That's how we'd catch the overlaps Sacramento's auditors found.
- **Employment Services gains one table,** for checking on someone's job after 90 days and after they leave the program.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

No module covers any of this today. A user or team owns every table. Each table starts with [what its name shows](property-columns.md#what-a-name-shows). Most are numbers, because a lookup shows a record's name even to someone who can't open it.

**Each program stays in its own office in Dataverse,** as the [other page](human-services-columns.md#keeping-programs-apart) explains.

## Adult Protective Services: first round

Three tables. Visits, the plan and notices to the police are in the foundation.

### Abuse Report

**Whoever is deciding on it owns it.** It starts with the team that takes reports.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Report Number, R | Text, numbered automatically | |
| Received Date Time, R | Date and time | The visit deadline starts here |
| Method of Contact, R | Core's Method of Contact | |
| Adult Name, R, P | Text | As the reporter gave it |
| Adult Person, P | Lookup to Contact | Filled in once they're matched |
| Adult Age | Whole number | Often a guess |
| Adult Phone, Adult Address, P | Text | |
| Where They Are Now, P | Text | Such as a hospital |
| Adult Lives In | New choice | Own Home, Family's Home, Care Home, Group Home, No Home, Other |
| Language | Lookup to Core's Language | |
| What Was Reported, R | Long text | It shouldn't name the reporter |
| In Danger Now, R | Yes or no | |
| Danger To Workers | Long text | |
| Reporter Name, Reporter Contact Details, P | Text | Hidden from everyone but staff who take reports |
| Reporter Relationship, P | Text | Hidden in the same way |
| Abuse Reporter Kind, R | New choice | Must Report By Law, Family, Friend Or Neighbor, The Adult, Wouldn't Say, Other |
| Wants To Hear Back | Yes or no | |
| Adult Agreed To Tell Them | Yes or no | Required before anyone answers the reporter |
| Reporter Told Date | Date | |
| Abuse Report Urgency, R | New choice | Immediate Risk, Not Immediate |
| Urgency Reason, R | Long text | |
| Visit Due Date Time | Date and time | Worked out. 24 hours or seven days under the federal rule. |
| Earlier Reports Checked, R | Yes or no | |
| Earlier Reports Count | Whole number | Worked out once the adult is matched |
| Abuse Report Decision, R | New choice | Waiting, Opened A Case, Added To An Open Case, Sent Elsewhere, Not For Us |
| Decision Reason | Long text | |
| Decided By, P | Lookup to User | |
| Decision Date Time | Date and time | |
| Second Look By, P | Lookup to User | Required to turn a report away |
| Service Case | Lookup | Several reports can lead to one case |

**The words of a report can give the reporter away.** "My mother told me" hides nothing. So What Was Reported is a summary that staff write, and the original goes in the hidden columns or a restricted document.

### Abuse Allegation

**The investigator owns it.** One row is one kind of harm to one adult.

**Name:** a number, never the accusation.

| Column | Type | Notes |
| --- | --- | --- |
| Allegation Number, R | Text, numbered automatically | |
| Abuse Report, R | Lookup | |
| Service Case | Lookup | |
| Abuse Kind, R | New choice | Physical, Sexual, Emotional, Neglect, Self-Neglect, Financial, Abandonment, Other |
| What's Alleged, R | Long text | |
| Harm Start Date | Date | |
| Still Happening | Yes or no | |
| Amount Lost | Currency | |
| Alleged Person Name, P | Text | Empty for self-neglect |
| Alleged Person, P | Lookup to Contact | Only when there already is one |
| Alleged Account, P | Lookup to Account | Such as a care home |
| Alleged Person Relationship | New choice | Family, Friend, Paid Caregiver, Guardian Or Agent, Stranger, Unknown, Other |
| Finding Due Date | Date | Worked out |
| Experts Asked | Long text | |
| Abuse Finding, R | New choice | Open, Supported, Not Supported, Not Enough Evidence, Adult Wouldn't Take Part |
| Proof Level Used | New choice | Some Credible Evidence, More Likely Than Not, Clear And Convincing |
| Finding Reason | Long text | |
| The approval | Four columns | |
| Finding Date | Date | |
| Alleged Person Told Date | Date | |
| Appeal By Date | Date | |
| First Finding | The same choice | Copied and locked, in case an appeal changes it |

### Abuse Evidence

The person who gathered it owns it. The design called it Case Evidence. Our [naming rule](../design-conventions.md) wants the module's subject first.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Evidence Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Abuse Evidence Kind, R | New choice | Interview, Statement, Photo, Bank Record, Medical Record, What We Saw, Object, Other |
| Description, R | Long text | |
| Gathered Date Time, R | Date and time | |
| Gathered By, R, P | Lookup to User | |
| Gathered From, P | Text | |
| Person Interviewed, P | Text | |
| Interviewed Alone | Yes or no | |
| Points To, R | New choice | Supports It, Against It, Neither |
| Permission Given | Yes or no | |
| Legal Authority | Lookup | When there was no permission |
| Document | Lookup to Core's Document | |
| Where It's Kept | Text | For an object |

**A many-to-many link to Abuse Allegation** says what it's about, because one interview can cover several.

## Adult Protective Services: second round

### Protective Action

**The investigator owns it.** One row is one step taken to protect someone, such as an emergency order. The federal rule calls it [a last resort](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/xml/CFR-2025-title45-vol5-sec1324-403.xml).

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Action Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Protective Action Kind, R | New choice | Court Order, Guardian, Emergency Move, Bank Hold, Emergency Purchase, Other |
| The Danger, R | Long text | |
| Gentler Ways Considered, R | Long text | |
| What The Adult Wants, R | Long text | |
| Adult Can Decide, R | New choice in Core, Yes No Not Sure | Yes, No, Not Sure |
| How We Know | Long text | |
| The approval | Four columns | |
| Asked For Date | Date | |
| Court Name, Court Case Number | Text | |
| Protective Action Result, R | New choice | Waiting, Granted, Denied, Withdrawn |
| Action Start Date | Date | |
| End By Date, R | Date | |
| Next Check Date | Date | |
| Action Ended Date | Date | |
| Amount | Currency | For a purchase |
| Disbursement | Lookup to Core's Disbursement | |

## Employment Services: first round

Four tables. The plan for work is the foundation's Service Plan, with the job they want as its main goal.

### Employment Eligibility

**The counselor owns it.** One row is one decision, so a later review gets its own.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Eligibility Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Applied Date, R | Date | |
| Decision Due Date | Date | Worked out. 60 days under the federal rule. |
| Agreed Later Date | Date | |
| Later Date Reason | Long text | |
| Person Agreed Date | Date | Required for a later date |
| Needs Trial Work | Yes or no | |
| Trial Work Plan | Long text | |
| Trial Work End Date | Date | |
| What We Relied On, R | Long text | Which records, and never the diagnosis |
| Gets Disability Benefits | Yes or no | From Social Security |
| Employment Eligibility Result, R | New choice | Waiting, Eligible, Not Eligible |
| Decision Reason | Long text | |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Talked It Over Date | Date | Required before a no |
| Letter Sent Date | Date | |
| Service Referral | Lookup | Where we sent them instead |
| Review By Date | Date | Within 12 months, for some refusals |
| Service Priority Group | New choice | First, Second, Third, Not Ranked |
| Priority Group Reason | Long text | |
| Group Is Being Served | Yes or no | Worked out from a setting |
| Group Letter Sent Date | Date | |

**When a group isn't being served, its people wait.** They go on the foundation's waiting list, and no plan can start.

### Client Training

The counselor owns it.

**Name:** a title, such as "Welding certificate".

| Column | Type | Notes |
| --- | --- | --- |
| Service Case, R | Lookup | |
| Planned Service | Lookup | It holds the cost |
| Client Training Kind, R | New choice | College, Trade School, High School Or Equivalent, On The Job, Apprenticeship, Short Course |
| School Account, P | Lookup to Account | |
| Leads To A Credential, R | Yes or no | |
| Credential Sought | Text | |
| Training Start Date, R | Date | |
| Planned End Date | Date | |
| Training End Date | Date | |
| Client Training Result, R | New choice | Enrolled, Finished, Left Early, Never Started |
| Left Reason | Long text | |
| Credential Earned Date | Date | |
| Supporting Document | Lookup to Core's Document | |

### Job Placement

The counselor owns it. One row is one job, so a second job never overwrites the first one's dates.

**Name:** a number, because a job title and an employer can point to one person.

| Column | Type | Notes |
| --- | --- | --- |
| Placement Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Employer Account, R, P | Lookup to Account | |
| Job Title, R | Text | |
| Occupation Code | Text | The federal one |
| Job Start Date, R | Date | |
| Hours Each Week, R | Decimal | |
| Hourly Pay, R | Currency | |
| Same Pay As Others | Yes or no | As people there without a disability, for the same work |
| Works Alongside Others | Yes or no | |
| Benefits | Long text | |
| Pay Proof Kind | New choice | Pay Stub, Employer, The Person, Wage Records, Other |
| Matches The Plan, R | Yes or no | |
| Support At Work | Long text | |
| Ninety Days Date | Date | Worked out |
| Agreed It's Going Well Date | Date | The person and the counselor both |
| Told About Later Help Date | Date | |
| Job End Date | Date | |
| Job End Reason | New choice | Quit, Laid Off, Let Go, Better Job, Health, Temporary Job Ended, Other |

### Employment Check

**New.** The counselor owns it. One row is one check on whether someone is working. Federal programs are measured [two and four quarters after someone leaves](https://www.govinfo.gov/content/pkg/CFR-2025-title20-vol4/xml/CFR-2025-title20-vol4-sec677-155.xml), when they may have a job we never heard about.

**Name:** parts. The reason and the due date.

| Column | Type | Notes |
| --- | --- | --- |
| Service Case, R | Lookup | |
| Job Placement | Lookup | |
| Employment Check Reason, R | New choice | Ninety Days, Second Quarter After Leaving, Fourth Quarter After Leaving, Regular |
| Check Due Date, R | Date | |
| Checked Date | Date | |
| Checked By, P | Lookup to User | |
| Couldn't Reach Them | Yes or no | |
| Is Working | Yes or no | Empty until we know |
| Same Employer | Yes or no | |
| Hours Each Week | Decimal | |
| Hourly Pay | Currency | |
| Quarter's Earnings | Currency | |
| Pay Proof Kind | The same choice | |
| Check Notes | Long text | |

## Employment Services: second round

### Skill Gain

The counselor owns it. One row is one step forward of a kind the federal rule counts.

**Name:** parts. The kind and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Client Training, R | Lookup | |
| Skill Gain Kind, R | New choice | Grade Level, Diploma, Report Card, Progress Report, Exam |
| Gain Date, R | Date | |
| Fiscal Period, R | Lookup to Core's Fiscal Period | |
| Description | Long text | |
| Supporting Document, R | Lookup to Core's Document | It doesn't count without proof |

### Employer Account

The staff member who works with them owns it. All staff can read it.

**Name:** parts. The employer's name.

| Column | Type | Notes |
| --- | --- | --- |
| Account, R, P | Lookup to Account | |
| Contact Person, P | Lookup to Contact | |
| Jobs They Hire For | Long text | |
| Open Jobs | Whole number | |
| Open Jobs Updated Date | Date | |
| Workplace Access | Long text | |
| Last Talked Date | Date | |
| Working With Us Since Date | Date | |
| Stopped Date | Date | |
| Stopped Reason | Long text | |

## Housing: first round

### Housing Unit

The housing office owns it. One row is one apartment, room or shelter bed.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Unit Number, R | Text, numbered automatically | Ours, not the one on the door |
| Housing Unit Kind, R | New choice | Apartment, House, Room, Shelter Bed, Motel Room |
| Unit Address, R, P | Text | |
| Address Is Private, R | Yes or no | |
| Location | Lookup to Core's Location | Never for a private address, because all staff can read locations |
| Landlord Account, P | Lookup to Account | |
| Bedrooms | Whole number | |
| Most People | Whole number | |
| Unit Access Features | New choice, several allowed | No Steps, Wide Doors, Roll-In Shower, Grab Bars, Visual Alarms, Other |
| Rent Asked | Currency | |
| Utilities Included | Text | |
| Takes Vouchers | Yes or no | |
| Housing Unit Status, R | New choice | Open, Held, Lived In, Being Repaired, Closed |
| Open From Date | Date | |
| Last Passed Inspection Date | Date | Worked out |

### Housing Member

The case's owner owns it. One row is one person in the family.

**Name:** a number, so a lookup never shows who it is.

| Column | Type | Notes |
| --- | --- | --- |
| Member Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Member Name, R, P | Text | |
| Member Person, P | Lookup to Contact | |
| Birth Date, P | Date | |
| Place In Family, R | New choice | Head, Spouse Or Partner, Child, Other Adult, Live-In Aide |
| Counts For Bedrooms, R | Yes or no | |
| Needs Access Features | Yes or no | |
| Joined Date, R | Date | |
| Left Date | Date | |
| Left Reason | Text | |

### Housing Stay

**The housing office owns it.** One row is one person in one unit. A flow makes one for each member of a family.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Stay Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Housing Member, R | Lookup | |
| Housing Unit, R | Lookup | |
| Provider Account, P | Lookup to Account | Who runs it |
| Lived Before, R | New choice | Own Home, Home With Help, Family Or Friends, Shelter, Another Unit Here, Hospital Or Treatment, Jail Or Prison, Care Home, Outside, Died, Unknown |
| Stay Start Date, R | Date | |
| Expected End Date | Date | |
| Lease Signed Date | Date | |
| Told To Leave Date | Date | |
| Told To Leave Reason | Long text | |
| Told How To Object Date | Date | |
| Stay End Date | Date | |
| Stay End Reason | New choice | Found A Home, Moved To Another Unit, New Provider, Time Ran Out, Asked To Leave, Left Without Word, Died, Other |
| Went To | The same choice as Lived Before | Required to end a stay. Unknown is an answer. |
| Went To Details | Text | |
| Next Stay | Lookup to Housing Stay | For a move inside the program |
| Days Stayed | Whole number | Worked out |
| Dates Overlap | Yes or no | Worked out. It goes on the supervisor's list. |
| Dates Explained | Long text | Why an overlap or a gap is right |

**A family that changes doesn't have to leave and come back.** When one person moves out, only their stay ends. In Sacramento, the whole family had to be taken out and entered again, and the dates stopped matching.

**An overlap is flagged, not blocked.** Dataverse's own rules can't compare one row with others, so a flow does it just after saving. The design said two stays can't overlap, and this is as close as we get without custom code.

## Housing: second round

### Housing Voucher

The housing office owns it. The design called it Voucher.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Voucher Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Waiting List Entry | Lookup | |
| Voucher Bedrooms, R | Whole number | |
| Issued Date, R | Date | |
| First End Date, R | Date | At least 60 days later under the federal rule |
| Extended To Date | Date | |
| Extension Reason | Long text | |
| Extended For A Disability | Yes or no | |
| Asked To Rent Date | Date | The clock stops here |
| Rent Answer Date | Date | And starts again here |
| Days Stopped | Whole number | Worked out |
| Runs Out Date | Date | Worked out |
| Housing Unit | Lookup | |
| Housing Voucher Status, R | New choice | Looking, Waiting For An Answer, In Use, Ran Out, Given Back, Ended |
| Used Date | Date | |
| Voucher Ended Date | Date | |
| Voucher End Reason | Long text | |

### Rent Share

The housing office owns it. One row is one amount for one stretch of time.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Rent Share Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Housing Voucher | Lookup | |
| Housing Unit, R | Lookup | |
| Rent Share Reason, R | New choice | Start, Yearly Check, Income Changed, Family Changed, Rent Changed, Correction |
| Rent Share Start Date, R | Date | |
| Rent Share End Date | Date | |
| Yearly Income Used | Currency | Copied and locked |
| Income Proof | Lookup to Core's Document | |
| No Outside Proof Reason | Long text | Required without proof from someone else |
| Most We Can Pay | Currency | The payment standard for their size |
| Rent To Owner, R | Currency | |
| Utility Allowance | Currency | |
| Family Pays, Agency Pays, R | Currency | |
| How We Worked It Out, R | Long text | |
| Rent Compared Date | Date | With similar homes nearby |
| Rent Compared By, P | Lookup to User | |
| The approval | Four columns | |
| Family Told Date, Landlord Told Date | Date | |
| Corrects Rent Share | Lookup to Rent Share | |

**It records the amounts and doesn't calculate them.** The federal formula has many parts, and I read only some. A person types the amounts and shows the working.

### Unit Inspection

**The inspector owns it.** One row is one check of one unit.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Inspection Number, R | Text, numbered automatically | |
| Housing Unit, R | Lookup | |
| Unit Inspection Kind, R | New choice | Before Move-In, Regular, Complaint, Quality Check, Going Back |
| Complaint Date Time | Date and time | |
| Inspection Due Date Time, R | Date and time | 24 hours or 15 days after a complaint |
| Inspected Date Time | Date and time | |
| Inspected By, P | Lookup to User | |
| Inspected By Account, P | Lookup to Account | |
| Unit Inspection Result, R | New choice | Planned, Passed, Failed, Couldn't Get In |
| Dangerous Problems | Long text | |
| Dangerous Fix By Date Time | Date and time | Worked out. 24 hours. |
| Other Problems | Long text | |
| Other Fix By Date | Date | Worked out. 30 days. |
| More Time Until Date | Date | |
| More Time Reason | Long text | |
| Landlord Told Date Time | Date and time | |
| Fixes Confirmed Date | Date | |
| Fix Proof Kind | New choice | Went Back, Photos, Other |
| Payments Held From Date, Payments Held Until Date | Date | |
| Earlier Inspection | Lookup to Unit Inspection | |
| Document | Lookup to Core's Document | |

**Why not the Regulatory foundation's inspection?** That one is for licenses and permits, with checklists, violations and penalties. Here there's one landlord, two deadlines and a payment to hold.

## Links and columns these add

| Table | Gains | Why |
| --- | --- | --- |
| Outside Notice | Abuse Report | Police may have to be told before there's a case |
| Decision Appeal, in Core | Abuse Allegation | The person said to have done it may object |
| Waiting List Entry | Bedrooms Needed | The federal rule wants it on the list |

That's three columns.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Taking reports](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/xml/CFR-2025-title45-vol5-sec1324-405.xml)** at any hour, with one way to do it online | Partly. The form needs the [portal](portals.md). |
| Telling a required reporter if a case was opened, when they ask and the adult agrees | Yes. Added by this test. |
| **[Two speeds](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/xml/CFR-2025-title45-vol5-sec1324-402.xml):** 24 hours in person, or seven days | Yes |
| The adult hears about their rights at first contact | Yes, on the case |
| **[The level of proof](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/xml/CFR-2025-title45-vol5-sec1324-403.xml)** used for a finding, and the experts asked | Yes. Both were added by this test. |
| Emergency spending to keep someone safe | Yes, with Emergency Purchase |
| The risk that's left and the reason for closing | Yes, on the case |
| **[Conflicts of interest](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/xml/CFR-2025-title45-vol5-sec1324-404.xml):** each double role, and what guards against it | Yes, on the case. Added by this test. |
| **[Job program eligibility](https://www.govinfo.gov/content/pkg/CFR-2025-title34-vol2/xml/CFR-2025-title34-vol2-sec361-41.xml)** in 60 days, or a date the person agreed to | Yes |
| **[A no](https://www.govinfo.gov/content/pkg/CFR-2025-title34-vol2/xml/CFR-2025-title34-vol2-sec361-43.xml)** only after talking, with a letter, a referral and a review in 12 months for some | Yes. Three columns were added by this test. |
| **[People with the most significant disabilities first](https://www.govinfo.gov/content/pkg/CFR-2025-title34-vol2/xml/CFR-2025-title34-vol2-sec361-36.xml)** when money is short | Yes |
| **[What a file has to show](https://www.govinfo.gov/content/pkg/CFR-2025-title34-vol2/xml/CFR-2025-title34-vol2-sec361-47.xml):** pay at or above the minimum, and no less than others get | Partly. It holds the pay, and someone has to know the local minimum. |
| **[Closing after a job](https://www.govinfo.gov/content/pkg/CFR-2025-title34-vol2/xml/CFR-2025-title34-vol2-sec361-56.xml):** 90 days, both agree it's going well, and they know about later help | Yes. Two columns were added by this test. |
| **[Six federal measures](https://www.govinfo.gov/content/pkg/CFR-2025-title20-vol4/xml/CFR-2025-title20-vol4-sec677-155.xml):** working two and four quarters later, pay, credentials, skills and the same employer | Yes, with the new table. It doesn't add them up. |
| **[A voucher's time limit](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol4/xml/CFR-2025-title24-vol4-sec982-303.xml):** 60 days or more, extra time, and a clock that stops | Yes |
| **[Inspections](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol4/xml/CFR-2025-title24-vol4-sec982-405.xml):** before move-in, every two years, and after complaints | Yes |
| **[Proof of income from someone else](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol4/xml/CFR-2025-title24-vol4-sec982-516.xml),** or why there's none | Yes. Added by this test. |
| **[A fair rent check](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol4/xml/CFR-2025-title24-vol4-sec982-507.xml)** before signing and before any increase | Yes. Added by this test. |
| **[Survivors' details](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol1/xml/CFR-2025-title24-vol1-sec5-2007.xml)** kept out of shared systems | Yes, by leaving them out. Nothing here has a place for them. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [New York City](https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2025-23s7.pdf): a second report two days after a case closed, sent to a different worker | Yes. Earlier Reports Count is on the report. |
| [Sacramento](https://www.cityofsacramento.gov/content/dam/portal/auditor/Audit-Reports/Audit%20of%20the%20City%27s%20Homeless%20Response%20City%20Motel%20Program.pdf): 115 people with overlapping stays | Yes, flagged within minutes |
| 247 stays with an unclear or conflicting place they went | Mostly. One list, and no "Other". |
| A change of provider recorded as going somewhere new | Yes. New Provider is a reason, and Next Stay links the two. |
| [Nevada](https://leg.state.nv.us/audit/Full/BE2024/LA24-02%20Rehabilitation%20Division%20Report%20FINAL%20WEBSITE.pdf): hearing aids bought for people who showed no sign of looking for work | Partly. The plan needs a job as its goal, and nothing proves it's meant. |
| [Iowa, 2022](https://bidopportunities.iowa.gov/Home/GetBidOpportunityDocument/26bd24eb-58dd-460b-a4b5-1049faf4d478): several jobs, without losing the first start date | Yes |
| Training, credentials and skill gains | Yes |
| Priority groups, and a letter to each person about theirs | Yes. Added by this test. |
| A reminder to assign a Social Security work ticket | No. Gets Disability Benefits finds the people, and the rest is a second look. |
| The federal report with over 400 facts | No, as the design says |

## Where this differs from the design

| Change | Why |
| --- | --- |
| A new table, Employment Check | The federal measures ask about jobs long after the placement |
| A stay is one person, not a family | One person can leave while the rest stay |
| An overlap is flagged, not blocked | Blocking it needs custom code |
| Outside Notice is in the foundation | Service Coordination needs it too |
| Case Evidence becomes Abuse Evidence, and Voucher becomes Housing Voucher | The naming rule |
| The reporter is typed and not a contact | All staff can read contacts |

## Library changes

None of these three domains is in the library yet. Their outlines gain six things:

| Domain | Add |
| --- | --- |
| Adult protective services | A check for earlier reports, and the level of proof |
| Adult protective services | Answering the reporter only if the adult agrees |
| Employment services | Priority groups |
| Employment services | Checks after someone leaves |
| Housing | One stay for each person |
| Housing | Two deadlines on one inspection |

## Decisions

Every decision is approved.

1. **Build Adult Protective Services,** three tables and then one, with these columns. *Approved.*
2. **Hide the reporter's details,** and never make the reporter a contact. *Approved.*
3. **Need a second person to turn a report away.** *Approved.* It adds work on a busy night, and a wrong no is the worst mistake this module can make.
4. **Build Employment Services,** four tables and then two. *Approved.*
5. **Add Employment Check.** *Approved.* This changes the approved design.
6. **Build Housing,** three tables and then three. *Approved.*
7. **Make a stay one person.** *Approved.* This changes the approved design.
8. **Flag overlapping stays instead of blocking them.** *Approved.* This changes the approved design.
9. **Type the rent amounts, and don't calculate them.** *Approved.*
10. **Rename Case Evidence and Voucher.** *Approved.*
11. **Add the three columns to other tables.** *Approved.*
12. **Add the 32 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.** Hiding columns worked in the [Legal Matters test](legal-matters-test.md). Created By still shows who typed a report.
- **State law on abuse reports.** States decide who must report, who can see a report, and what happens to someone with a finding against them. I read none of it.
- **The rest of the rent rules.** I read parts of the ones on rent, income checks and payment limits. Deductions, utilities and hardship have rules of their own.
- **Race, ethnicity and disability.** Federal housing and job programs ask for them. They wait for one answer that covers every domain.
- **A request for housing software or adult protective software.** Alameda's was for a service. Iowa's covers only job programs.
- **Shelters' federal data rules.** The list of places people go is ours. A program that reports to a shared homeless system has to match that system's list.
- **Forms, views, roles and flows.** Those come with the build.
