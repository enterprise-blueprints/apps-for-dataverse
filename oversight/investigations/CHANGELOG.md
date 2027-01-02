# Investigations Changelog

## Unreleased

### Added
- Investigations' records work with the Records Management Shared feature. It requires Records Management 1.0.0.3, so install that first.
- Lookups: Investigation on Records Management's Retention Record and Records Search, and Investigation Report on its Public Release.
- A Records tab on the Investigation form, with its retention records and records searches. The Investigation Report form lists its public releases.
- Flow, saved off: Investigations - Start a Closed Case's Retention, which starts an investigation's retention period when it's closed and stops it when it's reopened.

### Changed
- **Breaking:** Evidence Item's Evidence Number (`appbase_evidencenumber`) and Subpoena's Subpoena Number (`appbase_subpoenanumber`) are gone. The record's name is now that number. To upgrade an installation that has records:
  1. Before upgrading, copy each Evidence Number and Subpoena Number to the record's Name, because the upgrade deletes both columns. Keep the old names in the evidence item's Description or the subpoena's Records Requested if you need them.
  2. After upgrading, add everyone who uses the app to the Investigations - Case Numbers field security profile.
  3. Copy each investigation's and intake's Name to its Short Title, before anyone changes either the name or the number. That change turns the name into the number.
- An investigation's and an intake's number fills itself in, such as INV-2027-1000, and nobody can change it. A rule copies it to the name, because other records show the name to people who can't open the case. The old name's words go in the new Short Title column.
- Field security profile: Investigations - Case Numbers, which shows the numbers and lets people start cases. Everyone who uses the app needs it.
- Twenty-two tables, such as evidence items, subpoenas, parties and referrals, number themselves, such as PT-01000, so a list on another record no longer shows a person. Rules name allegations, findings, interviews and reports after the investigation's number and their own number or version, and those allegations, findings and interviews number themselves. Records that are there keep their names until someone changes a column the name comes from.
- The 83 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.

### Fixed
- Lists of 18 tables, such as assignments, subpoenas and referrals, inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.

## [3.0.0.0] - 2026-12-22

### Changed
- **Breaking:** Investigation's Lead Investigator (`appbase_leadinvestigator`, a contact) is replaced by Lead Agent (`appbase_leadagent`, a user), which the assignment flow fills in from the case's open assignment whose role is Lead Agent, and clears when that assignment ends. Lead Agent is read-only on the form. Upgrade: before upgrading, record each case's lead investigator as an assignment with the role Lead Agent; the flow then sets Lead Agent. The column's values are lost when it's removed.

### Added
- Semiannual Report (`appbase_InvestigationSemiannualReport`): the office's report of its results for a six-month period, with its due dates, the dates it was signed and sent to the agency head and Congress, the counts the law asks for (reports issued, referrals, indictments, convictions, recoveries, senior employee cases, retaliation findings, records refusals and serious problem reports), how each count was made, and what the agency did about each retaliation finding. The counts are entered by hand for now.
- Serious Problem Report (`appbase_InvestigationSeriousProblemReport`): the report of a particularly serious or flagrant problem a case revealed, with the dates it went to the agency head and to Congress, the 7-day due date and the agency head's comments.
- Interference (`appbase_InvestigationInterference`): an attempt by the agency to limit or delay the office's work, such as records refused, access restricted or a budget limit, with the agency's reason, for the semiannual report. It can link the case and the records request it started with.
- Peer Review (`appbase_InvestigationPeerReview`) and Peer Review Case (`appbase_InvestigationPeerReviewCase`): another office's review of the investigations, with its rating, the cases closed and sampled, and each sampled case with any exception found. Peer Review has activities turned on, so each recommendation is a Core Action Item regarding the review, with an owner and a due date.
- New choices: Investigation Semiannual Report Status, Investigation Interference Type and Investigation Peer Review Rating. Peer Review Case uses Core's Yes No.
- An Oversight group in the app's navigation holds semiannual reports, serious problem reports, interference and peer reviews. The investigation form's Case Management tab lists the case's serious problem reports and interference.
- Views: Serious Problem Reports Awaiting Congress and Ongoing Interference.
- Serious problem reports and interference are shared with an investigation's Case Team. Special Agents read the serious problem reports on their cases, and record interference. Special Agents in Charge have all five tables across the business unit, and the shared Activity privileges at business unit depth, for the recommendations.
- Sample data: three semiannual reports, two serious problem reports, two interference entries, and a peer review with two sampled cases and two recommendations. Requires Core's sample data for the peer reviewing office.
- Subpoena (`appbase_InvestigationSubpoena`): a demand for documents from a person or company outside the government, with its recipient, the records demanded, counsel's review, the signature, and the served, due and complied dates. Financial Institution flags a bank or card issuer, whose customers are owed a notice.
- Customer Notice (`appbase_InvestigationCustomerNotice`): the Right to Financial Privacy Act notice to a bank customer whose records a subpoena seeks, with how and when it went out, the objection due date, any challenge and its result, a court-ordered delay, and any sharing of the records with another agency.
- Records Request (`appbase_InvestigationRecordsRequest`): a request to an agency office for records or help, with its status, due date and the date a refusal was reported to the agency head.
- Case Review (`appbase_InvestigationCaseReview`): a supervisor's quarterly check of a case, with the decision (continue, reassign, add resources or escalate), next steps and the next review date.
- Assignment (`appbase_InvestigationAssignment`): one agent's time on a case and their role on it, so reassignments keep their history.
- Conflict Declaration (`appbase_InvestigationConflictDeclaration`): an agent's statement about conflicts of interest with a case's people, and whether they were recused.
- Law Enforcement Notice (`appbase_InvestigationLawEnforcementNotice`): a notice to or from another law enforcement agency about a criminal case both could investigate, such as the notice to the FBI within 30 days of opening one.
- New choices: Investigation Subpoena Status, Investigation Records Request Status, Investigation Notice Challenge Result, Investigation Review Decision, Investigation Assignment Role and Investigation Notice Reason. Customer Notice uses Core's Delivery Method, Law Enforcement Notice uses Core's Referral Direction, and the yes or no columns use Core's Yes No.
- A Case Management tab on the investigation form lists the case's assignments, conflict declarations, case reviews, subpoenas, records requests and law enforcement notices, and a Case Management group in the app's navigation holds all seven tables.
- Views: Subpoenas Awaiting Compliance, Customer Notices With Objection Period Open, Overdue Records Requests, and Cases Due for Review, which lists open cases with no case review in the last 90 days.
- The new records are shared with an investigation's Case Team, and customer notices with the people who can see their subpoena. Special Agents work subpoenas, customer notices, records requests, conflict declarations and law enforcement notices on their cases and read case reviews and assignments. Special Agents in Charge have all seven across the business unit.
- A cloud flow, Investigations - Add Assigned Agents to the Case Team, adds an assignment's agent to the case's Case Team while the assignment is open, and takes them off when End Date is filled in or the assignment is deactivated. It also keeps the case's Lead Agent set. It uses Core's Dataverse connection reference, so it needs Core 1.5.0.0 or later. On import, pick a Dataverse connection for that reference whose user can share investigations; the flow runs as that user.
- Sample data: subpoenas, a customer notice, records requests, case reviews, assignments, conflict declarations and law enforcement notices on the sample cases. Requires Core's sample data for First County Bank, the FBI field office and the Inspector General.

## [2.1.0.0] - 2026-12-22

### Added
- Reprisal Complaint (`appbase_InvestigationReprisalComplaint`): a complaint from an employee of a contractor or grantee who says they were harmed for reporting wrongdoing. It records the employer and the contract or grant, the protected disclosure and whom it was made to, the harm, the screening decision, the findings with their deadline and any agreed extension, and the agency head's decision with the relief ordered, compliance, enforcement and court dates. A Legal Authority lookup names the law that sets its deadlines, which are plain dates rather than calculated ones, because state and local laws set different clocks.
- Reprisal Complaint is a child of Investigation Complainant: sharing, assigning or deleting a complainant does the same to its reprisal complaints, so they're visible to exactly the people who can see the complainant, including the complainant's access team.
- New choices: Investigation Reprisal Status (Received, Investigating, Not Investigated, Findings Reported, Decided), Investigation Disclosure Recipient, Investigation Reprisal Decline Reason and Investigation Reprisal Relief. Finding Result uses Core's choice.
- Investigation Corrective Action: Reprisal Complaint, for action taken against officials after a reprisal finding.
- Forms, views and navigation for reprisal complaints, including Open Reprisal Complaints and Reprisal Complaints With Findings Due Within 30 Days, and Reprisal Complaints subgrids on the complainant and investigation forms.
- Icons for Reprisal Complaint, Investigation Complainant, Investigation Identity Disclosure, Investigation Prosecutive Referral and Investigation Judicial Action.
- Sample data: three reprisal complaints, one being investigated with an agreed extension, one declined and one decided with relief ordered. Requires Core's sample data for the whistleblower law and the agreements.
- Security roles: Investigations - Hotline Analyst, Whistleblower Protection Coordinator, Special Agent, Special Agent in Charge and Agency Action Official. Give each user Basic User and Core's Core - User as well, which comes with Core 1.4.0.0. The Investigations app is mapped to the five roles. See the design notes for what each one reaches.
- Investigation has access teams, with an Investigation Case Team template (read, write, append and append to) and a Case Team grid on the General tab of its form.

### Changed
- Sharing an investigation, including adding someone to its Case Team, now shares the records under it, and so do those under evidence items, interviews and prosecutive referrals: 21 relationships cascade Share, Unshare and Reparent. Complainants, identity disclosures, reprisal complaints, intakes and other investigations don't. Assigning or deleting an investigation still leaves its records alone.

## [2.0.0.0] - 2026-12-22

### Removed
- **Breaking:** Investigation Intake no longer has Reporter Person, Reporter Contact, Reporter Name or Reporter Account. Anyone who could read an intake could see who made the complaint. Record the person who complained as an Investigation Complainant instead. Upgrading deletes these columns and their data, so copy any reporter details into complainant records before you upgrade.
- **Breaking:** Investigation Intake no longer has Screening Status, which repeated Intake Status. Screening Date, Screened By and Screening Notes stay.
- **Breaking:** Intake Status loses Under Review, Assigned, Declined and Duplicate. Before you upgrade, change Under Review to Received, Assigned to Screened, and Declined and Duplicate to Closed, with the reason in Disposition.
- **Breaking:** Investigation Case Status loses Intake, Screening, Analysis, Report Writing, Pending Review, Pending Closure, Suspended and Referred Out. Before you upgrade, change Intake and Screening to Opened; Analysis, Report Writing, Pending Review and Suspended to Active; Pending Closure to Reported; and Referred Out to Closed, with Overall Disposition set to Referred. Records you don't change keep the old number but show no label.

- **Breaking:** Investigation Referral no longer has Referral Direction or Adjudication Type. A referral that comes in is an intake, and adjudication type belongs to the new prosecutive referral. Before you upgrade, copy each referral to prosecutors into an Investigation Prosecutive Referral with its adjudication type, and delete it from the referral table.

### Changed
- Investigation Referral is shown as **Agency Referral**, for referrals to an agency office or another authority. Its schema name is unchanged. Its form has an Agency Response tab, and the intake and investigation forms list agency referrals.
- Intake Status follows the library's complaint lifecycle: Received, Screened, Referred, Investigating (formerly Converted to Investigation) and a new Closed.
- Disposition shows the three-way decision: Investigate, Refer, or Close with a reason (Insufficient Evidence, Outside Scope, Duplicate, Already Resolved or No Further Action). Only the labels changed; the values are the same.
- Investigation Case Status follows the library's case lifecycle: Opened (formerly Open), Active (formerly Active Investigation), and new Reported, With Prosecutors and With the Agency values, then Closed.

### Added
- Investigation Complainant: links an intake to the contact who made the complaint, with confidentiality requested and consent to disclose. Access teams are enabled so the agents on a case can be given access. Audited.
- Investigation Identity Disclosure: logs each time a complainant's identity is shared, with the reason, the recipient, consent, notice and who approved it. Audited.
- Main, quick create and quick view forms and views for both, and Complainants and Identity Disclosures in the app's navigation.
- A Complainants subgrid on the intake form, in place of the reporter fields.
- Agency Referral: Intake, because an agency referral starts from the complaint; Inquiry Official; Independence Statement Signed; and a sufficiency review of the agency's response, with Sufficiency Decision (Core's Item Acceptance Status), Sufficiency Decision Date and Steps Still Needed.
- Investigation Prosecutive Referral: a referral of a case to prosecutors, with the prosecutor and office, judicial district, adjudication type, consultation and presented dates, and the prosecution decision (Core's Item Acceptance Status), its date and the declination reason.
- Investigation Judicial Action: each indictment, information, plea, conviction, acquittal, dismissal or sentence on a prosecutive referral, with the subject, using the new Investigation Judicial Action Type choice.
- Investigation Recovery Record: Prosecutive Referral, so restitution and fines link to the prosecution that ordered them.
- Forms, views and navigation for both new tables, and Prosecutive Referrals and Agency Referrals subgrids on the investigation form.
- Investigation Complainant Access: an access team template on Investigation Complainant with read, write and append to. Add the investigators on a case through the Case Access subgrid on the complainant form.
- Sample data: the twelve sample reporters are now complainant records, with one example identity disclosure. Intake and case statuses use the new values. Three referrals to prosecutors are now prosecutive referrals, one with judicial actions and linked recoveries, and the agency referrals link to their intakes and include two sufficiency reviews. Requires Core's sample data for the prosecutors' offices and judicial districts.

## [1.2.1.0] - 2026-05-06

### Added
- Icons: Assigned custom table icons for all Investigations entities

---

## [1.2.0.0] - 2026-04-11

### Added
- Forms: Configured quick create forms for all Investigations entities including streamlined field layouts for rapid data entry
- Subgrids: Configured related subgrids for all applicable Investigations entities to enable comprehensive related record navigation and management

---

## [1.1.0.0] - 2026-03-25

### Added

#### Core Case Management
- Investigation: Created table to track legal matters with case identification, classification, lifecycle status, investigative team assignments, location/jurisdiction details, budget/hours tracking, legal authority references, disposition, and closure documentation
- Investigation Intake: Created table to capture initial allegations and referrals with reporter details, screening workflow, disposition tracking, and conversion to formal investigations
- Investigation Allegation: Created table to document specific claims within cases including subjects, impacted parties, policy/regulation violations, monetary impact, and severity levels
- Investigation Issue: Created table to structure examination questions, policy elements, and control areas with analysis and conclusions
- Investigative Type: Created table to classify investigations by primary taxonomy (Fraud, Misconduct, Safety, Data Breach) with default priorities and review requirements
- Investigative Category: Created table for secondary classification supporting hierarchical categorization and reporting
- Investigation Related Cases: Created table to link cases together with relationship types (duplicate, predecessor, parallel, systemic)

#### Parties & Locations
- Investigation Party: Created table to manage persons and organizations involved in cases with roles, confidentiality levels, contact tracking, and protection status
- Investigative Party Role: Created table to define allowable party roles (subject, witness, etc.) with notification requirements
- Investigation Location: Created table to track physical and virtual locations relevant to cases with access details and relevance documentation

#### Planning & Work
- Investigation Plan: Created table to document scope, objectives, methodology, milestones, resource requirements, risk considerations, and approval workflow

#### Evidence Management
- Evidence Item: Created table to catalog collected materials with chain-of-custody verification, digital hash tracking, storage locations, and security classifications
- Evidence Type: Created table to classify evidence by category with special handling and retention requirements
- Evidence Link: Created table to associate evidence with allegations, issues, interviews, findings, and tasks
- Evidence Custody Record: Created table to maintain chain-of-custody audit trail documenting transfers, handling, condition changes, and seal integrity
- Evidence Access Log: Created table to track who viewed, downloaded, or accessed evidence items with IP addresses and audit details
- Evidence Storage Location: Created table to define physical and digital storage facilities with access controls, custodians, and security levels

#### Interviews
- Investigation Interview: Created table to manage interview sessions with scheduling, recording authorization, transcripts, key statements, and follow-up tracking
- Investigation Interview Participant: Created table to link participants to interviews with roles (interviewer, witness, observer, counsel) and attendance confirmation

#### Analysis & Results
- Investigation Finding: Created table to document formal conclusions regarding allegations/issues with substantiation status, evidence summary, monetary impact, and referral requirements
- Investigation Recommendation: Created table to propose corrective actions with management responses, implementation status, estimated costs, and priority tracking
- Investigation Corrective Action: Created table to assign and track remediation actions with owners, due dates, verification workflow, and progress documentation
- Investigation Outcome: Created table to capture overall case resolution with disposition summary, statistics on substantiated allegations, lessons learned, and approval workflow
- Investigation Recovery Record: Created table to track recovered funds, assets, restitution, and recoveries with payment references and disposition details

#### Reporting & External Coordination
- Investigation Report: Created table to manage formal written reports with version control, distribution tracking, approval workflow, and security classification
- Investigation Referral: Created table to record referrals to/from internal and external entities with response tracking and status management
- Investigative Referral Type: Created table to define referral categories (Legal, Law Enforcement, Regulator, HR) with standard response times

#### Choice Fields
- Investigation Status: Configured choice field (Intake, Screening, Open, Active Investigation, Analysis, Report Writing, Pending Review, Pending Closure, Closed, Suspended, Referred Out)
- Investigation Intake Status: Configured choice field (Received, Under Review, Screened, Assigned, Converted to Investigation, Declined, Referred, Duplicate)
- Investigation Screening Status: Configured choice field (Pending Screening, Under Review, Approved for Investigation, Declined, Referred)
- Investigation Intake Disposition: Configured choice field (Proceed with Investigation, Decline - Insufficient Evidence, Decline - Outside Scope, Refer to Other Entity, Duplicate Case, Already Resolved, Administrative Closure)
- Investigation Allegation Type: Configured choice field (Fraud, Theft, Misuse of Resources, Conflict of Interest, Ethics Violation, Safety Violation, Security Breach, Policy Violation, Misconduct, Discrimination, Harassment, Retaliation, Quality Defect, Environmental Violation)
- Investigation Allegation Status: Configured choice field (Pending Investigation, Under Investigation, Substantiated, Unsubstantiated, Inconclusive, Not Investigated, Withdrawn)
- Investigation Issue Type: Configured choice field (Policy Compliance, Control Effectiveness, Procedural Adherence, Documentation Adequacy, Authorization, Accountability, Transparency)
- Investigation Location Type: Configured choice field (Incident Site, Interview Location, Evidence Location, Subject Location, Facility, System Environment)
- Investigation Evidence Status: Configured choice field (Collected, In Custody, Under Analysis, Released, Archived, Destroyed)
- Investigation Evidence Category: Configured choice field (Documentary, Physical, Digital, Testimonial, Demonstrative)
- Investigation Evidence Link Type: Configured choice field (Supports Allegation, Contradicts Allegation, Relevant to Issue, Discussed in Interview, Basis for Finding, Referenced in Task)
- Investigation Custody Event Type: Configured choice field (Initial Collection, Transfer, Analysis, Viewing, Copying, Return, Release, Archival, Destruction)
- Investigation Interview Type: Configured choice field (Subject Interview, Witness Interview, Expert Interview, Follow Up Interview, Recorded Statement)
- Investigation Interview Participant Role: Configured choice field (Primary Interviewer, Co-Interviewer, Witness, Subject, Legal Counsel, Observer, Interpreter)
- Investigation Finding Type: Configured choice field (Allegation Finding, Policy Finding, Control Finding, Compliance Finding, Systemic Finding)
- Investigation Recommendation Type: Configured choice field (Disciplinary Action, Process Improvement, Policy Change, Control Enhancement, Training, System Modification, Management Action)
- Investigation Corrective Action Type: Configured choice field (Immediate Correction, Process Change, Policy Update, Training, Disciplinary Action, System Enhancement, Monitoring)
- Investigation Outcome Type: Configured choice field (Administrative Closure, Investigative Completion, Referral, Settled, Withdrawn)
- Investigation Overall Disposition: Configured choice field (Substantiated, Partially Substantiated, Unsubstantiated, Inconclusive, Unfounded, Referred, Administrative Closure)
- Investigation Recovery Type: Configured choice field (Monetary Recovery, Asset Recovery, Restitution, Fee or Penalty, Civil Settlement, Cost Savings)
- Investigation Recovery Status: Configured choice field (Identified, Pending Collection, Partial Recovery, Fully Recovered, Uncollectible, Written Off)
- Investigation Recovery Method: Configured choice field (Payment, Payroll Deduction, Asset Seizure, Legal Settlement, Insurance Claim, Voluntary Return)
- Investigation Referral Category: Configured choice field (Internal Department, Legal Counsel, Law Enforcement, Regulatory Agency, Inspector General, Human Resources, External Auditor)
- Investigation Adjudication Type: Configured choice field (Administrative, Civil, Criminal, Not Applicable)

#### User Interface Configuration
- Investigation: Configured baseline Main form and Active view
- Investigation Intake: Configured baseline Main form and Active view
- Investigation Allegation: Configured baseline Main form and Active view
- Investigation Issue: Configured baseline Main form and Active view
- Investigative Type: Configured baseline Main form and Active view
- Investigative Category: Configured baseline Main form and Active view
- Investigation Related Cases: Configured baseline Main form and Active view
- Investigation Party: Configured baseline Main form and Active view
- Investigative Party Role: Configured baseline Main form and Active view
- Investigation Location: Configured baseline Main form and Active view
- Investigation Plan: Configured baseline Main form and Active view
- Evidence Item: Configured baseline Main form and Active view
- Evidence Type: Configured baseline Main form and Active view
- Evidence Link: Configured baseline Main form and Active view
- Evidence Custody Record: Configured baseline Main form and Active view
- Evidence Access Log: Configured baseline Main form and Active view
- Evidence Storage Location: Configured baseline Main form and Active view
- Investigation Interview: Configured baseline Main form and Active view
- Investigation Interview Participant: Configured baseline Main form and Active view
- Investigation Finding: Configured baseline Main form and Active view
- Investigation Recommendation: Configured baseline Main form and Active view
- Investigation Corrective Action: Configured baseline Main form and Active view
- Investigation Outcome: Configured baseline Main form and Active view
- Investigation Recovery Record: Configured baseline Main form and Active view
- Investigation Report: Configured baseline Main form and Active view
- Investigation Referral: Configured baseline Main form and Active view
- Investigative Referral Type: Configured baseline Main form and Active view

### Changed
- 
