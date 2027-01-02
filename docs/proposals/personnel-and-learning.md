# Design: Personnel and Learning

[Backlog](../backlog.md) · [Patterns across domains](../patterns.md) · [Personnel crosswalk](../crosswalks/personnel.md) · [Learning crosswalk](../crosswalks/learning.md) · [Positions and Hiring design](positions-and-hiring.md) · [Workforce foundation](workforce-foundation.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Nothing here is built. It says what each side should become, and the build waits until the rest of the domains are designed.

Personnel handles what employees and supervisors ask of the HR office: accommodations, telework, awards, incentives, step increases and leave. Learning handles their training. They're designed together because they share one record, the service agreement, and because both act when a personnel action starts, moves or ends someone's job.

## In short

- **One service agreement for both.** An employee who takes an incentive or costly training promises to stay for a time, and owes money for leaving early. Personnel, Learning and Separations all need that record, so it goes in the Workforce foundation.
- **A detail isn't a new table.** The foundation's position assignment already has the types Detail, Acting and Temporary. It needs an end date, and its flow needs a fix.
- **Personnel gains the records behind its decisions:** awards, incentives, step increases, donated leave cases, probation, and medical documents kept apart from everything else.
- **Learning gets simpler, not bigger.** It gains assignments and requests, and uses a shared record to say who a requirement covers. It drops the four academic tables and two certificate tables that repeat Core's, and goes from 21 tables to 17.
- **The library has gaps too.** It has no enrollment record, an award for a group has one amount, and probation isn't covered by any domain.

## The foundation

### Service Agreement (new)

The library describes the same promise three times, in different records:

| | Incentive | Training agreement | Paid parental leave |
| --- | --- | --- | --- |
| Signed | `agreementSignedAt` | `signedAt` | `workAgreementAt` |
| Service starts and ends | `serviceStartsAt`, `serviceEndsAt` | `serviceStart`, `serviceEnd` | `workObligationEndsAt` |
| What's at stake | `amount`, `paidToDate` | `amountCovered` | The government's health insurance contributions |
| How it ended | `endedAt`, `endReason` | `separatedAt`, `separationType` | In the rule only |
| What's owed | `earned` | `amountOwed` | In the rule only |

The foundation's Service Agreement holds the employee, the kind, the dates, the amount covered, how it ended, the amount owed, the waiver decision and a status. The status uses the library's six states for training agreements: In Service, Fulfilled, Released, Owed, Waived and Settled. Each module adds a lookup from its own record: the incentive, the training request or the family leave case.

**Why it matters:** when someone resigns, one search finds everything they still owe service on. The library's Separations domain makes that check in two places today, once in Learning and once in Personnel.

Core's Agreement table doesn't fit. It's between organizations and has nowhere to name an employee. The debt itself waits for the shared Fees and Debts feature.

### Position Assignment (changed)

| Change | Why |
| --- | --- |
| Add Not To Exceed Date | Every detail and temporary promotion ends on a date, and someone has to extend or end it. |
| Add Competitive (yes or no) | A federal temporary promotion can become permanent only if it was made competitively. The limit of 120 days in 12 months counts only the ones that weren't. |
| Add Reimbursable, and a lookup to Core's Agreement | A detail to another agency may be paid back. This agreement is between organizations, so Core's table fits. |

**A bug to fix with it.** When a personnel action moves someone, the foundation's flow ends their current assignment, marks that position Vacant and starts a new one marked Permanent. That's wrong for a temporary promotion or a detail. The employee still holds their own position, and it would look open for filling. The fix is a new effect on the action type, Starts Temporary Assignment, which adds a second assignment that isn't the primary one and leaves the first alone. When it ends, only the second one closes.

## Personnel, first round

| Record | Change | What it holds |
| --- | --- | --- |
| Accommodation Request | Changed | The library's five states (Requested, In Discussion, Approved, In Place, Denied), plus Withdrawn. Gains the basis (disability, pregnancy or religion), who was asked first and when, the due date, interim help, the delay notice, the recommendation and who made it, and both confirmations: that it's in place and that it works. *Changed December 30, 2026:* named [Employee Accommodation](table-review.md#names-used-twice). |
| Medical Documentation, in the foundation | New | *Moved to the foundation by the [Separations and Retirement design](separations-and-retirement.md#medical-documentation-moved-from-personnels-design), because a disability retirement needs it too.* What was asked for and why, when it's due, when it came, who reviewed it, and whether it was enough. It serves accommodations, donated leave and family leave. |
| Donated Leave Case | New | An employee's approved need: who it's for, how long, the decision and its reason, whether coworkers may be told, and how it ended |
| Leave Donation | Changed | Points to a case instead of a person. Gains the donor's limit, any waiver and the hours given back. |
| Step Increase | New | One increase that's due: the date the waiting period ends, the rating it rests on, the determination, the notice, any reconsideration and the outcome |
| Award | New | The nomination: its kind, its basis, the justification, the funds check and the approval *Changed December 30, 2026:* named [Employee Award](table-review.md#names-used-twice). |
| Award Recipient | New | One person on an award, with their own amount or hours and the personnel action that pays it |
| Incentive | New | Recruitment, relocation or retention: the case for it, the rate and amount, the approval, the next yearly review, and how it ended. The service agreement holds the promise. |
| Probationary Period | New | When it started and ends, when the supervisor met the employee, the decision, who made it and why |
| Telework Agreement | Changed | Gains whether the job allows it, telework or remote work, the training date, the official worksite, the review dates and the reason it ended |
| Service Milestone | Changed | Keeps anniversaries and eligibility dates. Its probation types move to Probationary Period. |

**Why probation needs its own record.** It's a decision with a deadline, not a date to celebrate. For federal agencies, [5 CFR 11.5](https://www.law.cornell.edu/cfr/text/5/11.5) now says the agency must certify in writing, in the last 30 days, that keeping the employee serves the public interest, and must meet with them at least 60 days before the end. If nobody acts, the employee's service ends. A date on a milestone can't show that a certification is missing.

**Why medical documents stand apart.** The [federal disability rules](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XIV/part-1630/section-1630.14) require medical information to be kept on separate forms in separate, confidential files, and let supervisors know only about limits on the work and the accommodation itself. So the table has its own role, Workforce - Medical Reviewer, and the HR Specialist role doesn't read it. The accommodation request loses Medical Documentation Provided and Documentation Date.

**Links from a personnel action to an accommodation stay hidden,** as EEO's and Misconduct's do.

**Later rounds:**

- **Family and medical leave** comes second. The case belongs here, and the hours come from time records. *Settled December 30, 2026:* hours are [marked as family leave](time-and-travel.md#the-time-and-attendance-module) on the time entry, and Personnel counts them by person and date.
- **Leave pools** come after that ([below](#state-and-local-agencies)).

## Learning, first round

| Record | Today | Becomes |
| --- | --- | --- |
| Training Requirement | Qualification Requirement | What people must complete, and the law or policy behind it. Gains the days a new person has, how often it repeats and whether duty time is given. |
| Training Requirement Item | Qualification Requirement Item | One way to meet it: a course, a path, a credential, or a number of hours. Equivalent courses are alternatives in the same group. The clearance type goes, because the position has the clearance. |
| Workforce Audience, in the foundation | None | *Moved to the foundation by the [Performance design](performance.md#workforce-audience-moved-from-learnings-design), which needs it too.* One group that a requirement or a path is for: everyone, an organization unit and those below it, a position, a job series or class, supervisors, or people who aren't employees |
| Training Assignment | None | One person's copy of a requirement, or a course their supervisor gave them: due date, completion, and any exemption, pause or removal with its reason |
| Training Request | Part of Training Enrollment | Asking for training: the purpose, the costs, the supervisor's decision, the training office's decision and whether a service agreement is needed. Uses the library's eight states. |
| Training Enrollment | Training Enrollment | One person's place in one class. Keeps the waitlist, and gains any refund and any prerequisite waived. Loses the approval, costs, grades and certificate columns. |
| Training Completion | Training Completion | What was completed. Links to the assignment, request or class it came from. Gains the actual cost, whether it was self-reported, the date it was reported, the rating, and whether it's used on the job. |
| Training Session | Training Session | Start and end become real dates with times. Its two instructor columns go. |
| Training Session Instructor | A name and nothing else | Joins a class to each of its instructors |
| Certificate Requirement, Certificate Renewal | The same | Stay, but point to Core's credentials. *Changed December 31, 2026:* Certificate Requirement [folds into Training Requirement](personnel-and-learning-columns.md#where-this-differs-from-the-designs), which leaves 16 tables. |
| Certificate, Certificate Achievement | Two tables | **Removed.** Core's Credential Type and Credential Assignment already hold the same thing. |
| Academic program, term, completion and requirement | Four tables | **Removed.** Few agencies grant degrees, and the source stays in git history. |

The rest of the tables stay: courses and their requirements, objectives, paths and their courses, instructors, and attendance.

**Why Core should hold who has a credential.** Core's two tables were made for this, but no module uses them yet, because Learning has its own. A license matters outside training too: Hiring may need to check one before an offer. If Learning kept its own copy, no other module could see it. Core's Credential Assignment gains the continuing education hours earned, since Certificate Achievement had them.

**How requests, enrollments and assignments differ:**

- An assignment says someone *must* take something.
- A request asks the agency to *pay for or approve* something.
- An enrollment holds *a seat*.

A free online course may need only a completion. Outside training may have a request and a completion, with no enrollment here at all. Today one table tries to do all three jobs, with five status columns.

**Learning moves onto the Workforce foundation.** An audience can then name a position or a job class. Learning watches position assignments, so a new employee or new supervisor gets their assignments on the first day without Hiring or Personnel knowing Learning is there.

**Later rounds:** the second holds development plans, with a record for each planned activity. The third holds the yearly needs assessment, the gaps it finds, and the programs that close them. *Added January 1, 2027:* the gaps move to the foundation, in the approved [workforce planning design](workforce-planning.md#skills-third-round).

## State and local agencies

Most of this work is the same everywhere. These parts differ:

| Where | Federal | State and local | What the design does |
| --- | --- | --- | --- |
| Mandatory training | A named course, by a date | Often hours. California requires [24 hours or more every two years](https://post.ca.gov/refresher-training) for peace officers and dispatchers, and some officers must take part of it in set subjects. | A requirement item can ask for hours in a subject instead of a course. |
| Donated leave | Given to one person's case. Leave banks also exist, and the library leaves them out. | Texas agencies must run a [shared sick leave pool](https://hr.sao.texas.gov/publications/GuidetoSickParentalandRelatedLeave.pdf), and employees can also give leave to a coworker. | A later round adds the pool. The donation's case is optional, so it can point to a pool instead. |
| Step increases | A within-grade increase, with set waiting periods | Names and waiting periods vary | The table is called Step Increase, and the waiting period isn't built in. |
| Reports | Actions, training and telework go to OPM | To a state personnel office, or nobody | A reported date on the record, with no agency's name on it |

The library tested Learning against a county and a university system, but only for buying a training system. Neither one covers licensed staff such as police, which is where hours and credentials matter most.

## Library changes

| Domain | Change | Why |
| --- | --- | --- |
| Learning | Add an enrollment | `req.request` lets an employee join a free course without a request, `req.classes` keeps a roster and a waiting list, and `req.enroll` records refunds. No record holds any of them. |
| Learning | Say who a requirement or path covers in a record of its own, and let a requirement name several courses or a number of hours | `req.mandate` counts "an equivalent one the requirement names", but the record has one `courseId`. |
| Learning | Give a development plan its activities, a needs assessment its gaps, and the training plan its programs | `req.idp` wants a target date for each activity, `req.needs` follows each gap from year to year, and `req.trainingplan` gives each program a budget and an approver. All three are lists inside one field, or missing. |
| Learning | Add the credential: what it requires, who holds it and when it's renewed | The app has it, and licensed jobs depend on it. |
| Personnel | Give an award one recipient record for each person | `req.awardapprove` says each award in a batch is paid and reported as its own, but `nominees` shares one `amount`. |
| Personnel | Add the probationary period, with its meeting, its certification and its deadline | Hiring and Performance both say they leave probation out, and no other domain has it. |
| Personnel | Add both confirmations and a withdrawn state to the accommodation request | `req.provide` closes a request only when two people confirm it. The record has one date. |
| Personnel | Link medical documentation to donated leave cases | `req.leaveapply` puts the certificate in the medical file, but that record links only to accommodations and family leave. |
| Personnel, Learning, Separations | Share one service agreement | The same promise is in three records. |
| Performance, Misconduct | Consider using Learning's assignment for required training | Performance's supervisor training and Misconduct's training completion repeat it with fewer fields. Decide when Performance is designed. |
| Both | Say which steps are federal rules | The SF-182, action codes and OPM reports are federal. Awards, leave cases, assignments and requests aren't. |

## Decisions

Every decision is approved. The columns still go to the maintainer for review before anything is built.

1. **Put the service agreement in the Workforce foundation.** *Approved.* Three domains use it.
2. **Use the position assignment for details and temporary promotions,** with no table in Personnel. *Approved.*
3. **Give probation its own record,** in Personnel. *Approved.*
4. **Keep medical documents in one table with its own role,** shared by accommodations, leave and disability retirement. *Approved.*
5. **Move certificates to Core's credentials,** and remove Learning's two tables. *Approved.*
6. **Rename Qualification Requirement to Training Requirement.** *Approved.* It says what the record is for. "Qualification" reads as what a job applicant needs, which Hiring and Positions hold.
7. **Take FMLA out of the Leave Type choice.** *Approved.* It's a right to be away, and the employee chooses which leave pays for it. Time off would mark the hours as family leave instead.
8. **Decide where the rating of record lives.** Step increases, awards, incentives and layoffs all depend on it. *Approved: the Workforce foundation.* The [Performance design](performance.md#performance-rating-and-rating-level-new) has the reasons.
