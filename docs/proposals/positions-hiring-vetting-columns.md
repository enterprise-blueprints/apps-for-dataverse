# Columns: Positions, Hiring and Personnel Vetting

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Positions and Hiring design](positions-and-hiring.md) · [Personnel vetting design](personnel-vetting.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day,** including [what the procurement test adds](#what-the-procurement-test-adds), which came later. Nothing here is built. It covers the first rounds in step 3 of the build order: 32 tables, changes to two more, and 416 columns in all.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved designs mostly hold.** Five things change, and they're [listed together](#where-this-differs-from-the-designs).
- **An applicant isn't a contact right away.** Everyone who uses a module can read every contact, so an application keeps what the person typed. They usually become a contact when they're offered the job.
- **One vacancy can fill several positions.** The design allowed one, and agencies often announce five of the same job at once.
- **Vetting needs two more small lists:** the checks each level needs, and the factors a decision can rest on.
- **Hiring gets simpler.** It goes from 13 tables and 264 columns to 16 tables and 199.
- **I tested it against four sets of real rules,** two federal and two from California. They added columns to Hiring's certificates and priority claims, and one table to Vetting.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account. **M** means the column exists today, sometimes under another name. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes.

A user or team owns every table here, except the three marked as the agency's.

## The Workforce foundation

### Position: three new columns

| Column | Type | Notes |
| --- | --- | --- |
| Risk Level | New choice, Position Risk Level | Low, Moderate, High |
| Position Sensitivity | New choice | Not Sensitive, Noncritical, Critical, Special |
| Funding Source | Lookup to Core's Funding Source | Replaces the Funding Code text |

Staff set the first two by hand until [risk designation](positions-and-hiring.md#positions-first-round) gets its own record. The foundation's flow also has to clear Released For Filling Date when a position is filled.

### Job Series and Job Classification: one new column

*Added January 1, 2027.* Core's Job Series and the foundation's Job Classification each gain **Is Mission Critical,** a yes or no, for the [reports](first-reports.md#what-the-sketches-found-missing).

### Vetting Request

New. Hiring or a contract's manager creates it, and Vetting answers it. **It never holds a reason.**

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Position | Lookup to Position | Blank for a contractor or volunteer |
| Organization Unit | Lookup to Organization Unit | The office they'd work in |
| Vetting Subject Type, R | New choice | Applicant, New Hire, Employee, Contractor, Volunteer |
| Request Reason, R | New choice | New Job, Different Job, Renewal, Contract Work, Volunteer Work |
| Risk Level | The new choice above | Copied from the position |
| Position Sensitivity | The new choice above | Copied from the position |
| Clearance Level | Lookup to Core's Clearance Level | |
| Requested By, P | Lookup to User | |
| Requested Date, R | Date | |
| Needed By Date | Date | |
| Vetting Request Status, R | New choice | Requested, In Progress, May Start Early, May Start, May Not Start, Canceled |
| May Start Date | Date | |
| Valid Until Date | Date | When the decision runs out |

**A proposed refusal still shows as In Progress.** Anything else would tell the manager something before the person has had a chance to answer.

**The request and the case are two records.** That's one of the two ways the [access test](access-test.md#what-a-requester-sees) found to keep the person asking out of the staff's notes.

## Positions

### Position Request

| Column | Type | Notes |
| --- | --- | --- |
| Position Request Type, R | New choice | Establish, Change, Move, Abolish, Change Funded Hours, Reorganize |
| Organization Unit, R | Lookup to Organization Unit | The office asking |
| Requested By, P | Lookup to User | |
| Submitted Date | Date | |
| Work Description | Long text | What the position would do |
| Justification, R | Long text | |
| ~~In Staffing Plan~~ | | *Removed January 1, 2027.* Each item points to the plan's line [once there's a plan](workforce-planning-columns.md#changes-to-other-tables). |
| Proposed Effective Date | Date | |
| Position Request Status, R | New choice | Draft, Submitted, In Review, Approved, Partly Approved, Declined, Withdrawn |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Decision Reason | Long text | |
| Document | Lookup to Core's Document | Such as an organization chart |

**Core's Funding Confirmation gets two columns from Positions:** Position Request, and Full Time Equivalent Remaining.

### Position Request Item

One row for each position. Five identical new positions are five rows, because each one becomes a position of its own.

| Column | Type | Notes |
| --- | --- | --- |
| Position Request, R | Lookup | |
| Position | Lookup to Position | Blank for a new one, until a flow creates it |
| Item Action, R | New choice | Create, Change, Move, Abolish |
| Current Organization Name, Current Supervisor Position Number, Current Job Class, Current Pay Grade | Text | Copied when it's submitted, and locked |
| Current Full Time Equivalent | Decimal | Copied too |
| New Title | Text | |
| New Organization Unit | Lookup to Organization Unit | |
| New Reports To Position | Lookup to Position | |
| New Job Series | Lookup to Job Series | |
| New Job Classification | Lookup to Job Classification | For state and local agencies |
| New Pay Grade | Lookup to Pay Grade | |
| New Full Time Equivalent | Decimal | |
| New Position Designation | Core's Position Designation | Career, Temporary, Term and so on |
| Effective Date | Date | |
| Decision Status, R | Core's Item Decision Status | Each one can get its own answer |
| Staffing Plan Line | Lookup | *Added January 1, 2027.* Built with [workforce planning](workforce-planning-columns.md), in step 7 |
| Outside Plan Reason | Long text | The same. This or the line is required before approval. |

### Vacancy Review

| Column | Type | Notes |
| --- | --- | --- |
| Position, R | Lookup to Position | |
| Position Assignment | Lookup to Position Assignment | Who left, and when it started |
| Vacated Date, R | Date | |
| Requested By, P | Lookup to User | |
| Requested Action | New choice, Vacancy Action | Fill As Is, Restructure, Abolish, Leave Open |
| Request Reason | Long text | |
| Exception Reason | Long text | Why the usual review doesn't apply |
| Decided Action | Vacancy Action | |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Decision Reason | Long text | |
| Position Request | Lookup | The request it led to, if any |
| Staffing Plan Line, Outside Plan Reason | Lookup, long text | *Added January 1, 2027.* As on Position Request Item |

**Fill As Is sets the position's Released For Filling Date.** That's the whole handoff to Hiring.

### Classification Action

| Column | Type | Notes |
| --- | --- | --- |
| Position, R | Lookup to Position | |
| Position Request | Lookup | |
| Position Description | Lookup | The version to classify |
| Classification Reason, R | New choice | New Position, Changed Duties, New Standard, Vacancy, Appeal Or Audit, Correction |
| Requested By, P | Lookup to User | |
| Received Date, R | Date | |
| Found Complete Date | Date | When nothing was missing. The clock starts here. |
| Finished Date | Date | |
| Classification Status, R | New choice | Received, Waiting For Details, In Progress, Finished, Withdrawn |

### Classification Evaluation

| Column | Type | Notes |
| --- | --- | --- |
| Position Description, R | Lookup | |
| Classification Action | Lookup | |
| Classification Standard, R | Text | The standard and its date |
| Official Title | Text | |
| Job Series | Lookup to Job Series | For federal agencies |
| Job Classification | Lookup to Job Classification | For state and local agencies |
| Pay Grade | Lookup to Pay Grade | |
| Factor Details | Long text | Each factor, its level and its points |
| Total Points | Whole number | |
| Controlling Duties | Long text | The duties that decided the grade |
| Overtime Status | Core's Exemption Status | Exempt or Non-Exempt |
| Classified By, R, P | Lookup to User | |
| Classified Date, R | Date | |
| Second Reviewed By, P | Lookup to User | Never the person in Classified By |
| Second Review Date | Date | |
| Second Review Agrees | Yes or no | |
| Second Review Notes | Long text | |

### Position Description: four new columns

| Column | Type | Notes |
| --- | --- | --- |
| Supervisor Certified By, P | Lookup to User | They say the duties are accurate |
| Supervisor Certified Date | Date | |
| Replaces Description | Lookup to Position Description | |
| Is Standard Description | Yes or no | One that several positions share |

## Hiring

**Everything changes its name,** as approved, so nothing starts with "HR". Every table starts with Hiring except Applicant Interview and Pre-Employment Check, which were named earlier.

### Hiring Request

| Column | Type | Notes |
| --- | --- | --- |
| Position, R, M | Lookup to Position | It has to be released for filling |
| Hiring Vacancy | Lookup | **New.** Several requests can share one vacancy. |
| Organization Unit, R, M | Lookup to Organization Unit | |
| Hiring Reason, R, M | Choice, changed | Replacement, Temporary Backfill, Seasonal, Project Based, First Filling |
| Replaces Person, P, M | Lookup to Contact | |
| Requested By, P, M | Lookup to User | A contact today |
| Requested Date, M | Date | |
| Justification, M | Long text | |
| Proposed Start Date, M | Date | |
| The approval | Core | |

### Hiring Vacancy

| Column | Type | Notes |
| --- | --- | --- |
| Announcement Number, R, M | Text | |
| Organization Unit, R, M | Lookup to Organization Unit | |
| Hiring Manager, R, P, M | Lookup to User | A contact today |
| Hiring Path, R | New choice | Public, Current Employees, Veterans, Displaced Employees, Students And Graduates, Direct Hire, Other |
| Legal Authority, M | Lookup to Legal Authority | The authority to hire this way |
| Opening Date, Closing Date, M | Date | |
| Open Until Filled, M | Yes or no | |
| Minimum Salary, Maximum Salary, M | Currency | |
| Salary Frequency | Core's Schedule Frequency | |
| Work Location, M | Lookup to Location | |
| Remote Eligible, M | Yes or no | |
| Vacancy Status, R | New choice | Draft, Approved, Open, Closed, Rating, Referred, Filled, Canceled |
| Cancel Reason | Long text | |
| Canceled Date | Date | *Added January 1, 2027,* for the [reports](first-reports.md#what-the-sketches-found-missing) |
| Target Days | Whole number | *Added January 1, 2027.* How long hiring should take, in days. It starts from a setting. |

**The hiring specialist is the owner.** Counts of applications come from views, so nobody types them.

### Hiring Posting

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Vacancy, R, M | Lookup | |
| Posting Place, R, M | Choice, changed | Agency Website, Government Jobs Site, Internal Site, Professional Group, School, Newspaper, Other |
| Web Address, M | Text | |
| Posting Text, M | Rich text | Exactly as published. Three columns today. |
| Posting Start Date, Posting End Date, M | Date | |
| Publication Status, R, M | Core's Publication Status | |
| Posted By, P, M | Lookup to User | |
| Replaces Posting | Lookup | |
| Correction Notes | Long text | What changed, and why |

### Hiring Assessment Plan

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Vacancy, R | Lookup | |
| Ranking Method, R | New choice | Categories, Score, Pass Or Fail |
| Preference Method, R | New choice | Points Added, First In Category, First On The List, None |
| Category Rules | Long text | What puts someone in each group |
| Passing Score | Decimal | |
| Referral Rule | Long text | How many names go to the manager |
| The approval | Core | It locks the plan |

### Hiring Assessment Requirement

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Assessment Plan, R | Lookup | |
| Requirement Use, R, M | Choice, changed | Minimum Qualification, Must Pass, Scored, Preferred |
| Assessment Method, R | New choice | Application Review, Questionnaire, Written Exam, Skills Test, Interview |
| Competency, M | Lookup to Competency | |
| Credential Type, M | Lookup to Core's Credential Type | |
| Job Connection, R | Long text | Why the job needs it |
| Rating Guide, M | Long text | What each score means |
| Weight, M | Decimal | |
| Highest Score | Decimal | |
| Passing Score | Decimal | |

### Hiring Application

**The person's own details stay here.** Only the people handling the vacancy can open it.

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Vacancy, R, M | Lookup | |
| Hiring Posting, M | Lookup | Where they found it |
| Submitted Date Time, R, M | Date and time | |
| Applicant First Name, Applicant Middle Name, Applicant Last Name, P, M | Text | As typed. Only the last name is required. |
| Applicant Email, Applicant Phone, P, M | Text | As typed |
| Applicant Address Line 1, Applicant Address Line 2, Applicant City, Applicant Postal Code, P, M | Text | As typed |
| Applicant State Or Province, M | Lookup to State or Province | |
| Applicant Person, P, M | Lookup to Contact | Filled in with the first offer, or sooner for a current employee or someone who appeals |
| Current Employee, M | Yes or no | |
| Resume Document, M | Lookup to Core's Document | |
| Application Answers | Long text | |
| Application Status, R | New choice, Hiring Application Status | The library's nine: Received, Qualified, Not Qualified, Referred, Not Referred, Selected, Not Selected, Hired, Withdrawn |
| Status Reason, M | Long text | What the notice says |
| Quality Category | New choice | Best Qualified, Well Qualified, Qualified |
| Total Score, M | Decimal | Worked out from the ratings |
| Preference Claimed, M | New choice | None, Veteran, Disabled Veteran, Family Of A Veteran, Other |
| Preference Proof | Lookup to Core's Document | A hidden column. It can show a disability. |
| Preference Decision | Core's Item Decision Status | |
| Preference Decided By, P | Lookup to User | |
| Preference Points | Decimal | |
| Consent To Share | Yes or no | With other offices that are hiring |
| Notice Date | Date | |
| Notice Sent To, P | Text | The address used, copied and locked |

### Hiring Rating

One rater's score for one requirement. It replaces three tables.

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Application, R, M | Lookup | |
| Hiring Assessment Requirement, R, M | Lookup | |
| Applicant Interview, M | Lookup | When the score comes from one |
| Rated By, P, M | Lookup to User | One of these two is filled in |
| Rated By Person, P, M | Lookup to Contact | Someone from outside the agency on the panel |
| Conflict Declaration, R | Lookup to Core's Conflict Declaration | Signed first |
| Score, M | Decimal | |
| Rating Reason, M | Long text | |
| Rated Date, M | Date | |

### Hiring Priority Claim

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Application, R | Lookup | |
| Priority Program, R | New choice | Displaced From This Agency, Displaced From Another Agency, Rehire List, Other |
| Proof Document | Lookup to Core's Document | |
| Last Pay Grade | Text | |
| In Local Area | Yes or no | |
| Well Qualified | Yes or no | |
| Review Reason | Long text | |
| Reviewed By, P | Lookup to User | |
| Second Reviewed By, P | Lookup to User | Required when the answer is no. Never the first reviewer. |
| Second Review Date | Date | |
| Second Review Agrees | Yes or no | |
| Claim Result | New choice | Referred First, Not Well Qualified, Not Eligible, Exception Used, Vacancy Canceled |
| Exception Reason | Long text | |
| Another Priority Hire | Yes or no | Someone else with priority got the job |
| Notice Date | Date | |

### Hiring Certificate

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Vacancy, R | Lookup | |
| Certificate Type, R | New choice | Regular, Selective, Amended |
| Selective Reason | Long text | The extra skill the job needs |
| Selection Rule | Long text | Who the manager may choose, such as the top group |
| Issued Date, R | Date | |
| Issued By, P | Lookup to User | |
| Issued To, R, P | Lookup to User | |
| Return By Date | Date | |
| Returned Date | Date | |
| Amends Certificate | Lookup | |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Check Notes | Long text | |

### Hiring Certificate Candidate

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Certificate, R | Lookup | |
| Hiring Application, R | Lookup | |
| Referral Order, R | Whole number | |
| Referred Category, Referred Score, Referred Preference | Text | Copied when it's issued, and locked |
| Candidate Action, R | New choice | Waiting, Selected, Not Selected, Declined, No Reply, Withheld |
| Action Reason | Long text | |
| Action Date | Date | |
| Restored Date | Date | When a withheld name goes back on |

### Applicant Interview

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Application, R, M | Lookup | |
| Scheduled Date Time, M | Date and time | |
| Duration Minutes, M | Whole number | |
| Interview Type, M | Choice, changed | Phone, Video, In Person |
| Interview Location, M | Lookup to Location | |
| Meeting Link, M | Text | |
| Question Set | Lookup to Core's Document | The same for everyone |
| Accommodation Details | Long text | A hidden column, for the hiring specialist only |
| Attendance Status, M | Core's Attendance Status | |
| Interview Notes, M | Long text | |

**The panel is whoever has a rating.** Each member gets a blank Hiring Rating when the interview is set up, so no panel table is needed.

### Hiring Reference

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Application, R | Lookup | |
| Reference First Name, Reference Last Name, P | Text | As typed. They don't become a contact. |
| Reference Organization Name | Text | |
| Reference Email, Reference Phone, P | Text | |
| Reference Relationship | Text | |
| Consent Date | Date | When the applicant agreed |
| Asked Date | Date | |
| Answered Date | Date | |
| Reference Answers | Long text | |
| Recorded By, P | Lookup to User | |

### Hiring Selection

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Certificate Candidate, R | Lookup | It names the certificate and the application |
| Hiring Request, R | Lookup | **New.** Which position this person would fill |
| Selected By, R, P | Lookup to User | |
| Selection Date, R, M | Date | |
| Selection Reason, M | Long text | |
| Selection Status, R | New choice | Proposed, In Review, Approved, Returned, Withdrawn |

### Hiring Selection Review

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Selection, R | Lookup | |
| Reviewer Type, R | New choice | Personnel Office, Committee, Executive, Budget Office |
| Sent Date | Date | |
| Review Result | New choice, Selection Review Result | Approved, Returned, Declined |
| Review Reason | Long text | |
| Exception Reason | Long text | Why this one skipped the review |
| Decided By, P | Lookup to User | Never the person in Selected By |
| Decision Date | Date | |

### Hiring Offer

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Selection, R, M | Lookup | |
| Offer Type, R | New choice | Tentative, Final |
| Offered Title, Offered Pay Grade, M | Text | Copied when it's sent, and locked |
| Offered Step | Whole number | |
| Offered Salary, M | Currency | |
| Salary Frequency, M | Core's Schedule Frequency | |
| Employment Type, M | Core's Employment Type | |
| Sign On Bonus, Relocation Allowance, M | Currency | |
| Offer Conditions, M | Long text | |
| Proposed Start Date, M | Date | |
| Sent Date, M | Date | |
| Sent By, P, M | Lookup to User | A contact today |
| Offer Expiration Date, M | Date | |
| Offer Response, R, M | Choice, changed | Pending, Accepted, Declined, Expired, Taken Back |
| Response Date, M | Date | |
| Decline Reason, M | Long text | |
| Offer Document, M | Lookup to Core's Document | |

### Pre-Employment Check

| Column | Type | Notes |
| --- | --- | --- |
| Hiring Offer, R, M | Lookup | |
| Pre-Employment Check Type, R, M | Choice, changed | Vetting, Drug Test, Medical Exam, License Or Credential, Education, Work Eligibility, Other |
| Vetting Request | Lookup to the foundation's Vetting Request | Its status is all Hiring sees |
| Completion Status, R, M | Core's Item Completion Status | |
| Check Result, M | Choice, changed | Cleared, Cleared With Conditions, Not Cleared, Canceled |
| Needed Before Start, M | Yes or no | |
| Started Date, Due Date, Completed Date, M | Date | |
| Provider Account, M | Lookup to Account | |

**There's no column for details.** Medical and drug test results stay out of Hiring. Result Details and Supporting Document go.

**Two shared tables get a lookup from Hiring:** Conflict Declaration to the vacancy, and Decision Appeal to the application. The foundation's personnel action keeps its link to the selection.

## Personnel Vetting

**Roles come first,** as approved. Nothing gets moved or renamed until these four exist:

| Role | What it opens |
| --- | --- |
| Vetting Specialist | Their own cases, and the checks and concerns under them |
| Vetting Adjudicator | The cases they're on. They write determinations and proposed denials. |
| Vetting Deciding Official | The proposed denials they're asked to decide, and what the person was shown |
| Vetting Manager | Counts and due dates, and no concerns. Assigns cases. |

A manager's role can't hide some columns by itself. The concerns, the results and the reasons sit in tables that role can't read, and the case holds only who it's about, the level, the dates and a status.

### Vetting Standard

The agency owns it.

| Column | Type | Notes |
| --- | --- | --- |
| Standard Code, R | Text | |
| Risk Level | The foundation's new choice | |
| Clearance Level | Lookup to Core's Clearance Level | |
| Forms Needed | Long text | |
| Uses Continuous Vetting | Yes or no | |
| Reply Days | Whole number | How long someone has to answer a refusal |
| Legal Authority | Lookup to Legal Authority | |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Vetting Standard Check

**New.** The agency owns it. One check that a level needs.

| Column | Type | Notes |
| --- | --- | --- |
| Vetting Standard, R | Lookup | |
| Vetting Check Type, R | New choice | Fingerprints, Criminal Records, Court Records, Abuse Registry, Credit, Employment, Education, References, Neighbors, Military Records, Driving Record, Interview, Lie Detector, Medical Or Psychological, Full Investigation, Other |
| Years Covered | Whole number | |
| Repeat Months | Whole number | Blank when it's done once |
| Needed For Early Start | Yes or no | |

### Vetting Factor

**New.** The agency owns it. One thing a decision can rest on.

| Column | Type | Notes |
| --- | --- | --- |
| Factor Code, R | Text | |
| Factor Explanation, R | Long text | In the rule's own words |
| Legal Authority | Lookup to Legal Authority | |
| Not For Current Employees | Yes or no | |
| Outside Body Decides | Yes or no | Only another agency may act on it |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Vetting Case

This is the Personnel Security Review table, with 41 columns today.

| Column | Type | Notes |
| --- | --- | --- |
| Vetting Request | Lookup to the foundation's Vetting Request | |
| Person, R, P, M | Lookup to Contact | |
| Vetting Subject Type, R | The foundation's new choice | It decides which rules apply |
| Vetting Reason, R, M | Choice, changed | New Request, Renewal, Higher Level, Alert, Report, Transfer |
| Vetting Standard, R | Lookup | Replaces the fixed levels |
| Organization Unit, M | Lookup to Organization Unit | |
| Received Date, R, M | Date | |
| Earlier Decision Checked Date, M | Date | Federal agencies have to look first |
| Earlier Decision Accepted, M | Yes or no | |
| Earlier Decision Account, M | Lookup to Account | Whose decision it was |
| Forms Sent Date | Date | |
| Forms Received Date | Date | |
| Privacy Consent | Lookup to Core's Privacy Consent | The person's signed permission |
| Due Date, M | Date | |
| Vetting Case Status, R, M | Choice, changed | Received, Waiting For Forms, Checks Under Way, Deciding, Closed, Canceled |
| Closed Date, M | Date | |

### Vetting Check

It also replaces the Personnel Background Investigation table. A full investigation is one more kind of check.

| Column | Type | Notes |
| --- | --- | --- |
| Vetting Case, R, M | Lookup | |
| Vetting Check Type, R, M | The new choice above | |
| Provider Account, M | Lookup to Account | |
| Source Name, Source Email, Source Phone, P | Text | A former employer or neighbor, as typed. They don't become a contact. |
| Ordered By, P, M | Lookup to User | |
| Ordered Date, M | Date | |
| Due Date, M | Date | |
| Received Date, M | Date | |
| Reference Number, M | Text | |
| Period Start Date, Period End Date, M | Date | The years it looked at |
| Vetting Check Result | New choice | Nothing Found, Concern Found, Incomplete, Couldn't Be Done |
| Returned Date, Return Reason | Date, long text | When it's sent back as incomplete |
| Document, M | Lookup to Core's Document | |

### Vetting Concern

| Column | Type | Notes |
| --- | --- | --- |
| Vetting Case, R | Lookup | |
| Vetting Factor, R | Lookup | |
| Concern Source, R | New choice | Check, Alert, The Person, Supervisor, Internal Investigation, Someone Else |
| Vetting Check | Lookup | The check that raised it |
| Concern Details, R | Long text | |
| Conduct Start Date, Conduct End Date | Date | How long ago it was matters |
| Confirmation Status, R | New choice | Not Checked Yet, Confirmed, Not Confirmed |
| Confirmation Details | Long text | How they know |
| Confirmed By, P | Lookup to User | |
| Confirmed Date | Date | |
| Favorable Details | Long text | What weighs in the person's favor |
| Concern Result | New choice | Settled, Settled With Conditions, Not Settled |
| Result Reason | Long text | |
| Proposed Denial | Lookup | The proposal that names it |

**A proposal can't name a concern that isn't confirmed.** The federal manual says [an alert isn't evidence](personnel-vetting.md#what-the-rules-say).

### Trust Determination

This is the Personnel Adjudication table, with 44 columns today.

| Column | Type | Notes |
| --- | --- | --- |
| Vetting Case, R, M | Lookup | |
| Determination Type, R, M | Choice, changed | Early Start, Suitability, Fitness, Clearance, Identity Card |
| Determination Result, R, M | Choice, changed | Favorable, Favorable With Conditions, Unfavorable, No Decision |
| Clearance Level, M | Lookup to Core's Clearance Level | |
| Conditions, M | Long text | |
| Determination Reason, M | Long text | |
| Decided By, R, P, M | Lookup to User | A contact today |
| Decision Date, R, M | Date | |
| Valid Until Date | Date | |
| Proposed Denial | Lookup | Required before an unfavorable result |
| Person Told Date, M | Date | |
| Reported To Account | Lookup to Account | The central system it's reported to |
| Reported Date | Date | |
| Document, M | Lookup to Core's Document | |

### Proposed Denial

| Column | Type | Notes |
| --- | --- | --- |
| Vetting Case, R | Lookup | |
| Denial Action, R | New choice | Don't Hire, Remove, Bar For A Period, Deny Clearance, Take Away Clearance |
| Denial Reasons, R | Long text | What the person reads |
| Proposed By, R, P | Lookup to User | |
| Notice Sent Date | Date | |
| Notice Sent To, P | Text | The address used, copied and locked |
| Evidence Requested Date | Date | |
| Evidence Shared Date | Date | |
| Evidence Document | Lookup to Core's Document | Exactly what they were given |
| Reply Due Date | Date | From the standard's Reply Days |
| Reply Date | Date | |
| Reply Text | Long text | |
| Reply Document | Lookup to Core's Document | |
| Representative Person, P | Lookup to Contact | |
| Decided By, P | Lookup to User | Never the person in Proposed By |
| Decision Date | Date | |
| Denial Result | New choice | Upheld, Upheld In Part, Dropped |
| Decision Reason | Long text | |
| Decision Sent Date | Date | |
| Effective Date | Date | |
| Bar End Date | Date | |
| Appeal By Date | Date | |

**Core's Decision Appeal gets a lookup to it.** That case then uses a [team we create](access-test.md#decisions-from-the-results), so one change covers the case and its appeal.

### Vetting Eligibility

This is the Personnel Security Eligibility table, with 49 columns today.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P, M | Lookup to Contact | |
| Trust Determination, R | Lookup | |
| Eligibility Type, R, M | Choice, changed | Position Of Trust, Clearance, Contract Access |
| Clearance Level, M | Lookup to Core's Clearance Level | |
| Position | Lookup to Position | |
| Organization Unit, M | Lookup to Organization Unit | |
| Eligibility Status, R, M | Choice, changed | Active, Suspended, Taken Away, Expired, Ended |
| Start Date, R, M | Date | |
| End Date, M | Date | |
| Next Review Date, M | Date | |
| Conditions, M | Long text | |
| Briefing Date, Debriefing Date, M | Date | |

**I left out three columns on purpose:** Compartments Authorized, Special Access Programs and Foreign Government Approvals. Even a program's name can be classified, and [that question is still open](personnel-vetting.md#decisions).

### Eligibility Change

| Column | Type | Notes |
| --- | --- | --- |
| Vetting Eligibility, R | Lookup | |
| Eligibility Change Type, R | New choice | Granted, Suspended, Restored, Raised, Lowered, Conditions Changed, Taken Away, Ended, Passed To Another Agency |
| Change Date, R | Date | |
| Change Reason | Long text | |
| Decided By, P | Lookup to User | |
| Old Level, New Level | Text | Copied and locked |
| Vetting Case | Lookup | |
| Receiving Account | Lookup to Account | |

**The other three tables wait.** Continuous Evaluation and Reportable Event change in the second round, and Access Credential waits for Facility security. They stay as they are until then, behind the new roles.

## Tested against real rules

**[Los Angeles County's civil service rules](https://hr.lacounty.gov/wp-content/uploads/2026/05/CSRs-6-7-8-10-11-Full-Text-Plain-Language-Guide.pdf)** work differently from federal hiring, so they were the hardest test:

| What they ask for | This design |
| --- | --- |
| Groups by score, with veterans' credit added first | Yes, with Preference Method and Preference Points |
| A manager picks from the top group, or the next one when it's too small | Yes, as a written rule. The app doesn't work it out. |
| Selective certification for an extra skill, with the reason | Yes. Added by this test. |
| Withhold a name, say why, and restore it later | Yes. Added by this test. |
| Three business days to answer about availability | Partly. No Reply is there, and the deadline is an Action Item. |
| Fifteen business days to protest | Yes, with Core's Decision Appeal |
| Lists that last, get canvassed and serve other vacancies | No. That's the [eligible list](positions-and-hiring.md#state-and-local-hiring), in a later round. |

**[The federal rule for displaced employees](https://www.law.cornell.edu/cfr/text/5/330.706)** says what the final notice has to tell them. The design covers all five: whether they were well qualified, the second review's result, whether someone else with priority was hired, any exception used, and whether the vacancy was cancelled. The last three were missing.

**[The June 2026 suitability rule](https://www.govinfo.gov/content/pkg/FR-2026-06-30/html/2026-13154.htm)** led to the factor list:

| What it says | This design |
| --- | --- |
| Ten factors, and an agency can't act on two of them itself | Yes, with Outside Body Decides |
| One factor covers applicants and new hires, not current employees | Yes, with Not For Current Employees |
| Whoever proposes can't be whoever decides, and they can't discuss the case privately | The first part. The second is a rule for people. |
| Report each investigation and decision to a central system | Yes, for decisions. A check's own report date isn't there. |
| Continuous vetting needs signed permission | Yes, with Privacy Consent |
| Everyone who decides has been trained | In Learning, not here |

**[California's General Services procedure](https://www.dgs.ca.gov/-/media/Divisions/OHR/Attachments/Abolish-Establish-Procedures.pdf)** for adding and ending positions asks for the office, fiscal year, duties, position number, classification, effective date and two sign-offs. The design has all of them. The budget office signs Core's Funding Confirmation, which also has the fiscal year.

## What the procurement test adds

**Written later on December 30, 2026, and approved the same day.** These columns come on top of the 416 counted above. We tested the library's vetting domain against five procurements: two from the Defense Counterintelligence and Security Agency, and one each from the Consumer Financial Protection Bureau, HUD and Tennessee. The library's test changes are published. They add 15 columns on six of the tables above.

| Table | New columns | Why |
| --- | --- | --- |
| Vetting Request | Urgent Reason (long text) | An office can ask for a case to go first |
| Vetting Case | Vetting Priority (new choice: Routine, High, Urgent), Priority Reason (long text), Previous Vetting Case (lookup) | A manager decides what goes first. A new case can follow an earlier refusal, or one closed without a decision. |
| Vetting Standard Check | Search Area (new choice: Nationwide, Statewide, County, Another Country), Must Report (long text) | Two programs can want different answers from the same check |
| Vetting Check | Place Checked (text), Check Question (long text), Check Cost (currency), Stopped Date (date), Stop Reason (long text) | One check for each place a person lived, a short investigation of one question, and work that ends early |
| Proposed Denial | Company Report Sent Date, Appearance Requested Date, Appearance Date (dates) | A person gets a copy of a credit report [before a refusal rests on it](https://www.law.cornell.edu/uscode/text/15/1681b), and can ask to appear |
| Vetting Eligibility | Agreement Signed Date (date) | The nondisclosure agreement comes [before any classified information](https://www.law.cornell.edu/cfr/text/32/2001.80) |

**Two choices get one more value.** Vetting Check Result gains Stopped Early, and Concern Source gains Forms, for a risk that a person's own answers show.

**Two tables wait for the second round,** with alerts and reports. One would hold the rules that rate an alert, and the other would record a threat passed to another office. Questions from people being vetted would use the planned [Public Contact](public-services.md#public-contact) feature.

## Where this differs from the designs

| Change | Why |
| --- | --- |
| An applicant becomes a contact at the first offer, not when they apply | The [rule for people](people.md#what-the-record-keeps-for-itself) came later. It also keeps every applicant off a list that all staff can read. |
| A vacancy can cover several hiring requests | One announcement often fills several identical jobs |
| Vetting Standard Check is a table | Each check repeats on its own schedule |
| Vetting Factor is a table | The rules change, and states have their own |
| The Background Investigation table folds into Vetting Check | The design didn't say what happens to it. It's one more kind of check, with the same provider, dates and result. |

**What goes away:** the counts people typed, nine approval columns on a selection, and choices such as "Cultural Fit" and "Strong Hire". So do an applicant's expected salary, education level and LinkedIn profile.

## Library changes

| Domain | Change |
| --- | --- |
| Hiring | Let a vacancy cover several hiring requests |
| Hiring | Add what a priority claim's notice has to say: an exception used, another priority hire, or a cancelled vacancy |
| Hiring | Add a certificate's kind and reason, and a name withheld or restored. This goes with the [certificate candidate](positions-and-hiring.md#library-changes) already planned. |
| Hiring | Keep an applicant's details as typed on the application, as Public records does |
| Personnel vetting, new | Start with these ten records when the domain is written |

The library comes first, as in every step. Its Hiring and Positions changes are written. Personnel vetting is a whole new domain, so it's a round of its own. *Changed December 30, 2026:* the Hiring and Positions changes are published. Personnel vetting is published, with all ten of these records.

## Decisions

Every decision is approved.

1. **Add the three Position columns and Vetting Request** to the foundation. *Approved.*
2. **Add Positions' five tables** and the columns on Position Description. *Approved.*
3. **Rebuild Hiring as these 16 tables.** *Approved.*
4. **Keep an applicant's details on the application** until the first offer. *Approved.*
5. **Let one vacancy fill several positions.** *Approved.*
6. **Rebuild Personnel Vetting's first round as these ten tables,** with Vetting Standard Check and Vetting Factor added. *Approved.*
7. **Leave out the three columns that could hold classified names.** *Approved.*
8. **Add the new choices.** Risk Level, Position Sensitivity and Vetting Subject Type go in the foundation, and the rest stay in their module. *Approved.*
9. **Add the 15 columns and two choices from the [procurement test](#what-the-procurement-test-adds)** to the first round, and leave its two tables for the second. *Approved.*

## What hasn't been checked

- **No police department's requirements for vetting.** Honolulu's police asked for a background investigation system in January 2026, and the details need an account to read. *Changed December 30, 2026:* five other procurements have now [tested vetting](#what-the-procurement-test-adds).
- **Buffalo's request for a hiring system** covers certified lists, and its site refused the request. Bay County, Michigan's was gone.
- **Los Angeles County's rules** were read, not tried with someone who runs its hiring.
- **Other state laws on job applications.** Some limit when an agency can ask about criminal history. The library has a column for the federal exception, and it isn't here yet.
- **Forms, views, roles and flows.** Those come with the build.
