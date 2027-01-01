# Columns: the Human Services foundation and Service Coordination

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Human services design](human-services.md) · [Adult Protective Services, Employment Services and Housing](protective-employment-housing-columns.md) · [Core's columns](core-columns.md) · [Public services columns](public-services-columns.md) · [Access test](access-test.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers the first half of step 18 in the build order: the foundation that four modules share, and the first of those modules. That's 17 tables and 348 columns, with 30 new choices. The other three modules have [their own page](protective-employment-housing-columns.md).

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design mostly holds.** Its 11 foundation tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **The foundation gains three tables.** Two are short lists: the services a program gives, and the rules for who comes first on a waiting list. The third, Outside Notice, moves up from Adult Protective Services.
- **Each program gets its own office in Dataverse.** That's how one program stays out of another's cases, and our December test showed the main part working.
- **A contact can still give a program away.** It shows who made it, who changed it last and who owns it. So workers in these programs don't create or edit contacts.
- **Families can be linked.** Each person still has their own case, and the cases of one family point to one lead case. That answers most of what Atlanta asks for.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means it exists today in Programs and Services and its values move. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

A user or team owns every table except the two lists, which the agency owns. Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

**The deadlines are settings for each program,** such as how soon a first visit is due. They don't need a table.

## Keeping programs apart

This matters more than any column here, so it comes first.

**Each program's team is its own office in Dataverse** (a business unit). Our roles already let a worker see their own cases and a supervisor see one office's. In the [access test](access-test.md#offices), a supervisor saw only their own office, and a record moved when its owner did.

**Each case gets a team,** because its appeal sits in Core. That's the [approved way](access-test.md#an-appeal-shared-by-several-modules) to share both.

**These are the places where someone could still notice a case:**

| Where | What it would show | What we'd do |
| --- | --- | --- |
| The person's contact | Who created it, who last changed it, and who owns it. A protective services worker's name says a lot. | A flow creates it, and a neutral team owns it. Workers keep addresses, phone numbers and notes on the case. |
| Core's Disbursement | The finance team sees the person, the module and the reason | Use the case number. Leave On Behalf Of Person empty, and keep the reason general. |
| Core's Privacy Consent | The person and the program that asked | The program's own team owns it |
| Core's Decision Appeal | The person and the module | The case's team sees it, and nobody else |
| Core's Corrective Action | The problem, in words | Name the incident's number and never the person |
| A lookup to a case or report | Its name, even to someone who can't open it | Every name here is a number, a title or parts with no person in them |
| An administrator | Everything | Nothing in Dataverse stops this. It's why [survivors' services run in their own environment](human-services.md#privacy). |

**Two things are untested:** one worker with a role in two programs, and four modules sharing these tables. Both need a test before any real person's record goes in.

## Two lists

The agency owns both, and everyone can read them. They name services and rules, never people.

### Program Service

One service that one program gives, such as home-delivered meals. It starts from Service in Programs and Services.

**Name:** a title.

| Column | Type | Notes |
| --- | --- | --- |
| Service Code, M | Text | |
| Description, M | Long text | |
| Program, R, M | Lookup to Core's Program | |
| Program Service Kind, R | New choice | Case Management, Personal Care, Meals, Transportation, Health, Counseling, Training, Job Help, Housing Help, Legal Help, Money Management, Equipment, Other |
| Service Unit, R | New choice | Quarter Hour, Hour, Day, Month, Visit, Trip, Meal, Item, Whole Job |
| Standard Price, M | Currency | For one unit |
| Legal Authority, M | Lookup | |

### Waiting List Preference

One published reason to move up a list, such as being displaced by a fire. Auditors in [Annapolis](https://www.hudoig.gov/sites/default/files/2019-08/2019-PH-1004.pdf) found points given to 378 families, and the authority's plan never said how many points each reason was worth.

**Name:** a title.

| Column | Type | Notes |
| --- | --- | --- |
| Program, R | Lookup to Core's Program | |
| Who Qualifies, R | Long text | |
| Proof Needed | Long text | |
| Preference Points | Decimal | Empty when the program ranks instead |
| Preference Rank | Whole number | |
| Published In, R | Text | The plan and section that say so |
| Effective Start Date, R; Effective End Date | Date | |

## The case

### Service Case

**The worker owns it.** A program's team owns it until someone picks it up. One row is one person in one program. It starts from Service Participation.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Case Number, R, M | Text, numbered automatically | It doesn't say which program |
| Program, R | Lookup to Core's Program | |
| Organization Unit, R, M | Lookup | The office doing the work |
| Person, R, P, M | Lookup to Contact | |
| Service Case Stage, R, M | Choice, changed | Asked For Help, Deciding, Waiting, Planning, Active, Closed |
| Family Lead Case | Lookup to Service Case | For a family in the same program. The form offers only cases in the same program. |
| Earlier Case | Lookup to Service Case | When someone comes back to the same program |
| Case Came From, R | New choice | The Person, Family, Provider, Another Agency, Court, Abuse Report, Staff, Other |
| Referred By Account, P | Lookup to Account | |
| Asked Date Time, R, M | Date and time | The deadlines start here |
| Eligibility Due Date | Date | Worked out |
| Eligibility Status, M | Choice, kept as it is | |
| Eligibility Decided By, P, M | Lookup to User | |
| Eligibility Decision Date, M | Date | |
| Eligibility Reason, M | Long text | |
| Eligibility Letter Sent Date | Date | |
| Priority, M | Core's Priority | |
| Language | Lookup to Core's Language | |
| Interpreter Needed | Yes or no | |
| Safe Address, Safe Phone, P | Text | Never copied to the contact |
| Reaching Them Safely, P | Long text | What works, and what not to do, such as leaving a message |
| Visitor Safety Notes | Long text | What a worker should know before going |
| Rights Explained Date | Date | |
| Rights Explained How | Text | The language and format |
| Other Roles And Safeguards | Long text | Any other part the worker plays in this person's life, and what guards against it |
| Visit Every | Whole number | In days |
| Next Visit Due Date | Date | Worked out |
| Next Review Date | Date | Worked out from the plan |
| Is Something Late | Yes or no | Worked out. It puts the case on the supervisor's list. |
| Services Start Date, M | Date | |
| Expected End Date, M | Date | |
| Closed Date, M | Date | |
| Case Close Reason | New choice | Goals Met, Person Declined, Not Eligible, Couldn't Find Them, Moved Away, Moved To A Facility, Died, Someone Else Took Over, Program Ended, Other |
| Closing Summary, M | Long text | Required to close |
| Remaining Risk | Core's Severity Level | Required to close an adult protective case |
| Closing Approved By, P | Lookup to User | Never the worker |
| Closing Approved Date | Date | |

**A case can't close** while a visit is late, an order to a provider is open, or a delivered service hasn't been checked. Iowa asks for the second, and New York City's rules call for a supervisor.

**Nobody can have two open cases in one program.** A flow flags a second one right after it's saved, and only looks inside that program.

### Case Team Member

The case's owner owns it. One row is one relative, guardian, advocate, provider or specialist.

**Name:** parts. The role and the case number, such as "Guardian, 10442".

| Column | Type | Notes |
| --- | --- | --- |
| Service Case, R | Lookup | |
| Case Team Role, R | New choice | Family, Friend, Guardian, Health Care Agent, Money Manager, Advocate, Provider, Staff, Emergency Contact, Other |
| Member Name, R, P | Text | Most relatives never need a contact |
| Member Person, P | Lookup to Contact | Only when there already is one |
| Member Account, P | Lookup to Account | |
| Staff User, P | Lookup to User | A flow lets them into the case |
| Relationship | Text | |
| Member Phone, Member Email, P | Text | |
| What They Can Decide | Long text | |
| Authority Document | Lookup to Core's Document | The court order or signed form |
| Authority Checked Date, Authority End Date | Date | |
| May Receive Information, R | Yes or no | |
| Must Not Be Told, R | Yes or no | Someone the person is afraid of. It shows at the top of the case. |
| Signs The Plan | Yes or no | |
| Start Date, End Date | Date | |

## What the person needs

### Needs Assessment

The person who did it owns it.

**Name:** parts. The kind and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Service Case, R | Lookup | |
| Needs Assessment Kind, R | New choice | First, Yearly, Something Changed, Person Asked, Before Closing |
| Tool Used, R; Tool Version | Text | |
| Assessment Due Date | Date | |
| Assessment Date | Date | |
| Assessed By, P | Lookup to User | |
| Assessed By Account, P | Lookup to Account | When a contractor did it |
| People Present, P | Long text | |
| Score | Decimal | |
| Score Meaning | Text | What the tool says that score means |
| Worker Disagrees | Yes or no | |
| Worker's Reason | Long text | Required when they disagree |
| Strengths And Preferences | Long text | |
| Summary, R | Long text | |
| In Danger Now, R | Yes or no | |
| Supporting Document | Lookup to Core's Document | The completed tool |

### Assessed Need

The assessment's owner owns it. One row is one need or risk.

**Name:** a title, such as "Meals at home". It shouldn't name a diagnosis.

| Column | Type | Notes |
| --- | --- | --- |
| Needs Assessment, R | Lookup | |
| Need Kind, R | New choice | Safety, Health, Daily Living, Food, Housing, Money, Work, Learning, Transportation, Legal, Social, Other |
| Severity, R | Core's Severity Level | |
| Description, R | Long text | |
| Is Risk, R | Yes or no | |
| What Lowers The Risk | Long text | Required for a risk |
| Need Answer, R | New choice | Undecided, In The Plan, Already Met, Person Declined, Nothing Available, Later |
| Need Answer Reason | Long text | |

## The plan

### Service Plan

The worker owns it. One row is one version.

**Name:** parts. The case number and the version, such as "10442, version 2".

| Column | Type | Notes |
| --- | --- | --- |
| Service Case, R | Lookup | |
| Plan Version, R | Whole number | Worked out |
| Earlier Plan | Lookup to Service Plan | |
| Service Plan Stage, R | New choice | Draft, Waiting For Signatures, Active, Replaced, Ended |
| Change Reason | Long text | Required after the first version |
| Plan Due Date | Date | Worked out |
| Agreed Later Date | Date | Only when the person agreed to it |
| Main Goal, R | Long text | In the person's words |
| What Matters To Them | Long text | |
| Where They Chose To Live | Long text | And the other places they were offered |
| Meeting Date | Date | |
| People At The Meeting, P | Long text | |
| Person Signed Date | Date | |
| Plan Signed As | New choice | The Person, Guardian, Other Representative |
| Signed By Name, P | Text | |
| Not Signed Reason | Long text | The only way to start a plan with no signature |
| Agency Signed By, P | Lookup to User | |
| Agency Signed Date | Date | |
| Copy Given Date | Date | |
| Copy Given How | Text | The language and format |
| Who Watches The Plan, R, P | Text | The person or organization that checks it's being followed |
| Plan Start Date, Plan End Date | Date | |
| Next Plan Review Date, R | Date | |
| Last Plan Review Date | Date | Worked out from the visits |
| Approved Total, Spent Total | Currency | Worked out from the planned services |
| Signed Copy | Lookup to Core's Document | |

**An active plan locks.** A new version starts as a copy of the last one, with its goals and services.

### Plan Goal

The plan's owner owns it.

**Name:** a title, in a few words.

| Column | Type | Notes |
| --- | --- | --- |
| Service Plan, R | Lookup | |
| Goal In Their Words, R | Long text | |
| Steps | Long text | |
| How We'll Know | Long text | |
| Target Date | Date | |
| Goal Progress, R | New choice | Not Started, Going Well, Some Progress, Stuck, Met, Dropped |
| Progress Notes | Long text | |
| Last Checked Date | Date | |
| Earlier Goal | Lookup to Plan Goal | The same goal in the last version |

### Planned Service

The plan's owner owns it. One row is one service for one goal.

**Name:** parts. The service and its start date.

| Column | Type | Notes |
| --- | --- | --- |
| Service Plan, R | Lookup | |
| Program Service, R | Lookup | |
| Plan Goal | Lookup | |
| Assessed Need | Lookup | |
| Service Given By, R | New choice | Our Staff, Contractor, Another Program, Family Or Friend, The Person |
| Provider Account, P | Lookup to Account | |
| How They Chose, R | Long text | The choices the person had, and why this one |
| Units Each Time | Decimal | |
| How Often | Core's Schedule Frequency | |
| Units Approved | Decimal | |
| Unit Price | Currency | Copied and locked |
| Approved Limit, R | Currency | The most it can cost |
| The approval | Four columns | Checked against the approver's [Signing Authority](core-columns.md#signing-authority) |
| Limit Before | Currency | Copied when the limit goes up |
| Limit Raise Reason | Long text | |
| Spent So Far, Left To Spend | Currency | Worked out, and carried over from the last version |
| Person Pays | Currency | |
| Other Payer Account, P | Lookup to Account | Insurance, or another program |
| Other Payer Amount | Currency | |
| Funding Source | Lookup | |
| Service Start Date, R; Service End Date | Date | |
| Backup Plan | Long text | What happens if nobody comes |
| Earlier Planned Service | Lookup to Planned Service | The same service in the last version |

**Raising the limit alone doesn't need a new version.** The person doesn't have to sign again because a price went up. It does need a fresh approval, and the approval is measured against the new total.

## Getting the help

### Service Referral

**The worker owns it.** One row is one request to one provider. It's also the order, when the agency is paying.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Referral Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Planned Service | Lookup | Required for an order |
| Program Service, R | Lookup | |
| Service Referral Kind, R | New choice | Ask For Help, Order And Pay, Give Information |
| Provider Account, R, P | Lookup to Account | |
| What We Told Them, R | Long text | Only what they need to know |
| Privacy Consent | Lookup to Core's Privacy Consent | |
| Shared Without Consent Under | Lookup to Core's Legal Authority | |
| Shared Without Consent Reason | Long text | |
| The approval | Four columns | For an order |
| Units Ordered | Decimal | |
| Amount Ordered | Currency | It can't pass what's left to spend |
| Sent Date Time | Date and time | |
| Reply Due Date | Date | |
| Service Referral Answer, R | New choice | Waiting, Accepted, On Their Waiting List, Refused, No Reply |
| Answered Date | Date | |
| Answered By, P | Text | |
| Refusal Reason | Long text | Required when they refuse |
| First Service Due Date | Date | |
| First Service Date | Date | Worked out |
| Order Canceled Date | Date | |
| Order Cancel Reason | Long text | |
| Service Referral Outcome | New choice | Got The Service, Started And Stopped, Never Started, Person Said No, No Longer Needed |
| Outcome Notes | Long text | |
| Referral Closed Date | Date | |

**It can't be sent without cover.** That means a consent that names this provider, covers this information and hasn't ended, or a law and a reason. Sending can't be undone, so a server rule checks the provider and the end date. A person checks that it covers the information.

**A yes from the provider also counts as its signature on the plan.** The Medicaid rule wants [everyone responsible to sign](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol4/xml/CFR-2025-title42-vol4-sec441-301.xml).

### Service Delivered

**Whoever gave it owns it.** One row is one service on one date. It starts from Service Activity.

**Name:** parts. The service and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Service Case, R, M | Lookup | |
| Program Service, R | Lookup | |
| Planned Service | Lookup | |
| Service Referral | Lookup | The order it's billed against |
| Service Date, R, M | Date | |
| Minutes, M | Whole number | |
| Units, R, M | Decimal | |
| Given By, P, M | Lookup to User | For our own staff |
| Provider Account, P | Lookup to Account | |
| Given By Name, P | Text | The provider's worker |
| Service Place, M | Text | |
| Service Notes, M | Long text | |
| Unit Price | Currency | Copied and locked |
| Service Cost, M | Currency | Worked out |
| Someone Else Paid, R | Yes or no | Counted in reports, and not against the limit |
| Delivery Check, R | New choice | Not Checked, Confirmed, Questioned, Turned Down |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Check Notes | Long text | |
| Disbursement | Lookup to Core's Disbursement | One payment can cover many rows |
| Supporting Document, M | Lookup to Core's Document | |
| Corrects Service Delivered | Lookup to Service Delivered | |

**A service over the limit is saved and stopped there.** It happened, so the record stays. A flow marks it Questioned, and it can't be paid until someone raises the limit.

### Case Visit

**The worker who's due to go owns it.** One row is one try. A flow makes the next one ahead of time, so a missed visit is a late row and not a gap.

**Name:** parts. The purpose and the due date.

| Column | Type | Notes |
| --- | --- | --- |
| Service Case, R | Lookup | |
| Case Visit Purpose, R | New choice | First Visit, Regular Visit, Plan Meeting, Plan Review, Checking A Service, Before Closing |
| Service Delivery Method, R | Choice, kept as it is | Home Visit, In Person, Phone, Virtual and others |
| Visit Due Date Time, R | Date and time | |
| Visit Date Time | Date and time | When they went or called |
| Visit Result, R | New choice | Planned, Saw Them, Spoke With Them, Nobody There, Person Refused, Couldn't Find Them, Canceled, Missed |
| Saw The Person | Yes or no | Worked out. Only Saw Them counts. |
| Seen Alone | Yes or no | |
| Visited By, P | Lookup to User | |
| Visited By Account, P | Lookup to Account | |
| Visit Notes | Long text | Required once it's happened |
| Notes Finished Date | Date | Worked out |
| Is Visit Late | Yes or no | Worked out |
| Late Reason | Long text | |
| Earlier Try | Lookup to Case Visit | |
| Tries So Far | Whole number | Worked out |
| Supervisor Asked Date | Date | |
| What We Decided | Long text | After several tries |
| Service Plan | Lookup | For a plan review |
| Plan Review Result | New choice | No Change, Change The Plan, End The Plan |
| Next Step | Long text | |

**A yearly review has its own row, even when nothing changes.** In [Nevada](https://leg.state.nv.us/audit/Full/BE2024/LA24-02%20Rehabilitation%20Division%20Report%20FINAL%20WEBSITE.pdf), 33 of 80 files had nothing to show that a yearly review happened.

## Waiting for help

### Waiting List Entry

**The office that runs the list owns it.** A list is one program, one service and one area.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Entry Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Program Service, R | Lookup | |
| Area Location | Lookup to Core's Location | When an area has its own list |
| Applied Date Time, R | Date and time | It never changes, so a place on the list can be given back |
| Drawing Number | Whole number | When places are drawn at random |
| Points Total | Decimal | Worked out from the preferences |
| Preferences Checked By, P | Lookup to User | |
| Preferences Checked Date | Date | |
| Waiting List Status, R | New choice | Waiting, On Hold, Offered, Chosen, Declined The Offer, Taken Off |
| Offered Date | Date | |
| Offer Reply Due Date | Date | |
| Chosen Date | Date | |
| Chosen By, P | Lookup to User | |
| Place When Chosen | Whole number | Worked out |
| Out Of Order Reason | Long text | Required when Place When Chosen isn't 1 |
| Out Of Order Approved By, P | Lookup to User | Never the person who chose |
| List At That Moment | File | Case numbers, dates and points, with no names |
| Last Passed Over Date | Date | |
| Passed Over Reason | Long text | |
| Asked To Confirm Date | Date | When we last asked if they still need it |
| Confirmed Date | Date | |
| Taken Off Date | Date | |
| Taken Off Reason | New choice | Got Help, No Reply, Asked To Leave, Not Eligible, Moved Away, Died, Other |
| Taken Off Letter Date | Date | |
| Put Back Date | Date | |
| Put Back Reason | Long text | |

**A many-to-many link to Waiting List Preference** holds every preference they qualify for.

## Telling someone outside

### Outside Notice

**The person who has to send it owns it.** One row is one organization that was told about a report or an incident. The design put this in Adult Protective Services. Service Coordination needs the same record, and modules can't share each other's.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Notice Number, R | Text, numbered automatically | |
| Service Case | Lookup | Empty when a report never became a case |
| Outside Notice Recipient, R | New choice | Police, Licensing Office, Medicaid Agency, Prosecutor, Ombudsman, Disability Rights Group, Bank, Medical Examiner, Another Program, Family Or Guardian, Other |
| Recipient Account, P | Lookup to Account | |
| Person Told, P | Text | |
| Legal Authority | Lookup | The law that requires or allows it |
| Notice Reason, R | Long text | |
| What We Told Them, R | Long text | |
| Method of Contact, R | Core's Method of Contact | |
| Notice Due Date Time | Date and time | |
| Notice Sent Date Time | Date and time | |
| Is Notice Late | Yes or no | Worked out |
| Their Reference Number | Text | |
| Their Reply Due Date | Date | |
| Their Reply Date | Date | |
| Outside Action | New choice | No Reply Yet, Opened A Case, Working With Us, Declined, Finished |
| What They Said | Long text | |

## Service Coordination: first round

### Critical Incident

**The person looking into it owns it,** who can't be the case's worker. The worker sees it through the case.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Incident Number, R | Text, numbered automatically | |
| Service Case, R | Lookup | |
| Critical Incident Kind, R | New choice | Abuse, Neglect, Exploitation, Restraint Or Seclusion, Medication Error, Unexpected Death, Serious Injury, Missing Person, Other |
| Severity, R | Core's Severity Level | |
| First Reported Severity | Core's Severity Level | Copied and locked |
| Happened Date Time, R | Date and time | |
| Incident Place | Text | |
| What Happened, R | Long text | |
| Incident And Service, R | New choice | During A Service, Because A Service Didn't Happen, Neither |
| Provider Account, P | Lookup to Account | |
| Planned Service | Lookup | |
| Incident Found By, R | New choice | Provider, Person Or Family, Our Staff, Claims Check, Another Agency, Other |
| Provider Learned Date Time | Date and time | |
| Report Due Date Time | Date and time | Worked out |
| Reported Date Time, R | Date and time | |
| Reported By Name, P | Text | |
| Is Report Late | Yes or no | Worked out |
| Done Right Away, R | Long text | |
| Went To Emergency Room, Stayed In Hospital | Yes or no | |
| Death Date | Date | |
| Who Looks Into It, R | New choice | Us, Another Agency, Both |
| Looking Into It Account, P | Lookup to Account | |
| Their Answer Due Date | Date | |
| We Took Over Date | Date | When the other agency didn't answer in time |
| Review Start Due Date, Review Start Date | Date | |
| Review Done Due Date, Review Done Date | Date | |
| Incident Conclusion | New choice | Confirmed, Not Confirmed, Couldn't Tell |
| What We Found | Long text | |
| Needs A Fix | Yes or no | The fix is Core's Corrective Action |
| Closed By, P | Lookup to User | |
| Closed Date | Date | |

### Rights Restriction

The worker owns it. One row is one limit, such as a locked kitchen. The columns follow [the eight things](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol4/xml/CFR-2025-title42-vol4-sec441-301.xml) a plan has to show.

**Name:** a number, because its kind alone says too much.

| Column | Type | Notes |
| --- | --- | --- |
| Restriction Number, R | Text, numbered automatically | |
| Service Plan, R | Lookup | |
| Assessed Need, R | Lookup | |
| Rights Restriction Kind, R | New choice | Privacy, Visitors, Food, Schedule, Locks, Money, Moving Around, Other |
| What's Limited, R | Long text | |
| Support Tried First, R | Long text | |
| Gentler Ways That Didn't Work, R | Long text | |
| Why It Fits, R | Long text | In proportion to the need |
| How We'll Measure, R | Long text | |
| What We've Measured | Long text | |
| Why It Won't Cause Harm, R | Long text | |
| Consent Date | Date | Required to start |
| Consent By Name, P | Text | |
| The approval | Four columns | |
| Restriction Start Date | Date | |
| End By Date, R | Date | |
| Next Check Date, R | Date | |
| Last Check Date | Date | |
| Restriction Check Result | New choice | Keep, Loosen, End |
| Restriction Ended Date | Date | |

**It stops being allowed on its end date.** A new plan version has to say again why it's needed.

## Service Coordination: second round

### Provider Service

The office that manages providers owns it. All staff can read it, because it's about a business.

**Name:** parts. The provider and the service.

| Column | Type | Notes |
| --- | --- | --- |
| Provider Account, R, P | Lookup to Account | |
| Program Service, R | Lookup | |
| Agreement | Lookup to Core's Agreement | |
| Who They Take | Long text | |
| Who They Don't Take | Long text | |
| Agreed Price | Currency | For one unit |
| Most People At Once | Whole number | |
| Open Places | Whole number | |
| Open Places Updated Date | Date | |
| Taking Referrals, R | Yes or no | |
| Not Taking Reason | Long text | |
| Staff Checks Seen Date | Date | When we last saw proof of background checks and training |
| Service Start Date, R; Service End Date | Date | |

**Two many-to-many links** list the places it covers, from Core's Location, and the languages its staff speak, from Core's Language.

## What goes away

Programs and Services [retires](human-services.md#decisions) once this foundation and Public Benefits are built. These are the parts that this foundation replaces:

| Today | What happens |
| --- | --- |
| Service Participation: 29 columns | 14 move to Service Case. Consent moves to the referral, and people acting for someone become team members. |
| Its amount paid, total cost and funding source | The plan and its services hold these |
| Its cooperation status | A visit's result says it each time |
| Service Activity: 17 columns | Nine move to Service Delivered |
| Its next steps and follow-up date | Case Visit |
| Service: 21 columns | Five move to Program Service |
| Service Offering and the tables under it | They go. What a program offers, where and to whom is in Program Service, the waiting list and Public Benefits' rules. |

## Links and columns these add

| Table | Gains | Why |
| --- | --- | --- |
| Decision Appeal, in Core | Service Case | Someone can object to any decision in their case |
| Quality Review, in Core | Service Case | Supervisors sample finished cases |
| Privacy Consent, in Core | Service Case | So a referral's form offers only this case's consents |
| Funding Confirmation, in Core | Service Referral | Iowa wants money set aside for each order |
| Corrective Action, in Core | Critical Incident | |
| Outside Notice | Critical Incident | Service Coordination adds it |

That's six columns.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[A Medicaid home care plan](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol4/xml/CFR-2025-title42-vol4-sec441-301.xml):** goals, strengths, needs, paid and unpaid help, risks and a backup plan | Yes. Backup Plan, Strengths And Preferences and unpaid help were added by this test. |
| The person chose where they live, from choices that are written down | Yes. Added by this test. |
| Who watches the plan | Yes. Added by this test. |
| Signed by everyone responsible, providers included | Partly. A provider's yes to its referral stands in for a signature, and a state may want more. |
| A review every 12 months, when things change, or when the person asks | Yes |
| Providers don't write the plan for someone they serve, with narrow exceptions | Partly. Other Roles And Safeguards records it, and nothing stops it. |
| Services the person runs themselves | Partly. Service Given By has The Person, and there's no budget for them to manage. |
| Eight things to show for each limit on a right | Yes |
| **[Critical incidents](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol4/xml/CFR-2025-title42-vol4-sec441-302.xml):** six kinds at least, including deaths, medication errors and misuse of restraints | Yes |
| Providers report them within the state's time limit | Yes |
| Look for unreported ones in claims and other agencies' records | Partly. Incident Found By says how one turned up, and nothing here reads claims. |
| Look into it ourselves if the other agency doesn't answer in time | Yes. Added by this test. |
| 90% started, finished and fixed on time | Yes. Each has a due date and a real one. |
| **[A consent for drug and alcohol treatment records](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol1/xml/CFR-2025-title42-vol1-sec2-31.xml):** who shares, who receives, what, why, until when, and a signature | Partly. The consent has no signature of its own, and the document holds it. |
| **[A health privacy authorization](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol2/xml/CFR-2025-title45-vol2-sec164-508.xml):** the same facts, plus how to take it back | Partly. The record shows when someone took it back. The signed form has to explain how. |
| **[A housing waiting list](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol4/xml/CFR-2025-title24-vol4-sec982-204.xml):** the date and time, bedrooms, preferences and race or ethnicity | Partly. Housing adds the bedrooms. Race and ethnicity wait for [one answer for every domain](#what-hasnt-been-checked). |
| Put someone back in their old place when a disability kept them from answering | Yes. Added by this test. |
| A reason for each choice [that an auditor can follow](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol4/xml/CFR-2025-title24-vol4-sec982-207.xml) | Yes |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [New York City](https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2025-23s7.pdf): 43 late first or follow-up visits | Yes. Each due visit is a row before it happens. |
| A case closed with no sign that a supervisor was asked | Yes. Closing needs one. |
| Notes missing, or written long after | Yes. Notes Finished Date was added by this test. |
| A supervisor has to talk it over after three failed tries | Yes. Added by this test. |
| [Nevada](https://leg.state.nv.us/audit/Full/BE2024/LA24-02%20Rehabilitation%20Division%20Report%20FINAL%20WEBSITE.pdf): nine cases spent $104,000 more than was approved | Yes |
| Providers that refer too many people to themselves | Partly. Referred By Account allows a count, and nobody is warned. |
| [Connecticut](https://oig.hhs.gov/documents/audit/11902/OAS-25-01-072.pdf): 48 incidents never reported, 11 late, and seven at the wrong level | Yes, for the last two. A service can't find what nobody tells it. |
| 158 gaps in providers' background checks and training | Partly. One date for each provider, and no list of workers. |
| [Annapolis](https://www.hudoig.gov/sites/default/files/2019-08/2019-PH-1004.pdf): no record of why one family went first | Yes |
| [Alameda County, 2025](https://www.acgov.org/gsaapp/purchasing/bidContent_ftp/rfpDocs/3042_RFP%232025-SSA-AAS-APSCM.docx): a reason for each refusal, and a first visit in seven business days | Yes. First Service Due Date was added by this test. |
| A visit at least every 30 days | Yes |
| [Atlanta, 2026](https://procurement.atlantaregional.org/wp-content/uploads/2026/06/Request-for-Proposals-2.pdf): family cases, sub-cases and linked cases | Mostly, inside one program. There's no shared plan for a family. |
| Billing, rates and units of service | Partly. It prices and checks services, and doesn't send invoices to a payer. |
| [Iowa Department for the Blind, 2022](https://bidopportunities.iowa.gov/Home/GetBidOpportunityDocument/26bd24eb-58dd-460b-a4b5-1049faf4d478): orders approved by a supervisor, canceled, or paid in parts | Yes. A referral is the order, because of this test. |
| No closing until every order is paid or canceled | Yes. Added by this test. |
| Several staff on one case | Yes. Staff User was added by this test. |
| Stop two people being entered with the same Social Security number | No, on purpose. It checks name and birth date, and keeps no number. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| A new list, Program Service | Four tables name a service, and its price and unit have to match |
| A new list, Waiting List Preference | Annapolis used points that were never published |
| Outside Notice moves here from Adult Protective Services | Two modules need it |
| A referral can also be an order | The same provider, service and answer would otherwise be typed twice |
| A provider's yes counts as its signature on the plan | The Medicaid rule wants one, and a table of signatures seemed too much |
| Cases can be linked as a family | Atlanta asks for it |
| The approved cost is on each service, and the plan adds them up | A limit on the whole plan wouldn't say which service to stop |
| Each program is its own office in Dataverse | The design left this open |
| Workers don't create or edit contacts | The contact would show who did |

## Library changes

The domain isn't in the library yet. Its outline gains five things:

| Process | Add |
| --- | --- |
| Agree on a plan | The choices the person had, a backup, and who watches it |
| Arrange a service | One record for the request and the order |
| Check back | A row for each visit before it's due, and a review that changes nothing |
| Keep a waiting list | Published preferences, and how someone gets their place back |
| Respond to an incident | Taking over when another agency doesn't answer |

## Decisions

Every decision is approved.

1. **Build the foundation,** 14 tables, with these columns. *Approved.*
2. **Add Program Service and Waiting List Preference** to it. *Approved.* This changes the approved design.
3. **Move Outside Notice to the foundation.** *Approved.* This changes the approved design.
4. **Keep programs apart by giving each its own office in Dataverse.** *Approved.* This is the one to look at hardest, and it still needs a test.
5. **Have a flow create contacts,** owned by a neutral team, and keep workers in these programs from editing them. *Approved.* Somebody else has to fix a misspelled name.
6. **Link a family's cases,** and leave a shared family plan for later. *Approved.*
7. **Use one table for a referral and an order.** *Approved.*
8. **Count a provider's yes as its signature.** *Approved.* An agency should check that its state agrees.
9. **Build Service Coordination's first round,** two tables, and its second, one table. *Approved.*
10. **Keep no Social Security numbers here.** *Approved.* A state agency that has to report them needs a dedicated product anyway.
11. **Add the six columns to other tables.** *Approved.*
12. **Add the 30 new choices,** and change the values in Service Case Stage. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.** Keeping programs apart is still the biggest risk here.
- **Names made from other records.** Five tables here use them, and that hasn't been tested.
- **Race, ethnicity and disability.** Federal housing and job programs ask for them. The handoff lists one question about them for every domain, so they aren't here.
- **Health privacy law.** I read what an authorization has to say, and only that. A program that gives health care needs a lawyer's view of the rest.
- **State rules.** States set the time limits for visits and incidents. I read none of them for this page.
- **How long to keep a case.** Nobody has looked.
- **Forms, views, roles and flows.** Those come with the build.
