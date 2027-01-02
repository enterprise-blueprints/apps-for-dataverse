# Crosswalk: Learning and development

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#learning) · [Module](../../workforce/learning)

**December 29, 2026** · Library domain `us.federal.learning`, release 0.19.0-draft.1 · Module `appbase_learning` 1.2.1.0

This crosswalk compares the data model in the library's Learning and development domain with the tables in the Learning module. The [generated comparison](#appendix-generated-comparison) at the end lists the facts; the sections above it record what they mean and what to do about them.

When this was written, 6 of the domain's 11 own records had a table. Courses, sessions and completions are strong. What agencies must show an auditor is thin: who was assigned mandatory training, who approved outside training, and what the employee owes in return.

**The library's records changed on December 31, 2026,** and those changes are published. The [generated comparison](#appendix-generated-comparison) uses the new ones.

## Records that match

"Fit" says how closely the table covers the library's record. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Table | Fit | Differences |
| --- | --- | --- | --- |
| Course | Training Course | Close | Provider, purpose, the competencies it builds and equivalent courses have no columns. |
| Learning path | Learning Path, Learning Path Course | Close | The positions a path is for are free text. |
| Class session | Training Session | Close | The module adds waitlists, fees and attendance. Start and end times are text. |
| Training request | Training Enrollment | Partial | Enrollment has one approval, a funding source and amounts. The library asks for the purpose, the supervisor's and the training office's decisions, travel and indirect costs, and whether a service agreement is needed. |
| Enrollment | Training Enrollment | Close | The library now keeps it apart from the request, as the design does. |
| Training completion | Training Completion | Close | How useful the training was, whether it was self-reported and when it was reported have no columns. |
| Learning path item | Learning Path Course | Close | The library also allows an activity that isn't a course. |
| Credential type, Credential held | Core's Credential Type and Credential Assignment | Close | The library added both, with renewals. |
| Credential renewal | Training Certificate Renewal | Close | Both keep the hours, the fee and the dates before and after. |
| Mandatory requirement, Requirement item | Qualification Requirement, Qualification Requirement Item | Partial | Has the legal authority, the course, a grace period and how often it repeats. Who it applies to is missing, so nothing can be assigned from it. |

## In the library, not in the module

Nothing here is approved or built. The rounds are suggestions.

| Library entity | What it is | Suggested round |
| --- | --- | --- |
| Training assignment | One person's copy of a mandatory requirement, with its due date and any exemption | First |
| Workforce audience | Who a requirement or a path covers | First, in the Workforce foundation |
| Service agreement | The time an employee must stay after costly training, and what they owe if they leave | First |
| Development plan, Plan activity | An employee's goals and planned training | Second |
| Training needs assessment, Skill gap | The year's skill gaps and priorities | Third |
| Training program, Program evaluation | Each program's budget, and whether it worked | Third |
| Debt | Money owed when an agreement is broken | Waits for the shared Fees and Debts feature |
| Retention, Records search | How long files are kept, and searches of them | Connect them to [Records Management](../../features/records-management/DESIGN.md), as Investigations, Adjudication, EEO and Misconduct already are. |
| Message | Letters and notices | Dataverse's Email and Letter activities. |
| Suggestion | An AI agent's suggestion | On hold. Microsoft Agent 365 governs the agents, and no module has one of its own yet. |

## In the module, not in the library

- **Certificates:** what a certificate requires, who holds one, when it expires and how it's renewed (four tables). The library now covers most of this. Only the list of what each certificate requires works differently, and the design folds it into the training requirement.
- **Instructors, attendance and learning objectives.**
- **Academic programs, terms, completions and program requirements** (four tables). They describe a school that grants degrees, not an agency training its staff.
- **Training Session Instructor** has only a name. It was meant to join a session to its instructors, but it has no lookups, so it can't.

## Decisions this crosswalk raises

The [Personnel and Learning design](../proposals/personnel-and-learning.md) takes these further, and replaces the suggestions here where the two differ. Nothing is built until the maintainer has seen the patterns across every domain.

New tables and columns come to the maintainer as a proposal before they're built.

1. **Add the training assignment, and say who a requirement applies to.** *Recommended: yes, first. It's the domain's most common question: who's overdue?*
2. **Split the training request from the enrollment.** A request is decided before anyone enrolls, and outside training may never have an enrollment here. *Recommended: yes.*
3. **Take the four academic tables out.** Few agencies grant degrees, and no library domain covers it. *Recommended: yes. They stay in git history.*
4. **Fix or remove Training Session Instructor.** *Recommended: add its two lookups, and drop the session's Primary and Secondary Instructor columns.*
5. **Move the module onto the Workforce foundation,** so paths and requirements can name positions. *Recommended: yes, with the first round.*

## Not compared yet

- The library's requirements and their acceptance criteria.
- Choice values beyond the status fields.
- The library's components and how the module's forms, views and app map to them.

<!-- crosswalk:begin -->

## Appendix: generated comparison

Generated by `.scripts/crosswalk.py` from library domain `us.federal.learning` release 0.19.0-draft.1 and module `appbase_learning` 1.2.1.0. Don't edit this part: confirm or correct a match in [learning.json](learning.json) and run `python .scripts/crosswalk.py learning` again.

The library describes 33 entities, 18 of them from its shared patterns, with 2 lifecycles and 30 requirements. The module has 21 tables. 12 entities have a matching table: 12 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Course | Training Course | confirmed | title → Name; trainingType → Course Type; deliveryType → Delivery Method; purpose → (no column, confirmed); hours → Duration (Hours); cost → Standard Cost; status → Publication Status ~; prerequisites → Prerequisites; credits → Credit Hours | provider, competencies, accredited, equivalents, openEnrollment |
| Learning path | Learning Path, Learning Path Course | confirmed | title → Name; required → Is Required; owner → Path Owner ~; status → Publication Status ~ | competencies, announcedAt |
| Learning path item | Learning Path Course | confirmed | pathId → (the record itself); courseId → Training Course; sortOrder → Sequence Order; required → Is Required | activity |
| Training request | Training Enrollment | confirmed | employee → Person; startsAt → Start Date ~; purpose → (no column, confirmed); directCost → Tuition Amount; travelCost → (no column, confirmed); fundingSource → Funding Source; supervisorDecision → Approval Status; supervisorDecidedAt → Approved Date; denialReason → (no column, confirmed); enrolledAt → Enrollment Date; status → Enrollment Status | idpId, courseId, endsAt, trainingType, deliveryType, indirectCost, conference, submittedAt, officeDecision, officeDecidedAt, agreementNeeded, obligation, paymentMethod, idpActivityId |
| Training completion | Training Completion | confirmed | employee → Person; requestId → Training Enrollment; courseId → Training Course; completedAt → Completion Date ~; hours → Duration (Hours) ~; actualCost → (no column, confirmed); certificate → Certificate Number; score → Score; credits → Credit Hours Earned; verifiedBy → Verified By | trainingAssignmentId, rating, usedInWork, reportedAt, rejectionReason, selfReported, trainingEnrollmentId, idpActivityId |
| Mandatory requirement | Qualification Requirement, Qualification Requirement Item | confirmed | title → Name; authority → Legal Authority; firstDueDays → Grace Period (Days); interval → Validity Period (Months) | dutyTime, status, daysForCurrentPeople, earlierTrainingCountsMonths, credentialTypeId |
| Requirement item | Qualification Requirement Item | confirmed | mandateId → (the record itself); alternativeGroup → Alternative Group; courseId → Required Training Course; pathId → Required Learning Path; minimumScore → Minimum Score; required → Is Required | kind, credentialTypeId, hours, subject |
| Credential type | Credential Type (Core) | confirmed | description → Description; authority → Issuing Authority ~ | title, kind, issuer, monthsValid, hoursToRenew, renewalWarningDays, renewalFee, feePaidBy, active |
| Credential renewal | Training Certificate Renewal | confirmed | method → Renewal Method ~; hoursSubmitted → Continuing Education Hours Submitted ~; document → Supporting Document ~ | credentialHeldId, submittedAt, hoursAccepted, fee, paidAt, decidedBy, decidedAt, decision, reason, previousExpiresAt, newExpiresAt |

### Shared records

These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Class session | Training Session | confirmed | startsAt → Start Date ~; endsAt → End Date; location → Location; room → Room Number ~; delivery → Delivery Method ~; instructor → Primary Instructor ~; seats → Maximum Enrollment; status → Session Status ~; canceledAt → Cancellation Date; courseId → Training Course | title, changedAt |
| Enrollment | Training Enrollment | confirmed | classSessionId → Training Session; person → Person; status → Action Status ~; waitlistPosition → Waitlist Position; confirmedAt → Confirmed Date; withdrawalReason → Withdrawal Reason; requestId → (the record itself) | enrolledAt, withdrawnAt, attended, courseId, prerequisiteWaivedBy, prerequisiteWaiverReason, roomNeeds, refundAmount, refundedAt |
| Credential held | Credential Assignment (Core) | confirmed | person → Person; credential → Credential Number ~; number → Assignment Number ~; issuedAt → Issue Date ~; status → Certification Status ~; credentialTypeId → Credential Type | issuedBy, expiresAt, statusAt, statusReason |

No table: Workforce audience (Shared record); Training assignment (Shared record); Service agreement (Shared record); Message (Letters); Suggestion (AI assistance); Debt (Debts owed to the agency); Balance entry (Shared record); Payment received (Shared record); Repayment plan (Shared record); Waiver request (Shared record); Retention (Records retention); Records schedule item (Shared record); Records hold (Shared record); Held record (Shared record); Records search (Records searches and holds).

### Library entities with no table

"Confirmed" means the .json file records that the module has no table for it; the others have no table the script could suggest.

| Library entity | Fields | Note |
| --- | --- | --- |
| Training needs assessment | organization, year, occupations, priorities, budget, approvedBy, approvedAt | confirmed |
| Skill gap | needsId, occupation, competency, size, priority, previousGapId | confirmed |
| Training program | needsId, skillGapId, title, budget, spent, approver, approvalLevel, status | confirmed |
| Development plan | employee, supervisor, position, careerGoals, objectives, employeeSignedAt, supervisorSignedAt, updatedAt, status, pathId | confirmed |
| Plan activity | idpId, objective, kind, courseId, activity, targetAt, status, completedAt | confirmed |
| Program evaluation | year, needsId, goals, participants, cost, reactions, learning, behavior, results, changes, completedAt, trainingProgramId | confirmed |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Training Course | Certification Authority, Contact Hours, Continuing Education Units, Course Category, Course Code, Course Level, Course Materials, Course Objectives, Course Owner, Course Syllabus, Description, Duration (Days), Effective End Date, Effective Start Date, Is Instructor Led, Is Online, Is Published, Is Self Paced, Learning Outcomes, Materials Cost, Materials Cost (Base), Materials List, Maximum Enrollment, Owning Organization Unit, Parent Training Course, Requires Certification, Standard Cost (Base), Subject Area, Target Audience, Version, Website URL |
| Learning Path | Description, Difficulty Level, Effective End Date, Effective Start Date, Estimated Completion Time (Weeks), Is Published, Learning Objectives, Owning Organization Unit, Parent Learning Path, Path Category, Path Code, Path Type, Prerequisites, Target Audience, Total Credit Hours, Total Duration (Hours) |
| Learning Path Course | Course Notes, Credit Hours, Is Elective, Learning Path, Prerequisite Courses |
| Training Session | Academic Term, Cancellation Reason, Credit Hours, Current Enrollment, Duration (Hours), End Time, Enrollment Fee, Enrollment Fee (Base), Is Cancelled, Is Published, Materials Fee, Materials Fee (Base), Minimum Enrollment, Number of Sessions, Registration Close Date, Registration Open Date, Schedule Pattern, Secondary Instructor, Section Number, Session Agenda, Session Code, Session Materials, Session Type, Start Time, Total Fee, Total Fee (Base), Virtual Meeting URL, Waitlist Capacity, Waitlist Count |
| Training Enrollment | Accommodation Notes, Amount Paid, Amount Paid (Base), Approved By, Attendance Status, Certificate Issue Date, Certificate Issued, Completion Date, Credit Hours Earned, Drop Date, Drop Reason, Enrolled By, Enrollment Method, Enrollment Number, Grade, Materials Amount, Materials Amount (Base), Pass Fail, Payment Status, Requires Accommodation, Score, Supporting Document, Total Amount, Total Amount (Base), Tuition Amount (Base), Waitlist Date, Withdrawal Date |
| Training Completion | Academic Term, Action Status, Attempts, Certificate Expiration Date, Certificate Issue Date, Certificate Issued, Completion Method, Completion Number, Continuing Education Units Earned, External Course, External Provider, Grade, Instructor, Organization Unit, Pass Fail, Percentage, Result, Supporting Document, Transcript Entry, Transfer Credits, Verification Code, Verification Date |
| Qualification Requirement | Compliance Framework, Description, Effective End Date, Effective Start Date, Enforcement Level, Evaluation Logic, Owning Organization Unit, Purpose, Requirement Category, Requirement Code, Requirement Owner, Requirement Type, Validation Frequency |
| Qualification Requirement Item | Is Alternative, Item Type, Minimum Proficiency Level, Qualification Requirement, Required Clearance Level, Required Competency, Required Credential, Required Training Certificate, Requirement Notes |
| Credential Type (Core) | Credential Code, General Category, Parent Credential Type, Related Competency, Renewal Frequency (Months), Requirements, Requires Renewal, Typical Validity Period (Months) |
| Credential Assignment (Core) | Expiration Date, Renewal Date, Supporting Document |
| Training Certificate Renewal | Approval Date, Approval Status, Approved By, Continuing Education Hours Approved, Fee Paid, New Expiration Date, Payment Date, Prior Expiration Date, Processed By, Processed Date, Renewal Date, Renewal Fee, Renewal Fee (Base), Renewal Number, Renewal Status, Requirements Met, Requirements Notes, Training Certificate Achievement |

### Module tables with no library entity

| Module table | Columns | Description |
| --- | --- | --- |
| Academic Program (`appbase_academicprogram`) | 33 |  |
| Academic Program Completion (`appbase_academicprogramcompletion`) | 28 |  |
| Academic Program Requirement (`appbase_academicprogramrequirement`) | 14 |  |
| Academic Term (`appbase_academicterm`) | 13 |  |
| Training Certificate (`appbase_trainingcertificate`) | 30 |  |
| Training Certificate Achievement (`appbase_trainingcertificateachievement`) | 21 |  |
| Training Certificate Requirement (`appbase_trainingcertificaterequirement`) | 14 |  |
| Training Course Requirement (`appbase_trainingcourserequirement`) | 14 |  |
| Training Instructor (`appbase_traininginstructor`) | 17 |  |
| Training Objective (`appbase_trainingobjective`) | 11 |  |
| Training Session Attendance (`appbase_trainingsessionattendance`) | 14 |  |
| Training Session Instructor (`appbase_trainingsessioninstructor`) | 1 |  |

### Relationships

Of the library's 13 relationships between two matched entities, the module has 8 as lookups, 0 as lookups the other way round, and lacks 5.

| Library relationship | In the module |
| --- | --- |
| Training request → Course (`courseId`) | missing: Training Enrollment has no lookup to Training Course |
| Enrollment → Course (`courseId`) | missing: Training Enrollment has no lookup to Training Course |
| Credential renewal → Credential held (`credentialHeldId`) | missing: Training Certificate Renewal has no lookup to Credential Assignment (Core) |
| Mandatory requirement → Credential type (`credentialTypeId`) | missing: Qualification Requirement, Qualification Requirement Item has no lookup to Credential Type (Core) |
| Requirement item → Credential type (`credentialTypeId`) | missing: Qualification Requirement Item has no lookup to Credential Type (Core) |

### Lifecycles

**Training request**: With the supervisor, With the training office, Waiting for the agreement, Approved, Enrolled, Completed, Denied, Canceled.

- Training Enrollment, Enrollment Status: has Enrolled, Completed, Canceled = Cancelled; lacks With the supervisor, With the training office, Waiting for the agreement, Approved, Denied; adds Registered, Confirmed, Waitlisted, In Progress, Withdrawn, Dropped, No Show.

**Continued service agreement**: In service, Fulfilled, Released, Owed, Waived, Settled.

No table matches this lifecycle's entity.

<!-- crosswalk:end -->
