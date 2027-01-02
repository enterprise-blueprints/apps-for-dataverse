# Columns: the Workforce foundation, Personnel and Learning

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Personnel and Learning design](personnel-and-learning.md) · [Performance design](performance.md) · [Separations and Retirement design](separations-and-retirement.md) · [Performance, Separations, Retirement and Labor Relations columns](performance-separations-retirement-labor-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved every decision on December 31, 2026.** Nothing here is built. It covers the first half of step 7 in the build order: what the Workforce foundation still needs, and the first rounds of Personnel and Learning. That's 39 tables and 586 columns, including the ones that exist today. *Added January 1, 2027:* two more, in [Training Completion](#training-completion).

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved designs mostly hold.** [Everything that differs](#where-this-differs-from-the-designs) is listed together.
- **Private reasons stay with the people who need them.** A supervisor sees the accommodation, never why. The reason for donated leave stays with the leave office.
- **A step increase can be late or skipped for good reasons.** Federal rules let an agency delay the decision or waive it, so "granted" and "denied" weren't enough.
- **Probation can get longer.** Washington State adds days for some kinds of leave, and lets some people go back to their old job.
- **Rating scales need a small table of their own,** because one program can use two: one for each element and one for the whole year.
- **Learning loses one more table.** A credential's requirements work like any other training requirement, so they become one. That takes Learning to 16 tables.
- **I tested it against federal rules and Washington State's.** [What they changed](#tested-against-real-rules) is below.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account. **M** means the column exists today, sometimes under another name. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

A user or team owns every table here, except the ones marked as the agency's. A part has the same owner as its parent.

## The Workforce foundation

**Some of this gets built in step 1.** That's the four Adverse Action tables, the new columns on Position Assignment and the two new effects. [Step 1's page](public-records-columns.md#step-1-core) covered only Core, so their columns are here.

### Bargaining Unit

**The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Union Account, R | Lookup to Account | |
| Unit Code | Text | The payroll system's code for it |
| Who It Covers | Long text | |
| Organization Unit | Lookup to Organization Unit | The part of the agency it covers |
| Certification Number | Text | From the labor board |
| Recognized Date | Date | |
| Bargaining Unit Status, R | New choice | Recognized, Excluded, Ended |
| Status Date | Date | When that status began |
| Status Reason | Long text | |
| Legal Authority | Lookup to Legal Authority | |

**Two text columns become lookups to it:** Position's Bargaining Unit, and Job Classification's Default Bargaining Unit.

### Leave Type

**The agency owns it.** It replaces the choice list. FMLA leaves the list, as approved.

| Column | Type | Notes |
| --- | --- | --- |
| Leave Code | Text | The payroll system's code |
| Is Paid, R | Yes or no | |
| Can Be Donated, R | Yes or no | |
| Hours To Keep | Decimal | What a donor must have left. Washington's differs for vacation and sick leave. |
| Is Active, R | Yes or no | |
| Description | Long text | |

### Rating Scale

New since the design. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Description | Long text | |
| Is Active, R | Yes or no | |

### Rating Level

**The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Rating Scale, R | Lookup to Rating Scale | |
| Level Number, R | Whole number | |
| Is Acceptable, R | Yes or no | What a step increase asks |
| Description | Long text | |

### Performance Rating

**The office that keeps ratings owns it.** It's locked once issued.

| Column | Type | Notes |
| --- | --- | --- |
| Employee, R, P | Lookup to Contact | |
| Performance Rating Type, R | New choice | Annual, Probationary, Other |
| Period Start Date, Period End Date | Date | |
| Rating Level, R | Lookup to Rating Level | |
| Issued Date, R | Date | |
| Issued By Person, P | Lookup to Contact | |
| Position | Lookup to Position | |
| Position Title | Text | As it was then |
| Rating Agency Account | Lookup to Account | Only when another agency gave it |
| Replaces Rating | Lookup to Performance Rating | |
| Rating Change Reason | New choice | Employee Asked, Grievance Or Appeal, Calculation Error |

### Service Agreement

**The office that manages the promise owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Employee, R, P | Lookup to Contact | |
| Service Agreement Type, R | New choice | Recruitment, Relocation, Retention, Training, Parental Leave, Other |
| Service Agreement Status, R | New choice | In Service, Fulfilled, Released, Owed, Waived, Settled |
| Signed Date | Date | |
| Service Start Date, Service End Date | Date | |
| Start Delay Reason | Long text | Service can start after training or probation ends |
| Required Area | Text | Where a relocated employee must live |
| Amount Covered | Currency | |
| Agreement File | File | The signed copy |
| Ended Date | Date | |
| Service End Reason | New choice | Completed, Resigned, Changed Agency, Removed For Cause, Low Rating, Agency's Needs, Laid Off, Disability, Death, Other |
| End Notice Date | Date | When the employee was told in writing |
| Amount Earned, Amount Owed | Currency | |
| Waiver Requested Date | Date | |
| Waiver Status | Core's Item Decision Status | |
| Amount Waived | Currency | |
| Waiver Decided By, P | Lookup to User | |
| Waiver Decision Date | Date | |
| Waiver Reason | Long text | |
| Debt Number | Text | Its number in Fees and Debts or the finance system |

**Debt Number is text on purpose.** A lookup would make every Workforce module bring Fees and Debts with it.

### Medical Documentation

**The medical reviewer's team owns it.** Only the role Workforce - Medical Reviewer can open it.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Medical Purpose, R | New choice | Accommodation, Donated Leave, Family Leave, Disability Retirement, Reply To An Action, Return To Work |
| Information Requested | Long text | |
| Request Reason | Long text | Why it's needed |
| Requested Date | Date | |
| Due Date, First Due Date | Date | The first is copied and locked |
| Received Date | Date | |
| Medical File | File | **Not Core's Document,** which other staff can read |
| Reviewed By, P | Lookup to User | |
| Reviewed Date | Date | |
| Medical Review Result | New choice | Waiting, Enough, Not Enough, No Longer Needed |
| What's Missing | Long text | What to ask for next |
| Valid Until Date | Date | |

**The case never says what's in it.** A flow tells the case's owner only that the papers are due, are enough, or aren't.

### Adverse Action

Moved from Misconduct's Disciplinary Action. **The employee relations specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Action Number, M | Text | |
| Adverse Action Basis, R | New choice | Conduct, Performance, Both |
| Employee, R, P, M | Lookup to Contact | |
| Position, M | Lookup to Position | |
| Bargaining Unit | Lookup to Bargaining Unit | As it was then |
| Adverse Action Status, R, M | Choice, moved | Proposed, Answered, Decided, Appealed, Withdrawn, Closed |
| Proposed Penalty, M | Choice, moved | Gains Salary Reduction |
| Proposing Official Person, P, M | Lookup to Contact | |
| Proposed Date, M | Date | |
| Legal Authority, M | Lookup to Legal Authority | |
| Notice Delivered Date | Date | The clock starts here |
| Notice Delivery Method | New choice in Core | In Person, Certified Mail, Registered Mail, Electronic, Other. *Changed December 31, 2026:* it goes in Core, because [Legal Matters](correspondence-and-legal-columns.md#links-these-modules-add) uses it too. |
| Short Notice Reason | Long text | Such as a likely crime |
| Work During Notice | New choice | Usual Duties, Other Duties, Paid Leave, Unpaid Leave |
| Reply Due Date, First Reply Due Date, M | Date | The first is copied and locked. Extended Reply Due Date goes away. |
| Decision Due Date | Date | |
| Deciding Official Person, P, M | Lookup to Contact | Can't be the one who proposed it |
| Concurring Official Person, P | Lookup to Contact | A higher official who must agree |
| Decision Date, M | Date | |
| Decided Penalty, M | Choice, moved | The same list as Proposed Penalty |
| Suspension Days, M | Whole number | |
| Salary Reduction Amount | Currency | |
| Salary Reduction End Date | Date | |
| Paid Instead Of Notice | Yes or no | |
| Penalty Factors, M | Long text | |
| Decision Reason, M | Long text | |
| Effective Date, M | Date | |
| Reprimand Removal Date, M | Date | |
| Appeal Rights, M | Long text | |
| Personnel Action Type, M | Lookup to Personnel Action Type | |
| Withdrawal Reason, M | Long text | |
| Closed Date, M | Date | |

### Adverse Action Ground

| Column | Type | Notes |
| --- | --- | --- |
| Adverse Action, R, M | Lookup to Adverse Action | |
| Specifications, M | Long text | |
| First Event Date, Last Event Date | Date | A federal removal for poor performance counts only the last year |
| Adverse Action Ground Result, M | Choice, moved | Pending, Sustained, Sustained In Part, Not Sustained, Withdrawn |

### Adverse Action Material

| Column | Type | Notes |
| --- | --- | --- |
| Adverse Action, R, M | Lookup to Adverse Action | |
| Document, R, M | Lookup to Document | |
| Added Date, Disclosed Date, M | Date | |

### Adverse Action Reply

| Column | Type | Notes |
| --- | --- | --- |
| Adverse Action, R, M | Lookup to Adverse Action | |
| Received Date, M | Date | |
| Written Reply, M | Long text | |
| Oral Reply Date | Date | |
| Heard By Person, P, M | Lookup to Contact | |
| Oral Reply Summary, M | Long text | |
| Representative Person, P, M | Lookup to Contact | |
| Designated Date, M | Date | |
| Representative Refused Reason | Long text | |
| Medical Condition Raised | Yes or no | Replaces Medical Documentation Received. The papers go in Medical Documentation. |

### Workforce Audience

**The agency owns it.** Each row names one group.

| Column | Type | Notes |
| --- | --- | --- |
| Audience Type, R | New choice | Everyone, Organization Unit, Position, Job Series, Job Classification, Pay Grade, Supervisors, People Who Aren't Employees |
| Leaves Out, R | Yes or no | Yes means this group isn't covered |
| Organization Unit | Lookup to Organization Unit | |
| Includes Units Below | Yes or no | |
| Position | Lookup to Position | |
| Job Series | Lookup to Job Series | |
| Job Classification | Lookup to Job Classification | |
| Pay Grade | Lookup to Pay Grade | |
| Personnel Type | Lookup to Personnel Type | Such as contractors or volunteers |
| Job Skill | Lookup to Job Skill | *Added January 1, 2027,* and built with [workforce planning](workforce-planning-columns.md#job-skill) |

### Placement Priority

**The office that placed the person on the list owns it.** One row for each job class.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Placement Program, R | New choice | Layoff List, Reemployment List, Career Transition, Displaced Elsewhere, Return After Disability, Other |
| Job Classification | Lookup to Job Classification | |
| Job Series | Lookup to Job Series | |
| Highest Pay Grade | Lookup to Pay Grade | |
| Placement Area | Text | Where they'll work |
| Organization Unit | Lookup to Organization Unit | Blank means the whole agency |
| Start Date, End Date | Date | |
| Seniority Date | Date | For lists in order of service |
| Placement Priority Status, R | New choice | Active, Placed, Expired, Removed |
| Removed Reason | Long text | |

### New columns on built tables

| Table | New columns | Why |
| --- | --- | --- |
| Position Assignment | Not To Exceed Date, Competitive, Reimbursable, Agreement | As approved. Agreement is a lookup to Core's. |

**Personnel Action Type's effects gain two values:** Starts Temporary Assignment and Ends Temporary Assignment. The design had the first. Without the second, a flow can't tell which of two assignments to close.

## Personnel

### Employee Accommodation

Accommodation Request today. **The accommodation coordinator owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P, M | Lookup to Contact | |
| Position | Lookup to Position | |
| Accommodation Status, R | New choice | Requested, In Discussion, Approved, In Place, Denied, Withdrawn |
| Accommodation Basis | New choice | Disability, Pregnancy, Religion, Safety. **Only the coordinator sees it.** |
| First Asked Date, R, M | Date | Request Date today. The clock starts here. |
| First Asked Person, P | Lookup to Contact | Who the employee told first |
| Request In Their Words, M | Long text | Need Description today. Only the coordinator sees it. |
| Is Urgent | Yes or no | |
| Accommodation Type, M | Choice | |
| Requested Accommodation, M | Long text | |
| Work Limits | Long text | What a supervisor may know |
| Decision Due Date | Date | |
| Interim Help | Long text | |
| Delay Notice Date | Date | |
| Delay Reason | Long text | |
| Recommendation | Long text | |
| Recommended By Person, P | Lookup to Contact | |
| The approval, M | | |
| Approved Accommodation, M | Long text | |
| Duties Paused | Long text | Pregnancy rules can set a main duty aside for a time |
| Duties Paused Until Date | Date | |
| Denial Reason, M | Long text | |
| Decision Notice Date | Date | |
| In Place Date, M | Date | Implementation Date today |
| Supervisor Confirmed Date | Date | It's in place |
| Employee Confirmed Date | Date | It works |
| Effectiveness Evaluation, M | Long text | |
| Accommodation Cost, M | Currency | |
| Is Temporary, M | Yes or no | |
| End Date, M | Date | |
| Next Review Date, M | Date | Review Date today |
| Separation Warning Date | Date | When the employee was told in writing that they could lose the job without one |

### Donated Leave Case

**The leave office's specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Recipient Person, R, P | Lookup to Contact | |
| Applicant Person, P | Lookup to Contact | When someone applies for them |
| Donated Leave Reason, R | New choice | Medical Emergency, Pregnancy Or Parental, Military Service, Disaster Volunteering, Domestic Violence, Other Reason In Law. **Only the leave office sees it.** |
| Who Needs Care | New choice | The Employee, A Family Member. Only the leave office sees it. |
| Application Date, R | Date | |
| Decision Due Date | Date | |
| Expected Start Date, Expected End Date | Date | |
| Comes And Goes | Yes or no | |
| Expected Unpaid Hours | Decimal | |
| The approval | | |
| May Tell Coworkers | Yes or no | The recipient's choice |
| Message To Coworkers | Long text | In the recipient's words |
| Donated Leave Status, R | New choice | Applied, Approved, Denied, Ended, Closed |
| Hours Received, Hours Used | Decimal | Worked out |
| Lifetime Days Used | Decimal | Washington has a lifetime limit |
| End Notice Date | Date | When the agency says it thinks the need is over |
| Ended Date | Date | |
| Donated Leave End Reason | New choice | Need Ended, Left The Agency, Disability Retirement, Limit Reached, Withdrawn |
| Hours To Give Back | Decimal | |

**Some reasons don't get recorded.** Washington covers an immigration enforcement action, and tells employers to warn employees against giving details of their status. "Other Reason In Law" is all the app should hold.

### Leave Donation

**The leave office's specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Donor Person, R, P, M | Lookup to Contact | |
| Donated Leave Case | Lookup to Donated Leave Case | Blank for a leave pool, later |
| Donor Agency Account | Lookup to Account | When the donor works elsewhere |
| Donation Date, M | Date | |
| Leave Type Donated, Leave Type Received, M | Lookup to Leave Type | |
| Hours Donated, Hours Received, M | Decimal | |
| Conversion Rate, M | Decimal | When pay rates differ |
| Donor Balance Before, M | Decimal | |
| Donor Limit | Decimal | The most they may give this year |
| Limit Waiver Reason | Long text | |
| The approval, M | | |
| Processed Date, M | Date | |
| Leave Donation Status, R | New choice | Offered, Approved, Declined, Processed, Given Back |
| Hours Given Back | Decimal | |
| Give Back Choice | New choice | This Leave Year, Next Leave Year, Another Person |
| Given Back Date | Date | |

**Nobody can donate to their own supervisor** under the federal rule. The app checks that when the donation is made.

### Step Increase

**The employee's supervisor owns it,** then the official who reconsiders.

| Column | Type | Notes |
| --- | --- | --- |
| Employee, R, P | Lookup to Contact | |
| Position Assignment, R | Lookup to Position Assignment | |
| Pay Grade | Lookup to Pay Grade | |
| Current Step, Next Step | Whole number | Some increases skip a step |
| Waiting Period Start Date, Waiting Period End Date | Date | |
| Performance Rating | Lookup to Performance Rating | The one it rests on |
| Step Increase Status, R | New choice | Coming Up, Waiting For Decision, Delayed, Granted, Denied, Being Reconsidered, Closed |
| Step Increase Decision | New choice | Acceptable, Not Acceptable, Not Needed |
| Delay Or Waiver Reason | Long text | Why the decision waits, or isn't needed |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| What Must Improve | Long text | |
| Notice Date | Date | |
| Reconsideration Due Date | Date | |
| Reconsideration Requested Date | Date | |
| Reconsideration Reason | Long text | The employee's |
| Representative Person, P | Lookup to Contact | |
| Reconsidered By, P | Lookup to User | |
| Reconsideration Date | Date | |
| Reconsideration Result | New choice | Granted, Denied, Withdrawn |
| Reconsideration Explanation | Long text | |
| Effective Date | Date | Can be earlier than the decision |
| Next Review Date | Date | After a denial |
| Personnel Action | Lookup to Personnel Action | |

### Employee Award

**The person who nominates owns it,** then the HR specialist.

| Column | Type | Notes |
| --- | --- | --- |
| Employee Award Type, R | New choice | Cash, Time Off, Honorary, Extra Step |
| Employee Award Basis, R | New choice | Rating, Special Act, Suggestion, Productivity, Referral, Service |
| Employee Award Status, R | New choice | Nominated, Returned, Approved, Declined, Given |
| Nominated By Person, P | Lookup to Contact | |
| Nomination Date | Date | |
| Justification | Long text | |
| Accomplishment Start Date, Accomplishment End Date | Date | |
| Organization Unit | Lookup to Organization Unit | |
| Total Amount | Currency | Worked out |
| Total Hours | Decimal | Worked out |
| Funding Confirmation | Lookup to Core's Funding Confirmation | |
| The approval | | |
| Higher Approval Needed | Yes or no | |
| Higher Approval Date | Date | |
| Given Date | Date | |

### Award Recipient

| Column | Type | Notes |
| --- | --- | --- |
| Employee Award, R | Lookup to Employee Award | |
| Person, R, P | Lookup to Contact | |
| Performance Rating | Lookup to Performance Rating | When the award rests on one |
| Award Amount | Currency | |
| Time Off Hours | Decimal | |
| Time Off Use By Date | Date | |
| Personnel Action | Lookup to Personnel Action | |
| Notified Date | Date | |
| Paid Date | Date | |

### Incentive

**The supervisor who asks owns it,** then the HR specialist.

| Column | Type | Notes |
| --- | --- | --- |
| Incentive Type, R | New choice | Recruitment, Relocation, Retention |
| Incentive Status, R | New choice | Requested, Declined, Approved, In Service, Completed, Ended Early, Settled |
| Employee, P | Lookup to Contact | Blank when it covers a group |
| Group Covered | Long text | |
| Position | Lookup to Position | |
| Organization Unit | Lookup to Organization Unit | |
| Justification, R | Long text | Why the job is hard to fill, or the person likely to leave |
| Base Salary | Currency | On the day it was approved |
| Incentive Percent | Decimal | |
| Incentive Amount | Currency | |
| Amount Limit | Currency | Worked out |
| Critical Need | Yes or no | Allows a higher limit |
| Incentive Payment Method | New choice | At The Start, In Installments, At The End, Every Payday |
| Payment Schedule | Long text | |
| Performance Rating | Lookup to Performance Rating | |
| Funding Confirmation | Lookup to Core's Funding Confirmation | |
| The approval | | |
| Service Agreement | Lookup to Service Agreement | Some retention pay needs none |
| Start Date, End Date | Date | |
| Last Reviewed Date, Next Review Date | Date | |
| Amount Paid | Currency | |
| End Reason Explanation | Long text | |
| Personnel Action | Lookup to Personnel Action | |

### Probationary Period

**The employee's supervisor owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Employee, R, P | Lookup to Contact | |
| Position Assignment, R | Lookup to Position Assignment | |
| Probation Type, R | New choice | New Hire, New Supervisor, After A Promotion, Returning Employee |
| Probation Status, R | New choice | Under Way, Decision Due, Passed, Ended, Moved Back |
| Start Date, R | Date | |
| Planned End Date, R | Date | |
| Days Credited | Whole number | Time in a closely related job |
| Days Added | Whole number | For leave that doesn't count |
| Extension Reason | Long text | |
| Current End Date, R | Date | Worked out |
| Supervisor View | Long text | How the employee is doing, written before the meeting |
| Supervisor View Date | Date | |
| Meeting Due Date, Meeting Date | Date | |
| Meeting Held By Person, P | Lookup to Contact | The official the agency names, who often isn't the supervisor |
| Meeting Notes | Long text | |
| Decision Due Date | Date | |
| Performance Rating | Lookup to Performance Rating | |
| Probation Decision | New choice | Keep, End Employment, Move Back |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Decision Reason | Long text | |
| Certified Date | Date | When the agency certified that keeping them serves the public |
| Notice Date | Date | |
| Former Position | Lookup to Position | The job they can go back to |
| Personnel Action | Lookup to Personnel Action | |

### Telework Agreement

**The employee's supervisor owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P, M | Lookup to Contact | |
| Position Assignment | Lookup to Position Assignment | |
| Telework Status, R | New choice | Requested, Approved, Active, Denied, Ended |
| Job Allows Telework | Yes or no | |
| Not Eligible Reason | Long text | |
| Telework Type, M | Choice | Its Full Time Remote value covers remote work |
| Requested Date, M | Date | |
| Start Date, End Date, M | Date | |
| Schedule Description, M | Long text | |
| Telework Address, P, M | Text | |
| Official Worksite | Lookup to Location | It sets local pay |
| Training Completed Date | Date | |
| Safety Checklist Completed, M | Yes or no | |
| Equipment Needs, M | Long text | |
| Emergency Duties | Long text | |
| Supervisor Person, P, M | Lookup to Contact | |
| The approval, M | | |
| Employee Signed Date, Supervisor Signed Date | Date | |
| Last Reviewed Date, Next Review Date | Date | |
| Telework End Reason | New choice | Employee Asked, Work Changed, Terms Not Met, Left The Job, Other |
| End Explanation | Long text | |

**It never says when telework is an accommodation.** The coordinator's record does.

### Service Milestone

**The HR office owns it.** Its probation types go.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P, M | Lookup to Contact | |
| Milestone Type, R, M | Choice | *Changed January 1, 2027:* loses Retirement Eligibility, so there's [no list of who could retire](workforce-planning-columns.md#decisions) |
| Milestone Date, R, M | Date | |
| Milestone Status, M | Core's Milestone Status | |
| Years Of Service, M | Whole number | |
| Notification Date, M | Date | |
| Recognition Provided, M | Yes or no | |
| Description, M | Long text | |

## Learning

### Training Requirement

Qualification Requirement today. **The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Requirement Code, M | Text | |
| Training Requirement Type, R, M | Choice | |
| Credential Type | Lookup to Core's Credential Type | The credential it leads to, when it's for one |
| Description, M | Long text | |
| Enforcement Level, M | Core's Obligation Level | |
| Legal Authority, M | Lookup to Legal Authority | |
| Compliance Framework, M | Lookup to Compliance Framework | |
| Organization Unit, M | Lookup to Organization Unit | The office that keeps it |
| Effective Start Date, Effective End Date, M | Date | |
| Days For New People | Whole number | |
| Days For Everyone Else, M | Whole number | Grace Period today |
| Repeats Every Months | Whole number | Replaces Validation Frequency, which can't say "every five years" |
| Earlier Training Counts Months | Whole number | How old a past completion can be |
| Duty Time Hours | Decimal | |
| Can Be Waived | Yes or no | |

### Training Requirement Item

Qualification Requirement Item today. **The agency owns it.** It also takes over what a credential needs.

| Column | Type | Notes |
| --- | --- | --- |
| Training Requirement, R, M | Lookup to Training Requirement | |
| Requirement Item Type, R, M | Choice | Loses Clearance and Certificate. Gains Hours. |
| Is Required, M | Yes or no | |
| Alternative Group, M | Text | Items in one group are alternatives |
| Training Course, M | Lookup to Training Course | |
| Learning Path, M | Lookup to Learning Path | |
| Credential Type, M | Lookup to Core's Credential Type | |
| Competency, M | Lookup to Core's Competency | |
| Minimum Proficiency Level, M | Whole number | |
| Minimum Score, M | Whole number | |
| Required Hours | Decimal | |
| Hours Subject | Text | Such as "use of force" |
| Minimum Experience Months | Whole number | |
| Requirement Notes, M | Long text | |

### Training Assignment

**The person's supervisor owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Training Requirement | Lookup to Training Requirement | One of these two is filled in |
| Training Course | Lookup to Training Course | |
| Assignment Reason | Text | Such as "new supervisor" |
| Assigned By, P | Lookup to User | Blank when a flow did it |
| Assigned Date, R | Date | |
| Due Date, R | Date | |
| Training Assignment Status, R | New choice | Assigned, Completed, Paused, Exempt, Removed |
| Completed Date | Date | |
| Training Completion | Lookup to Training Completion | |
| Status Reason | Long text | Why it's paused, exempt or removed |
| Paused Until Date | Date | |
| Status Decided By, P | Lookup to User | |
| Next Due Date | Date | When it repeats |

### Training Request

**The employee owns it, then whoever has to act next.**

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Training Request Status, R | New choice | With The Supervisor, With The Training Office, Waiting For The Agreement, Approved, Enrolled, Completed, Denied, Canceled |
| Training Course | Lookup to Training Course | Blank for an outside course |
| Course Title, R | Text | |
| Provider Account | Lookup to Account | |
| Provider Name | Text | When it isn't an account |
| Training Session | Lookup to Training Session | |
| Start Date, End Date | Date | |
| Training Hours | Decimal | A service promise is based on them |
| Delivery Method | Choice | Learning's Training Delivery Method |
| Purpose, R | Long text | |
| Is Conference | Yes or no | |
| Leads To Promotion | Yes or no | Federal rules then ask for competition |
| Tuition Amount, Materials Amount, Travel Amount, Other Amount | Currency | |
| Total Amount | Currency | Worked out |
| Funding Source | Lookup to Core's Funding Source | |
| Submitted Date | Date | |
| Supervisor Decision | Core's Item Decision Status | |
| Supervisor Decided By, P | Lookup to User | |
| Supervisor Decision Date | Date | |
| The approval | | The training office's |
| Denial Reason | Long text | The employee reads it |
| Needs Service Agreement | Yes or no | |
| Service Agreement | Lookup to Service Agreement | |

### Training Enrollment

**The training office owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P, M | Lookup to Contact | |
| Training Session, R, M | Lookup to Training Session | |
| Training Request | Lookup to Training Request | |
| Enrollment Status, R, M | Core's Registration Status | |
| Enrollment Date, M | Date | |
| Enrolled By, P, M | Lookup to User | |
| Waitlist Date, M | Date | |
| Waitlist Position, M | Whole number | |
| Confirmed Date, M | Date | |
| Withdrawal Date, M | Date | Drop Date joins it |
| Withdrawal Reason, M | Long text | Drop Reason joins it |
| Classroom Needs, M | Long text | Accommodation Notes today. What to set up, never why. |
| Prerequisite Waived By, P | Lookup to User | |
| Prerequisite Waiver Reason | Long text | |
| Refund Amount | Currency | |
| Refund Date | Date | |

### Training Completion

**The training office owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P, M | Lookup to Contact | |
| Training Course, M | Lookup to Training Course | |
| Course Title | Text | For outside training, or as it was then |
| External Provider, M | Text | |
| Training Assignment | Lookup to Training Assignment | |
| Training Request | Lookup to Training Request | |
| Training Enrollment, M | Lookup to Training Enrollment | |
| Completion Method, M | Choice | |
| Start Date | Date | |
| Completion Date, R, M | Date | |
| Training Hours, M | Decimal | Duration (Hours) today |
| Education Hours Earned, M | Decimal | Continuing Education Units Earned today |
| Score, M | Decimal | |
| Pass Or Fail, M | Core's Pass Fail Status | Replaces three columns that say the same thing |
| Actual Cost | Currency | Zero when it was free |
| Is Self Reported | Yes or no | |
| Reported Date | Date | When it was sent outside the agency |
| Supporting Document, M | Lookup to Document | |
| Verified By, P, M | Lookup to User | |
| Verification Date, M | Date | |
| Employee Rating | Whole number | One to five |
| Employee Comments | Long text | |
| Used On The Job | Yes or no | The supervisor's answer, 90 days later |
| Supervisor Answered Date | Date | |

*Added January 1, 2027,* from [one agency's training rules](what-agencies-are-buying.md#qualification-programs):

| Column | Type | Notes |
| --- | --- | --- |
| Learning Path Course | Lookup to Learning Path Course | The activity that was finished, when it isn't a course |
| Credit Reason | Long text | Why earlier experience counts. Required when the method is Prior Learning Assessment. |

### Training Session

**The training office owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Training Course, R, M | Lookup to Training Course | |
| Session Code, M | Text | |
| Session Status, R, M | Core's Scheduled Event Status | |
| Start Date Time, End Date Time, M | Date and time | Four columns today |
| Schedule Pattern, M | Text | |
| Delivery Method, M | Choice | |
| Location, M | Lookup to Location | |
| Room Number, M | Text | |
| Virtual Meeting URL, M | Text | |
| Registration Open Date, Registration Close Date, M | Date | |
| Minimum Enrollment, Maximum Enrollment, M | Whole number | |
| Waitlist Capacity, M | Whole number | |
| Enrollment Fee, M | Currency | |
| Session Materials, M | Lookup to Document | |
| Cancellation Reason, M | Long text | |

### Training Session Instructor

| Column | Type | Notes |
| --- | --- | --- |
| Training Session, R | Lookup to Training Session | |
| Training Instructor, R | Lookup to Training Instructor | |
| Is Lead | Yes or no | |

### Training Session Attendance

| Column | Type | Notes |
| --- | --- | --- |
| Training Enrollment, R, M | Lookup to Training Enrollment | |
| Attendance Date, R, M | Date | |
| Attendance Status, R, M | Core's Attendance Status | |
| Attendance Method, M | Core's Participation Mode | |
| Check In Date Time, Check Out Date Time, M | Date and time | |
| Minutes Attended, M | Whole number | |
| Excuse Reason, M | Long text | |
| Recorded By, P, M | Lookup to User | |

### Training Instructor

**The training office owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P, M | Lookup to Contact | |
| Instructor Type, M | Choice | |
| Instructor Status, M | Core's Duty Status | |
| Organization Unit, M | Lookup to Organization Unit | |
| Subject Matter Expertise, M | Long text | |
| Biography, M | Long text | What students see |
| Hourly Rate, M | Currency | |
| Effective Start Date, Effective End Date, M | Date | |

An instructor's own certificate becomes a Credential Assignment in Core.

### Training Course

**The course's owner owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Course Code, M | Text | |
| Description, M | Long text | |
| Course Category, M | Choice | |
| Course Level, M | Core's Content Level | |
| Delivery Method, M | Choice | |
| Subject Area, M | Text | |
| Provider Account | Lookup to Account | Blank when it's ours |
| Organization Unit, M | Lookup to Organization Unit | |
| Duration Hours, M | Decimal | |
| Education Hours, M | Decimal | Continuing Education Units today |
| Maximum Enrollment, M | Whole number | |
| Standard Cost, M | Currency | |
| Course Syllabus, Course Materials, M | Lookup to Document | |
| Website URL, M | Text | |
| Version, M | Text | |
| Publication Status, R, M | Core's Publication Status | |
| Effective Start Date, Effective End Date, M | Date | |

### Training Course Requirement

What someone needs before they take a course.

| Column | Type | Notes |
| --- | --- | --- |
| Training Course, R, M | Lookup to Training Course | |
| Requirement Timing, R | New choice | Before The Course, At The Same Time |
| Required Course, M | Lookup to Training Course | |
| Required Path, M | Lookup to Learning Path | |
| Credential Type, M | Lookup to Core's Credential Type | |
| Competency, M | Lookup to Core's Competency | |
| Minimum Score, M | Whole number | |
| Can Be Waived, M | Yes or no | |
| Requirement Notes, M | Long text | |

### Training Objective

| Column | Type | Notes |
| --- | --- | --- |
| Training Course, R, M | Lookup to Training Course | |
| Objective Code, M | Text | |
| Description, M | Long text | |
| Competency, M | Lookup to Core's Competency | |
| Assessment Method, M | Long text | |

### Learning Path

**The path's owner owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Path Code, M | Text | |
| Path Type, M | Choice | |
| Description, M | Long text | |
| Organization Unit, M | Lookup to Organization Unit | |
| Total Hours, M | Decimal | Worked out |
| Publication Status, R, M | Core's Publication Status | |
| Effective Start Date, Effective End Date, M | Date | |

### Learning Path Course

| Column | Type | Notes |
| --- | --- | --- |
| Learning Path, R, M | Lookup to Learning Path | |
| Training Course, M | Lookup to Training Course | |
| Other Activity | Text | Such as a detail or mentoring |
| Sort Order, M | Whole number | |
| Is Required, M | Yes or no | |
| Course Notes, M | Long text | |

### Certificate Renewal

**The training office owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Credential Assignment, R, M | Lookup to Core's Credential Assignment | |
| Renewal Status, R, M | Core's Renewal Status | |
| Renewal Method, M | Choice | |
| Renewal Date, M | Date | |
| Education Hours Submitted, Education Hours Accepted, M | Decimal | |
| Renewal Fee, M | Currency | |
| Payment Date, M | Date | |
| The approval, M | | |
| Prior Expiration Date, New Expiration Date, M | Date | |
| Supporting Document, M | Lookup to Document | |

## Links these modules add

These are lookups, on top of the columns counted above. They're hidden from people who don't work the case.

| Table | Gains a lookup to |
| --- | --- |
| Medical Documentation | Employee Accommodation and Donated Leave Case, from Personnel |
| Workforce Audience | Training Requirement and Learning Path, from Learning |
| Decision Appeal, in Core | Adverse Action, from the foundation. Step Increase, from Personnel. |
| Personnel Action | Adverse Action, from the foundation. Employee Accommodation, from Personnel. |
| Adverse Action | Corrective Action Decision, from Misconduct, as today |
| Adverse Action Ground | Misconduct Allegation, from Misconduct, as today |

**Result Reason on Decision Appeal** also moves from Misconduct to the foundation, because performance appeals need it too.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **Step increases:** a decision can be [delayed](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol1/xml/CFR-2025-title5-vol1-sec531-409.xml), or waived when leave or long training left nothing to judge | Yes. Added by this test. |
| A denied employee has [15 days to ask again](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol1/xml/CFR-2025-title5-vol1-sec531-410.xml), with a representative | Yes |
| **Incentives:** the agreement says [how much, when it's paid and when service starts](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol1/xml/CFR-2025-title5-vol1-sec575-110.xml) | Yes. The delayed start was missing. |
| What's repaid depends on [who ended it and why](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol1/xml/CFR-2025-title5-vol1-sec575-111.xml) | Yes. A person works out the amount. |
| **Training:** service of [at least three times the training's length](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol1/xml/CFR-2025-title5-vol1-sec410-309.xml) | Yes, with Training Hours |
| Washington's [new supervisors](https://app.leg.wa.gov/WAC/default.aspx?cite=357-34&full=true) train within six months, and recent training counts | Yes. Added by this test. |
| **Probation:** Washington's [can be extended, and time in a related job can count](https://app.leg.wa.gov/WAC/default.aspx?cite=357-19&full=true) | Yes. Added by this test. |
| **Donated leave:** unused hours go back, and [the donor picks how](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol1/xml/CFR-2025-title5-vol1-sec630-911.xml) | Yes. The choice was missing. |
| Washington's [shared leave](https://app.leg.wa.gov/WAC/default.aspx?cite=357-31&full=true) covers more than medical needs, and has a lifetime limit | Yes. Added by this test. |
| **Accommodations:** Washington's [reasons](https://app.leg.wa.gov/WAC/default.aspx?cite=357-26&full=true) include safety, such as for someone facing domestic violence | Yes. Added by this test. |
| Pregnancy rules can [set a main duty aside for a time](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol4/xml/CFR-2025-title29-vol4-sec1636-3.xml) | Yes. Added by this test. |
| Medical papers stay in [separate, confidential files](https://www.govinfo.gov/content/pkg/CFR-2025-title29-vol4/xml/CFR-2025-title29-vol4-sec1630-14.xml) | Yes |
| **Discipline:** the federal notice period lets the employee [keep working, change duties or go on leave](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol2/xml/CFR-2025-title5-vol2-sec752-404.xml) | Yes. Added by this test. |
| Washington can [cut base salary, or pay someone instead of giving notice](https://app.leg.wa.gov/WAC/default.aspx?cite=357-40&full=true) | Yes. Added by this test. |

**Washington's pregnancy rules change on January 1, 2027.** I read the ones in force today.

## Where this differs from the designs

| Change | Why |
| --- | --- |
| Rating Scale is a table | A program can rate each element on one scale and the year on another. Text would let two spellings make two scales. |
| Certificate Requirement folds into Training Requirement and its items | The [table review](remaining-domains.md#the-tables-already-built) asked for a look at merging it with Training Course Requirement. It's a better match here, because a credential also needs alternatives and hours. A course's own requirements stay with the course. |
| Personnel Action Type gets a second new effect | A flow has to know which assignment to end |
| Medical papers are a file on their own table | Core's Document can be read by more people |
| Accommodations have a fourth basis, Safety | Washington's rules |
| Rating Scale, Rating Level and Bargaining Unit belong to the agency | They're lists. The [ownership page](ownership.md#every-table-that-the-agency-should-own) now names them. |

**What goes away:**

- **Employee Accommodation** loses its two medical columns, Security Classification, Privacy Consent, Supporting Document and Notes.
- **Leave Donation** loses Recipient, since the case names them. It also loses the balances after, Processing Status, Justification and Notes.
- **Telework Agreement** loses Agreement Date, Agreement Signed, Frequency, Internet Speed Available, Business Justification, Primary Telework Location and Notes.
- **Service Milestone** loses Notification Sent, Recorded By and Recorded Date.
- **Learning** loses columns that repeat a status or belong to a school, such as Is Cancelled, Academic Term, Grade, Class counts that people typed, and Bloom's Taxonomy Level.

## Library changes

**These are written and published,** in the library's format 0.56.0. The [design's list](personnel-and-learning.md#library-changes) still stands. The columns add these:

| Domain | Change |
| --- | --- |
| Personnel | A step increase's delay or waiver, with the reason |
| Personnel | Safety as a basis for an accommodation, and a main duty set aside for a time |
| Personnel | More reasons for donated leave, a lifetime limit, and the donor's choice for unused hours |
| Personnel | Probation's extension, days added and return to an old job |
| Learning | How old a past completion can be |
| Misconduct | The employee's work during the notice, pay instead of notice, and a cut in salary |

## Decisions

Every decision is approved.

1. **Add the foundation's 13 tables,** counting the four that move from Misconduct, with the changes to built tables. *Approved.*
2. **Add Rating Scale** as its own table. *Approved.*
3. **Add Ends Temporary Assignment** to the action type's effects. *Approved.*
4. **Rebuild Personnel's first round as these ten tables.** *Approved.*
5. **Keep an accommodation's basis and a donated leave reason with the office that handles them.** *Approved: hide those columns from everyone else.*
6. **Rebuild Learning's first round as these 16 tables,** and fold Certificate Requirement into Training Requirement. *Approved.*
7. **Keep Debt Number as text** on a service agreement. *Approved. It keeps Fees and Debts optional.*
8. **Add the 39 new choices.** Each goes in the layer that holds its table. *Approved.*
9. **Add four columns to Probationary Period:** Supervisor View and Meeting Notes (Long text), Supervisor View Date (Date) and Meeting Held By Person (Lookup to Contact). *Approved. Writing probation in the library showed the gap. [The rule](https://www.law.cornell.edu/cfr/text/5/11.5) has an official the agency names hold the meeting, and that often isn't the supervisor. The official needs the supervisor's view first, and the record had nowhere for it.*

## What hasn't been checked

- **Hiding single columns.** Dataverse can do it, but we haven't tried it here. If it doesn't work well, those columns move to a table of their own. The test environment is a good place to try.
- **The probation rule's latest change.** I read the regulation again on December 31, 2026, as amended in August 2026, and the columns match it. I didn't read the order behind it. The rule doesn't cover a new supervisor's probation.
- **State rules beyond Washington's.** The donated leave limits, probation lengths and penalties are different elsewhere.
- **No procurement for Personnel.** The library tested Learning against a county and a university system.
- **How an employee asks without a license.** That's [designed separately](staff-without-a-license.md).
- **Forms, views, roles and flows.** Those come with the build.
