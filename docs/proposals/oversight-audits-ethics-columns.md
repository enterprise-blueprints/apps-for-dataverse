# Columns: Oversight, Audits and Ethics

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Oversight design](oversight.md) · [Core's columns](core-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Access test](access-test.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved all twelve decisions the same day.** Nothing here is built. It covers step 4 of the build order: the Oversight foundation, and the first rounds of Audits and Ethics. That's 36 tables and 485 columns, counting what [writing the library's Ethics domain](#what-writing-ethics-adds) and [testing it](#what-testing-ethics-adds) added.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design mostly holds.** Three tables are new, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **An agency's answers get their own table.** Agencies report on a recommendation again and again, so one answer column would lose the history. It also keeps what the agency writes apart from what the auditor decides.
- **The office's figures become rows.** Congress rewrote the federal list in 2022, and a state office counts other things.
- **Filing rules become a list.** Due dates, review days and late fees differ by state and by kind of report. The design said they had to be data, and had no table for them.
- **A referral never shows the file it led to.** Otherwise, asking "is there an investigation?" would give away the answer.
- **This answers an open question:** [who sees the shared records](#who-sees-what).

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account. **M** means the column exists today, sometimes under another name. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. A user or team owns every table here, except the ones marked as the agency's.

## The Oversight foundation

Eight tables move from Investigations, and four are new. Every part of a file has the same owner as the file, unless its table says otherwise.

### Oversight File

New. One investigation, audit or other review. **Its name is only a number, and it doesn't say what it's about.**

| Column | Type | Notes |
| --- | --- | --- |
| Oversight File Type, R | New choice | Investigation, Audit, Inspection, Evaluation, Other Review |
| Organization Unit, R | Lookup | The office doing the work |
| Opened Date, R | Date | |
| Closed Date | Date | |
| Oversight File Status, R | New choice | Open, On Hold, Closed |
| Started From Referral | Lookup to Oversight Referral | Only people on this file can see the link |

### Recommendation

It has 19 columns today. **The auditor who follows it up owns it.** The official it's addressed to gets it by sharing, once the report is issued.

| Column | Type | Notes |
| --- | --- | --- |
| Oversight File, M | Lookup | Blank when an outside auditor made it |
| Recommendation Number, R | Text | |
| Recommendation Text, R, M | Long text | |
| Recommendation Type, M | Choice, moved as it is | |
| Priority, M | Core's Priority | |
| Is Significant | Yes or no | Some states' yearly reports list only these |
| Addressed To Organization Unit, M | Lookup | |
| Addressed To Account | Lookup to Account | When a state auditor reviews another government |
| Addressed To Person, P | Lookup to Contact | The official who has to answer |
| Issued Date, M | Date | |
| Decision Due Date, M | Date | |
| Management Decision, R | New choice | Waiting, Agreed, Partly Agreed, Disagreed |
| Decision Date | Date | |
| First Target Date | Date | Copied once, then locked |
| Target Date | Date | |
| Questioned Cost | Money | |
| Unsupported Cost | Money | The part of it that lacks paperwork |
| Better Use Amount | Money | What the agency could save or spend better |
| Disallowed Amount | Money | What the agency agreed it shouldn't have paid |
| Better Use Agreed Amount, Better Use Completed Amount | Money | |
| Office Disagrees | Yes or no | The office doesn't accept the agency's decision |
| Waiting On | New choice | Money, Appeal Or Court, New Law, Something Else |
| Settlement Decision | Long text | How the follow-up official settled a disagreement, and why |
| Settled By, P | Lookup to User | |
| Settled Date | Date | |
| Recommendation Status, R, M | New choice, Oversight Recommendation Status | Draft, Waiting For Decision, In Disagreement, Fix Under Way, Closed |
| Closure Reason | New choice | Done, Done Another Way, Not Accepted, No Longer Applies, Partly Done And Stopping, Repeated Later |
| Closure Evidence | Long text | Required for the first two |
| Closed By, P | Lookup to User | |
| Closed Date | Date | |
| Repeats Recommendation | Lookup | The earlier one it repeats |
| Outside Number | Text | An outside auditor's own number |
| First Reported Year | Whole number | |
| Is Public | Yes or no | |

**The amounts are here and not on the finding.** The agency decides on each recommendation, and federal law counts the money by those decisions. Keeping amounts in both places would count them twice.

**"Past due" isn't a status.** Views work it out from the target date.

### Recommendation Response

**New, and not in the design.** One thing the agency tells the office about a recommendation, and what the office makes of it. **The agency's official owns it until they send it.** Then the auditor does, and the official can still read it.

| Column | Type | Notes |
| --- | --- | --- |
| Recommendation, R | Lookup | |
| Recommendation Response Type, R | New choice | Comment On The Draft, Decision, Changed Decision, New Date, Progress, Ready To Close |
| Management Decision | The new choice above | For the first two |
| Response Details, R, M | Long text | The plan, the reason for disagreeing, or why the date moved |
| New Target Date | Date | |
| Disallowed Amount, Better Use Agreed Amount | Money | |
| Document | Lookup to Core's Document | The proof |
| Responded By Person, R, P, M | Lookup to Contact | Some officials work for another government and never sign in |
| Sent Date, M | Date | It's locked from here on |
| Office Answer | New choice | Accepted, More Needed, Not Accepted |
| Office Answer Details | Long text | |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |

**Once the office accepts it, a flow copies the decision, the date and the amounts** to the recommendation. The work itself stays in Core's Corrective Action.

### Recovery

It has 17 columns today.

| Column | Type | Notes |
| --- | --- | --- |
| Oversight File, M | Lookup | |
| Recommendation | Lookup | |
| Owed By Person, P, M | Lookup to Contact | |
| Owed By Account, P, M | Lookup to Account | |
| Recovery Type, R, M | Choice, changed | Money, Property, Restitution, Fine Or Penalty, Civil Settlement. "Cost Savings" goes, since Better Use covers it. |
| Property Description, M | Long text | |
| Amount Owed, M | Money | |
| Agreed Date | Date | |
| Receivable Number, M | Text | The finance office's own number |
| Recorded Date, M | Date | When finance recorded the debt |
| Collected Amount, Offset Amount, Property Value, Written Off Amount, M | Money | |
| Recovery Status, R, M | Choice, changed | Identified, Collecting, Partly Recovered, Recovered, Written Off |
| Closed Date | Date | |
| Document, M | Lookup to Core's Document | |

**It holds a number and totals, not a link to the debt.** Finance collects the money, often in its own system. An agency that uses [Fees and Debts](fees-and-debts-columns.md) puts that debt's number here, so the foundation doesn't need the feature.

### Oversight Records Request

It has 8 columns today. "Records Request" would be confused with Public Records, which has a Records Request Message, Pause and Track.

| Column | Type | Notes |
| --- | --- | --- |
| Oversight File, M | Lookup | |
| Organization Unit, M | Lookup | Who was asked |
| Asked Account | Lookup to Account | |
| Asked Person, P | Lookup to Contact | |
| Records Requested, R, M | Long text | |
| Sent Date, M | Date | |
| Due Date, R, M | Date | |
| First Due Date | Date | The date first set, copied and locked |
| Delay Reason | Long text | |
| Received Date, M | Date | |
| Request Status, R, M | Choice, moved as it is | |
| Escalated Date | Date | When it went to a supervisor |
| Reported To Agency Head Date, M | Date | |

### Interference

It has 9 columns today, and keeps them all.

| Column | Type | Notes |
| --- | --- | --- |
| Oversight File, M | Lookup | Blank when it's about the whole office, such as its budget |
| Interference Type, R, M | Choice, moved as it is | |
| Description, R, M | Long text | |
| Agency Reason, M | Long text | |
| Oversight Records Request, M | Lookup | |
| Start Date, End Date, M | Date | |
| Recorded By, P, M | Lookup to User | |
| Office Report, M | Lookup | The report it goes in |

### Serious Problem Report

It has 9 columns today. The file stops being required, because the law doesn't limit these reports to investigations.

| Column | Type | Notes |
| --- | --- | --- |
| Oversight File, M | Lookup | |
| Description, R, M | Long text | |
| Supporting Facts, M | Long text | |
| Drafted By, P, M | Lookup to User | |
| Sent To Agency Head Date, M | Date | |
| Agency Head Comments, M | Long text | |
| Forwarding Due Date, M | Date | Seven days later, for a federal agency |
| Forwarded Date, M | Date | To Congress or the legislature |
| Office Report, M | Lookup | |

### Office Report

The Semiannual Report, with 24 columns today. **The office's head owns it.** Core's [Required Report](core-columns.md#required-report) holds the period, the due date, who gets it, when it went and where it's posted.

| Column | Type | Notes |
| --- | --- | --- |
| Required Report, R | Lookup to Core's Required Report | |
| Office Report Status, R, M | Choice, changed | Drafting, Figures Checked, Signed, Sent To Agency Head, Sent |
| Main Problems | Long text | |
| Retaliation Details, M | Long text | What happened to officials who retaliated |
| Peer Review, M | Lookup | The latest one of this office |
| Signed By, P | Lookup to User | |
| Signed Date, M | Date | |
| Agency Head Due Date, M | Date | |
| Sent To Agency Head Date, M | Date | |
| Agency Head Comments, M | Long text | |

### Office Report Figure

**New, and not in the design.** One number in the report. It replaces 11 number columns, and audits would need more.

| Column | Type | Notes |
| --- | --- | --- |
| Office Report, R | Lookup | |
| Figure Code, R | Text | The same from one report to the next, so they can be compared |
| Report Section | Text | |
| Figure Count | Whole number | |
| Figure Amount | Money | |
| Counting Method, M | Long text | The law asks for it |
| Counted Date | Date | |
| Checked By, P | Lookup to User | |

A flow counts what it can from the records, and people type the rest. **Signing the report locks its figures.**

### Peer Review

It has 9 columns today. It now covers the reviews this office does of others, because its report has to list those too.

| Column | Type | Notes |
| --- | --- | --- |
| Peer Review Direction, R | New choice | Of This Office, By This Office |
| Peer Review Type, R | New choice | Audits, Investigations, Inspections And Evaluations |
| Other Office Account, R, P, M | Lookup to Account | |
| Period Start Date, Period End Date, M | Date | |
| Files Closed, Files Sampled, Exceptions Found, M | Whole number | |
| Peer Review Rating, M | Choice, changed | Compliant, Noncompliant, Pass, Pass With Deficiencies, Fail |
| Issued Date, M | Date | |
| Open Recommendations | Long text | For the other office's. This office's own are Corrective Actions. |
| Document, M | Lookup to Core's Document | |

### Peer Review Case

It has 4 columns today, and keeps them.

| Column | Type | Notes |
| --- | --- | --- |
| Peer Review, R, M | Lookup | |
| Oversight File, R, M | Lookup | |
| Exception Found, M | Yes or no | |
| Exception Details, M | Long text | |

### Oversight Referral

New. A matter one side sends the other, or a question before starting. **The side that has to answer owns it.** The sender can still read it.

| Column | Type | Notes |
| --- | --- | --- |
| Oversight Referral Type, R | New choice | Possible Fraud, Weak Control, Check Before Starting, Other |
| Oversight File | Lookup | The sender's file, if there is one. Blank when an investigation sends it, so the audit side can't tell that a case exists. |
| Sent To Organization Unit, R | Lookup | |
| Matter Details, R | Long text | |
| Sent By, R, P | Lookup to User | |
| Sent Date, R | Date | |
| Needed By Date | Date | |
| Referral Answer | New choice | Accepted, Not Accepted, Proceed, Wait, Talk To Us |
| Check Again Date | Date | For Wait |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |

**There's no reason and no link to the other side's file, on purpose.** The new file points back to the referral instead, and only its own team can see that.

### What it adds to Core's tables

| Core table | New lookups |
| --- | --- |
| Time Entry | Oversight File |
| Corrective Action | Recommendation, Peer Review |

## What changes in Investigations

| Change | Why |
| --- | --- |
| Investigation gets a lookup to its Oversight File | |
| The eight tables move, and Corrective Action goes to Core | [Approved](oversight.md#decisions) |
| Investigations adds its own lookups back: Investigation Finding on Recommendation and Recovery, Prosecutive Referral on Recovery, and Reprisal Complaint and Investigation Finding on Corrective Action | A lower layer can't point up |
| Its conflict declaration merges into Core's, with a lookup to the investigation | [Approved](oversight.md#investigations) |
| Actual Hours goes | Time Entry counts them |
| Three roles, the app and its navigation point to the new tables | They name the old ones today |

**Finding names have to stay plain.** An official who can open a recommendation sees its finding's name, though not the finding.

## Audits

### Auditable Area

An auditor owns it.

| Column | Type | Notes |
| --- | --- | --- |
| Organization Unit | Lookup | |
| Account | Lookup to Account | Another government, or a contractor |
| Program | Lookup | |
| Area Description | Long text | |
| Yearly Spending | Money | |
| Inherent Risk | Core's Degree | Before counting any controls |
| Earlier Findings | Whole number | |
| Complaints | Whole number | |
| Risk Score | Decimal | |
| Score Reason | Long text | |
| Scored By, P | Lookup to User | |
| Scored Date | Date | |
| Last Reviewed Date | Date | |
| Is Active | Yes or no | |

### Audit Plan

| Column | Type | Notes |
| --- | --- | --- |
| Fiscal Period, R | Lookup | |
| Plan Summary | Long text | |
| Hours Available | Decimal | |
| Checked With Others Date | Date | When the office made sure nobody else is doing the same work |
| The approval | Four columns | |
| Published Date | Date | |
| Plan URL | Link | |
| Replaces Audit Plan | Lookup | A changed plan is a new one |
| Change Reason | Long text | |

People who comment on a proposed plan use Core's [Review Request](core-columns.md#review-request).

### Engagement

One audit, inspection or evaluation. **The audit manager owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Oversight File, R | Lookup | |
| Audit Plan | Lookup | |
| Auditable Area | Lookup | |
| Engagement Type, R | New choice | Performance Audit, Financial Audit, Compliance Audit, Attestation, Inspection, Evaluation, Follow-up |
| Audit Standard, R | Lookup to Core's Compliance Framework | |
| Organization Unit | Lookup | Who's being reviewed |
| Account | Lookup to Account | |
| Agency Contact Person, P | Lookup to Contact | |
| Is Required | Yes or no | |
| Legal Authority | Lookup | The law that requires it |
| Reason Chosen | Long text | Required when no law asks for it |
| Risk Score When Chosen | Decimal | Copied and locked |
| Objectives, R | Long text | |
| Scope | Long text | |
| Methodology | Long text | |
| Earlier Reviews, Open Proceedings, Fraud Risks | Long text | Each says "none" if there are none, before the plan is approved |
| Engagement Template | Lookup | |
| Template Version | Text | Copied and locked |
| Planned Hours | Decimal | |
| Plan Approved By, P | Lookup to User | |
| Plan Approved Date | Date | |
| Plan Changes | Long text | Each change to the objectives or scope, and why |
| Announced Date | Date | |
| Entrance Meeting Date, Exit Meeting Date | Date | |
| Fieldwork Due Date, Fieldwork Ended Date | Date | |
| Report Due Date | Date | |
| Engagement Status, R | New choice | Planned, Announced, Fieldwork, On Hold, Reporting, Issued, Closed, Canceled |
| Hold Or Cancel Reason | Long text | |

**Open Proceedings needs care.** It says what the agency may know. Anything about an open investigation stays in the referral.

### Engagement Template

The agency owns it.

| Column | Type | Notes |
| --- | --- | --- |
| Engagement Type, R | The new choice above | |
| Audit Standard | Lookup to Core's Compliance Framework | |
| Version Number, R | Text | |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Engagement Template Step

The agency owns it.

| Column | Type | Notes |
| --- | --- | --- |
| Engagement Template, R | Lookup | |
| Step Number, R | Whole number | |
| Template Step Type, R | New choice | Milestone, Test |
| Step Objective | Long text | |
| Risk Tested | Long text | The risk, and the control that should catch it |
| Procedure | Long text | |
| Days From Start | Whole number | |

Choosing a template makes an Action Item for each milestone and a work paper for each test.

### Engagement Team Member

| Column | Type | Notes |
| --- | --- | --- |
| Engagement, R | Lookup | |
| Team Member, R, P | Lookup to User | It gives them access |
| Engagement Role, R | New choice | Manager, Lead, Auditor, Specialist, Independent Checker |
| Conflict Declaration | Lookup to Core's Conflict Declaration | They can't start until it's signed |
| Planned Hours | Decimal | |
| Training Plan | Long text | Required for someone who's short of training |
| Start Date, End Date | Date | |

### Work Paper

**The auditor doing the test owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Engagement, R | Lookup | |
| Work Paper Number, R | Text | |
| Engagement Template Step | Lookup | |
| Test Objective, R | Long text | |
| Risk Tested | Long text | |
| Procedure | Long text | |
| Test Scope | Long text | What was sampled, and how |
| Evidence Source | Long text | |
| Test Result | Long text | |
| Test Conclusion | Long text | |
| Document | Lookup to Core's Document | |
| Due Date | Date | |
| Prepared By, P | Lookup to User | |
| Prepared Date | Date | |
| Reviewed By, P | Lookup to User | Never the person in Prepared By |
| Reviewed Date | Date | It's locked from here on |
| Work Paper Status, R | New choice | Not Started, In Progress, Ready For Review, Returned, Signed Off, Replaced |
| Replaces Work Paper | Lookup | A change after sign-off is a new one |

### Review Note

| Column | Type | Notes |
| --- | --- | --- |
| Work Paper, R | Lookup | |
| Question Text, R | Long text | |
| Asked By, R, P | Lookup to User | |
| Asked Date, R | Date | |
| Answer Text | Long text | |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |
| Settled Date | Date | Set by the reviewer. A work paper can't be signed off with a note still open. |

### Audit Finding

| Column | Type | Notes |
| --- | --- | --- |
| Engagement, R | Lookup | |
| Criteria, R | Long text | What should happen |
| Condition, R | Long text | What does happen |
| Cause | Long text | |
| Effect | Long text | |
| Severity | Core's Severity Level | |
| Legal Authority | Lookup | The rule behind the criteria |
| Repeats Audit Finding | Lookup | |
| Audit Finding Status, R | New choice | Draft, Reviewed, Reported, Dropped |
| Drop Reason | Long text | |

It links to as many work papers as it needs. Audits adds a lookup from Recommendation to the finding and to the report.

### Audit Report

Each draft and each final version is a row.

| Column | Type | Notes |
| --- | --- | --- |
| Engagement, R | Lookup | |
| Report Number | Text | |
| Report Edition, R | New choice | Discussion Draft, Draft For Comment, Final, Corrected Final |
| Version Number, R | Whole number | |
| Document, R | Lookup to Core's Document | |
| Standards Statement | Long text | |
| Information Left Out | Long text | What was withheld from the reader, and why |
| Facts Checked By, P | Lookup to User | Someone outside the team |
| Facts Checked Date | Date | |
| The approval | Four columns | |
| Sent Date | Date | |
| Comments Due Date | Date | |
| Comments Received Date | Date | |
| Comments Document | Lookup to Core's Document | |
| Office Reply To Comments | Long text | |
| Issued Date | Date | |
| Not Published Reason | Long text | The office's report has to explain these |
| Withdrawn Date | Date | |
| Withdrawal Reason | Long text | |

Records Management's Public Release publishes the final report.

### Audit Report Statement

| Column | Type | Notes |
| --- | --- | --- |
| Audit Report, R | Lookup | |
| Page Reference | Text | |
| Statement Text, R | Long text | |
| Work Paper | Lookup | What supports it |
| Statement Check | New choice | Supported, Needs A Change, Not Supported |
| Check Notes | Long text | |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |

## Ethics

**It needs only Core and Records Management,** as approved.

### Disclosure Report Type

**New, and not in the design.** The agency owns it. One kind of report and its rules.

| Column | Type | Notes |
| --- | --- | --- |
| Report Type Code, R | Text | |
| Form Edition | Text | |
| Reports Per Year | Whole number | San Diego's gift report is due twice a year |
| Legal Authority | Lookup | |
| Is Public Report, R | Yes or no | |
| Kept In Other System, R | Yes or no | Such as the federal system, Integrity. We only track the dates. |
| Yearly Due Month, Yearly Due Day | Whole number | |
| New Filer Days, Leaving Days | Whole number | Days to file after starting or leaving. Blank when none is due. |
| Trade Notice Days, Longest Trade Days | Whole number | After the person hears of a trade, and after the trade. Whichever comes first. |
| Longest Extension Days | Whole number | |
| Review Days | Whole number | |
| Question Reply Days | Whole number | |
| Remedy Days | Whole number | |
| Supervisor Reviews First, R | Yes or no | If no, the supervisor never sees the report |
| Late Fee Grace Days | Whole number | |
| Late Fee Amount, Daily Late Fee, Largest Late Fee | Money | |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Disclosure Position

The agency owns it. One job, or one seat on a board, whose holder files.

| Column | Type | Notes |
| --- | --- | --- |
| Disclosure Report Type, R | Lookup | |
| Position Number | Text | A board seat may not have one |
| Position Title, R | Text | |
| Organization Unit | Lookup | |
| Requirement Reason, R | Long text | Copied to the person's Disclosure Requirement |
| What To Report | Long text | California lists it for each position |
| Decided By, P | Lookup to User | |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |
| Last Checked Date | Date | California's state agencies [check their list in odd-numbered years](https://www.fppc.ca.gov/filing-officers/conflict-of-interest-code-rules/state-agencies) |

### Prohibited Holding

The agency owns it. One kind of interest that a law or the agency's own rule forbids.

| Column | Type | Notes |
| --- | --- | --- |
| Holding Description, R | Long text | |
| Legal Authority | Lookup | |
| Who It Covers, R | Long text | |
| Covers Family, R | Yes or no | A spouse and minor children |
| Exceptions | Long text | |
| Days To Report, Days To Give Up | Whole number | [30 and 90 at Housing and Urban Development](https://www.govinfo.gov/content/pkg/CFR-2026-title5-vol3/xml/CFR-2026-title5-vol3-sec7501-104.xml) |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Ethics Reviewer Assignment

The agency owns it. One person's part for one office.

| Column | Type | Notes |
| --- | --- | --- |
| Assigned User, R, P | Lookup to User | |
| Organization Unit, R | Lookup | |
| Disclosure Report Type | Lookup | Blank for all of them |
| Ethics Reviewer Part, R | New choice | Reviews, Certifies, Helps People File |
| Start Date, R | Date | |
| End Date | Date | |

A flow gives a filed report to the reviewer for that office. The person who helps people file gets a list by email of who still has to file. They get no access to the reports.

### Disclosure Requirement

Why one person has to file. **The ethics office owns it.** The design's name, Filing Requirement, sounds like the Adjudication foundation's Filing.

| Column | Type | Notes |
| --- | --- | --- |
| Filer Person, R, P | Lookup to Contact | Some never sign in |
| Disclosure Report Type, R | Lookup | |
| Organization Unit | Lookup | |
| Position Title, R | Text | The module doesn't need the Workforce foundation |
| Disclosure Position | Lookup | Blank when the reason is the person and not the job |
| Requirement Reason, R | Long text | |
| Start Date, R | Date | |
| Ethics Office Told Date | Date | Human resources has 15 days |
| Filer Told Date | Date | |
| End Date | Date | |

A flow makes each year's report from it.

### Disclosure Report

**The filer owns it until they file it.** Then a reviewer does, and the filer can still read it.

| Column | Type | Notes |
| --- | --- | --- |
| Disclosure Requirement, R | Lookup | |
| Filer Person, R, P | Lookup to Contact | |
| Disclosure Report Type, R | Lookup | |
| Report Reason, R | New choice | New Position, Yearly, Leaving, After A Trade, Nomination |
| Position Title, R | Text | Copied and locked |
| Period Start Date, Period End Date | Date | |
| Due Date, R | Date | |
| First Due Date | Date | The date first set, copied and locked |
| Extension Reason | Long text | |
| Extension Approved By, P | Lookup to User | |
| Nothing To Report | Yes or no | |
| Filed Date | Date | The day it arrived. The review clock starts here. |
| Received Method | Core's Method Of Contact | Some arrive on paper. The scan goes in Document. |
| Entered By, P | Lookup to User | When staff enter a paper report |
| Supervisor Reviewed By, P | Lookup to User | When the ethics office asks for it |
| Supervisor Reviewed Date | Date | |
| Reviewed By, P | Lookup to User | |
| First Reviewed Date | Date | |
| Certified By, P | Lookup to User | Never the filer |
| Certified Date | Date | It's locked from here on |
| Late Certification Reason | Long text | |
| Disclosure Report Status, R | New choice | Not Started, In Progress, Filed, Question Asked, Fixing A Conflict, Certified, Excused |
| Late Notice Sent Date | Date | Some fines start here |
| Late Fee | Money | |
| Fee Waiver Asked Date | Date | |
| Fee Waiver Result | Core's Item Acceptance Status | |
| Fee Waiver Reason | Long text | |
| Fee Paid Date | Date | |
| Correction Asked Date, Correction Due Date | Date | The correction is a new report that points to this one |
| Corrects Disclosure Report | Lookup | |
| Outside System Number | Text | |
| Document | Lookup to Core's Document | |

**There's no column for private notes, on purpose.** The filer can read the whole record and everything under it.

### Disclosed Interest

The filer types these in.

| Column | Type | Notes |
| --- | --- | --- |
| Disclosure Report, R | Lookup | |
| Disclosed Interest Type, R | New choice | Asset, Income, Debt, Outside Position, Agreement, Gift Or Travel, Real Estate, Lobbyist Connection |
| Held By, R | New choice, Interest Held By | Filer, Spouse, Child, Jointly, Other Family |
| Source Name, R, P | Text | As typed |
| Source Location | Text | |
| Matched Account | Lookup to Account | Staff fill it in, to find companies the agency deals with |
| Interest Details | Long text | |
| Lowest Value, Highest Value | Money | The ends of the range. The same number twice when it's exact. |
| Debt Interest Rate | Decimal | |
| Start Date, End Date | Date | |
| Trade Date, Trade Notice Date | Date | They set when a trade report is due |
| Does Business With Agency | Yes or no | |
| Is Publicly Traded | Yes or no | |
| Fund Sector | Text | Blank for a diversified fund |
| Prohibited Holding | Lookup | A reviewer decides that it matches |
| Document | Lookup to Core's Document | Some states ask for the contract |

**The range is two amounts, not a list.** Each law has its own ranges, and they change.

### Disclosure Question

| Column | Type | Notes |
| --- | --- | --- |
| Disclosure Report, R | Lookup | |
| Disclosed Interest | Lookup | |
| Question Text, R | Long text | |
| Asked By, R, P | Lookup to User | |
| Asked Date, R | Date | |
| Due Date, R | Date | |
| First Due Date | Date | The date first set, copied and locked |
| Answer Text | Long text | |
| Answered Date | Date | |

### Disclosure Review Note

A reviewer's note for whoever looks at the report next. It has the same owner as the report. The filer can read it, like everything else under their report.

| Column | Type | Notes |
| --- | --- | --- |
| Disclosure Report, R | Lookup | |
| Note Text, R | Long text | |
| Written By, R, P | Lookup to User | |
| Written Date, R | Date | |

### Conflict Remedy

One thing a person agreed to do.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Disclosure Report | Lookup | |
| Disclosed Interest | Lookup | |
| Conflict Remedy Type, R | New choice | Stay Out Of It, Sell, Resign From It, Waiver, Trust, Change Of Duties, Pay Back, Other |
| Remedy Details, R | Long text | |
| Filer Told Date | Date | The time limit starts here |
| Filer Response | Long text | They get to answer before a remedy is set |
| Agreed Date | Date | |
| Due Date, R | Date | Three months later, for a federal employee |
| First Due Date | Date | The date first set, copied and locked |
| Extension Reason | Long text | |
| Recusal | Lookup to Core's Recusal | For the first type |
| How It's Enforced | Long text | Who screens the person's work |
| Supervisor Told Date | Date | |
| Completed Date | Date | |
| Document | Lookup to Core's Document | The proof |
| Checked By, P | Lookup to User | |
| Checked Date | Date | |
| Conflict Remedy Status, R | New choice | Proposed, Agreed, Done, Overdue, No Longer Needed |

**The remedy points to the recusal, and never the other way.** Core's Recusal gives no reason, so a supervisor can see it.

### Ethics Referral

**The ethics official owns it, and nobody else sees it unless they share it.** One suspected violation, sent to the office that can look into it. The filer can read everything under their report, so it isn't part of the report.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Disclosure Report | Lookup | |
| Suspected Violation, R | Long text | |
| Referred To Account, R | Lookup to Account | |
| Referred By, R, P | Lookup to User | |
| Referred Date, R | Date | |
| Ethics Agency Told Date | Date | When it went to the Department of Justice |
| Outcome | Long text | |
| Closed Date | Date | |

### Outside Activity Request

**The employee owns it, then the supervisor, then the ethics office.** The employee can always read it.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Organization Unit | Lookup | |
| Position Title, R | Text | Copied and locked |
| Outside Activity Type, R | New choice | Paid Job, Own Business, Board Or Officer, Professional Services, Teaching Speaking Or Writing, Expert Witness, Unpaid Work, Other |
| Outside Organization Name, R | Text | As typed |
| Outside Organization Address | Text | |
| Matched Account | Lookup to Account | |
| Activity Details, R | Long text | |
| Related Duties, R | Long text | How it touches their job |
| Start Date, R | Date | |
| End Date | Date | |
| Hours Per Year | Decimal | |
| During Work Hours, R | Yes or no | |
| Leave Hours | Decimal | |
| Is Paid, R | Yes or no | |
| Payment Basis | Text | Such as a fee, salary or stock |
| Payment Amount | Money | |
| Earlier Payments | Long text | |
| Travel Paid By Others | Long text | |
| Does Business With Agency, R | Yes or no | |
| Supervisor Reviewed By, P | Lookup to User | |
| Supervisor Reviewed Date | Date | |
| Supervisor Comments | Long text | |
| The approval | Four columns | |
| Approval Conditions | Long text | |
| Approval End Date | Date | |
| Renews Request | Lookup | |
| Document | Lookup to Core's Document | |

### Advice Request

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P | Lookup to Contact | |
| Advice Topic, R | New choice | Financial Conflict, Gift, Outside Work, Looking For A Job, After Leaving, Political Activity, Travel, Use Of Position, Other |
| Question Text, R | Long text | |
| Asked Date, R | Date | |
| Needed By Date | Date | |
| Advice Given | Long text | It's locked once sent |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |
| Outside Activity Request | Lookup | |
| Document | Lookup to Core's Document | |

## Who sees what

The design left [access to the shared records](oversight.md#who-sees-the-shared-records) open until something could be tried. **The [access test](access-test.md#decisions-from-the-results) has since settled most of it.** The maintainer approved creating a team for each case that has records in another module. Every investigation and engagement now does, because its file is in the foundation.

| Who | How they get in |
| --- | --- |
| The people on an investigation or engagement | One team for each, made by a flow. It's shared with both the file and the investigation or engagement, and the parts of each follow. |
| The official who has to answer | The recommendation is shared with them, and nothing else on the file |
| The side that gets a referral | They own the referral |
| Supervisors | A role that covers their own office |
| The ethics office | Its own role. Nobody else sees reports, interests or advice. |
| A filer's supervisor | The recusal, and the outside activity request while they review it |

**Investigators and auditors in one office need separate business units,** or a supervisor's role would cover both. An agency with one shared supervisor can skip that.

An outside audit's recommendation has no file. [Internal Controls](internal-controls.md#internal-controls-in-three-rounds) shares it with the people who coordinate that audit.

## Tested against real rules

| What it asks for | This design |
| --- | --- |
| **[The Inspector General's report twice a year](https://www.law.cornell.edu/uscode/text/5/405):** 16 kinds of facts from the office, and the agency's figures on money recovered, written off and put to better use. It also asks why each fix isn't finished. | Meets it, with figures as rows. **The better use amounts, Waiting On and reviews of other offices came from here.** I used the 2022 version, which the page lists under "Amendments Not Shown in Text". |
| **[White House rules on audit follow-up, 2024](https://www.whitehouse.gov/wp-content/uploads/2024/11/M-25-01-Revised-Circular-A-50.pdf):** planned actions with dates, reasons for disagreeing, and an official who settles disputes | Meets it |
| **[Florida's inspectors general](http://www.leg.state.fl.us/Statutes/index.cfm?App_mode=Display_Statute&URL=0000-0099/0020/Sections/0020.055.html):** 20 working days to answer, the office's reply in the final report, a yearly report that lists significant recommendations, and long-term and yearly plans | Meets most of it. A plan covers one year. A contractor named in an audit gets 20 days to reply, which waits for the second round. |
| **[San Diego's follow-up report, June 2026](https://www.sandiego.gov/sites/default/files/2026-09/recommendation-follow-up-report-period-ending-june-30-2026.pdf):** what each department reported, what the auditor concluded, first and current dates, eight statuses, and which fixes need more money | Meets it. **Recommendation Response and the closure reasons came from here.** |
| **[New York City school retirement system's audit software, 2025](https://www.bers.nyc.gov/assets/bers/downloads/pdf/requests-for-proposals/rfp_2025-003_audit_mgmt._software_solution.pdf):** risk scores, plans, work papers, review notes, severity, hours planned and used, and answers from managers | Meets most of it. **Risk Tested came from here.** It has no sample picker, data analysis scripts, tick marks on documents or surveys. |
| **[Federal review of disclosure reports](https://www.law.cornell.edu/cfr/text/5/2634.605):** 60 days to review, 30 to answer a question, seven kinds of remedy and three months to finish one | Meets it. **The supervisor's review and the referral came from here.** |
| **[Proof that a conflict was settled](https://www.law.cornell.edu/cfr/text/5/2634.804):** the recusal, how it's enforced, and copies of waivers | Meets it. **How It's Enforced came from here.** |
| **[South Carolina's disclosure statement](https://www.scstatehouse.gov/code/t08c013.php):** income, property, debts with their interest rate, gifts, paid travel and lobbyists, for the filer and close family | Meets most of it. A debt has one range, and the law asks for the first amount and what's left. Staff put the second in the details. The daily fine goes up after ten days, so staff type the amount. |
| **[Outside work at Health and Human Services](https://www.law.cornell.edu/cfr/text/5/5501.106):** 15 facts in each request, from duties to six years of earlier payments, and approval for up to a year | Meets most of it. Pay grade, salary and whether the person files a disclosure aren't copied here. |

## Where this differs from the design

| Design | What I'd do instead | Why |
| --- | --- | --- |
| Management's answer is part of the recommendation | Add Recommendation Response | Agencies answer many times, and only they should write it |
| The office report holds its own counts | Add Office Report Figure | The list differs by government, and changes |
| Filing dates and fees are data, with no table named | Add Disclosure Report Type | Each kind of report has its own |
| The finding holds the costs questioned | Put them on the recommendation | The agency decides there, and it's counted once |
| Debts go to Fees and Debts | Recovery keeps the receivable's number and totals | Finance often has its own system |
| Peer Review covers reviews of this office | Cover both directions | The law asks for both |
| Records Request, Template Step, Report Statement, Filing Requirement, Report Question | Oversight Records Request, Engagement Template Step, Audit Report Statement, Disclosure Requirement, Disclosure Question | The short names could be taken for another module's |

**The totals:** the foundation has 12 tables instead of 10, Audits still has 11, and Ethics has 13 instead of 7.

## Library changes

*Changed December 30, 2026:* the Audits and Investigations changes are written and published. The two share 11 records.

**Writing them turned up two things for these columns.** Both are approved, and are in the tables above:

| Table | Change | Why |
| --- | --- | --- |
| Recommendation Response | Add "Comment On The Draft" to Recommendation Response Type | The agency agrees or disagrees with each recommendation before the final report. The other five values all come after it. |
| Oversight Referral | Leave Oversight File blank when an investigation sends one | The audit side can open the referral, so a link to the file would tell it that a case exists. |

| Domain | Change |
| --- | --- |
| Audits | Add the seven records and other changes in the [approved design](oversight.md#library-changes) |
| Audits | Add an agency's response to a recommendation, with the office's answer to each |
| Audits | Keep the money on the recommendation, and take it off the finding |
| Audits | Say why each closed recommendation was closed |
| Audits, Investigations | Hold the office report's numbers as figures |
| Audits, Investigations | Record peer reviews this office does of others |
| Audits, Investigations | Check both against the 2022 rewrite of the office report |
| Ethics, new | Start with these eight records when the domain is written |

*Changed December 30, 2026:* the Ethics domain is written and published. It has 24 records: these eight, the gift report and copy request from the design's second round, a referral, the recusal, and the shared records for fees, letters, tasks and so on. The recusal is shared with the state courts.

### What writing Ethics adds

**All of it is approved,** and is in the tables above. The rules ask for these facts, and the first version had no place for them.

| Table | Add | Why |
| --- | --- | --- |
| Disclosure Report Type | Trade Notice Days and Longest Trade Days | A trade is due [30 days after the person hears of it, and no later than 45 days after it](https://www.law.cornell.edu/cfr/text/5/2634.201). |
| Disclosure Report Type | Remedy Days | Three months is the federal limit. Other governments can differ. |
| Disclosure Report Type | Supervisor Reviews First, yes or no | The rules let an agency choose. If it's no, the supervisor never sees the report. |
| Disclosed Interest | Trade Date and Trade Notice Date | The due date comes from these two. |
| Conflict Remedy | Filer Told Date and Filer Response | The person must be [told, and get a chance to respond](https://www.law.cornell.edu/cfr/text/5/2634.605), before a remedy is set. The three months start on that date. |
| Ethics Referral, new | Person, Disclosure Report, Suspected Violation, Referred To Account, Referred By, Referred Date, Ethics Agency Told Date, Outcome, Closed Date | Someone who never files, or files falsely, is [referred](https://www.law.cornell.edu/cfr/text/5/2634.701) with no remedy to hang it on. The filer can read everything under their report, so it can't be there. |

**With that table, Conflict Remedy lost Referred To Account and Referred Date.** Its Overdue And Referred status became Overdue.

**Two differences are on purpose:**

- **The late fee.** The library uses the shared fee, payment and waiver records. The app keeps four columns on the report, because Ethics needs only Core and Records Management.
- **How a recusal is confirmed.** In the library, the recusal says when the supervisor confirmed it. Core's Recusal stays as approved, and the remedy keeps Supervisor Told Date.

### What testing Ethics adds

**All of it is approved,** and is in the tables above. On December 30, 2026, we scored the library's Ethics domain against eight procurements. Six are federal, one is San Diego's, and one is from California's parks department. Of 143 items, 58 fit, 31 fit awkwardly, 12 had nowhere to go, and 42 were about the product or the contract. The library's changes are published.

**Four new tables for the first round:** [Disclosure Position](#disclosure-position), [Prohibited Holding](#prohibited-holding), [Ethics Reviewer Assignment](#ethics-reviewer-assignment) and [Disclosure Review Note](#disclosure-review-note).

**Ten columns on tables that are already approved:**

| Table | Add | Why |
| --- | --- | --- |
| Disclosure Report Type | Form Edition, text | Three buyers want the form kept up to date |
| Disclosure Report Type | Reports Per Year, whole number | San Diego's gift report is due twice a year |
| Disclosure Requirement | Disclosure Position, lookup | Blank when the reason is the person and not the job |
| Disclosure Report | Received Method, Core's Method Of Contact, and Entered By, a lookup to User | Some reports arrive on paper. The scan goes in Document. |
| Disclosure Report | Correction Asked Date and Correction Due Date | The correction itself is a new report that points to this one, as approved |
| Disclosed Interest | Prohibited Holding, lookup | A reviewer decides that it matches |
| Disclosed Interest | Is Publicly Traded, yes or no, and Fund Sector, text | Federal rules treat [each kind of fund](https://www.govinfo.gov/content/pkg/CFR-2026-title5-vol3/xml/CFR-2026-title5-vol3-sec2640-201.xml) and share differently |

**These can wait for Ethics' second round,** and I'd write their columns then:

- **Outside Activity Report,** for each year of approved outside work. [Health and Human Services requires it](https://www.govinfo.gov/content/pkg/CFR-2026-title5-vol3/xml/CFR-2026-title5-vol3-sec5502-102.xml) by February 28. We haven't found another agency that does.
- **Ethics Program Review,** for a check of the program itself. Corrective Action would get a lookup to it.
- **Checks of finished work.** They use Core's Quality Review, which comes in step 8. Ethics would add its lookups to it.
- **Reports posted online.** That needs a public website, and depends on [whether Ethics serves a statewide commission](oversight.md#decisions).
- **What an event or award needs before someone accepts it.** It goes on the Gift Report.

## Decisions

Every decision is approved.

1. **Build the foundation's tables with these columns.** *Approved.*
2. **Add Recommendation Response,** so each answer is kept. *Approved.*
3. **Add Office Report Figure,** in place of number columns. *Approved.*
4. **Add Disclosure Report Type,** so each state's dates and fees are data. *Approved.*
5. **Keep the money on the recommendation,** and only a number and totals for a recovery. *Approved.*
6. **Never show a sender which file a referral led to.** *Approved.*
7. **Build Audits' 11 tables and Ethics' eight** with these columns. *Approved.*
8. **Give each investigation or engagement one team,** shared with it and its file. *Approved.* This settles [decision 12](oversight.md#decisions) in the design.
9. **Use the five longer names.** *Approved.*
10. **Add the 28 new choices.** The foundation gets the ones its tables use, and the rest stay in their module. *Approved.*
11. **Add eight columns and Ethics Referral,** [found while writing the library's Ethics domain](#what-writing-ethics-adds), and take two columns off Conflict Remedy. *Approved.*
12. **Add four tables, ten columns on approved tables and one choice,** [found by testing Ethics against procurements](#what-testing-ethics-adds). Leave five other findings for the second round. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** The access test covered a part of a part, which is what a response is, but with made-up tables.
- **An official adding a response.** They need the right to attach a row to a recommendation they can only read. Try that before building.
- **Corrective actions.** The person fixing the problem owns them, so the auditors need to be given access. A flow could share each one with the file's team.
- **Two Ethics procurements we couldn't read.** The sites that hold the Maryland courts' request and San José's contract refused automated reading. *Changed December 30, 2026:* [eight others are tested](#what-testing-ethics-adds).
- **The standards themselves.** The federal audit standards weren't read, because the site refused an earlier request. Neither were the ones for inspections.
- **Ranges and fees in other states.** Only South Carolina's form was read in full.
- **Forms, views, roles and flows.** Those come with the build.
