# Crosswalk: Learning and development

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#learning) · [Module](../../workforce/learning)

**December 29, 2026** · Library domain `us.federal.learning`, release 0.19.0-draft.1 · Module `appbase_learning` 1.2.1.0

This crosswalk compares the data model in the library's Learning and development domain with the tables in the Learning module. The [generated comparison](#appendix-generated-comparison) at the end lists the facts; the sections above it record what they mean and what to do about them.

Of the domain's 11 own records, 6 have a table. Courses, sessions and completions are strong. What agencies must show an auditor is thin: who was assigned mandatory training, who approved outside training, and what the employee owes in return.

## Records that match

"Fit" says how closely the table covers the library's record. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Table | Fit | Differences |
| --- | --- | --- | --- |
| Course | Training Course | Close | Provider, purpose, the competencies it builds and equivalent courses have no columns. |
| Learning path | Learning Path, Learning Path Course | Close | The positions a path is for are free text. |
| Class session | Training Session | Close | The module adds waitlists, fees and attendance. Start and end times are text. |
| Training request | Training Enrollment | Partial | Enrollment has one approval, a funding source and amounts. The library asks for the purpose, the supervisor's and the training office's decisions, travel and indirect costs, and whether a service agreement is needed. |
| Training completion | Training Completion | Close | How useful the training was, whether it was self-reported and when it was reported have no columns. |
| Mandatory requirement | Qualification Requirement, Qualification Requirement Item | Partial | Has the legal authority, the course, a grace period and how often it repeats. Who it applies to is missing, so nothing can be assigned from it. |

## In the library, not in the module

Nothing here is approved or built. The rounds are suggestions.

| Library entity | What it is | Suggested round |
| --- | --- | --- |
| Training assignment | One person's copy of a mandatory requirement, with its due date and any exemption | First |
| Continued service agreement | The time an employee must stay after costly training, and what they owe if they leave | First |
| Development plan | An employee's goals and planned training | Second |
| Training needs assessment | The year's skill gaps and priorities | Third |
| Program evaluation | Whether a program worked | Third |
| Debt | Money owed when an agreement is broken | Waits for the shared Fees and Debts feature |
| Retention, Records search | How long files are kept, and searches of them | Connect them to [Records Management](../../features/records-management/DESIGN.md), as Investigations, Adjudication, EEO and Misconduct already are. |
| Message | Letters and notices | Dataverse's Email and Letter activities. |
| Suggestion | An AI agent's suggestion | On hold. Microsoft Agent 365 governs the agents, and no module has one of its own yet. |

## In the module, not in the library

- **Certificates:** what a certificate requires, who holds one, when it expires and how it's renewed (four tables). Licenses and certifications matter to public safety, health and inspection staff, so this is the strongest candidate to offer the library.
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

The library describes 20 entities, 9 of them from its shared patterns, with 2 lifecycles and 27 requirements. The module has 21 tables. 6 entities have a matching table: 6 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Course | Training Course | confirmed | title → Name; trainingType → Course Type; deliveryType → Delivery Method; purpose → (no column, confirmed); hours → Duration (Hours); cost → Standard Cost; status → Publication Status ~; prerequisites → Prerequisites; credits → Credit Hours | provider, competencies, accredited, equivalents, openEnrollment |
| Learning path | Learning Path, Learning Path Course | confirmed | title → Name; audience → Target Audience ~; activities → Training Course; order → Sequence Order; required → Is Required; owner → Path Owner ~; status → Publication Status ~ | positions, competencies, announcedAt |
| Class session | Training Session | confirmed | courseId → Training Course; startAt → Start Date; endAt → End Date; location → Location; room → Room Number ~; instructor → Primary Instructor ~; seats → Maximum Enrollment; registered → Current Enrollment; waitlist → Waitlist Count; cancelledAt → Cancellation Date; status → Session Status ~ | attendance, changedAt |
| Training request | Training Enrollment | confirmed | employee → Person; startAt → Start Date; purpose → (no column, confirmed); directCost → Tuition Amount; travelCost → (no column, confirmed); fundingSource → Funding Source; supervisorDecision → Approval Status; supervisorDecidedAt → Approved Date; denialReason → (no column, confirmed); enrolledAt → Enrollment Date; status → Enrollment Status | idpId, courseId, endAt, trainingType, deliveryType, indirectCost, conference, submittedAt, officeDecision, officeDecidedAt, agreementNeeded, obligation, paymentMethod |
| Training completion | Training Completion | confirmed | employee → Person; requestId → Training Enrollment; courseId → Training Course; completedAt → Completion Date ~; hours → Duration (Hours) ~; actualCost → (no column, confirmed); certificate → Certificate Number; score → Score; credits → Credit Hours Earned; verifiedBy → Verified By | assignmentId, rating, usedInWork, reportedAt, rejectedReason, sessionId, selfReported |
| Mandatory requirement | Qualification Requirement, Qualification Requirement Item | confirmed | title → Name; authority → Legal Authority; courseId → Required Training Course; firstDueDays → Grace Period (Days); interval → Validity Period (Months) | appliesTo, dutyTime, status |

### Shared records

These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.

No table: Message (Letters); Suggestion (AI assistance); Debt (Debts owed to the agency); Balance entry (Shared record); Payment received (Shared record); Repayment plan (Shared record); Waiver request (Shared record); Retention (Records retention); Records search (Records searches and holds).

### Library entities with no table

"Confirmed" means the .json file records that the module has no table for it; the others have no table the script could suggest.

| Library entity | Fields | Note |
| --- | --- | --- |
| Training needs assessment | organization, year, occupations, competencies, gaps, priorities, budget, approvedBy, approvedAt | confirmed |
| Development plan | employee, supervisor, position, careerGoals, objectives, activities, employeeSignedAt, supervisorSignedAt, updatedAt, status, pathId | confirmed |
| Training assignment | mandateId, employee, assignedAt, dueAt, completedAt, remindedAt, exemptReason, assignedBy, pausedAt, removedAt, removedReason | confirmed |
| Continued service agreement | requestId, employee, trainingHours, serviceStart, serviceEnd, amountCovered, signedAt, separatedAt, separationType, otherAgency, noticeBeforeMoveAt, amountOwed, debtId, status | confirmed |
| Program evaluation | program, year, needsId, goals, participants, cost, reactions, learning, behavior, results, changes, completedAt | confirmed |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Training Course | Certification Authority, Contact Hours, Continuing Education Units, Course Category, Course Code, Course Level, Course Materials, Course Objectives, Course Owner, Course Syllabus, Description, Duration (Days), Effective End Date, Effective Start Date, Is Instructor Led, Is Online, Is Published, Is Self Paced, Learning Outcomes, Materials Cost, Materials Cost (Base), Materials List, Maximum Enrollment, Owning Organization Unit, Parent Training Course, Requires Certification, Standard Cost (Base), Subject Area, Target Audience, Version, Website URL |
| Learning Path | Description, Difficulty Level, Effective End Date, Effective Start Date, Estimated Completion Time (Weeks), Is Published, Learning Objectives, Owning Organization Unit, Parent Learning Path, Path Category, Path Code, Path Type, Prerequisites, Total Credit Hours, Total Duration (Hours) |
| Learning Path Course | Course Notes, Credit Hours, Is Elective, Learning Path, Prerequisite Courses |
| Training Session | Academic Term, Cancellation Reason, Credit Hours, Delivery Method, Duration (Hours), End Time, Enrollment Fee, Enrollment Fee (Base), Is Cancelled, Is Published, Materials Fee, Materials Fee (Base), Minimum Enrollment, Number of Sessions, Registration Close Date, Registration Open Date, Schedule Pattern, Secondary Instructor, Section Number, Session Agenda, Session Code, Session Materials, Session Type, Start Time, Total Fee, Total Fee (Base), Virtual Meeting URL, Waitlist Capacity |
| Training Enrollment | Accommodation Notes, Action Status, Amount Paid, Amount Paid (Base), Approved By, Attendance Status, Certificate Issue Date, Certificate Issued, Completion Date, Confirmed Date, Credit Hours Earned, Drop Date, Drop Reason, Enrolled By, Enrollment Method, Enrollment Number, Grade, Materials Amount, Materials Amount (Base), Pass Fail, Payment Status, Requires Accommodation, Score, Supporting Document, Total Amount, Total Amount (Base), Training Session, Tuition Amount (Base), Waitlist Date, Waitlist Position, Withdrawal Date, Withdrawal Reason |
| Training Completion | Academic Term, Action Status, Attempts, Certificate Expiration Date, Certificate Issue Date, Certificate Issued, Completion Method, Completion Number, Continuing Education Units Earned, External Course, External Provider, Grade, Instructor, Organization Unit, Pass Fail, Percentage, Result, Supporting Document, Transcript Entry, Transfer Credits, Verification Code, Verification Date |
| Qualification Requirement | Compliance Framework, Description, Effective End Date, Effective Start Date, Enforcement Level, Evaluation Logic, Owning Organization Unit, Purpose, Requirement Category, Requirement Code, Requirement Owner, Requirement Type, Validation Frequency |
| Qualification Requirement Item | Alternative Group, Is Alternative, Is Required, Item Type, Minimum Proficiency Level, Minimum Score, Qualification Requirement, Required Clearance Level, Required Competency, Required Credential, Required Learning Path, Required Training Certificate, Requirement Notes |

### Module tables with no library entity

| Module table | Columns | Description |
| --- | --- | --- |
| Academic Program (`appbase_academicprogram`) | 33 |  |
| Academic Program Completion (`appbase_academicprogramcompletion`) | 28 |  |
| Academic Program Requirement (`appbase_academicprogramrequirement`) | 14 |  |
| Academic Term (`appbase_academicterm`) | 13 |  |
| Training Certificate (`appbase_trainingcertificate`) | 30 |  |
| Training Certificate Achievement (`appbase_trainingcertificateachievement`) | 21 |  |
| Training Certificate Renewal (`appbase_trainingcertificaterenewal`) | 22 |  |
| Training Certificate Requirement (`appbase_trainingcertificaterequirement`) | 14 |  |
| Training Course Requirement (`appbase_trainingcourserequirement`) | 14 |  |
| Training Instructor (`appbase_traininginstructor`) | 17 |  |
| Training Objective (`appbase_trainingobjective`) | 11 |  |
| Training Session Attendance (`appbase_trainingsessionattendance`) | 14 |  |
| Training Session Instructor (`appbase_trainingsessioninstructor`) | 1 |  |

### Relationships

Of the library's 5 relationships between two matched entities, the module has 3 as lookups, 0 as lookups the other way round, and lacks 2.

| Library relationship | In the module |
| --- | --- |
| Training request → Course (`courseId`) | missing: Training Enrollment has no lookup to Training Course |
| Training completion → Class session (`sessionId`) | missing: Training Completion has no lookup to Training Session |

### Lifecycles

**Training request**: With the supervisor, With the training office, Waiting for the agreement, Approved, Enrolled, Completed, Denied, Cancelled.

- Training Enrollment, Enrollment Status: has Enrolled, Completed, Cancelled; lacks With the supervisor, With the training office, Waiting for the agreement, Approved, Denied; adds Registered, Confirmed, Waitlisted, In Progress, Withdrawn, Dropped, No Show.

**Continued service agreement**: In service, Fulfilled, Released, Owed, Waived, Settled.

No table matches this lifecycle's entity.

<!-- crosswalk:end -->
