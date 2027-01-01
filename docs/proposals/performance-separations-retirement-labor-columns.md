# Columns: Performance, Separations, Retirement and Labor Relations

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Performance design](performance.md) · [Separations and Retirement design](separations-and-retirement.md) · [Labor Relations design](labor-relations.md) · [Foundation, Personnel and Learning columns](personnel-and-learning-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved every decision on December 31, 2026.** That includes [what writing the library's Labor relations domain adds](#what-writing-labor-relations-adds), which comes on top of the counts below. Nothing here is built. It covers the second half of step 7 in the build order: the first rounds of four new modules. That's 29 tables and 389 columns. All four sit on the [Workforce foundation](personnel-and-learning-columns.md#the-workforce-foundation), which comes first.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved designs hold.** Every table is one the designs named, and [what differs](#where-this-differs-from-the-designs) is small.
- **A supervisor's rating isn't final until it's issued.** Then a flow copies it to the foundation, where other modules can see the level and nothing else.
- **A survivor's details stay on their claim.** Most survivors will never deal with the agency again, so they don't need to become contacts.
- **The exit survey says as little as it can about who wrote it.** It has the month and a range of years, not dates.
- **Retirement works for any retirement system.** The federal one is a row in a list.
- **A union contract's deadlines are data.** I tried Connecticut's contract on the tables, and it added six columns.
- **Who can see a grievance is still undecided.** That's [your call from the design](labor-relations.md#decisions), and nothing here depends on it.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. None of these tables exists today.

A user or team owns every table here, except the ones marked as the agency's. A part has the same owner as its parent.

## Performance

### Appraisal Program

**The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Description | Long text | |
| Year Rating Scale, R | Lookup to Rating Scale | For the final rating |
| Element Rating Scale | Lookup to Rating Scale | Blank when it's the same |
| Rating Rule | Long text | How the elements lead to the final rating |
| Minimum Days | Whole number | How long someone works under a plan before they're rated |
| Days To Issue Plan | Whole number | |
| Days To Ask For Change | Whole number | |
| Reviews Each Period | Whole number | |
| Lowest Rating Needs Approval | Yes or no | A higher official must agree |
| Legal Authority | Lookup to Legal Authority | |
| Effective Start Date, Effective End Date | Date | |

### Appraisal Cycle

**The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Appraisal Program, R | Lookup to Appraisal Program | |
| Parent Cycle | Lookup to Appraisal Cycle | When one office has its own dates |
| Organization Unit | Lookup to Organization Unit | That office |
| Period Start Date, Period End Date, R | Date | |
| Plan Due Date | Date | |
| Review Due Date | Date | |
| Accomplishments Due Date | Date | |
| Rating Due Date | Date | |
| Unit Review Due Date | Date | |
| Appraisal Cycle Status, R | New choice | Planned, Open, Closed |

### Appraisal

**The supervisor owns it,** then the reviewing official while it's under review.

| Column | Type | Notes |
| --- | --- | --- |
| Employee, R, P | Lookup to Contact | |
| Position Assignment, R | Lookup to Position Assignment | Someone with two jobs has two appraisals |
| Appraisal Type, R | The foundation's Performance Rating Type | Annual, Probationary, Other |
| Appraisal Program, R | Lookup to Appraisal Program | |
| Appraisal Cycle | Lookup to Appraisal Cycle | Blank when the dates are the employee's own |
| Appraisal Status, R | New choice | Planning, In Progress, Extended, In Review, Issued, Closed |
| Period Start Date, Period End Date, R | Date | |
| Supervisor Person, R, P | Lookup to Contact | |
| Reviewing Official Person, P | Lookup to Contact | |
| Plan Issued Date | Date | |
| Plan Acknowledged Date | Date | |
| Earliest Rating Date | Date | Worked out from Minimum Days |
| Accomplishments | Long text | The employee's own words |
| Accomplishments Date | Date | |
| Extended Until Date | Date | When a rating can't be given yet |
| Extension Reason | Long text | |
| Proposed Rating Level | Lookup to Rating Level | The supervisor's |
| Final Rating Level | Lookup to Rating Level | |
| Rating Reason | Long text | |
| Supervisor Signed Date | Date | |
| Sent Back Reason | Long text | |
| The approval | | The reviewing official's |
| Issued Date | Date | |
| Employee Acknowledged Date | Date | |
| Employee Comments | Long text | |
| Not Rated Reason | Long text | |
| Performance Rating | Lookup to Performance Rating | Made by a flow when it's issued |

### Performance Element

| Column | Type | Notes |
| --- | --- | --- |
| Appraisal, R | Lookup to Appraisal | |
| Element Number | Whole number | |
| Element Type, R | New choice | Critical, Noncritical, Additional |
| Counts Toward Rating, R | Yes or no | Federal additional elements don't |
| Performance Standard, R | Long text | |
| Strategic Goal | Lookup to Core's Strategic Goal | |
| Element Weight | Decimal | For programs that use weights |
| Effective Start Date, Effective End Date | Date | A change during the year ends one and starts another |
| Replaces Element | Lookup to Performance Element | |

### Element Rating

**The person who gives it owns it.** It's locked once given.

| Column | Type | Notes |
| --- | --- | --- |
| Performance Element, R | Lookup to Performance Element | |
| Rating Stage, R | New choice | During The Year, Before A Change, Final |
| Rating Level, R | Lookup to Rating Level | |
| Rated By Person, R, P | Lookup to Contact | |
| Rated Date, R | Date | |
| Rating Reason | Long text | |

### Progress Review

| Column | Type | Notes |
| --- | --- | --- |
| Appraisal, R | Lookup to Appraisal | |
| Due Date | Date | |
| Reviewed Date | Date | |
| Held By Person, P | Lookup to Contact | |
| Review Summary | Long text | |
| Employee Comments | Long text | |
| Employee Acknowledged Date | Date | |

### Performance Note

**The person who writes it owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Appraisal, R | Lookup to Appraisal | |
| Performance Element | Lookup to Performance Element | |
| Performance Note Type, R | New choice | Accomplishment, Feedback, Shortfall, Input From Others |
| Event Date | Date | |
| Note Text, R | Long text | |
| Written By Person, P | Lookup to Contact | |
| Employee Saw Date | Date | |
| Employee Answer | Long text | |
| Employee Answer Date | Date | |

## Separations

### Separation

**The separations specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Employee, R, P | Lookup to Contact | |
| Position Assignment, R | Lookup to Position Assignment | |
| Organization Unit | Lookup to Organization Unit | |
| Separation Type, R | New choice | Resignation, Transfer, Retirement, End Of Appointment, Probation Ended, Removal, Layoff, Disability, Job Abandoned, Death |
| Separation Status, R | New choice | Notice Given, Being Cleared, Separated, Settled, Withdrawn |
| Notice Date | Date | |
| Last Worked Date | Date | |
| Effective Date, R | Date | |
| Reason In Their Words | Long text | Kept as written |
| Supervisor Person, P | Lookup to Contact | |
| Forwarding Address, P | Long text | |
| Forwarding Email, P | Text | |
| Moving To Account | Lookup to Account | The next agency, for a transfer |
| Withdrawal Requested Date | Date | |
| Withdrawal Result | Core's Item Decision Status | |
| Withdrawal Refused Reason | Long text | A federal agency must give a valid one |
| Access End Date Time | Date and time | |
| Access Ended Date Time | Date and time | |
| Final Salary Amount | Currency | |
| Leave Payout Hours | Decimal | |
| Leave Payout Amount | Currency | |
| Amount Owed | Currency | What the employee owes |
| Final Pay Due Date | Date | |
| Final Pay Date | Date | |
| Papers Given Date | Date | |
| Coverage Notice Due Date | Date | About keeping health coverage |
| Coverage Notice Date | Date | |
| Records Certified Date | Date | When they certified they took no agency records |
| Survey Offered Date | Date | Never whether they answered |
| Personnel Folder Sent Date | Date | |
| Personnel Folder Sent To | Text | |
| Can Be Rehired | Yes or no | |
| Personnel Action | Lookup to Personnel Action | |

### Clearance Item

**Whoever takes the item back owns it.** A team does until someone's named.

| Column | Type | Notes |
| --- | --- | --- |
| Separation, R | Lookup to Separation | |
| Clearance Item Type, R | New choice | Return Something, End Access, Settle Money, Sign Something |
| Item Held | Lookup to Core's Item Held | |
| Instructions | Long text | |
| Organization Unit | Lookup to Organization Unit | |
| Due Date | Date | |
| Clearance Item Status, R | New choice | Open, Cleared, Missing, Not Needed |
| Cleared By, P | Lookup to User | |
| Cleared Date | Date | |
| Clearance Notes | Long text | |

### Handover Item

**The supervisor owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Separation, R | Lookup to Separation | |
| Work Description, R | Long text | |
| Next Deadline Date | Date | |
| Successor Person, P | Lookup to Contact | |
| File Location | Long text | |
| Key Contacts | Long text | |
| Completion Status, R | Core's Item Completion Status | |
| Completed Date | Date | |

### Exit Survey

**The separations office's team owns every one.** It has no link to a separation or a person.

| Column | Type | Notes |
| --- | --- | --- |
| Organization Unit | Lookup to Organization Unit | A large office, never a small team |
| Separation Type | The new choice on Separation | |
| Length Of Service Range | New choice | Under 1 Year, 1 To 5 Years, 6 To 10 Years, 11 To 20 Years, Over 20 Years |
| Survey Month | Text | Such as "2027-03" |
| Main Leaving Reason | New choice | Pay, Benefits, Career Growth, The Work, Supervisor, Workload, Schedule Or Location, Personal, Retirement, Other |
| Other Reasons | Long text | |
| Going To | New choice | Another Government Job, Private Company, Nonprofit, School, Not Working, Rather Not Say |
| What Would Have Helped | Long text | |
| Would Come Back | New choice | Yes, Maybe, No |
| Would Recommend Us | The same choice | |

### Survivor Pay Claim

**The separations specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Separation, R | Lookup to Separation | |
| Claimant Name, R, P | Text | As typed |
| Claimant Phone, Claimant Email, P | Text | |
| Claimant Address, P | Long text | |
| Claimant Person, P | Lookup to Contact | Only if they need one |
| Claim Basis, R | New choice | Named By The Employee, Spouse, Child, Parent, Estate, Other By Law |
| Designation Checked Date | Date | When staff looked for the employee's own choice |
| Claim Received Date | Date | |
| Death Certificate Date | Date | When it arrived |
| Proof Missing | Long text | |
| Missing Proof Letter Date | Date | |
| Share Percent | Decimal | |
| Amount Approved | Currency | |
| The approval | | |
| Is Disputed | Yes or no | |
| Sent For Decision Date | Date | A disputed federal claim goes outside the agency |
| Survivor Pay Claim Status, R | New choice | Expected, Received, Waiting For Proof, Approved, Paid, Denied |
| Paid Date | Date | |

## Retirement

### Retirement Plan

**The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Retirement System Account, R | Lookup to Account | |
| Plan Code | Text | |
| Description | Long text | |
| Days To Send Application | Whole number | |
| Days To Answer Requests | Whole number | CalPERS allows 30 for one kind |
| Day Count Type | Core's Day Count Type | |
| Pay Average Years | Whole number | How many of the highest years count |
| Sick Leave Counts | Yes or no | |
| Legal Authority | Lookup to Legal Authority | |
| Is Active, R | Yes or no | |

### Retirement Case

**The retirement counselor owns it,** then payroll while it's there.

| Column | Type | Notes |
| --- | --- | --- |
| Employee, R, P | Lookup to Contact | |
| Retirement Plan, R | Lookup to Retirement Plan | |
| Retirement Type, R | New choice | Regular, Early, Disability, Deferred, Other |
| Retirement Case Status, R | New choice | Counseling, Applying, HR Review, In Payroll, At The Retirement System, More Information Needed, Paid, Withdrawn |
| Planned Retirement Date | Date | |
| Counselor Person, P | Lookup to Contact | Employees ask later who advised them |
| First Contact Date | Date | |
| Application Signed Date | Date | The clock starts here |
| Send By Date | Date | Worked out from the plan |
| Sent Back Date | Date | To the employee |
| Sent Back Reason | Long text | |
| Service Certified Date | Date | |
| Service Approved Date | Date | When the employee agreed |
| Certified By, P | Lookup to User | |
| Certified Date | Date | |
| Second Review By, P | Lookup to User | Can't be the first |
| Second Review Date | Date | |
| Sent To Payroll Date | Date | |
| Sent To System Date | Date | |
| System Case Number | Text | |
| First Payment Date | Date | |
| Withdrawn Date | Date | |
| Closed Date | Date | |
| Separation Date | Date | From the personnel action |
| Personnel Action | Lookup to Personnel Action | |

### Retirement Estimate

**It's locked once it's sent.**

| Column | Type | Notes |
| --- | --- | --- |
| Retirement Case, R | Lookup to Retirement Case | |
| Retirement Date, R | Date | The date it's for |
| Eligibility Rule | Long text | |
| Is Eligible | Yes or no | |
| Service Years, Service Months, Service Days | Whole number | |
| Sick Leave Hours | Decimal | |
| Average Pay | Currency | |
| Monthly Benefit | Currency | Before any reduction |
| Monthly Benefit With Survivor | Currency | |
| Age Reduction Percent | Decimal | |
| Unpaid Deposit Effect | Long text | |
| Health Coverage Continues | Yes or no | |
| Life Insurance Continues | Yes or no | |
| Assumptions | Long text | |
| Prepared Date | Date | |
| Sent Date | Date | |

### Service Period

| Column | Type | Notes |
| --- | --- | --- |
| Retirement Case, R | Lookup to Retirement Case | |
| Service Type, R | New choice, Service Period Type | This Agency, Another Agency, Military, Leave Without Pay, Other |
| Employer Name | Text | |
| Start Date, End Date, R | Date | |
| Work Share Percent | Decimal | For part-time work |
| Service Counts, R | New choice | Counts, Counts If A Deposit Is Paid, Doesn't Count, Not Checked |
| Reason | Long text | |
| Evidence Description | Text | Such as "DD 214" |
| Confirmed By, P | Lookup to User | |
| Confirmed Date | Date | |

### Service Deposit

| Column | Type | Notes |
| --- | --- | --- |
| Service Period, R | Lookup to Service Period | |
| Requested Date | Date | |
| Earnings During Service | Currency | |
| Deposit Percent | Decimal | |
| Interest Start Date | Date | |
| Interest Amount | Currency | |
| Deposit Amount | Currency | |
| Quote Good Until Date | Date | Interest keeps growing |
| Deposit Payment Method | New choice | One Payment, From Pay, Transfer From Another Account |
| Amount Each Payday | Currency | |
| Amount Paid | Currency | |
| Pay By Date | Date | A federal military deposit is due before they leave |
| Paid In Full Date | Date | |
| Service Deposit Status, R | New choice | Asked, Quoted, Being Paid, Paid, Dropped |

### Retirement Election

| Column | Type | Notes |
| --- | --- | --- |
| Retirement Case, R | Lookup to Retirement Case | |
| Retirement Election Type, R | New choice | Survivor Benefit, Health Coverage, Life Insurance, Payment Option, Tax Withholding, Other |
| Choice Made | Text | |
| Survivor Name, P | Text | As typed |
| Survivor Percent | Decimal | |
| Consent Needed | Yes or no | From the spouse |
| Consent Signed Date | Date | |
| Consent Notarized | Yes or no | |
| Consent Waived Reason | Long text | Such as a spouse who can't be found |
| Election Date | Date | |
| Change By Date | Date | |

### Retirement Document

| Column | Type | Notes |
| --- | --- | --- |
| Retirement Case, R | Lookup to Retirement Case | |
| Retirement Election | Lookup to Retirement Election | When one choice calls for it |
| Document | Lookup to Document | Never a medical one |
| Requested Date, Received Date | Date | |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Retirement Document Status, R | New choice | Needed, Received, Accepted, Sent Back, Not Needed |
| Problem Found | Long text | |

### Final Pay Record

**The payroll specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Retirement Case, R | Lookup to Retirement Case | |
| Payroll Office Account | Lookup to Account | When another agency's payroll sends one |
| Requested Date, Received Date | Date | |
| Pay Period Through Date | Date | |
| Total Contributions | Currency | |
| Final Salary Rate | Currency | |
| Final Payments Amount | Currency | |
| Payments That Count | Currency | The part that goes into the average |
| Leave Payout Amount | Currency | |
| Unused Sick Leave Hours | Decimal | |
| Pay Explanation | Long text | When earnings look unusual |
| Certified By, P | Lookup to User | |
| Certified Date | Date | |
| Sent Date | Date | |

### System Request

**The person who has to answer owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Retirement Case | Lookup to Retirement Case | Blank until it's matched |
| System Request Type, R | New choice | Missing Document, Question, Error, Service To Certify |
| Request Number | Text | |
| Received Date, R | Date | |
| Request Details, R | Long text | |
| Answer Due Date | Date | |
| Sent To Employee Date | Date | When only the employee has the answer |
| Error Cause | Long text | |
| Is Disputed | Yes or no | |
| Answer | Long text | |
| Answered Date | Date | |
| System Request Status, R | New choice | Open, With The Employee, Answered, Disputed, Closed |

## Labor Relations

### Agreement, in Core

| Table | New columns |
| --- | --- |
| Agreement | Bargaining Unit |

**The lookup comes from this module.** Agreement Type gains Collective Bargaining Agreement.

### Agreement Article

**The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Agreement, R | Lookup to Core's Agreement | |
| Article Number, R | Text | |
| Section Number | Text | A grievance names a specific one |
| Article Text | Long text | |
| Article Subject | Text | |
| Can Be Grieved, R | Yes or no | |
| Can Be Arbitrated, R | Yes or no | Connecticut leaves some matters out |

### Grievance Procedure

**The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Agreement | Lookup to Core's Agreement | Blank for employees with no union |
| Grievance Procedure Type, R | New choice | Regular, Expedited, No Union |
| Days To File, R | Whole number | |
| Day Count Type, R | Core's Day Count Type | |
| Holiday Calendar | Core's Holiday Calendar | |
| Clock Start, R | Core's Clock Start | |
| Who Pays The Arbitrator | Text | |
| Effective Start Date, Effective End Date | Date | |
| Legal Authority | Lookup to Legal Authority | |

### Procedure Step

**The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Grievance Procedure, R | Lookup to Grievance Procedure | |
| Step Order, R | Whole number | |
| Answered By Office, R | Text | Such as "agency head" |
| Is Arbitration, R | Yes or no | |
| Days To Move Here | Whole number | After the last answer |
| Days To Meet | Whole number | |
| Days To Answer | Whole number | From the meeting, or from filing when there's none |
| Day Count Type | Core's Day Count Type | Only when it differs from the procedure's |
| No Answer Result, R | New choice | Can Move Up, Counts As Denied, Counts As Granted, Nothing |
| Subjects That Start Here | Grievance's subject choice, several allowed | |
| Who Can Move It Here | New choice, several allowed | Union, Employee, Agency |

### Grievance

**The labor relations specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Grievance Number, R | Text | |
| Filing Side, R | New choice | Employee, Group, Union, Agency |
| Employee, P | Lookup to Contact | Blank for a union's or a group's |
| Group Description | Long text | |
| Bargaining Unit | Lookup to Bargaining Unit | |
| Grievance Procedure, R | Lookup to Grievance Procedure | |
| Organization Unit | Lookup to Organization Unit | |
| Labor Representative | Lookup to Labor Representative | |
| Employee Acts Alone | Yes or no | |
| Union Told Date | Date | Needed when the employee acts alone |
| Grievance Subject, R | New choice | Discipline, Removal, Pay, Hours Or Schedule, Leave, Assignment Or Transfer, Layoff, Safety, Evaluation, Discrimination, Union Rights, Other |
| What Happened, R | Long text | |
| Event Date | Date | |
| Learned Date | Date | When they found out |
| File By Date | Date | Worked out |
| Filed Date, R | Date | |
| Remedy Asked | Long text | |
| Amended Date | Date | |
| Grievance Status, R | New choice | Filed, Being Heard, Waiting To Move Up, In Arbitration, Settled, Decided, Withdrawn, Closed |
| Current Step | Lookup to Procedure Step | |
| Arbitrability Question | Long text | Whether it can go to arbitration at all |
| Grievance Result | New choice | Granted, Partly Granted, Denied, Settled, Withdrawn, Too Late |
| Settlement Terms | Long text | |
| Sets No Precedent | Yes or no | |
| Closed Date | Date | |

### Grievance Article

| Column | Type | Notes |
| --- | --- | --- |
| Grievance, R | Lookup to Grievance | |
| Agreement Article, R | Lookup to Agreement Article | |
| How It Was Broken | Long text | |

### Grievance Step

**The person who has to answer owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Grievance, R | Lookup to Grievance | |
| Procedure Step, R | Lookup to Procedure Step | |
| Filed Date, R | Date | |
| Meeting Due Date, Meeting Date | Date | |
| Answer Due Date | Date | |
| First Answer Due Date | Date | The date first set, copied and locked |
| Extension Agreed By | Text | Both sides have to agree |
| Answered By Person, P | Lookup to Contact | |
| Answer | Long text | |
| Answered Date | Date | |
| Step Result | New choice | Granted, Partly Granted, Denied, No Answer, Skipped |
| Move Up By Date | Date | Worked out |

### Arbitration

**The labor relations specialist owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Grievance, R | Lookup to Grievance | |
| Requesting Side | The choice on Procedure Step | Union, Employee or Agency |
| Requested Date, R | Date | |
| Arbitrator Person, P | Lookup to Contact | |
| Chosen Date | Date | |
| Question To Decide | Long text | |
| Hearing Start Date, Hearing End Date | Date | |
| Award Due Date | Date | |
| Award Date | Date | |
| Arbitration Result | New choice | For The Union Or Employee, Split, For The Agency, Settled, Withdrawn, Not Arbitrable |
| Award Summary | Long text | |
| Award Document | Lookup to Document | |
| Agency's Share Of Cost | Currency | |
| Challenge By Date | Date | |
| Challenged Date | Date | |
| Challenge Result | Long text | |

### Labor Representative

**The labor relations office's team owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Speaks For, R | New choice | Union, Agency |
| Bargaining Unit | Lookup to Bargaining Unit | |
| Labor Role | Text | Such as "steward" |
| Organization Unit | Lookup to Organization Unit | The part of the agency they cover |
| Start Date, End Date | Date | |
| Told In Writing Date | Date | When the union named them |

## Links these modules add

These are lookups, on top of the columns counted above.

| Table | Gains a lookup to |
| --- | --- |
| Workforce Audience | Appraisal Program, from Performance |
| Medical Documentation | Retirement Case, from Retirement |
| Decision Appeal, in Core | Grievance, from Labor Relations. Retirement Case, from Retirement. |

**Decision Appeal shows Misconduct which route came first.** Its forum is Negotiated Grievance and its Filed Date is the grievance's. Federal law makes the first route filed on time the only one.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **Performance:** plans normally within [30 days](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol1/xml/CFR-2025-title5-vol1-sec430-206.xml) | Yes |
| The lowest federal rating needs [a higher official's approval](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol1/xml/CFR-2025-title5-vol1-sec430-208.xml), and additional elements don't count | Yes. Both added by this test. |
| Washington lets an employee [ask for a review of the process](https://app.leg.wa.gov/WAC/default.aspx?cite=357-37&full=true) | Not yet. It fits the second round's change request. |
| **Separations:** a refusal to let someone take back a resignation needs [a valid reason](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol2/xml/CFR-2025-title5-vol2-sec715-202.xml) | Yes |
| Washington has a [disability separation](https://app.leg.wa.gov/WAC/default.aspx?cite=357-46&full=true), which isn't discipline | Yes. Added by this test. |
| A notice about [keeping health coverage](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol2/xml/CFR-2025-title5-vol2-sec890-1104.xml) | Yes. Added by this test. |
| **Survivors:** federal pay goes to [the person named, then the spouse, children, parents and estate](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol1/xml/CFR-2025-title5-vol1-part178.xml) | Yes. The app doesn't choose. |
| Washington pays a spouse [up to $10,000](https://app.leg.wa.gov/RCW/default.aspx?cite=49.48.120) without an estate being opened | Partly. A person checks the limit. |
| **Retirement:** a federal military deposit must be [paid before the employee leaves](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol2/xml/CFR-2025-title5-vol2-sec842-307.xml) | Yes, with Pay By Date |
| New York asks for [final payments, unused sick leave and an explanation of unusual pay](https://www.osc.ny.gov/retirement/employers/when-employees-retire/processing-retirement-applications) | Yes. The explanation and the payments that count were missing. |
| CalPERS gives an employer [30 days to certify past service](https://www.calpers.ca.gov/employers/policies-and-procedures/employment-certification) | Yes, as a System Request |
| **Grievances:** an employee can act alone, and [the union can be there](https://www.govinfo.gov/content/pkg/USCODE-2023-title5/html/USCODE-2023-title5-partIII-subpartF-chap71-subchapIII-sec7121.htm) | Yes |

**[Connecticut's contract](https://portal.ct.gov/opm/-/media/opm/olr/contracts/full---ar-contract--july-1-2021-expiring-june-30-2025--clean-v01_24_2023.pdf?rev=93c85d949f594975a7c348ec4b41bf87&hash=181900C80478BF1E2D10E19E63CD04CC)** was the hardest test for Labor Relations:

| What it says | This design |
| --- | --- |
| Discipline skips the first step | Yes |
| Days are calendar days at some steps and working days at others | Yes. Added by this test. |
| No answer in time lets the grievance move up | Yes. Added by this test. |
| Only the union or the state can ask for arbitration, except in serious discipline | Partly. The exception is a rule for people. |
| Some matters can be grieved but not arbitrated | Yes. Added by this test. |
| An expedited route with shorter times | Yes, as a second procedure. Added by this test. |
| Whether something can be arbitrated is decided on its own | Partly. The question has a column. A separate arbitrator is a second Arbitration row. |
| The clock starts on the day of the event, or the day they should have known | Yes, with Event Date and Learned Date. Added by this test. |

## Where this differs from the designs

| Change | Why |
| --- | --- |
| An appraisal records the level first proposed, and why it was sent back | The design put both in the second round. They're two columns, and one supervisor and one reviewer need them too. |
| A survivor's details are typed on the claim | The [rule for people](people.md#what-the-record-keeps-for-itself) came later |
| The exit survey holds a month, not a date | A date can point to one person |
| A regular and an expedited procedure can share a contract | Connecticut's has both |
| A grievance shows which side filed it, including the agency | Federal law lets the agency ask for arbitration too |

**Retirement's medical papers** go in the foundation's Medical Documentation, never in Retirement Document.

## Library changes

**These are written and published,** in the library's format 0.56.0. The new Labor relations domain is published in format 0.57.0. The designs' lists for [Performance](performance.md#library-changes) and for [Separations and Retirement](separations-and-retirement.md#library-changes) still stand. The columns add these:

| Domain | Change |
| --- | --- |
| Performance | Whether an element counts toward the rating, and a higher official's approval of the lowest one |
| Separations | Disability as a kind of separation, and the notice about keeping health coverage |
| Separations | A survivor's details as typed, and what each claim rests on |
| Retirement | Which final payments count, an explanation of unusual pay, and a deposit's last day |
| Labor relations, new | *Done:* it starts with these eight records and the contract, and [adds more](#what-writing-labor-relations-adds) |

## What writing Labor relations adds

**The maintainer approved all of this on December 31, 2026.** The library's [Labor relations domain](https://enterprise-blueprints.github.io/#labor) is written. I compared its records with the tables above, and the approved design holds. It needs three more tables, 24 columns on others and three new choices.

### Unit Status Change

**The agency owns it.** It's in Labor Relations. The foundation's Bargaining Unit keeps the status in force today, and this keeps the ones before it. An order can take a unit's rights away, and a court can give them back, so an agency has to know what the status was on any day.

| Column | Type | Notes |
| --- | --- | --- |
| Bargaining Unit, R | Lookup to Bargaining Unit | |
| Bargaining Unit Status, R | The foundation's choice | |
| Start Date, R | Date | |
| End Date | Date | |
| Legal Authority | Lookup to Legal Authority | The law, order or ruling |
| Change Reason | Long text | |
| Supporting Document | Lookup to Core's Document | |

### Grievance Member

**It has the same owner as its grievance.** The design left this for the second round. The next table needs it, because an award can owe each person a different amount.

| Column | Type | Notes |
| --- | --- | --- |
| Grievance, R | Lookup to Grievance | |
| Member Person, R, P | Lookup to Contact | |
| What They Lost | Long text | |
| Amount Owed | Currency | |
| Paid Date | Date | |
| Added Date | Date | |

### Remedy Action

**The person who has to do it owns it.** One settlement or award can order several things, such as back pay, a corrected record and a posted notice. Each has its own person, date and proof.

| Column | Type | Notes |
| --- | --- | --- |
| Grievance, R | Lookup to Grievance | |
| Grievance Member | Lookup to Grievance Member | |
| Arbitration | Lookup to Arbitration | Blank for a settlement |
| Action To Take, R | Long text | |
| Remedy Action Type, R | New choice | Pay, Leave, Record Correction, Notice, Training, Change Of Practice, Other |
| Remedy Hours | Decimal | |
| Remedy Amount | Currency | |
| Interest Amount | Currency | |
| Due Date, R | Date | |
| Done Date | Date | |
| Proof Document | Lookup to Core's Document | |
| Union Reply | Long text | When the union says it isn't right |

**It replaced four columns,** which are gone from the tables above: Grievance's Remedy Due Date and Remedy Done Date, and Arbitration's Carry Out By Date and Carried Out Date.

**Core's Corrective Action doesn't fit.** That record fixes a weakness in how the agency works, and it can be public. A remedy is about one employee and what they're owed.

### Columns on other tables

| Table | New columns | Why |
| --- | --- | --- |
| Position, in the foundation | No Unit Reason (new choice: Supervisor Or Manager, Confidential Employee, Personnel Work, Labor Relations Work, National Security Work, Internal Investigations, No Union, Other) | A blank unit can mean "none" or "nobody checked". Federal law [lists who can't be in a unit](https://www.govinfo.gov/content/pkg/USCODE-2023-title5/html/USCODE-2023-title5-partIII-subpartF-chap71-subchapII-sec7112.htm). |
| Agreement, in Core | End Reason (Long text) | Someone may end a contract early, and has to say why *Changed January 1, 2027:* built in Core with the table. |
| Agreement Article | Replaces Article (Lookup to Agreement Article) | A side agreement can change one article |
| Grievance Procedure | What It Leaves Out (Long text), Checked By (Lookup to User), Checked Date (Date) | One wrong number of days makes every deadline wrong, so a second person checks |
| Grievance | Similar Grievance (Lookup to Grievance), Settled Date (Date) | The person who answers can see how a similar case ended |
| Grievance Step | Extension Asked By (Text), Extension Agreed Date (Date), Meeting Skipped (Yes or no), Agreed Notes (Long text) | Both sides can agree to skip a meeting |
| Arbitration | Names Came From (Text), Names Struck (Long text), No Stake Signed Date (Date) | How the arbitrator was chosen |
| Arbitration | Served Date (Date), Served Method (Text) | The time to challenge an award [starts when it's served](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol3/xml/CFR-2025-title5-vol3-part2425.xml), not on the award's own date |
| Arbitration | Challenge Goes To (new choice: Labor Board, Court), Challenge Advice (Long text), Challenge Decided By (Lookup to User), Challenge Decision Date (Date) | The agency decides whether to challenge, and has to do it in time |
| Arbitration | Challenged By Side (the choice on Procedure Step), Challenge Answer Due Date (Date), Challenge Answered Date (Date) | The union can challenge too, and the agency has to answer |

**One status gets a wider name.** Core's approved list of agreement statuses adds Expired But Occupied, for leases. A union contract can also stay in effect after its end date, so one status, **Expired But Still In Effect,** would cover both.

### Tables for the second round

The design named seven. The library adds six. Their columns come with that round.

| Table | What it holds |
| --- | --- |
| Unit Petition | A request to the labor board to create, change or end a unit, with its dates |
| Bargaining Goal | The agency's private aim and limit for one article. Only its own team can see it. |
| Bargaining Session | One meeting: when, how long and who came. Asking for help with a deadlock takes these facts. |
| Bargaining Dispute | The agency says it doesn't have to bargain over a proposal, and the union appeals |
| Formal Meeting | One meeting the union had a right to attend, and when it was told |
| Requested Item | One thing the union asked for in an information request, with its own answer and reason |

**Official Time becomes Union Time Request.** It holds the request and its approval. The hours go in Core's Time Entry, as [already approved](time-and-travel.md#core-hours-worked).

### What stays out

- **Hearing exhibits.** Core's Document can point to the arbitration.
- **Each side's private notes.** They wait for [who can see a grievance](labor-relations.md#decisions). The library shows one answer: both sides share one file, and each side's notes are kept apart. An agency that doesn't let its unions into the app needs only its own notes.
- **Who has joined the union.** Nothing records it.

## Decisions

Every decision is approved.

1. **Build Performance's first round as these seven tables.** *Approved.*
2. **Build Separations' first round as these five tables.** *Approved.*
3. **Keep a survivor's details on the claim** instead of making each one a contact. *Approved.*
4. **Limit what an exit survey says about the person** to a large office, a kind of departure, a range of years and a month. *Approved.*
5. **Build Retirement's first round as these nine tables.** *Approved.*
6. **Build Labor Relations' first round as these eight tables,** and add Bargaining Unit to Core's Agreement. *Approved.*
7. **Add the 35 new choices.** Each stays in its module. *Approved.*
8. **Add what writing Labor relations found:** three tables with 25 columns, 24 columns on others, three new choices and a wider name for one agreement status. Drop the four columns that Remedy Action replaces, and add six tables to the second round's list. *Approved. Each one answers a rule or a case that the first tables couldn't hold.*

## What hasn't been checked

- **Who can see a grievance.** It's [still open](labor-relations.md#decisions). If unions use the app, their private notes and the agency's need tables of their own.
- **No procurement for Separations, Retirement or Labor Relations in this round.** I used rules, one contract and two retirement systems' pages for employers.
- **Only one union contract.** Oregon's was a proposal when the design was written, and Washington's was gone.
- **Whether the exit survey is really anonymous.** Dataverse records when each row is made. The design's flow has to be tested, such as by adding answers in batches.
- **State final pay deadlines.** They differ, so Final Pay Due Date is typed in.
- **Layoffs.** They're the second round.
- **Forms, views, roles and flows.** Those come with the build.
