# What each table's name shows

[Backlog](../backlog.md#field-cleanup) · [Build order](patterns-and-build-order.md#a-build-order) · [Design conventions](../design-conventions.md) · [The Legal Matters test](legal-matters-test.md#a-matters-name) · [The table review](table-review.md)

**Written January 1, 2027.** The maintainer approved its [decisions](#decisions) the same day. The [handoff](../handoff.md#when-building-starts) says which modules follow it so far.

Every Dataverse table has a name column. It's the text that every lookup shows, including to people who can't open the record. This page decides what goes in it, for every table we're keeping.

## In short

- **795 tables are covered.** The later columns pages already decided 270. This page decides the other 525.
- **Names give people away today.** Our sample data has an EEO complaint named "Okafor - Age", a party named "Nadia Osman - Accused Employee", and an investigation record named after the person who complained. They're invented people, but real users would copy the pattern.
- **Six flows do it too.** One names a personnel action after the suspension and the employee.
- **Most tables can number themselves.** That takes about 160 small rules instead of about 600.
- **Five more tables need to show a person's name.** Courts work by name, and staff pick people from the other tables.

## How to choose

| Kind | Use it when | Who fills it in | On this page |
| --- | --- | --- | --- |
| **A title** | People look for it by what it's called, such as a type, a plan or a place | Someone types it | 123 |
| **A number** | It's a request, a case or a decision, or its subject could be private | Dataverse | 315 |
| **Parts** | It only makes sense with its parent, and something points to it | A rule | 82 |
| **A person** | Staff can't do the job without it, and the decision is written down | A rule | 5 |

**When two fit, choose the more private one.** These hold for every kind:

- **Never show** what someone is accused of, a health condition, a kind of leave, or why something was refused.
- **A title someone types gets a line of help** under it: "Other people can see this. Don't name a person."
- **Parts use the parent's number when it has one.** A number never changes. If a parent's title changes, the names under it stay as they were until someone saves them.
- **A rule can read one step up,** from a row to its parent. So a row two steps down uses its parent's name, and not its grandparent's.

## How a number gets there

**The earlier pages use a rule** that copies the number into the name after every save. We [tested that](legal-matters-test.md#a-matters-name) for legal matters, and it works. But it would mean a rule for nearly every table.

**The name column can be the number instead.** Microsoft says [an existing text column can be changed to number itself](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/create-auto-number-attributes). Then there's one column, labeled "Request Number", and no rule. The form shows it locked. Someone could still type over it with a bulk edit, so it isn't enough for a sensitive case.

**16 tables keep the locked number and the rule,** because other offices' records point to them, and a name typed there would tell those offices something private:

Abuse Report, Adverse Action, Benefit Filing, Civil Rights Case, EEO Complaint, Employee Accommodation, Grievance, Investigation, Investigation Intake, Legal Matter, Misconduct Report, Oversight File, Request For Resolution, Service Case, Vetting Case and Workplace Violence Report.

**About these numbers:**

- **They can skip.** Someone who starts a record and cancels [uses up a number](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/autonumber-fields). An agency that needs every number in order needs another way.
- **The starting number doesn't travel** with the solution. Each agency sets its own.
- **A number that a court, a funder or a vendor gives** is still typed, in its own column.

## Skip the rule when nothing points to a table

A name matters most in a lookup. Nothing points to 197 of the tables here, so they just number themselves.

The approved pages gave parts to 72 more tables that nothing points to. They can start as numbers too. We'd add the rule when a lookup first needs it. The other 58 approved ones keep their rule.

## Telling two numbers apart

"10442" means nothing in a list. So each table's lookup view also shows the two or three columns that identify the row, such as the person, the kind and the date. Dataverse shows those only to people who can open the row.

After someone picks a row, the form shows only the number. That's the cost of this choice.

## Tables that show a person

[Authorized Driver](facilities-and-fleet-columns.md#authorized-driver) and [Board Member](boards-and-commissions-columns.md#board-member) are approved. These five would join them:

| Table | Why |
| --- | --- |
| Adjudication Case | Courts and hearing offices use the caption, such as "Johnson v. Chen" |
| Case Party | "Filed by Petitioner 2" isn't enough on a docket |
| Shift Worker, Shift Participant | A supervisor picks people by name |
| Training Instructor | Students see it anyway |

**A limited case loses its names.** When a case's access is masked, confidential or sealed, a rule changes its name to the number, and its parties to a role and a number. Today a [retention record shows a sealed case's caption](../../foundation/adjudication/DESIGN.md) to any records officer.

## What changes in the built modules

| Change | Where |
| --- | --- |
| Six flows stop using a person's name | Workforce foundation, Misconduct, Hiring, the Adjudication foundation, and two in Court Case Management |
| A personnel action is a number. An assignment is the position's number and its start date. | Workforce foundation |
| A Short Title column, because the name held one until now | Investigation, Investigation Intake, Misconduct Report, EEO Complaint, Request For Resolution |
| An automatic number of its own | Case Party, Misconduct Party, Misconduct Allegation |
| The sample data gets new names | Every built module with a number or parts |

Four designed tables need an automatic number as well: Legal Matter Party, Civil Rights Party, Enforcement Case Party and Allegation. That's 12 new columns in all, and no new tables or choices.

**Nobody has these modules installed,** so only our own sample data changes.

## Every table

**Titles** are typed. **Numbers** come from Dataverse. **Locked numbers** have the rule. Each small table lists the names made from parts.

### Core: designed

Columns: [Core: designed](core-columns.md).

**Titles:** Emergency, Financial Classification, Funding Source, Public Body, Required Report, Strategic Goal, Time Code.

**Numbers:** Agency Loss (*added January 1, 2027*), Corrective Action, Disbursement, Funding Confirmation, Place Booking (*added January 1, 2027*), Quality Review, Recusal, Risk Acceptance, Safety Incident, Time Entry.

**Numbers, and nothing points to them:** Corrective Action Date Change, Quality Review Error, Review Request, Site Party.

| Table | What its name shows |
| --- | --- |
| Financial Assurance | The kind and its number |
| Initiative Estimate | The kind and the date |
| Item Held | The kind and the source record's number, such as "Laptop 10432" |
| Signing Authority | The kind and the office, such as "Contracts, Public Works" |
| Subject Site | The street address, or the parcel number |

### Core: built

**Titles:** Action Item, Agreement, Clearance Level, Competency, Compliance Framework, Compliance Framework Category, Content Template, Country, Credential Type, Document, Fiscal Period, Formal Decision, Grade-Rank, Job Series, Judicial District, Language, Legal Amendment, Legal Authority, Location, Organization Initiative, Organization Unit, Organization Unit Type, Pay Grade, Personnel Type, Product, Program, Risk Item, State or Province.

**Numbers:** Conflict Declaration, Credential Assignment, Privacy Consent.

**Numbers, and nothing points to them:** Legal Cross-Reference.

| Table | What its name shows |
| --- | --- |
| Compliance Requirement | The requirement's number and the framework |

### Public Records

Columns: [Public Records](public-records-columns.md).

**Titles:** Holiday, Records Exemption, Records Request Track.

**Numbers:** Public Records Request, Records Request Message, Responsive Record.

**Numbers, and nothing points to them:** Decision Appeal, Records Consultation, Records Request Pause, Records Withholding.

| Table | What its name shows |
| --- | --- |
| Records Release | The request's number and the part's |

### Fees and Debts

Columns: [Fees and Debts](fees-and-debts-columns.md).

**Titles:** Fee Schedule Item.

**Numbers:** Balance Entry, Debt, Fee, Payment Received, Waiver Request.

**Numbers, and nothing points to them:** Repayment Plan.

### Records Management

**Titles:** Records Hold, Records Schedule, Records Schedule Item.

**Numbers, and nothing points to them:** Held Record.

| Table | What its name shows |
| --- | --- |
| Public Release | The document's number and the edition |
| Records Search | The request's number and the office |
| Retention Record | The file's number, as flows fill it in today |

### Knowledge Management

**Titles:** KM Category, KM Item, KM Item Type.

**Numbers, and nothing points to them:** KM Item Relation.

### Process Automation

**Titles:** Process Step, Process Template.

### Shift Scheduling

**Titles:** Shift Location, Shift Role, Shift Rotation Pattern, Shift Schedule, Shift Template.

**Numbers, and nothing points to them:** Shift Assignment, Shift Availability, Shift Team Assignment.

| Table | What its name shows |
| --- | --- |
| Shift Participant | **A person.** The name, for the same reason |
| Shift Staffing Requirement | The shift's name and the role |
| Shift Worker | **A person.** The name, because a supervisor picks people by name |

### Correspondence and Legal Matters

Columns: [Correspondence and Legal Matters](correspondence-and-legal-columns.md).

**Titles:** Executive Item Type, Legal Date Rule, Legal Matter Type.

**Locked numbers:** Legal Matter.

**Numbers:** Executive Item, Legal Advice, Legal Claim, Legal Demand, Legal Statement.

**Numbers, and nothing points to them:** Counsel Firm, Counsel Request, Executive Assignment Date Change, Executive Item Person, Executive Item Question, Executive Item Review Rule, Executive Package, Executive Reply, Executive Status Update, Hold Notice, Legal Claim Proof, Legal Conflict Check, Legal Evidence Set, Legal Matter Cost, Legal Office Rate, Legal Past Job, Legal Settlement.

| Table | What its name shows |
| --- | --- |
| Counsel Engagement | The matter's number and the firm |
| Counsel Rate | The role and the start date |
| Executive Item Assignment | The item's number and the office |
| Legal Discovery Request | The matter's number and the set's number |
| Legal Filing | The matter's number, the kind and the date |
| Legal Matter Date | The matter's number and the kind of date |
| Legal Matter Party | The role and its own number, such as "Witness 1042" |

### Financial foundation, Contracts and Acquisition

Columns: [Financial foundation, Contracts and Acquisition](financial-columns.md).

**Titles:** Acquisition, Contract Deliverable, Contract Milestone, Contract Performance Standard, Evaluation Factor.

**Numbers:** Contract Performance Issue, Eligibility Check, Financial Posting, Proposal, Purchase Request.

**Numbers, and nothing points to them:** Acquisition Plan, Contract Issue Step, Contract Option, Contract Receipt, Evaluation Finding, Evaluation Team Member, Invoice Line, Market Research, Oversight Designation, Proposal Price, Responsibility Determination, Selection Decision, Vendor Question.

| Table | What its name shows |
| --- | --- |
| Allotment | The fund, the office and the period |
| Award Received | The funder and its award number |
| Contract | The contract's number and the contractor |
| Contract Line | The contract's number and the line's |
| Contract Modification | The contract's number and the modification's |
| Contract Performance Check | The contract's number and the date |
| Invoice | The contract's number and the vendor's invoice number |
| Purchase Request Item | The request's number and the line's |
| Reimbursement Claim | The award's number and the claim's |
| Solicitation | The solicitation's own number |
| Solicitation Amendment | The solicitation's number and the amendment's |

### Grants and Budget

Columns: [Grants and Budget](grants-and-budget-columns.md).

**Titles:** Budget Call, Funding Opportunity, Grant Budget Line, Grant Criterion, Grant Document Requirement, Grant Goal, Requested Budget Change.

**Numbers:** Grant Application, Grant Application Review, Grant Award.

**Numbers, and nothing points to them:** Budget Decision, Budget Question, Grant Criterion Score, Grant Document, Grant Payment Request, Grant Progress Report, Grant Risk Review.

| Table | What its name shows |
| --- | --- |
| Budget Cost Line | The version's name and the line's number |
| Budget Request | The program, the office and the period |
| Budget Request Version | The request's name and the version |

### Adjudication foundation

**Titles:** Calendar Session, Case Type.

**Numbers:** Internal Note.

**Numbers, and nothing points to them:** Access Restriction, Accommodation Request, Appearance, Condition, Delivery, Interpreter Request, Representation.

| Table | What its name shows |
| --- | --- |
| Adjudication Case | **A person.** The caption, such as "Johnson v. Chen". Only the number, once access to the case is limited. |
| Adjudicator Assignment | The case's number and the role |
| Case Order | The case's number and the order's |
| Case Party | **A person.** The name and the role. Only the role and a number, once access to the case is limited. |
| Deadline | The case's number and what's due |
| Decision | The case's number and the kind |
| Docket Entry | The case's number and the entry's |
| Filing | The case's number and the kind |
| Hearing | The case's number and the kind. Not the date, because [a rule writes times in its owner's time zone](../dataverse-notes.md#rules-that-run-inside-a-save). The lookup view shows it. *Changed January 1, 2027, while building.* |
| Motion | The case's number and the kind |

### Court Case Management

**Numbers:** Judgment Award, Protection Order, Service.

**Numbers, and nothing points to them:** Default Request, Fiduciary Report, Mediation, Writ.

| Table | What its name shows |
| --- | --- |
| Bond | The case's number and the bond's |
| Disposition | The case's number and the date |

### Appeals

**Numbers:** Finding, Instruction, Review Petition.

**Numbers, and nothing points to them:** Challenged Finding, Preliminary Question.

| Table | What its name shows |
| --- | --- |
| Issue | The case's number and the issue's |

### Oversight, Audits and Ethics

Columns: [Oversight, Audits and Ethics](oversight-audits-ethics-columns.md).

**Titles:** Audit Plan, Auditable Area, Disclosure Position, Disclosure Report Type, Engagement, Engagement Template, Engagement Template Step, Prohibited Holding.

**Locked numbers:** Oversight File.

**Numbers:** Audit Finding, Disclosed Interest, Disclosure Report, Disclosure Requirement, Outside Activity Request, Oversight Records Request, Oversight Referral, Recommendation.

**Numbers, and nothing points to them:** Advice Request, Audit Report Statement, Conflict Remedy, Disclosure Question, Disclosure Review Note, Engagement Team Member, Ethics Referral, Ethics Reviewer Assignment, Interference, Office Report Figure, Peer Review Case, Recommendation Response, Recovery, Review Note, Serious Problem Report.

| Table | What its name shows |
| --- | --- |
| Audit Report | The report's number and its edition |
| Office Report | The period it covers |
| Peer Review | The other office and the period's end |
| Work Paper | The engagement's title and the paper's number |

### Investigations

**Titles:** Evidence Storage Location, Evidence Type, Investigative Category, Investigative Issue, Investigative Party Role, Investigative Referral Type, Investigative Type.

**Locked numbers:** Investigation, Investigation Intake.

**Numbers:** Evidence Item, Investigation Complainant, Investigation Prosecutive Referral, Reprisal Complaint, Subpoena.

**Numbers, and nothing points to them:** Agency Referral, Assignment, Case Review, Customer Notice, Evidence Access Log, Evidence Custody Record, Evidence Link, Investigation Identity Disclosure, Investigation Interview Participant, Investigation Issue, Investigation Judicial Action, Investigation Location, Investigation Outcome, Investigation Party, Investigation Plan, Investigation Related Cases, Law Enforcement Notice.

| Table | What its name shows |
| --- | --- |
| Investigation Allegation | The investigation's number and the allegation's |
| Investigation Finding | The investigation's number and the finding's |
| Investigation Interview | The investigation's number and the interview's |
| Investigation Report | The investigation's number and the version |

### Workforce foundation: built

**Titles:** Job Classification, Personnel Action Type, Position.

**Numbers:** Personnel Action.

| Table | What its name shows |
| --- | --- |
| Position Assignment | The position's number and the start date. Never the employee. |

### Positions: built

| Table | What its name shows |
| --- | --- |
| Position Description | The position's number and the version |

### Positions, Hiring and Personnel Vetting

Columns: [Positions, Hiring and Personnel Vetting](positions-hiring-vetting-columns.md).

**Titles:** Hiring Assessment Requirement, Hiring Vacancy, Vetting Factor, Vetting Standard.

**Locked numbers:** Vetting Case.

**Numbers:** Applicant Interview, Classification Action, Hiring Application, Hiring Assessment Plan, Hiring Certificate, Hiring Offer, Hiring Request, Hiring Selection, Position Request, Proposed Denial, Trust Determination, Vetting Check, Vetting Eligibility, Vetting Request.

**Numbers, and nothing points to them:** Classification Evaluation, Eligibility Change, Hiring Priority Claim, Hiring Rating, Hiring Reference, Hiring Selection Review, Position Request Item, Pre-Employment Check, Vacancy Review, Vetting Concern, Vetting Standard Check.

| Table | What its name shows |
| --- | --- |
| Hiring Certificate Candidate | The certificate's number and the order |
| Hiring Posting | The vacancy's number and the place |

### Workforce foundation, Personnel and Learning

Columns: [Workforce foundation, Personnel and Learning](personnel-and-learning-columns.md).

**Titles:** Bargaining Unit, Learning Path, Leave Type, Rating Level, Rating Scale, Training Course, Training Objective, Training Requirement, Workforce Audience.

**Locked numbers:** Adverse Action, Employee Accommodation.

**Numbers:** Donated Leave Case, Employee Award, Performance Rating, Service Agreement, Training Assignment, Training Completion, Training Enrollment, Training Request.

**Numbers, and nothing points to them:** Adverse Action Ground, Adverse Action Material, Adverse Action Reply, Award Recipient, Certificate Renewal, Incentive, Learning Path Course, Leave Donation, Medical Documentation, Placement Priority, Probationary Period, Service Milestone, Step Increase, Telework Agreement, Training Course Requirement, Training Requirement Item, Training Session Attendance, Training Session Instructor.

| Table | What its name shows |
| --- | --- |
| Training Instructor | **A person.** The name, which students see anyway |
| Training Session | The course and the start date |

### Performance, Separations, Retirement and Labor Relations

Columns: [Performance, Separations, Retirement and Labor Relations](performance-separations-retirement-labor-columns.md).

**Titles:** Agreement Article, Appraisal Cycle, Appraisal Program, Grievance Procedure, Performance Element, Procedure Step, Retirement Plan.

**Locked numbers:** Grievance.

**Numbers:** Appraisal, Arbitration, Grievance Member, Retirement Case, Retirement Election, Separation.

**Numbers, and nothing points to them:** Clearance Item, Element Rating, Exit Survey, Final Pay Record, Grievance Article, Grievance Step, Handover Item, Performance Note, Progress Review, Remedy Action, Retirement Document, Retirement Estimate, Service Deposit, Survivor Pay Claim, System Request, Unit Status Change.

| Table | What its name shows |
| --- | --- |
| Labor Representative | The role and the unit, such as "Steward, Nurses". Never the person. |
| Service Period | The kind and the start date |

### EEO

**Locked numbers:** EEO Complaint, Request For Resolution.

**Numbers:** EEO Relief, EEO Settlement, EEO Sworn Statement.

**Numbers, and nothing points to them:** EEO Appeal, EEO Claim, Proposed Dismissal.

| Table | What its name shows |
| --- | --- |
| ADR Session | The request's or complaint's number, and the date |
| EEO Investigation | The complaint's number and the kind |
| Final Agency Decision | The complaint's number and the date |

### Misconduct

**Locked numbers:** Misconduct Report.

**Numbers:** Corrective Action Decision.

**Numbers, and nothing points to them:** Discipline Appeal, Interim Measure, Misconduct Access Grant, Misconduct Statement.

| Table | What its name shows |
| --- | --- |
| Misconduct Allegation | The report's number and its own number |
| Misconduct Inquiry | The report's number and the kind |
| Misconduct Party | The role and its own number |

### Public services

Columns: [Public services](public-services-columns.md).

**Titles:** Benefit Season, Benefit Type, Civil Rights Rule, Contact Topic, Eligibility Rule.

**Locked numbers:** Benefit Filing, Civil Rights Case.

**Numbers:** Benefit Award, Benefit Decision, Benefit Evidence, Benefit Representative, Contact Handoff, Financial Item, Household Member, Public Contact.

**Numbers, and nothing points to them:** Agreement Report, Agreement Term, Calculation Line, Callback, Civil Rights Evidence, Civil Rights Mediation, Counted Member, Debt Person, Eligibility Result, Identity Check, Possible Duplicate, Proposed Change, Service Complaint, Statement Of The Case, Supplier Answer, Verification Item.

| Table | What its name shows |
| --- | --- |
| Allegation | The case's number and its own. Never the basis. |
| Benefit Calculation | The issue's name and the period |
| Benefit Interview | The filing's number and the date |
| Benefit Issue | The filing's number and the benefit |
| Benefit Supplier | The supplier's account |
| Civil Rights Party | The role and its own number |
| Data Request | The case's number and the date sent |
| Household Bill | The filing's number and the kind of bill |

### Permits, Inspections and Licensing

Columns: [Permits, Inspections and Licensing](regulatory-columns.md).

**Titles:** Approved Course, Authorization Requirement, Authorization Type, Inspection Checklist Item, Inspection Program, Inspection Type, License List, Office Area, Outreach Activity, Permit Project, Regulatory Deadline.

**Numbers:** Authorization, Discipline Report, Enforcement Case, Inspection Evidence, License Qualification, Past Record Question, Regulatory Application, Regulatory Complaint, Regulatory Hold, Regulatory Inspection, Violation, Violation Notice.

**Numbers, and nothing points to them:** Applicant Request, Application Party, Application Pause, Application Requirement, Application Site, Background Check, Case Stage, Daily Closeout, Education Audit, Enforcement Case Referral, Enforcement Hearing, Enforcement Step Rule, Evidence Handoff, Exam Change Request, Exam Seat, Fitness Exam, Group Message, Inspection Review, License Private Detail, License Proof, License Relationship, Monitoring Check, Outside License, Past Offense, Penalty Rule, Public License Document, Renewal Permission, Sanction Guide, Site Risk Rating, Violation Notice Delivery, Visit Date Offer, Visit Frequency Rule.

| Table | What its name shows |
| --- | --- |
| Accepted Course Provider | The provider's name |
| Authorization Condition | The authorization's number and the condition's |
| Enforcement Case Party | The role and its own number |
| Enforcement Sanction | The case's number and the kind |
| Exam Sitting | The exam, the place and the date |
| Inspected Part | The inspection's number and the part's label |
| Inspection Result | The inspection's number and the item's |
| Plan Review | The submission's name and the discipline |
| Plan Review Comment | The review's name and the comment's number |
| Plan Submission | The application's number and the round |


## What's left out

- **157 built tables** that the approved designs remove or replace, or that we haven't decided about. Event Management, Gamification and Request Tracker are in that group, and keep the names they have. *Changed January 1, 2027:* [Event Management](event-management-columns.md) and [Request Tracker](request-tracker-columns.md) now say what their own names show.
- **The 270 tables decided earlier.** Each columns page written since December 31, 2026 says what its names show.

## Decisions

Every decision is approved.

1. **Adopt the four kinds and the rules under them,** and add them to the design conventions. *Approved.*
2. **Let the name column number itself.** *Approved.* This changes the approved pages, which copy the number with a rule.
3. **Keep the locked number and the rule** for the 16 tables above. *Approved.*
4. **Skip the rule for a table nothing points to,** including 72 that the approved pages gave parts. *Approved.*
5. **Let five more tables show a person's name.** *Approved.*
6. **Take the names off a limited case and its parties.** *Approved.*
7. **Show identifying columns in every lookup view.** *Approved.*
8. **Add the 12 columns,** and change the six flows when their modules are next built. *Approved.*
9. **Use the names in the lists above.** *Approved.*

## What hasn't been checked

- *Tested the same day.* **A name column can number itself, and a rule can build a name from a parent's number.** The [test](name-columns-test.md) also found that a limited case's parties need a flow.
- **The label.** Microsoft's page says [a name column's label can't be changed](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-edit-entities-portal) after the table is saved. The [test](name-columns-test.md#numbers) changed one through the Web API, so built tables can get the right label too.
- **Who points to what.** I counted lookups with a script that reads the columns pages and the built solutions. It may have missed a few that are described in a sentence. An action item or an email can also point to almost anything.
- **Names made by the limited-case rule.** Older copies of a caption, such as in an email's subject, stay as they were.
