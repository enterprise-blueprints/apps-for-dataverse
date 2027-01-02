# Columns: Regulatory foundation, Permits, Inspections and Licensing

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Regulatory design](regulatory.md) · [Places and public comment](places-and-public-comment.md) · [Core's columns](core-columns.md) · [Fees and Debts columns](fees-and-debts-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved every [decision](#decisions) the same day.** Decision 17 covers [what testing Licensing adds](#what-testing-licensing-adds): ten tables and 27 columns on others, which the totals below leave out. Decision 16 covers [what writing Licensing adds](#what-writing-licensing-adds): nine tables and 43 columns on others, which the totals below leave out. Decision 15 covers [what testing Inspections adds](#what-testing-inspections-adds): seven tables and 24 columns on others, which the totals below leave out. Decision 14 covers [what writing Inspections adds](#what-writing-inspections-adds): five tables and 34 columns on others, which the totals below leave out. Decision 13 covers [what testing Permits adds](#what-testing-permits-adds): three tables and 34 more columns, which the totals below leave out. Decision 12 covers four columns found while writing the library's Permits domain. Nothing here is built. It covers step 6 in the build order: the Regulatory foundation, and the first rounds of Permits, Inspections and Licensing. That's 29 tables and 493 columns, and there's no module today for any of them.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design mostly holds.** Testing it against real rules adds [four tables](#where-this-differs-from-the-design) to the foundation.
- **Every time limit is a row, not a column.** One Washington permit has three different clocks, and Florida's depend on the size of the building. A complaint, a citation and an answer have limits too.
- **What was typed on an application stays there.** The applicant is also a Contact or an Account, so the agency can see everything they hold.
- **A complaint keeps its first priority** when someone changes it, with the reason.
- **Who complained is hidden** from everyone but the staff handling complaints.
- **A hold never says why.** It gives an office to call. The case points to the hold, so opening a hold doesn't show the case.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. A user or team owns every table, unless it says the agency does. A part has the same owner as the record it belongs to.

## The Regulatory foundation

Nineteen tables, four more than approved. The first sixteen come with Permits. The last three come with Inspections.

### Authorization Type

One kind of license or permit. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Type Code, R | Text | |
| Authorization Kind, R | New choice | License, Permit, Registration, Certificate, Land Use Approval. Each app shows its own kinds. |
| Held By, R | New choice, Authorization Holder Kind | Person, Business, Either |
| Organization Unit, R | Lookup | The office that decides |
| Public Body | Lookup to Core's Public Body | When a board decides |
| Legal Authority | Lookup | |
| Description | Long text | |
| Needs Site, R | Yes or no | |
| Needs Public Notice, R | Yes or no | |
| Needs Public Hearing, R | Yes or no | |
| Term Months | Whole number | Blank means it doesn't run out |
| Fixed End Month, Fixed End Day | Whole number | For licenses that all end on the same day, such as December 31 |
| Charges For Part Of A Year, R | Yes or no | |
| Renewal Opens Days | Whole number | How long before the end someone can renew |
| Start Work Days | Whole number | How long a holder has to start work |
| Continues While Renewing, R | Yes or no | It stays in force while a renewal that arrived on time is decided |
| Can Be Transferred, R | Yes or no | |
| In Public Lookup, R | Yes or no | |
| Effective Start Date, Effective End Date | Date | |

### Regulatory Deadline

New since the design. One time limit in the rules. **The agency owns it.** A new law is a new row, so older applications keep their own limit.

| Column | Type | Notes |
| --- | --- | --- |
| Deadline Kind, R | New choice | Check It's Complete, Check It Again, Decide, Applicant Replies, Start The Work, Assess A Complaint, Resolve A Complaint, Cite A Violation, Prove A Correction, Answer A Notice, Ask For An Emergency Hearing, Hold An Emergency Hearing, Replace A Person In Charge |
| Authorization Type | Lookup | Blank when it covers every type |
| Request Type | The same choice as on Regulatory Application | Such as a shorter limit for renewals |
| Priority | Core's Priority | For complaints |
| Applies When | Text | Such as "under 7,500 square feet" |
| Number Of Days, R | Whole number | |
| Day Count Type, R | Core's Day Count Type | |
| Holiday Calendar | Core's Holiday Calendar | |
| Clock Start, R | Core's Clock Start | Day Received, Next Day, Next Working Day |
| Extension Days | Whole number | The most the law allows |
| Late Result, R | New choice | Nothing, Counts As Complete, Counts As Approved, One Refund, Refund Each Day |
| Late Refund Percent | Decimal | |
| Longer Delay Percent | Decimal | How late counts as very late, as a share of the limit |
| Longer Delay Refund Percent | Decimal | |
| Legal Authority | Lookup | |
| Effective Start Date, Effective End Date | Date | |

### Authorization Requirement

One thing a type needs. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization Type, R | Lookup | |
| Requirement Kind, R | New choice | Document, Plan, Exam, Education, Supervised Work, Background Check, Bond Or Insurance, Another Authorization, Statement, Office Review, Inspection |
| Requirement Stage, R | New choice | To Apply, To Decide, After It's Granted |
| Request Type | The same choice as on Regulatory Application | Blank means all of them |
| Application Route | The same choice as on Regulatory Application | Someone licensed elsewhere may need less |
| Expired At Least Months | Whole number | Some states ask for more the longer a license has been expired |
| Sort Order | Whole number | |
| Instructions | Long text | What the applicant reads |
| Is Required, R | Yes or no | |
| Required Hours | Decimal | |
| Required Amount | Money | Such as the size of a bond |
| Inspection Type | Lookup | When the requirement is an inspection |
| Good For Months | Whole number | How long proof of it lasts |
| Legal Authority | Lookup | |
| Effective Start Date, Effective End Date | Date | |

### Regulatory Application

A request for a new license or permit, or to renew, change, transfer or bring one back. **The person working on it owns it.** The office's team does until someone picks it up.

| Column | Type | Notes |
| --- | --- | --- |
| Application Number, R | Text, numbered automatically | |
| Authorization Type, R | Lookup | |
| Request Type, R | New choice | New, Renewal, Change, Transfer, Bring Back |
| Application Route, R | New choice | Standard, Licensed Elsewhere, Military Family, Other |
| Authorization | Lookup | The one it renews or changes |
| Applicant Person, P | Lookup to Contact | One of these two is filled in |
| Applicant Account | Lookup to Account | |
| Applicant Name, R, P | Text | As typed on the form |
| Applicant Email, Applicant Phone, P | Text | |
| Applicant Address, P | Long text | |
| Subject Site | Lookup to Core's Subject Site | The main one |
| Request Description, R | Long text | |
| Received Date Time, R | Date and time | |
| Received Method | Core's Method Of Contact | |
| Signed Date | Date | When the applicant swore it was true |
| Found Complete Date | Date | The clock to decide starts here |
| Complete Basis | New choice | Staff Decided, Time Ran Out |
| Clock Restart Date | Date | When the project changed so much that the time starts over |
| Clock Restart Reason | Long text | |
| Regulatory Deadline | Lookup | The limit to decide that applies |
| First Due Date | Date | Worked out, then locked |
| Due Date | Date | Worked out from the limit, the pauses and any extra days |
| Extra Days | Whole number | |
| Extra Days Reason | Long text | |
| Applicant Agreed Date | Date | When the applicant agreed in writing to more time |
| Deadline Waived Date | Date | When the applicant gave up the limit in writing |
| Days Counted | Whole number | Worked out |
| Application Status, R | New choice, Regulatory Application Status | Draft, Received, Incomplete, In Review, Waiting, Ready To Decide, Decided, Closed |
| Application Decision | New choice | Approved, Approved With Conditions, Denied, Withdrawn, Abandoned |
| Decided By, P | Lookup to User | For a board, Core's Formal Decision holds the vote |
| Decision Date | Date | |
| Decision Reason | Long text | Required for a denial |
| Decision Sent Date | Date | |
| Granted Start Date, Granted End Date | Date | What this decision allowed, so each renewal leaves a trace |
| Late Refund Amount | Money | Worked out |

### Application Party

New since the design. Someone else on the application.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Application, R | Lookup | |
| Application Party Role, R | New choice | Property Owner, Contractor, Architect, Engineer, Applicant's Agent, Business Owner, Other |
| Party Person, P | Lookup to Contact | |
| Party Account | Lookup to Account | |
| Party Name, R, P | Text | As typed |
| Party Email, Party Phone, P | Text | |
| License Number | Text | As typed |
| Authorization | Lookup | When this agency issued that license |
| License Checked Date | Date | |
| Is Main Contact, R | Yes or no | |

### Application Site

New since the design. Another parcel the application covers. The main one is on the application.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Application, R | Lookup | |
| Subject Site, R | Lookup | |

### Application Requirement

One needed item on one application. A flow copies the list from the type.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Application, R | Lookup | |
| Authorization Requirement | Lookup | Blank for something extra that staff asked for |
| Requirement Text, R | Long text | Copied that day |
| Requirement Status, R | New choice | Needed, Received, Met, Not Met, Waived, Doesn't Apply |
| Received Date | Date | |
| Document | Lookup to Core's Document | |
| Financial Assurance | Lookup to Core's Financial Assurance | |
| Proof Authorization | Lookup to Authorization | When another license or permit is the proof |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Check Notes | Long text | For a background check, only the result goes here |
| Good Until Date | Date | |

### Application Pause

One stop of the clock.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Application, R | Lookup | |
| Pause Reason, R | New choice, Application Pause Reason | Waiting For Information, Waiting For A Fee, Waiting For Notice To Be Posted, Applicant Asked, Waiting For Another Agency, Environmental Study, Appeal, Complaint Open Elsewhere |
| Start Date, R | Date | The day the agency wrote to the applicant, for the first three |
| End Date | Date | Blank while it's paused |
| What Was Asked | Long text | |
| Waiting On Account | Lookup to Account | The other agency |
| Warned About Delay, R | Yes or no | Washington can add 30 days only if its letter said so |

### Authorization

What was granted. **The team in the office that granted it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization Number, R | Text | It stays the same when it's renewed |
| Authorization Type, R | Lookup | |
| Holder Person, P | Lookup to Contact | One of these two is filled in |
| Holder Account | Lookup to Account | |
| Printed Name, R, P | Text | As it appears on the license or permit |
| Printed Address, P | Long text | |
| Subject Site | Lookup | |
| Regulatory Application | Lookup | The one that first granted it |
| Parent Authorization | Lookup | Such as a building permit above an electrical one |
| Transferred From Authorization | Lookup | A new holder gets a new record |
| First Issued Date, R | Date | |
| Current Start Date, Expiration Date | Date | |
| Authorization Status, R | New choice | Active, Continued During Renewal, Inactive, Suspended, Expired, Completed, Surrendered, Revoked |
| Status Date, R | Date | |
| Last Renewed Date | Date | |
| Start Work By Date | Date | Worked out |
| Work Started Date | Date | |
| Certificate Date | Date | The day the building was approved for use |

### Authorization Condition

One term the holder must meet. **The team that checks it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization | Lookup | |
| Subject Site | Lookup | So an inspector sees every open condition on the place |
| Enforcement Case | Lookup | When it came from discipline. It comes with the last three tables. |
| Condition Source, R | New choice | Standard, Added By Staff, Board Or Council, Discipline, Agreement |
| Content Template | Lookup to Core's Content Template | The standard wording |
| Condition Number | Text | |
| Condition Text, R | Long text | Copied, then edited if needed |
| What Sets It Off | Text | Such as "before anyone moves in" |
| Who Pays | Text | |
| Confirming Organization Unit, R | Lookup | |
| Stays With The Land, R | Yes or no | |
| Due Date | Date | |
| Repeats | Core's Schedule Frequency | |
| Condition Status, R | New choice | Open, Met, Not Met, Removed |
| Confirmed By, P | Lookup to User | |
| Confirmed Date | Date | |
| Document | Lookup to Core's Document | |

### Regulatory Hold

A stop on issuing or renewing. **The team of the office that placed it owns it,** so only they can lift it. Everyone who issues can read it.

| Column | Type | Notes |
| --- | --- | --- |
| Held Person, P | Lookup to Contact | At least one of these four is filled in |
| Held Account | Lookup to Account | |
| Subject Site | Lookup | |
| Authorization | Lookup | |
| Authorization Type | Lookup | When it stops only one kind of permit |
| Hold Effect, R | New choice | Stops New Ones, Stops Renewals, Stops Both, Warning Only |
| Organization Unit, R | Lookup | |
| Who To Call, R | Text | An office and a number |
| Placed By, R, P | Lookup to User | |
| Start Date, R | Date | |
| Lifted By, P | Lookup to User | |
| Lifted Date | Date | |

**It has no column for the reason,** and it doesn't point to the case. The case points to it.

### Inspection Type

New since the design. One kind of inspection, such as framing or a restaurant visit. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Type Code, R | Text | |
| Organization Unit, R | Lookup | |
| Description | Long text | |
| Legal Authority | Lookup | |
| Usual Minutes | Whole number | For scheduling |
| Advance Notice Allowed, R | Yes or no | It's a crime in federal workplace safety, unless it's authorized |
| Can Be Requested, R | Yes or no | A builder asks for a framing inspection. A restaurant doesn't ask. |
| Comes After Inspection Type | Lookup | The one that has to pass first |
| Effective Start Date, Effective End Date | Date | |

### Inspection Checklist Item

One thing to check. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Inspection Type, R | Lookup | |
| Item Number, R | Text | |
| Checklist Section | Text | |
| What To Check, R | Long text | |
| Compliance Requirement | Lookup to Core's Compliance Requirement | The rule behind it |
| Violation Wording | Long text | What the notice says when it isn't met |
| Usual Severity | Core's Severity Level | |
| Usual Correction Days | Whole number | |
| Is Required, R | Yes or no | |
| Effective Start Date, Effective End Date | Date | |

### Regulatory Inspection

One visit. **The inspector owns it.** The office's team does until someone's assigned.

| Column | Type | Notes |
| --- | --- | --- |
| Inspection Number, R | Text, numbered automatically | |
| Inspection Type, R | Lookup | |
| Inspection Reason, R | New choice | Routine, Needed For A Permit, Complaint, Follow Up, Condition Check, Incident |
| Subject Site | Lookup | |
| Regulatory Application | Lookup | |
| Authorization | Lookup | |
| Follows Up Inspection | Lookup | |
| Requested Date | Date | |
| Requested By Name, P | Text | |
| Scheduled Start Date Time, Scheduled End Date Time | Date and time | |
| Inspector, P | Lookup to User | |
| Outside Inspector, P | Lookup to Contact | A private provider, where the law allows one |
| Outside Inspector Account | Lookup to Account | |
| Told Ahead, R | Yes or no | |
| Entry Result | New choice | Let In, Refused, Nobody There, Entered With A Warrant, Emergency Entry |
| Entry Notes | Long text | Such as the warrant's number |
| Started Date Time, Finished Date Time | Date and time | |
| Inspection Status, R | New choice | Requested, Scheduled, Done, Not Done, Canceled |
| Inspection Outcome | Core's Pass Fail Status | |
| Inspection Score | Decimal | For agencies that post one |
| Summary | Long text | |
| Person Met Name, Person Met Title, P | Text | |
| Report Given Date | Date | |
| Document | Lookup to Core's Document | The signed report |

### Inspection Result

One item on one visit.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Inspection, R | Lookup | |
| Inspection Checklist Item | Lookup | Blank for something that isn't on the list |
| Item Text, R | Long text | Copied that day |
| Item Result, R | New choice | Meets The Rule, Doesn't Meet It, Fixed During The Visit, Not Seen, Doesn't Apply |
| What Was Seen | Long text | Required when it doesn't meet the rule |

### Violation

One rule broken. **The inspector or investigator following it up owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Violation Number, R | Text, numbered automatically | |
| Inspection Result | Lookup | |
| Regulatory Inspection | Lookup | |
| Regulatory Complaint | Lookup | Comes with the last three tables |
| Enforcement Case | Lookup | Comes with the last three tables |
| Subject Site | Lookup | |
| Authorization | Lookup | |
| Authorization Condition | Lookup | When it's a condition that was broken |
| Responsible Person, P | Lookup to Contact | Who was in charge when it happened. It doesn't change when the place is sold. |
| Responsible Account | Lookup to Account | |
| Compliance Requirement | Lookup | |
| Rule Text, R | Long text | Copied that day |
| What Was Seen, R | Long text | |
| Occurred Date | Date | |
| Found Date, R | Date | |
| Cite By Date | Date | Worked out. The last day the agency can act. |
| Severity, R | Core's Severity Level | |
| Is Willful, R | Yes or no | |
| Repeats Violation | Lookup | |
| Notice Date | Date | |
| Notice Method | New choice | Handed Over, Certified Mail, Mail, Email, Posted, Published |
| First Correction Date | Date | |
| Correction Due Date | Date | |
| New Date Reason | Long text | A new owner may get more time |
| New Date Allowed By, P | Lookup to User | |
| Proof Required, R | Yes or no | |
| Reported Fixed Date | Date | When the owner said so |
| How It Was Fixed | Long text | |
| Confirmed By, P | Lookup to User | |
| Confirmed Fixed Date | Date | |
| Violation Status, R | New choice | Alleged, Open, Reported Fixed, Fixed, Not Proven, Withdrawn |

### Regulatory Complaint

What someone reported. **The intake team owns it, and then the investigator.**

| Column | Type | Notes |
| --- | --- | --- |
| Complaint Number, R | Text, numbered automatically | |
| Organization Unit, R | Lookup | |
| Received Date Time, R | Date and time | |
| Received Method | Core's Method Of Contact | |
| Reporter Name, P | Text | Hidden, like the next three |
| Reporter Email, Reporter Phone, Reporter Address, P | Text | Hidden |
| Is Anonymous, R | Yes or no | Florida's code inspectors usually can't act on one |
| Reporter Kind, R | New choice | Member Of The Public, Customer Or Patient, Employer, Another License Holder, Another Agency, Agency Staff |
| Required By Law, R | Yes or no | Some employers have to report |
| About Person, P | Lookup to Contact | |
| About Account | Lookup to Account | |
| About Name, P | Text | As the reporter gave it |
| Authorization | Lookup | |
| Subject Site | Lookup | |
| What Was Reported, R | Long text | |
| Incident Date | Date | |
| Same Matter As | Lookup to Regulatory Complaint | |
| First Priority, R | Core's Priority | Locked |
| Priority, R | Core's Priority | |
| Priority Reason | Long text | Required for a change |
| Immediate Danger, R | Yes or no | |
| Assessed Date | Date | |
| First Step | New choice | Investigate, Inspect, Refer, Take No Action |
| Referred To Account | Lookup to Account | |
| Investigated By, P | Lookup to User | |
| Investigation Finished Date | Date | |
| Due Date | Date | Worked out |
| Finding Result | Core's Finding Result | Substantiated ones count toward a site's risk |
| Closed Date | Date | |
| Close Reason | Long text | |
| Reporter Told Date | Date | |
| Public On Date | Date | Blank while it's private |
| Complaint Status, R | New choice, Regulatory Complaint Status | Received, Assessed, Under Review, Waiting For A Decision, Closed |

### Enforcement Case

One or more violations taken forward. **The enforcement officer owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Case Number, R | Text, numbered automatically | |
| Enforcement Kind, R | New choice | Fine Or Order, License Discipline, Emergency Action, Court Action |
| Organization Unit, R | Lookup | |
| Respondent Person, P | Lookup to Contact | One of these two is filled in |
| Respondent Account | Lookup to Account | |
| Representative Person, P | Lookup to Contact | |
| Subject Site | Lookup | |
| Authorization | Lookup | |
| Regulatory Hold | Lookup | The hold this case placed |
| Investigated By, R, P | Lookup to User | This person can't decide it |
| Agency Attorney, P | Lookup to User | |
| Notice Date | Date | |
| Notice Method | The same choice as on Violation | |
| Notice Delivered Date | Date | The time to answer often starts here |
| No Chance To Comply Reason | Long text | Why the agency skipped it, such as danger to the public |
| First Answer Due Date | Date | Worked out, then locked |
| Answer Due Date | Date | |
| More Time Reason | Long text | |
| More Time Allowed By, P | Lookup to User | |
| Answered Date | Date | |
| Answer Kind | New choice, Enforcement Answer Kind | Agrees, Disagrees, Asks For A Hearing, Offers To Settle, No Answer |
| Answer Text | Long text | |
| Hearing Date | Date | |
| Hearing Officer, P | Lookup to Contact | |
| Case Outcome | New choice | Violation Found, Not Proven, Settled With A Finding, Settled Without A Finding, Dismissed |
| Decided By, P | Lookup to User | For a board, Core's Formal Decision holds the vote |
| Decision Date | Date | |
| Decision Reason | Long text | |
| Final Date | Date | When it can't be contested any more |
| Court Reference Number | Text | |
| Document | Lookup to Core's Document | The order or the agreement |
| Public On Date | Date | |
| Case Status, R | New choice | Preparing, Notice Sent, Answered, Hearing, Decided, Watching Compliance, Closed |

### Enforcement Sanction

One penalty or order.

| Column | Type | Notes |
| --- | --- | --- |
| Enforcement Case, R | Lookup | |
| Violation | Lookup | The one it's for |
| Sanction Type, R | New choice | Fine, Order To Fix, Stop Work, Reprimand, Probation, Limits On Practice, Suspension, Revocation, Denial, Training Or Treatment, Supervised Practice, Refund To Customer, Agency's Costs, Surrender |
| Sanction Status, R | New choice | Proposed, Ordered, On Hold, Finished, Overturned |
| Fixed Amount | Money | |
| Daily Amount | Money | For a fine that runs each day |
| Daily Start Date, Daily End Date | Date | |
| Total Amount | Money | Worked out. Fees and Debts collects it. |
| Penalty Basis | Long text | Size, seriousness, good faith and history, or why it departs from the usual penalties |
| Start Date, End Date | Date | Blank end means until someone lifts it |
| On Hold Terms | Long text | What keeps it on hold |
| Is Emergency, R | Yes or no | Ordered before a decision |
| Emergency Hearing Asked Date | Date | |
| Emergency Hearing Due Date | Date | Worked out |
| Emergency Hearing Date | Date | |
| Emergency Result | New choice | Kept, Changed, Lifted |
| Finished Date | Date | |
| Lien Reference Number | Text | |
| Lien Recorded Date, Lien Released Date | Date | |
| Reported Elsewhere Date | Date | Such as to the federal data bank on health professionals |

### What the foundation adds to other tables

These 12 lookups aren't in the count above.

| Table | Lookups |
| --- | --- |
| Fee, in Fees and Debts | Regulatory Application, Authorization, Regulatory Inspection |
| Fee Schedule Item, in Fees and Debts | Authorization Type |
| Debt, in Fees and Debts | Enforcement Sanction |
| Decision Appeal, in Core | Regulatory Application, Enforcement Case |
| Formal Decision, in Core | Regulatory Application, Enforcement Case |
| Financial Assurance, in Core | Authorization |
| Review Request, in Core | Regulatory Application, Enforcement Case |

## Permits: first round

Four tables, as approved.

### Permit Project

One piece of work that needs several permits. **The coordinator owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Project Number, R | Text, numbered automatically | |
| Project Description, R | Long text | |
| Subject Site | Lookup | |
| Applicant Person, P | Lookup to Contact | |
| Applicant Account | Lookup to Account | |
| Permit Coordinator, R, P | Lookup to User | Washington's law asks for one |
| Combined Review, R | Yes or no | The applicant chose to have it all decided together |
| Parent Permit Project | Lookup | A subdivision, and then each phase |
| Start Date | Date | |
| Due Date | Date | Worked out. The latest one among its applications. |
| Project Status, R | New choice | Planning, Under Review, Being Built, Finished, Stopped |

### Plan Submission

One round of plans.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Application, R | Lookup | |
| Round Number, R | Whole number | |
| Received Date, R | Date | |
| Submitted By Name, P | Text | |
| Plan Version | Text | |
| What Changed | Long text | |
| Document | Lookup to Core's Document | |
| Review Due Date | Date | |
| Returned Date | Date | When every comment went back together |
| Submission Result, R | New choice | Under Review, Returned For Changes, Accepted, Replaced |

### Plan Review

One reviewer's part of a round. **The reviewer owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Plan Submission, R | Lookup | |
| Review Discipline, R | New choice | Zoning, Building, Structural, Electrical, Plumbing, Mechanical, Fire, Accessibility, Public Works, Health, Environmental, Police, Parks, Solid Waste, Traffic, Other. *The four before Other were added January 1, 2027,* for [event permits](#what-event-permits-add). |
| Organization Unit | Lookup | |
| Reviewer, P | Lookup to User | |
| Outside Reviewer, P | Lookup to Contact | |
| Outside Reviewer Account | Lookup to Account | |
| Waits For Plan Review | Lookup | Blank means it can start now |
| Sent Date | Date | |
| Due Date | Date | |
| Finished Date | Date | |
| Review Result | New choice, Permit Plan Review Result | Approved, Approved With Notes, Changes Needed, Not Needed |
| Signed Statement | Lookup to Core's Document | From a private reviewer, where the law asks for one |
| Review Notes | Long text | |
| Review Hours | Decimal | For agencies that charge by the hour |

### Plan Review Comment

One comment, and the applicant's answer.

| Column | Type | Notes |
| --- | --- | --- |
| Plan Review, R | Lookup | |
| Comment Number, R | Whole number | |
| Page Reference | Text | |
| Content Template | Lookup to Core's Content Template | The standard comment it started from |
| Comment Text, R | Long text | |
| Compliance Requirement | Lookup | The rule behind it |
| Must Be Fixed, R | Yes or no | |
| Answer Text | Long text | |
| Answered Date | Date | |
| Comment Status, R | New choice | Open, Answered, Settled, Dropped |
| Settled By, P | Lookup to User | |
| Settled Date | Date | |
| Earlier Comment | Lookup to Plan Review Comment | The same point from the last round |

### What Permits adds to other tables

These seven columns aren't in the count either.

| Table | Columns |
| --- | --- |
| Regulatory Application | Permit Project, Work Class, Work Value, Floor Area, Homes Added, Current Use, Proposed Use |

**Work Class is a new choice:** New, Addition, Alteration, Repair, Demolition, Change Of Use. Florida's time limits depend on the value of the work and the floor area.

### What event permits add

*Added January 1, 2027.* These come with Permits' second round. The [design](regulatory.md#a-variation-event-permits) is approved.

| Table | Columns |
| --- | --- |
| Regulatory Application | Roads To Close (long text), Copied From Application (lookup to Regulatory Application) |
| Place Booking, in Core | Regulatory Application |

The times are in Core's [Place Booking](place-booking-columns.md), whose columns are waiting for decisions.

## Inspections: first round

Three tables, as approved.

### Inspection Program

A kind of oversight, such as restaurants. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Program Code, R | Text | |
| Organization Unit, R | Lookup | |
| Inspection Type, R | Lookup | The routine visit |
| Description | Long text | |
| Legal Authority | Lookup | |
| High Risk Days, Medium Risk Days, Low Risk Days | Whole number | Days between visits |
| New Site Days | Whole number | How soon after opening |
| Effective Start Date, Effective End Date | Date | |

### Site Risk Rating

A site's rating in one program. **The inspection team for that area owns it.** A new rating is a new row.

| Column | Type | Notes |
| --- | --- | --- |
| Subject Site, R | Lookup | |
| Inspection Program, R | Lookup | |
| Authorization | Lookup | |
| Risk Level, R | New choice, Site Risk Level | High, Medium, Low, No Visits Needed |
| Rating Reasons, R | Long text | |
| Hazards | Long text | Such as the kind of food and how it's prepared |
| People Served | Whole number | |
| Serves Vulnerable People, R | Yes or no | |
| Checks Itself, R | Yes or no | It follows an approved safety plan of its own |
| Past Violations, Repeat Violations, Confirmed Complaints | Whole number | Worked out on the day it was rated |
| Rated By, R, P | Lookup to User | |
| Rated Date, R | Date | |
| End Date | Date | When a newer rating replaced it |
| Last Visit Date | Date | Worked out |
| Next Visit Date | Date | Worked out |

### Inspection Evidence

A photo, sample, statement or measurement.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Inspection | Lookup | One of the first two is filled in |
| Regulatory Complaint | Lookup | |
| Violation | Lookup | |
| Evidence Kind, R | New choice, Regulatory Evidence Kind | Photo, Sample, Statement, Measurement, Document, Other |
| Evidence Number, R | Text | |
| Evidence Description, R | Long text | |
| Collected By, R, P | Lookup to User | |
| Collected Date Time, R | Date and time | |
| Statement From Name, P | Text | |
| Document | Lookup to Core's Document | |
| Where It's Kept | Text | |
| Lab Account | Lookup to Account | |
| Sent To Lab Date | Date | |
| Lab Result Date | Date | |
| Lab Result | Long text | |
| Measured Amount | Decimal | |
| Measured Unit | Text | |
| Disposed Date | Date | |

### What Inspections adds to other tables

| Table | Lookups |
| --- | --- |
| Regulatory Inspection | Inspection Program |
| Regulatory Complaint | Inspection Program |
| Regulatory Deadline | Inspection Program |

## Licensing: first round

Three tables, as approved.

### License Qualification

One exam, degree, course or period of supervised work. **The licensing team owns it.** It belongs to the person, so a later application can use it again.

| Column | Type | Notes |
| --- | --- | --- |
| Qualified Person, R, P | Lookup to Contact | |
| Authorization | Lookup | The license a course counts toward |
| Qualification Kind, R | New choice | Exam, Degree, Course, Continuing Education, Supervised Work |
| Qualification Title, R | Text | |
| Topic | Text | Some renewals need hours in a certain topic |
| Provider Account | Lookup to Account | |
| Provider Name | Text | As typed, or as the school's file gives it |
| Start Date, Finish Date | Date | |
| Hours | Decimal | |
| Score | Decimal | |
| Attempt Number | Whole number | |
| Pass Fail Status | Core's Pass Fail Status | |
| Supervised By, P | Lookup to Contact | |
| Supervisor Authorization | Lookup to Authorization | It has to be active for those dates |
| Verification Status, R | Core's Verification Status | |
| Verification Method | New choice | From The Source, Looked Up Online, Supervisor Signed, Applicant's Word |
| Verified By, P | Lookup to User | |
| Verified Date | Date | |
| Source Reference Number | Text | So loading a school's file twice adds nothing |
| Good Until Date | Date | |
| Document | Lookup to Core's Document | |

### License Relationship

Ties a license to a business, a supervisor or a school.

| Column | Type | Notes |
| --- | --- | --- |
| Authorization, R | Lookup | The person's license, or the student's permit |
| Relationship Kind, R | New choice | Works For, In Charge Of, Supervised By, Studies At, Owner Or Officer |
| Related Authorization | Lookup to Authorization | One of these two is filled in |
| Related Account | Lookup to Account | |
| Start Date, R | Date | |
| End Date | Date | |
| End Reason | Text | |
| Confirmed Date | Date | When the other side agreed |
| Replace By Date | Date | Worked out, when a business has to find someone new |

### Outside License

A license from another state or country.

| Column | Type | Notes |
| --- | --- | --- |
| License Holder, R, P | Lookup to Contact | |
| Regulatory Application | Lookup | |
| State Or Province | Lookup | |
| Country | Lookup | |
| Issuing Agency Name, R | Text | |
| License Number, R | Text | |
| License Title, R | Text | |
| Issued Date | Date | |
| Expiration Date | Date | |
| License Standing, R | New choice | Not Checked, Good Standing, Limited, Suspended, Revoked, Surrendered, Expired |
| Education Confirmed, Exam Confirmed, Experience Confirmed, R | Yes or no | What the other state checked at the time |
| Has Discipline, R | Yes or no | |
| Discipline Details | Long text | |
| Discipline Resolved Date | Date | |
| Complaint Open, R | Yes or no | It pauses the application in Arizona |
| Is Multistate, R | Yes or no | |
| Verification Method | The same choice as on License Qualification | |
| Verified By, P | Lookup to User | |
| Verified Date | Date | |
| Document | Lookup to Core's Document | |

### What Licensing adds to other tables

| Table | Columns |
| --- | --- |
| Application Requirement | License Qualification, Outside License |
| Authorization | Is Multistate |

## Who sees what

| Who | How they get in |
| --- | --- |
| Permit, licensing and inspection staff | Roles that cover their office. The type or the kind of inspection says which office that is. |
| A reviewer or inspector from another office | A flow shares the application or the inspection with them, and its parts come with it |
| Complaint and enforcement staff | Their own role. Nobody else in the agency opens a complaint or a case. |
| Who complained | A column security profile, given only to staff who handle complaints |
| Everyone who issues | Holds, to read |
| Applicants, builders and license holders | Nothing yet. That needs [a portal](portals.md). |
| The public | Nothing yet. The public dates and the type's setting say what a portal may show. |

**Hiding the reporter hasn't been tried.** What Was Reported can still give someone away, so staff need to write a clean summary before they share it.

## Rules to build in

These add to the [eight approved ones](regulatory.md#rules-to-build-in).

1. **A decision waits** until every required item is met, waived or doesn't apply, and no hold applies.
2. **A new round of plans waits** until every comment on the last one has gone back.
3. **Whoever investigated can't decide the case.**
4. **A legal deadline is worked out, never typed.** Staff do set the dates for plan reviews, conditions and corrections.
5. **No criminal history is kept.** A background check leaves only its result, as Texas requires of its system.
6. **When a relationship or a supervisor's license ends,** staff get a task to check the licenses that depended on it.

## Tested against real rules

| What it asks for | This design |
| --- | --- |
| **[Is an application complete, in Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.070):** 28 days to say. After that it counts as complete. 14 days to check anything added. | Meets it. **Regulatory Deadline and Complete Basis came from here.** |
| **[Deciding on time, in Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.080):** 65, 100 or 170 days, less six kinds of waiting. A long silence can add 30 days, if the letter warned of it. A late decision refunds 10 or 20 percent. | Meets it. The reasons for a pause follow its list. |
| **[Building permits in Florida](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0553/Sections/0553.792.html):** limits by size and value, and 10 percent off for each business day late | Meets it. Staff pick which limit applies. |
| **[Renewing on time, federally](https://www.govinfo.gov/content/pkg/USCODE-2023-title5/html/USCODE-2023-title5-partI-chap5-subchapII-sec558.htm):** the license stays in force. Written notice and a chance to comply come before most suspensions. | Meets it |
| **[Coming back after a license expires, in Washington](https://app.leg.wa.gov/WAC/default.aspx?cite=246-12-040):** three lists, by how long it's been | Meets it. **Expired At Least Months came from here.** |
| **[Licensed in another state, in Arizona](https://www.azleg.gov/ars/32/04302.htm):** a year's license, good standing, discipline resolved and no open complaint | Meets it |
| **[How often to inspect restaurants](https://app.leg.wa.gov/WAC/default.aspx?cite=246-215-08405)** and [what the report says](https://app.leg.wa.gov/WAC/default.aspx?cite=246-215-08430) | Meets most of it. The type of water supply and sewage has no column. |
| **[Citing](https://www.govinfo.gov/content/pkg/USCODE-2023-title29/html/USCODE-2023-title29-chap15-sec658.htm), [contesting](https://www.govinfo.gov/content/pkg/USCODE-2023-title29/html/USCODE-2023-title29-chap15-sec659.htm) and [correcting](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol5/xml/CFR-2025-title29-vol5-sec1903-19.xml) a federal workplace safety violation** | Meets most of it. Correction plans come in the second round. Employees can contest the date too, and only the employer's answer has a place. |
| **[Code enforcement in Florida](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0162/Sections/0162.06.html)** and [its daily fines](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0162/Sections/0162.09.html) | Meets it. A new owner's extra time is a new correction date. |
| **[Discipline in Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=18.130.160)** and [emergency suspensions](https://app.leg.wa.gov/RCW/default.aspx?cite=18.130.135): a dozen sanctions, some on hold, and a hearing within 14 days of asking | Meets it. A settlement [without a finding](https://app.leg.wa.gov/RCW/default.aspx?cite=18.130.172) has its own outcome. |
| **[A federal water permit](https://www.govinfo.gov/content/pkg/CFR-2025-title40-vol24/xml/CFR-2025-title40-vol24-sec122-41.xml):** limits, regular reports and a 24-hour report of danger | Not yet. It needs the second round's Permit Monitoring Report. |

## Tested against what agencies ask for

| Agency | This design |
| --- | --- |
| [Bismarck](https://www.bismarcknd.gov/DocumentCenter/View/54890/Permit-License-Asset-Mgmt---RFP) | Covers parcels that split, one end date with a part-year fee, reviews by several offices and outside reviewers, and earlier versions of plans |
| [Gorham](https://www.gorhammaine.gov/sites/g/files/vyhlif4456/f/news/rfp_-_inspection_software_final_-_blf_revisions_91422.pdf) | Covers comments and answers for each round, reviews at once or in order, standard comments, holds on an address, and a checklist of common violations |
| [Fargo](https://download.fargond.gov/0/rfp_-_permit_and_project_management_system.pdf) | Covers several parcels for each project, one main contact, several violations on a case, holds that a case places, and hidden reporters. **Application Site and Application Party came from here.** Deposits for plan review need a check against Fees and Debts. |
| [Texas](https://media.governmentnavigator.com/media/bid/1723835921_08-16-2024_452-24-BLC020.pdf) | Covers people tied to businesses, 45 days to replace someone in charge, supervised hours, course files, exam results and bonds |
| [Delaware](https://bidcondocs.delaware.gov/STA/STA_16204NewLicensureApp_QA_Extract.pdf), Nebraska, Texas's courts and Vermont | Tested in full, with the library's Licensing domain. See [what it adds](#what-testing-licensing-adds). |
| [Arizona's nursing board audit](https://www.azauditor.gov/sites/default/files/2025-09/25-110_Report.pdf) | Covers a limit for each priority, a date for each main step, and a priority that changes |

**What none of it covers** is what the design already [leaves out](regulatory.md#what-these-modules-wouldnt-do): maps, marked-up drawings, card payments, working without a signal, and a website.

## Where this differs from the design

| Design | What I'd do instead | Why |
| --- | --- | --- |
| Time limits are columns on Authorization Type | Add Regulatory Deadline | One permit has several clocks, and complaints and cases have limits too |
| The application names one applicant | Add Application Party | Owners, contractors, architects and agents all take part |
| One site for each application | Add Application Site | Fargo and Bismarck both want several parcels |
| A checklist is for "a kind of inspection" | Add Inspection Type | Nothing listed the kinds |
| Clock Start is a choice in Public Records | Move it to Core | Two areas use it now, and neither is built *Changed January 1, 2027:* step 2 builds it in Core. |

**The totals:** the foundation has nineteen tables instead of 15. It would be built as sixteen, then three. The modules have four, three and three, as approved.

## Library changes

*Changed December 30, 2026:* the library's Permits, Inspections and Licensing domains are written and published. The [design](regulatory.md#what-the-library-should-cover) lists the processes each one needs. These columns add:

| Domain | Add |
| --- | --- |
| All three | Time limits as a record, with what happens when the agency is late |
| Permits | The other people and parcels on an application |
| Inspections | The kinds of inspection, and which of them a permit needs |
| Licensing | What someone needs to come back after a license expires |

The Permits domain had 43 records, and testing it added five more. It covers the monitoring reports from the module's second round, and the notices and comments from the shared feature. [What testing it adds](#what-testing-permits-adds) is below.

### What writing Permits adds

**All four are approved,** and are in the tables above.

| Table | Add | Why |
| --- | --- | --- |
| Authorization Type | Start Work Days | Start Work By Date is worked out, and nothing says how many days to use. |
| Inspection Type | Comes After Inspection Type, a lookup | Work gets covered up. Framing has to pass before anyone can ask for the inspection that follows it. |
| Plan Review | Signed Statement, a lookup to Core's Document | A private reviewer in Florida must [sign an affidavit](https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0553/Sections/0553.791.html) that the plans meet the code. The review can't finish without it. |
| Authorization | Certificate Date | The day the building was approved for use. Completed is a status, and its date changes if the status does. |

The library also differs in two ways that need no new columns:

- **Notes from an early meeting** are a field on the library's project. In the app they can be a document on the project.
- **The permit doesn't point back to its first application.** In the library, each application points to its permit. The app keeps both lookups, because Dataverse allows it and it saves a search.

### What testing Permits adds

**All of this is approved,** as decision 13. The library tested its Permits domain against [seven procurements](https://github.com/enterprise-blueprints/enterprise-blueprints.github.io/blob/main/docs/rfi-analysis-permits.md): 330 items, of which 54 fit awkwardly and 60 had nowhere to go. The library added five records. The apps need three tables, with 31 columns, and 34 columns on other tables. None of them are in the totals above.

#### Applicant Request

In the Regulatory foundation, because license holders ask for the same things. **The person answering it owns it.** The office's team does until someone picks it up.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Application | Lookup | One of these two is filled in |
| Authorization | Lookup | |
| Applicant Request Type, R | New choice | Withdraw, More Time, Refund, Faster Review, Correct Details, Give It Up |
| Request Reason | Long text | |
| Received Date, R | Date | |
| Requested End Date | Date | For more time |
| Fee | Lookup to Fee | For a faster review. The fee already has the estimate and the most they agreed to pay. |
| Due Date | Date | Louisiana answers within 10 working days |
| Applicant Request Status, R | New choice | Waiting, Approved, Refused, Dropped |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Decision Reason | Long text | Required for a refusal |
| Ended Date | Date | When a faster review stopped |

#### Office Area

In the Regulatory foundation. Which office covers a place. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Organization Unit, R | Lookup | |
| City | Text | At least one of these two is filled in. They match Subject Site. |
| County | Text | |
| Uses Own System, R | Yes or no | |
| Effective Start Date, Effective End Date | Date | |

#### Daily Closeout

In Fees and Debts. One counter's money for one day. **The person who counts it owns it,** and then the person who checks it.

| Column | Type | Notes |
| --- | --- | --- |
| Organization Unit, R | Lookup | |
| Counter Name | Text | When an office has more than one |
| Business Date, R | Date | |
| Counted Amount | Currency | Cash and checks |
| Recorded Amount | Currency | Worked out from the payments |
| Processor Amount | Currency | What the card company reports |
| Bank Amount | Currency | |
| Difference Explanation | Long text | Required when the amounts don't match |
| Counted By, R, P | Lookup to User | |
| Checked By, P | Lookup to User | Never the person who counted |
| Checked Date | Date | |
| Closeout Status, R | New choice | Open, Counted, Checked |

**Columns on other tables:**

| Table | Add | Why |
| --- | --- | --- |
| Authorization Type | Can Be Issued At Once, R | Only the official's fixed rules can issue it without a person. New Jersey requires this for home solar systems. |
| Regulatory Deadline | Organization Unit | An office can have its own limit where the law allows |
| Authorization Requirement | Obtained By, R | New choice: Applicant, Agency. The agency gets some items itself, such as a view on historic places. |
| Regulatory Application | Organization Unit, R, Change Class, Decided By Fixed Rules, R, Expected Decision Date, Draft Sent Date, Reasons Document | The office that decides. Change Class is a new choice: Class 1, Class 2, Class 3. The expected date is worked out from recent ones, and is an estimate. The last two are for a draft permit and its fact sheet. |
| Application Party | Preferred Contact Method, Preferred Language | How to reach each person |
| Application Requirement | Asked Account, Asked Date, Due Date | Which agency was asked, and when it has to answer |
| Authorization Condition | Regulatory Application, What To Measure, Limit Amount, Limit Unit | A draft's conditions exist before the permit does, so they need the application. Repeats already says how often to measure. |
| Plan Submission | Sealed By Name, P, Seal License Number | Who sealed the plans |
| Plan Review | No Ties Statement Date, Signer License Number | For a private reviewer |
| Permit Project | Low Balance Amount | When to warn that the deposit is running low |
| Financial Assurance, in Core | Cost To Cover | What the bond has to pay for, beside what it pays *Changed January 1, 2027:* built in Core with the table. |
| Fee Schedule Item, in Fees and Debts | Organization Unit, Funding Source, Withdrawal Refund Percent | Each office's own price, where the money goes, and how much comes back *Changed January 1, 2027:* built in Fees and Debts with the table. |
| Fee, in Fees and Debts | Permit Project, Fee Due Stage | New choice: Now, When Issued, Before Final Approval |
| Payment Received, in Fees and Debts | Permit Project, Daily Closeout | A deposit belongs to a project before it belongs to a fee |
| Time Entry, in Core | Permit Project, Plan Review, Fee | Hours charged to a project, and the bill they ended up on |

**Two choices get a new value.** Authorization Kind gets Written Answer, for a question that ends in a letter and not a permit. Application Decision gets Answered.

**One list of people:** Regulatory Inspection gets a many-to-many list of other inspectors. The lead inspector still owns the visit.

**What needs nothing new:**

- **Staff notes** use Dataverse's own timeline on the application and the permit. The library has a record for them.
- **Hours charged to a project** are Core's Time Entry. The library has a Time charge record.
- **Postage and notices** are charges on a fee, at their actual cost.
- **Bringing back an expired permit** is already a kind of application.

### What writing Inspections adds

**All of this is approved,** as decision 14. The library's Inspections and enforcement domain is published, and [tested against six procurements](#what-testing-inspections-adds). Writing it turned up five tables, with 40 columns, and 34 columns on other tables. None of them are in the totals above.

#### Violation Notice

In the Regulatory foundation. One notice can list several violations. **The person who sends it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Violation Notice Kind, R | New choice | Warning, Notice To Fix, Citation, Emergency Order, Hearing Notice, Decision |
| Regulatory Inspection | Lookup | At least one of these two is filled in |
| Enforcement Case | Lookup | |
| Notice Person, P | Lookup to Contact | One of these two is filled in |
| Notice Account | Lookup to Account | |
| Sent Date, R | Date | |
| Delivered Date | Date | When the law counts it as delivered. The time to answer often starts here. |
| Document | Lookup to Core's Document | |

**It replaces five approved columns:** Notice Date and Notice Method on Violation, and Notice Date, Notice Method and Notice Delivered Date on Enforcement Case.

#### Violation Notice Delivery

In the Regulatory foundation. One try to deliver a notice. It has the notice's owner.

| Column | Type | Notes |
| --- | --- | --- |
| Violation Notice, R | Lookup | |
| Notice Method, R | The choice that was on Violation | |
| Delivery Address, P | Text | As it was that day |
| Tried Date Time, R | Date and time | |
| Tried By, P | Lookup to User | |
| Delivery Result | New choice | Delivered, Refused, Nobody There, Came Back, Not Signed For, Posted |
| Signed By Name, P | Text | |
| Document | Lookup to Core's Document | The receipt, or a dated photo of the posted notice |

**Why both:** Florida lets a city [post a notice](https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0162/Sections/0162.12.html) if nobody signs for the certified letter within 30 days, and keeps proof. One date and one method can't show both tries. Chicago's auditors [couldn't confirm](https://igchicago.org/wp-content/uploads/2025/10/Audit-of-CFDs-Annual-Fire-Prevention-Inspections-and-Tests.pdf) that notices arrived.

#### Penalty Rule

In Inspections. What a program charges for each kind of violation. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Inspection Program, R | Lookup | |
| Severity, R | Core's Severity Level | |
| Is Repeat, R | Yes or no | |
| Usual Amount | Money | |
| Usual Daily Amount | Money | |
| Highest Amount | Money | What the law allows |
| Legal Authority | Lookup | |
| Effective Start Date, Effective End Date | Date | |

#### Enforcement Step Rule

In Inspections. When a program goes further, and how. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Inspection Program, R | Lookup | |
| Step Order, R | Whole number | |
| Severity | Core's Severity Level | Blank means every level |
| Is Repeat, R | Yes or no | |
| Days After Due Date | Whole number | |
| Next Enforcement Step, R | New choice | Warning, Second Look With A Fee, Citation, Enforcement Case, Order To Close |
| Legal Authority | Lookup | |
| Effective Start Date, Effective End Date | Date | |

**Why both:** San Diego's auditors found that investigators [took different steps](https://www.sandiego.gov/sites/default/files/22-009_dsd_code_enforcement.pdf) in similar cases.

#### Evidence Handoff

In Inspections. One time a sample changed hands. It has the evidence's owner. Investigations has a similar record for its own evidence. Domain modules can't share it, and this one needs less.

| Column | Type | Notes |
| --- | --- | --- |
| Inspection Evidence, R | Lookup | |
| Given By Name, R, P | Text | Some of these people work at a lab |
| Taken By Name, R, P | Text | |
| Moved Date Time, R | Date and time | |
| Handoff Place | Text | |
| Condition Notes | Long text | |

**Columns on other tables:**

| Table | Add | Why |
| --- | --- | --- |
| Violation | Violation Notice, Fixed Date | The notice that listed it. A daily fine stops on the day it was fixed, not on the day someone came to look. |
| Inspection Checklist Item | Proof Accepted | What the owner can send to show a fix |
| Regulatory Inspection | Told Ahead Reason, Told Ahead Approved By, P, Person's Response, Refused To Sign, R, Report Due Date, Public On Date | Federal workplace inspectors need [a listed reason, and usually approval](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol5/xml/CFR-2025-title29-vol5-sec1903-6.xml), to tell a business ahead. Washington [records a refusal to sign](https://app.leg.wa.gov/WAC/default.aspx?cite=246-215-08445). |
| Regulatory Complaint | Someone Hurt, R, Agreed To Share Date, Preferred Language, Referral Received Date | Whether the reporter agreed to be named, and proof that the other office has it |
| Enforcement Case | Settlement Approved By, P | Someone else approves an agreement |
| Enforcement Sanction | Penalty Rule, Held Back Amount, Held Back Until Date, Lien Checked By, P, Lien End Date | Part of a fine can wait to see whether the violation comes back. Florida's lien [ends after 20 years](https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0162/Sections/0162.10.html). |
| Applicant Request | Violation, Steps Taken, Safe Until Then, Workers Told Date, Objections | An owner who asks for more time says [what they've done and how workers are safe](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol5/xml/CFR-2025-title29-vol5-sec1903-14a.xml). Workers have 10 working days to object. |
| Site Risk Rating | Suggested Risk Level | So a different choice shows |
| Inspection Program | Repeat Within Months, New Inspector After Visits, Public After Days | |
| Fee Schedule Item, in Fees and Debts | Inspection Program | For second looks |
| Subject Site, in Core | Opened Date, Closed Date, Close Reason, Safety Warning, Safety Warning End Date | A closed place leaves the list with a reason. A warning tells the next inspector about a danger, such as a loose dog. |

**One table gets a better name.** Applicant Request becomes **Regulatory Request,** because an owner with a violation isn't an applicant. Its two choices change to match.

**One choice gets a new value.** Hold Effect gets Stops Operating, for a place that has to close.

**What needs nothing new:**

- **The reporter's details** are a record of their own in the library. The app hides those columns instead, as decision 7 says. If the test shows that they can leak, they move to a table of their own.
- **Who covers which area** is the office's teams and Office Area. The library has a record for each inspector's area and training.
- **A lien** is columns on the sanction. The library makes it a record that points to the debt.
- **A hearing** is two columns on the case. The library has a record for it, because one can be put off.

**What can wait for the second round,** beside the correction plan. Each needs its columns written and approved first:

| Record | What it holds |
| --- | --- |
| Outside Test Report | A contractor's test of sprinklers, an elevator or a boiler, with when it's due and the result. A failed one opens a violation. |
| Joint Visit and its answers | A supervisor's own answers beside the inspector's, to see whether they agree |
| Work At The Owner's Cost | A repair or a fence the agency has done, who approved it, and what it cost |

### What testing Inspections adds

**All of this is approved,** as decision 15. The library's Inspections and enforcement domain was tested against [six procurements](https://github.com/enterprise-blueprints/enterprise-blueprints.github.io/blob/main/docs/rfi-analysis-inspections.md): Boston's health commission, Malibu's code officers, the Texas Railroad Commission, HUD, FDA and Hawaii's health department. Of 436 items, 191 fit, 75 were awkward, 91 had no place and 79 describe any system. That adds seven tables, with 66 columns, and 24 columns on other tables. None of them are in the totals above.

#### Inspected Part

In the Regulatory foundation, because Inspection Result points to it. One home, shared area or machine looked at during a visit. It has the inspection's owner.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Inspection, R | Lookup | |
| Part Kind, R | New choice | Home, Shared Area, Outside, Room, Machine Or System |
| Part Label, R | Text | Such as Apartment 4C |
| How Chosen, R | New choice | At Random, Spare, Always Inspected, Reported Problem |
| Replaces Part | Lookup to Inspected Part | The one a spare stands in for |
| Entry Result | The choice on Regulatory Inspection | |
| Not Done Reason | Text | |
| Started Date Time, Finished Date Time | Date and time | |

**Why:** HUD sets [how many homes to look at](https://sam.gov/opp/036baca14afb4451a60ecfc3d7cedcf4/view) by the size of the property. The [federal rule](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol1/xml/CFR-2025-title24-vol1-sec5-705.xml) covers the inside, the outside and the homes.

#### Enforcement Case Party

In the Regulatory foundation. One person or company with a part in a case, beside the respondent. It has the case's owner.

| Column | Type | Notes |
| --- | --- | --- |
| Enforcement Case, R | Lookup | |
| Party Person, P | Lookup to Contact | One of these two is filled in |
| Party Account | Lookup to Account | |
| Party Role, R | New choice | Owner, Tenant, Contractor, Representative, Witness, Staff Member, Other |
| Speaks For Party | Lookup to Enforcement Case Party | Whom a lawyer speaks for |
| Permission Shown Date | Date | When they proved they can |
| Start Date, End Date | Date | |

#### Enforcement Case Referral

In the Regulatory foundation. One time a case went to a lawyer, a court or another agency. **The enforcement officer owns it,** and keeps following it.

| Column | Type | Notes |
| --- | --- | --- |
| Enforcement Case, R | Lookup | |
| Case Referral Kind, R | New choice | Agency's Lawyers, Court, Prosecutor, Another Agency |
| Sent To Account | Lookup to Account | One of these two is filled in |
| Sent To Name | Text | |
| What Was Asked, R | Long text | |
| Sent By, R, P | Lookup to User | |
| Sent Date, R | Date | |
| Received Date | Date | When they confirmed it |
| Their Reference Number | Text | |
| Next Date | Date | |
| Referral Outcome | Long text | |
| Closed Date | Date | |

**It replaces one approved column:** Court Reference Number on Enforcement Case. Asking the agency's lawyers for a view, without sending the case, is still Core's Review Request.

#### Visit Frequency Rule

In Inspections. How often to visit at one level of risk. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Inspection Program, R | Lookup | |
| Risk Level, R | The choice on Site Risk Rating | |
| Most Days Between Visits, R | Whole number | |
| Fewest Days Between Visits | Whole number | FDA leaves a shop alone for 365 days |
| Legal Authority | Lookup | |
| Effective Start Date, Effective End Date | Date | |

**It replaces three approved columns:** High Risk Days, Medium Risk Days and Low Risk Days on Inspection Program. Hawaii has four levels.

#### Visit Date Offer

In Inspections. One date offered for a visit that isn't a surprise. It has the inspection's owner.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Inspection, R | Lookup | |
| Offered Date Time, R | Date and time | |
| Told Date | Date | |
| Told Method | Core's Method Of Contact | |
| Offer Answer | New choice | Accepted, Asked For Another, Refused, No Answer |
| Answered Date | Date | |
| Change Reason | Long text | |
| Change Allowed By, P | Lookup to User | |
| Last Reminder Date | Date | |
| Residents Told Date | Date | As the owner reported it |

#### Inspection Review

In Inspections. One time someone checked a visit's results before they were final. **The reviewer owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Inspection, R | Lookup | |
| Sent Date Time, R | Date and time | The visit locks here |
| Due Date | Date | Worked out |
| Reviewed By, P | Lookup to User | Never the inspector |
| What The System Noticed | Long text | Such as a violation with no photo |
| Inspection Review Decision | New choice | Accepted, Question, Rejected |
| Decision Reason | Long text | Required, unless it's accepted |
| Decision Date | Date | |
| Asked For By The Operator, R | Yes or no | [HUD's rule](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol1/xml/CFR-2025-title24-vol1-sec5-711.xml) lets an owner ask within 45 days |

**Why:** Texas, HUD and FDA all ask for it. Core's Quality Review can't do this, because it checks a sample after the work is final.

#### Outreach Activity

In Inspections. One class, talk or visit to help. **The person who leads it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Outreach Kind, R | New choice | Class, Talk, Meeting, Community Event, Visit To Help |
| Organization Unit, R | Lookup | |
| Subject Site | Lookup | For a visit to help one place |
| Place Description | Text | |
| Start Date Time, R | Date and time | |
| Topics Covered, R | Long text | |
| Language Used | Text | |
| Led By, R, P | Lookup to User | |
| Asked For By Name, P | Text | |
| People Reached | Whole number | |
| Follow Up Notes | Long text | |

**Why:** [FDA's standards](https://www.fda.gov/media/86853/download) ask every food program to teach and to keep a record. Boston spends a section on it.

**Columns on other tables:**

| Table | Add | Why |
| --- | --- | --- |
| Inspection Type | Tell Ahead Days, First Reminder Days, Second Reminder Days, Visit Hours, How Many Parts, Needs Review, R, Review Days | HUD tells an owner 28 days ahead, reminds them 14 and 2 days before, and reviews every visit |
| Inspection Checklist Item | Photo Required, R | |
| Regulatory Inspection | Replaces Inspection, Asked For By Account, Not Done Reason, Inspector Signed Date, Posted Sign | A rejected visit is done again by someone else. Another agency can ask for one. Hawaii posts a colored sign at the door. |
| Inspection Result | Inspected Part | Which home it was in |
| Regulatory Complaint | Place Description, Problem Kinds | A landmark, when there's no address, and more than one kind of hazard |
| Enforcement Case | Joined To Case, Related Case, Hearing Open To Public, R, Person Signed Date | Texas joins, splits and links cases, and lists its hearings. The last is for an agreement signed online. |
| Inspection Program | Posts A Sign, R | |
| Subject Site, in Core | Added From, Not Covered Reason | Where a place came from. A state can't enforce FDA's tobacco rules on tribal land [without the tribe's consent](https://www.govinfo.gov/content/pkg/USCODE-2023-title21/html/USCODE-2023-title21-chap9-subchapVII-partA-sec372.htm). |
| Credential Assignment, in Core | Returned Date | When someone gave back a badge or a commission |

**One choice gets a new value.** Risk Level gets Very High, for a program with four levels.

**Two many-to-many lists:** the Credential Types an Inspection Program asks for, and the other Inspection Types whose checklists a visit used.

**What needs nothing new:**

- **An inspector's commission, license, background check and insurance** are Core's Credential Assignment. The library has a record of its own.
- **The day's money** is the approved Daily Closeout, and each fee already names its Funding Source.
- **Receipts** already have a number in Fees and Debts.
- **Notes** use Dataverse's own timeline, as Permits does. The library has a record for them.
- **Stopping a renewal over an unpaid fine,** and a hold that only warns, are already values of Hold Effect.
- **A complaint made by staff** is already a Reporter Kind.
- **Statements and reminders** for unpaid fines come with Fees and Debts' letters.

**What should wait for a design of its own:** visits where someone under age tries to buy tobacco. FDA's states hire buyers aged 16 to 20, with a parent's consent for minors, and keep their names private.

### What writing Licensing adds

**All of this is approved,** as [decision 16](#decisions). The library's Professional and business licensing domain has 56 records. Most of them match what's approved. Comparing them adds nine tables with 103 columns, writes the 22 columns of two tables that were already approved for a second round, and adds 43 columns to other tables. None of them are in the totals above.

#### Case Stage

In the Regulatory foundation, so inspection complaints can use it too. One stage a complaint or case went through. It has the complaint's or the case's owner. The next stage starts the day this one ends, so no day goes missing.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Complaint | Lookup | One of these two is filled in |
| Enforcement Case | Lookup | |
| Case Stage Kind, R | New choice | First Look, Investigation, Choosing What Happens, Settlement, Hearing, Decision |
| Regulatory Deadline | Lookup | The limit that applies |
| Start Date, R | Date | |
| Due Date | Date | Worked out |
| End Date | Date | |
| Late Reason, New Plan | Long text | |
| Looked At By, P | Lookup to User | The manager who looked at a late one |
| Looked At Date | Date | |

**Why:** Washington sets [a limit for each stage](https://app.leg.wa.gov/WAC/default.aspx?cite=246-14&full=true), not only for the whole complaint. [Virginia's auditors](https://www.oversight.gov/sites/default/files/documents/reports/2026-03/DPOR%20Compliance%20and%20Investigations%20Audit%20Report.pdf) found complaints waiting for a first look.

#### Enforcement Hearing

In the Regulatory foundation. One hearing on a case. It has the case's owner.

| Column | Type | Notes |
| --- | --- | --- |
| Enforcement Case, R | Lookup | |
| Enforcement Sanction | Lookup | The emergency order that a quick hearing is about |
| Enforcement Hearing Kind, R | New choice | Emergency Order, Charges, Return Of A License |
| Asked For Date | Date | |
| Hold By Date | Date | Worked out |
| Scheduled Start Date Time | Date and time | |
| Place Or Link | Text | |
| Open To Public, R | Yes or no | |
| Interpreter Language | Text | |
| Evidence Shared Date | Date | When both sides got it |
| Hearing Officer, P | Lookup to Contact | |
| New Date Reason | Long text | A hearing that moves is a new row |
| Held Date | Date | |
| Recording | Lookup to Core's Document | |

**It replaces six approved columns:** Hearing Date, Hearing Officer and Hearing Open To Public on Enforcement Case, and the emergency hearing's three dates on Enforcement Sanction. A disciplined person can have two hearings, and either can be put off. A [quick hearing](https://app.leg.wa.gov/RCW/default.aspx?cite=18.130.135) in Washington has to happen within 14 days of the request.

#### Past Record Question

In Licensing. Someone asks whether an old conviction would rule out a license, before they pay for school. **The licensing team owns it,** and no other board sees it.

| Column | Type | Notes |
| --- | --- | --- |
| Asked By Person, R, P | Lookup to Contact | |
| Authorization Type, R | Lookup | |
| Received Date, R | Date | |
| Found Complete Date | Date | The time to answer starts here |
| Due Date | Date | Worked out |
| What Happened, R | Long text | In their own words |
| Happened Date | Date | |
| What Has Happened Since | Long text | |
| Past Record Answer | New choice | Not A Problem, Could Be Fixed, Rules It Out |
| Answer Reasons | Long text | |
| How To Fix It | Long text | |
| Answer Sent Date | Date | |

**Why:** [Arizona](https://www.azleg.gov/ars/41/01093-04.htm) gives everyone the right to ask first. A yes also binds the agency later, so the answer has to be easy to find.

#### Exam Change Request

In Licensing. One request to take an exam differently because of a disability. **A specialist owns it.** It needs a role of its own, and the board never sees that someone asked.

| Column | Type | Notes |
| --- | --- | --- |
| Asked By Person, R, P | Lookup to Contact | |
| Authorization Type, R | Lookup | |
| Exam Name, R | Text | |
| What Is Needed, R | Long text | |
| Changes Before | Long text | What they had at school, for example |
| Document | Lookup to Core's Document | |
| Received Date, R | Date | |
| Exam Change Status, R | The status choice on Regulatory Request | |
| What Was Allowed | Long text | |
| Decision Reason | Long text | |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Sent To Exam Company Date | Date | |

**Why:** the [federal rule](https://www.govinfo.gov/content/pkg/CFR-2025-title28-vol1/xml/CFR-2025-title28-vol1-sec36-309.xml) asks for a timely answer, and gives weight to changes the person had before.

#### Background Check

In Licensing. One source asked about one applicant. **A specialist trained to read results owns it.** The result itself is never stored.

| Column | Type | Notes |
| --- | --- | --- |
| Checked Person, R, P | Lookup to Contact | |
| Regulatory Application | Lookup | |
| Background Check Source, R | New choice | State Police, FBI, National List, Other |
| Person Agreed Date | Date | |
| Asked Date, Returned Date | Date | |
| Something Came Back, R | Yes or no | |
| Copy Sent Date | Date | When the person could see it |
| Answer Due Date | Date | Nobody can refuse the license before this |
| Answer Received Date | Date | |
| Source Corrected Date | Date | |
| Background Check Result | New choice | Clear, Reviewed And No Concern, Sent To The Board |
| Reviewed By, P | Lookup to User | |
| Reviewed Date | Date | |
| Record Destroyed Date | Date | |

**Why:** the approved item only keeps a result. The [FBI's rule](https://www.govinfo.gov/content/pkg/CFR-2025-title28-vol2/xml/CFR-2025-title28-vol2-sec50-12.xml) gives people time to correct a record before anyone turns them down, so the dates need a place.

#### License Private Detail

In Licensing. The facts the law makes the agency ask for, kept away from the license file. **A small team owns it.** Each person has one.

| Column | Type | Notes |
| --- | --- | --- |
| Detail Person, R, P | Lookup to Contact | |
| Social Security Number, P | Text | Hidden with column security too |
| Status Checked, R | Yes or no | Immigration status, where the law asks |
| Status Check Result | New choice | Confirmed, Not Confirmed, Waiting |
| Status Checked Date | Date | |

**Why:** federal law makes states [collect the number](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap7-subchapIV-partD-sec666.htm) with a license application, for child support. It also [limits state licenses](https://www.govinfo.gov/content/pkg/USCODE-2023-title8/html/USCODE-2023-title8-chap14-subchapII-sec1621.htm) by immigration status, unless the state decides otherwise. The other choice is to keep the number in the state's child support system and record only that it was given. That's safer, where the agency can do it.

#### Fitness Exam

In Licensing. One mental or physical exam that the board ordered. **The investigator owns it.** It needs a role of its own, because it's about someone's health.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Complaint, R | Lookup | |
| Formal Decision | Lookup to Core's Formal Decision | The order |
| Fitness Exam Kind, R | New choice | Mental Health, Physical, Both |
| Exam Reasons, R | Long text | What raised the doubt about safe work |
| Examiner Name, P | Text | |
| Scheduled Date | Date | |
| Object By Date | Date | |
| Objection, Objection Answer | Long text | |
| Fitness Exam Result | New choice | Safe To Work, Safe With Limits, Not Safe Now, Didn't Go |
| Result Date | Date | |

**Why:** [Washington's boards](https://app.leg.wa.gov/RCW/default.aspx?cite=18.130.170) can order one, and the notice has to give the reasons.

#### Sanction Guide

In Licensing. The usual range for one kind of violation. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization Type | Lookup | Blank covers every type |
| Violation Kind, R | Text | |
| Severity, R | Core's Severity Level | |
| Lowest Sanction, R | Text | |
| Highest Sanction, R | Text | |
| What Makes It Worse, What Makes It Better | Long text | |
| Legal Authority | Lookup | |
| Effective Start Date, Effective End Date | Date | |

**Inspections' Penalty Rule stays apart.** It's an amount of money for each program. A guide for a profession is a range that runs from a reprimand to losing the license.

#### Discipline Report

In Licensing. One report of a sanction to one place that has to know. **A specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Enforcement Sanction, R | Lookup | |
| Report Recipient Kind, R | New choice | Federal Data Bank, National List, Another State, Employer, Other |
| Sent To Name, R | Text | |
| Changes Report | Lookup to Discipline Report | When an appeal changes the first one |
| Due Date | Date | Worked out |
| Report Text | Long text | |
| Sent Date | Date | |
| Accepted Date | Date | |
| Their Reference Number | Text | |
| Copy To Holder Date | Date | |
| Disputed Date | Date | |
| Dispute Result | Long text | |

**It replaces one approved column:** Reported Elsewhere Date on Enforcement Sanction. One order can go to several places, and the [federal data bank](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol1/xml/CFR-2025-title45-vol1-sec60-5.xml) allows 30 days.

#### Education Audit

Approved for Licensing's second round. These are its columns. One renewal picked for a check of its courses. **A specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization, R | Lookup | |
| Picked Date, R | Date | A flow picks at random, and staff can't remove one |
| Period Start Date, Period End Date, R | Date | |
| Asked Date | Date | |
| Due Date | Date | Worked out |
| Answered Date | Date | |
| Hours Needed, Hours Proved | Decimal | |
| Education Audit Result | New choice | Met, Making Up Hours, Not Met, Sent To Complaints |
| Make Up By Date | Date | |
| Checked By, P | Lookup to User | |
| Closed Date | Date | |

#### Monitoring Check

Approved for Licensing's second round. These are its columns. One date on which a term of an order had to be shown. **The person watching the case owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization Condition, R | Lookup | |
| Due Date, R | Date | |
| Received Date | Date | |
| What Was Sent | Long text | |
| Document | Lookup to Core's Document | |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Was Met | Yes or no | Blank until someone checks |
| What Happens Next | Long text | |

**Columns on other tables:**

| Table | Add | Why |
| --- | --- | --- |
| Authorization Type | Staff May Approve, R, Can Be Multistate, R, Most Businesses In Charge Of | A clear file doesn't wait for a board meeting. An agency can limit how many businesses one person is in charge of. |
| Authorization Requirement | Topic | Some renewals need hours in a certain subject |
| Regulatory Application | Closer Look Reason | Why a file went to the board |
| Authorization | Is Temporary, R, Status Reason, Home State, Home State Proved Date | A permit can cover the wait for [one last check](https://app.leg.wa.gov/RCW/default.aspx?cite=18.130.064). A [multistate license](https://www.azleg.gov/ars/32/01660.htm) depends on where the nurse lives. |
| Authorization Condition | Shown To Public, R | |
| Regulatory Complaint | Report Due Date, Priority Approved By, P, First Step Reason, Person Told Date, Not Told Yet Reason, Ask Again By Date, Asked Again Date | Employers have a limit for reporting. The person complained about [has to be told](https://app.leg.wa.gov/RCW/default.aspx?cite=18.130.095), or the file says why not. The reporter can [ask once more](https://app.leg.wa.gov/RCW/default.aspx?cite=18.130.057). |
| Violation | Charge Number, Charge Answer, Finding Reasons, What Was Relied On | A charge is a violation that a case has to prove. Charge Answer is a new choice: Admits, Denies, Doesn't Know. |
| Enforcement Case | On Hold Since Date | When a court or the police ask the agency to wait |
| Enforcement Sanction | Sanction Guide | |
| Regulatory Request | Enforcement Case, Earliest Date, Ask Again Date | For asking to have a license back |
| Inspection Evidence | Enforcement Case, Under Oath, R, Original File Mark, Has Health Facts, R, Hearing Copy | The mark shows that nobody changed the original. The hearing copy has other patients' names covered. |
| License Qualification | Not Counted Reason | |
| Outside License | Last Used Date, Orders End Date, Found By Search, R | A [military family's license](https://www.govinfo.gov/content/pkg/USCODE-2023-title50/html/USCODE-2023-title50-chap50-subchapVII-sec4025a.htm) counts until the orders end, if they used it in the last two years |
| License Relationship | Other Side Told Date, Replaced Date | |
| Financial Assurance, in Core | Holder Told Date | Washington's contractors hear within two days *Changed January 1, 2027:* built in Core with the table. |
| Formal Decision, in Core | Regulatory Complaint, Past Record Question | A panel decides whether to investigate |
| Conflict Declaration, in Core | Regulatory Application, Enforcement Case | Members sign before they see the file |
| Review Request, in Core | Formal Decision | A state official checks a board's decision that [could limit competition](https://www.law.cornell.edu/supremecourt/text/13-534) |

**Two approved tables move to the foundation.** Inspection Evidence becomes **Regulatory Evidence,** and Evidence Handoff goes with it. Licensing's investigators need both, and domain modules can't share a table any other way.

**Three choices get a new value.** The kind of Regulatory Request gets Have A License Back. Violation Status gets Proven. Review Type, in Core, gets Competition.

**One rule changes.** Rule 5 says that no criminal history is kept. A Past Record Question holds what the person chose to tell the agency, so the rule should cover only what comes back from a check.

**What needs nothing new:**

- **The license holder** is a Contact or an Account. The library gives them one record. The address the public sees is already Printed Address.
- **A board's decision** is Core's Formal Decision.
- **A statement** is evidence of that kind, and already has the name of who gave it.
- **How a license was earned elsewhere** is already the three confirmed columns on Outside License.
- **How long a business has to replace someone** is already a kind of Regulatory Deadline.
- **A settlement that is or isn't a finding** is already two values of Case Outcome.
- **The reporter's details** stay hidden columns, as decision 7 says.

### What testing Licensing adds

**All of this is approved,** as [decision 17](#decisions). The library's Professional and business licensing domain was compared with four requests: [Nebraska's health department](https://das.nebraska.gov/materiel/purchasing/6249/6249%20Z1%20Attachment%202%20Business%20Requirements%20Traceability.pdf), [Delaware's professional regulation office](https://bidcondocs.delaware.gov/STA/STA_16204NewLicensureApp_QA_Extract.pdf), [Texas's court certification commission](https://www.txcourts.gov/media/1361487/RFP-212-6-0611-JBCC-Licensing-and-Compliance-System.pdf) and [Vermont's professional regulation office](https://www.governmentcontracts.us/government-contracts/opportunity-details/84798899299814408.htm?searchText=Safety). It adds ten tables with 102 columns, all in Licensing, and 27 columns on other tables. None of them are in the totals above.

#### License Proof

One request to send proof of a license somewhere, or for another copy of the card. **The licensing team owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization, R | Lookup | |
| License Proof Kind, R | New choice | Letter, Full History, Sealed Letter, Copy Of The Card |
| Asked By Person, P | Lookup to Contact | Blank when another state asks |
| Asked By Name, P | Text | As typed |
| Received Date, R | Date | |
| Proof Reason | Text | |
| Send To Name, R | Text | Another state, an employer or an insurer |
| Send To Address, P | Long text | |
| Fee | Lookup to Fees and Debts' Fee | |
| Sent Date | Date | |
| Accepted Date | Date | |
| Document | Lookup to Core's Document | What was sent, as it was that day |

**Why:** Nebraska and Delaware both ask for it, and Delaware wants the letter to go out with no work by staff. The letter always shows public discipline.

#### License List

One list of license holders, made once or sent on a schedule. **The licensing team owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization Type | Lookup | Blank covers every type |
| License List Kind, R | New choice | Public List, Employer's Staff, National System, Another Agency |
| Asked By Account | Lookup to Account | One of these two is filled in |
| Asked By Person, P | Lookup to Contact | |
| Which Licenses, R | Long text | Status and place, for example |
| Facts Included, R | Long text | Only public ones, unless an agreement says more |
| Send Frequency | Core's Schedule Frequency | Blank for a list that's made once |
| Send To, P | Text | |
| Agreement Document | Lookup to Core's Document | For another agency or a national system |
| Fee | Lookup to Fees and Debts' Fee | |
| Last Sent Date | Date | |
| End Date | Date | |

**Why:** Delaware's hospitals subscribe to lists, and its nurses' licenses go to a national system each day.

#### Accepted Course Provider

A school or company whose courses all count. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization Type, R | Lookup | |
| Provider Account | Lookup to Account | |
| Provider Name, R | Text | |
| Accepted Basis, R | New choice | Named In A Rule, Approved By The Board, Approved By Staff |
| Start Date, R | Date | |
| End Date | Date | |

#### Approved Course

One course that someone asked the board to count. **A specialist owns it** until it's decided, and then the agency's team does.

| Column | Type | Notes |
| --- | --- | --- |
| Course Number, R | Text, numbered automatically | |
| Authorization Type, R | Lookup | |
| Accepted Course Provider | Lookup | |
| Provider Name, R | Text | As typed |
| Course Title, R | Text | |
| Topic | Text | |
| Hours, R | Decimal | |
| Asked By Person, P | Lookup to Contact | A holder can ask too |
| Received Date, R | Date | |
| Decision Status, R | Core's Item Decision Status | |
| Decision Reason | Long text | Required for a refusal |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Good Until Date | Date | A course taken before this day still counts |
| Document | Lookup to Core's Document | The outline |
| Fee | Lookup to Fees and Debts' Fee | |

**Why:** some of Delaware's boards accept only providers, and some approve every course. Learning's courses are for the agency's own staff, so they stay apart.

#### Exam Sitting

One day and part of an exam that the office gives itself. **The specialist running it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization Type, R | Lookup | |
| Exam Name, R | Text | |
| Exam Part, Exam Form | Text | |
| Start Date Time, R | Date and time | |
| Place, R | Text | |
| Seat Count, R | Whole number | |
| Passing Score | Decimal | Locked before the exam |
| Led By, P | Lookup to Contact | |
| Closed Date | Date | |

#### Exam Seat

One person's place in a sitting. It has the sitting's owner.

| Column | Type | Notes |
| --- | --- | --- |
| Exam Sitting, R | Lookup | |
| Exam Taker, R, P | Lookup to Contact | |
| Regulatory Application | Lookup | |
| License Qualification | Lookup | The score, once there is one |
| Seat Number | Text | |
| Given Date, R | Date | |
| Given Up Date | Date | |
| Signed In Date Time, Left Date Time | Date and time | |
| Seat Notes | Long text | |

**Why:** Texas's court reporters take an exam in parts that the commission runs, with a list of who sits each one. Nebraska runs exams too.

#### Renewal Permission

One holder lets one employer renew or pay for them. **The licensing team owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Holder Person, R, P | Lookup to Contact | |
| Authorization | Lookup | Blank covers all their licenses |
| Employer Account, R | Lookup to Account | |
| May Renew, R | Yes or no | |
| May Pay, R | Yes or no | |
| Agreed Date, R | Date | |
| End Date | Date | The holder can end it at any time |

**Why:** Nebraska wants a holder to be able to hand a renewal to an employer. In Delaware, one hospital pays for many doctors in training.

#### Past Offense

One offense that a person told the office about. **A small team owns it,** the same one as License Private Detail.

| Column | Type | Notes |
| --- | --- | --- |
| Offense Person, R, P | Lookup to Contact | |
| Regulatory Application | Lookup | One of these two is filled in |
| Past Record Question | Lookup | |
| Offense, R | Text | |
| Place | Text | |
| Occurred Date | Date | |
| Past Offense Result, R | New choice | Convicted, Not Convicted, Dismissed, Waiting, Pardoned Or Cleared |
| Result Date | Date | |
| Sentence End Date | Date | |
| Told Date, R | Date | |
| Document | Lookup to Core's Document | |

**Why:** Texas asks for the arrest date, the offense and the result. **It holds only what the person said.** What comes back from a background check still leaves nothing but its result.

#### Group Message

One message to everyone with a kind of license, or to some of them. **The person writing it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization Type | Lookup | Blank covers every type |
| Who Gets It, R | Long text | Such as those in one county |
| Subject, R | Text | |
| Message Text, R | Long text | |
| Is Urgent, R | Yes or no | |
| Approval Status, R | Core's Approval Status | |
| Approved By, P | Lookup to User | Someone other than the writer |
| Sent Date Time | Date and time | |
| People Sent To, People Not Reached | Whole number | |

**Why:** Vermont writes to its license holders in emergencies, and Delaware does it often.

#### Public License Document

One paper that staff chose to show the public. **The licensing team owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Authorization, R | Lookup | |
| Public Document Kind, R | New choice | Order, Agreement, Inspection Report, Ownership, Other |
| Document, R | Lookup to Core's Document | |
| Public Title, R | Text | |
| Chosen By, R, P | Lookup to User | |
| Public Date, R | Date | |
| Taken Down Date | Date | |
| Taken Down Reason | Text | |

**Columns on other tables:**

| Table | Add | Why |
| --- | --- | --- |
| Authorization Type | Replaces Authorization Type, Abandoned After Days | An aide's license ends when they become a nurse. An application closes after so long with no answer. |
| Authorization Requirement | Needed Authorization Type, First Term Hours, Passing Score | An advanced nurse needs a nurse's license first. A short first term asks for fewer hours. |
| Regulatory Application | Start Wanted Date, First Application Route, Closing Warning Date | Someone can ask to start later. When staff change the path, the first one stays. |
| Application Requirement | Added Or Waived Reason | Staff can add or waive one item for one person |
| Authorization | Replaced By Authorization, Extended Until Date, Extended Reason | A board can give more time without moving the next end date |
| License Qualification | Approved Course, Exam Part, Exam Form, Passing Score | |
| License Relationship | Ownership Percent | Owners are already one of its kinds |
| Education Audit | Education Audit Pick Reason, R, Asked For By, P | It's a new choice: Picked At Random, Renewed Late, Hours Fall Short, Order, Staff Asked |
| Regulatory Complaint | Closing Agreed By, P | Delaware wants a second person to agree |
| Enforcement Case Party | Regulatory Complaint, Authorization, Party Result | Several people can be named before there's a case, and each gets their own result |
| Enforcement Sanction | Authorization | One order can cover several people, or two licenses of one person |
| Fee, in Fees and Debts | Period Start Date, Period End Date | For a yearly fee, or part of a term *Changed January 1, 2027:* built in Fees and Debts with the table. |
| Balance Entry, in Fees and Debts | Refund Returned Date | When a refund check comes back in the mail *Changed January 1, 2027:* built in Fees and Debts with the table. |

**One column stops being required.** Enforcement Case on Enforcement Case Party can be blank when Regulatory Complaint is filled in.

**Two choices get a new value.** Authorization Status gets Replaced. Party Role gets License Holder.

**What needs nothing new:**

- **A license that rests on another** uses Parent Authorization, which is approved.
- **A business that moves or is sold** uses Subject Site, Site Party and Transferred From Authorization.
- **A hold that staff place, or one that only warns,** is already in Regulatory Hold.
- **A bounced check** already has Returned Date and Return Reason, and Bill To Name can be someone with no license.
- **The rule a charge cites** is already Compliance Requirement on Violation.
- **Giving up a license to end a case** is already Surrendered, with Status Reason.
- **An abandoned application** is already a value of Application Decision.

## Decisions

Every decision is approved.

1. **Build the foundation's approved 15 tables with these columns.** *Approved.*
2. **Add Regulatory Deadline,** and take the time limits off the type. *Approved.*
3. **Add Application Party and Application Site.** *Approved.*
4. **Add Inspection Type.** *Approved.*
5. **Keep one authorization through every renewal,** and give a new holder a new one. Each application keeps the dates it granted. *Approved.*
6. **Keep the reason for a hold off the hold.** The case points to it. *Approved.*
7. **Hide the reporter's name, email, phone and address** with column security, and keep a complaint's first priority. *Approved.*
8. **Build Permits' four tables with these columns,** and add its seven columns to the application. *Approved.*
9. **Build Inspections' three tables with these columns.** *Approved.*
10. **Build Licensing's three tables with these columns.** *Approved.*
11. **Add the 46 new choices,** and move Clock Start to Core. The foundation gets the ones its tables use, and the rest stay in their module. *Approved.*
12. **Add four columns** [found while writing the library's Permits domain](#what-writing-permits-adds). *Approved.*
13. **Add three tables, 34 columns, six choices, two choice values and one list of inspectors** [found while testing Permits against procurements](#what-testing-permits-adds). *Approved.*
14. **Add five tables with 40 columns, 34 columns on other tables, three choices and one choice value,** and rename Applicant Request to Regulatory Request. They were [found while writing the library's Inspections domain](#what-writing-inspections-adds). Five approved notice columns move to the new notice. *Approved.*
15. **Add seven tables with 66 columns, 24 columns on other tables, seven choices, one choice value and two lists,** [found while testing Inspections against procurements](#what-testing-inspections-adds). Four approved columns move to the new tables. *Approved.*
16. **Add nine tables with 103 columns, 43 columns on other tables, eleven choices and three choice values,** and settle the 22 columns of Education Audit and Monitoring Check. They were [found while writing the library's Licensing domain](#what-writing-licensing-adds). Seven approved columns move to the new tables, and Inspections' two evidence tables move to the foundation. *Approved.*
17. **Add ten tables with 102 columns, 27 columns on other tables, six choices and two choice values,** [found while testing Licensing against procurements](#what-testing-licensing-adds). One required column becomes optional. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** Test hiding the reporter first, and then whether a flow can work out due dates across pauses and holidays.
- **Texas's detailed requirements** are in a separate workbook that I couldn't find. **New Hampshire's 2026 licensing request** is on a site that refuses automated reading.
- **Undercover visits with buyers under age.** They need a design of their own.
- **Hawaii's food inspection request has no date.** It names tablets from about 2014, so newer ones may ask for more. Clark County, Washington's request, from August 2022, is the best next test.
- **Other states.** The rules come from Washington, Florida, Arizona and the federal government.
- **Washington changed its permit laws in 2026.** I read the current text, and didn't check when each change takes effect.
- **Second rounds:** monitoring reports, correction plans, course audits and checks on discipline.
- **Forms, views, roles and flows.** Those come with the build.
