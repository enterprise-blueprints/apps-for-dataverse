# Crosswalk: Federal personnel administration

[Backlog](../backlog.md) · [Library domain](https://enterprise-blueprints.github.io/#personnel) · [Module](../../workforce/personnel)

**December 29, 2026** · Library domain `us.federal.personnel`, release 0.19.0-draft.1 · Module `appbase_personnel` 1.0.0.0

This crosswalk compares the data model in the library's Federal personnel administration domain with the tables in the Personnel module. The [generated comparison](#appendix-generated-comparison) at the end lists the facts; the sections above it record what they mean and what to do about them.

When this was written, 4 of the domain's 11 own records had a table. The personnel action matches almost completely. Accommodation, telework and leave donation match in purpose, and seven records are missing.

**The library's records changed on December 31, 2026,** and those changes are published. The [generated comparison](#appendix-generated-comparison) uses the new ones.

## Records that match

"Fit" says how closely the table covers the library's record. **Close** means the purpose and most fields match. **Partial** means the purpose matches but important fields or rules are missing.

| Library entity | Table | Fit | Differences |
| --- | --- | --- | --- |
| Personnel action | Personnel Action, in the Workforce foundation | Close | Has the library's whole lifecycle. The accommodation it carries out has no column. |
| Accommodation request | Accommodation Request | Partial | Has the need, the request, the decision and the reason. The discussion with the employee, due dates, interim help, a delay notice and requests from applicants have no columns. It uses a general approval status, so In Discussion and In Place aren't there. |
| Telework agreement | Telework Agreement | Partial | Whether the job allows telework, the training date, the official worksite and the reviews have no columns. The worksite matters because it sets locality pay. |
| Leave donation | Leave Donation | Partial | Goes straight from one person to another. In the library it goes to an approved case, with a limit, a waiver and hours returned when the need ends. |

## In the library, not in the module

Nothing here is approved or built. The rounds are suggestions.

| Library entity | What it is | Suggested round |
| --- | --- | --- |
| Within-grade increase | The step increase due after a waiting period, and what happens if it's denied | First |
| Award | Cash, time off or an honor, with its approvals | First |
| Award recipient | Each person's share of an award | First |
| Incentive | A recruitment, relocation or retention payment | First |
| Service agreement | The time an employee must stay in return for a payment, training or leave | First, in the Workforce foundation |
| Performance rating | One final rating for one period | First, in the Workforce foundation |
| Probationary period | When probation ends, and whether the employee stays | First |
| Leave transfer case | An employee's approved need for donated leave | First |
| Temporary assignment | A detail or temporary promotion, and when it must end | Second |
| Medical documentation | A request for medical proof, and whether it was enough | Second. It must be kept apart from the personnel file. |
| Family and medical leave case | Leave under the Family and Medical Leave Act, with hours used | Second |
| Debt | Money an employee owes back | Waits for the shared Fees and Debts feature |
| Retention, Records search | How long files are kept, and searches of them | Connect them to [Records Management](../../features/records-management/DESIGN.md), as Investigations, Adjudication, EEO and Misconduct already are. |
| Task, Message | Staff tasks and letters | Core's Action Item, and Dataverse's Email and Letter activities. |
| Suggestion | An AI agent's suggestion | On hold. Microsoft Agent 365 governs the agents, and no module has one of its own yet. |

## In the module, not in the library

- **Service Milestone** tracks anniversaries, the end of probation and eligibility dates. The library now has probation as a record of its own.
- **The Cancelled status** on a personnel action.

## Decisions this crosswalk raises

The [Personnel and Learning design](../proposals/personnel-and-learning.md) takes these further, and replaces the suggestions here where the two differ. Nothing is built until the maintainer has seen the patterns across every domain.

New tables and columns come to the maintainer as a proposal before they're built.

1. **Add the leave transfer case, and point donations to it.** *Recommended: yes. It's breaking, because a donation's recipient moves to the case.*
2. **Give the accommodation request the library's five states,** in place of the general approval status. *Recommended: yes.*
3. **Keep medical documents in a table of their own,** with its own roles, because the law requires them to be kept apart. *Recommended: yes, and move Medical Documentation Provided and Documentation Date there.*
4. **Hide the link from a personnel action to an accommodation,** as EEO and Misconduct do for theirs, once that link exists. *Recommended: yes.*
5. **Decide where family and medical leave goes.** Time, Travel & Expenses holds time off. *Recommended: the case goes here and the hours stay there.*

## Not compared yet

- The library's requirements and their acceptance criteria.
- Choice values beyond the status fields.
- The library's components and how the module's forms, views and app map to them.

<!-- crosswalk:begin -->

## Appendix: generated comparison

Generated by `.scripts/crosswalk.py` from library domain `us.federal.personnel` release 0.19.0-draft.1 and module `appbase_personnel` 1.0.0.0. Don't edit this part: confirm or correct a match in [personnel.json](personnel.json) and run `python .scripts/crosswalk.py personnel` again.

The library describes 30 entities, 19 of them from its shared patterns, with 4 lifecycles and 48 requirements. The module has 4 tables. 5 entities have a matching table: 5 confirmed in the .json file and 0 suggested from names and columns.

A field is found by a pin in the .json file, by a lookup to the table that matches the entity it names, or by its name. "~" marks a name that is only similar.

### Entities with a matching table

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Accommodation request | Accommodation Request | confirmed | employee → Person; firstRequestedAt → Request Date; need → Need Description ~; requested → Requested Accommodation ~; decision → Approval Status; accommodation → Approved Accommodation; reason → Denial Reason ~; decidedAt → Approval Date; providedAt → Implementation Date | applicant, kind, basis, essentialFunctions, receivedBy, loggedAt, expedited, dueAt, interim, recommendation, recommendedBy, recommendedAt, delayNoticeAt, delayReason, dutiesPaused, dutiesPausedUntil, supervisorConfirmedAt, employeeConfirmedAt, withdrawnAt |
| Telework agreement | Telework Agreement | confirmed | employee → Person; arrangement → Telework Type; schedule → Schedule Description ~; location → Primary Telework Location ~; approvedBy → Approved By; signedAt → Agreement Date; endedAt → End Date | eligible, trainingCompletedAt, officialWorksite, personnelActionId, reviewDueAt, reviewedAt, reason |
| Leave donation | Leave Donation | confirmed | donor → Donor; hours → Hours Donated ~; requestedAt → Donation Date; transferredAt → Processed Date | leaveCaseId, limitHours, waiver, restoredHours, restoreChoice, restoredAt |

### Shared records

These entities come from the library's shared patterns, which most domains use. They may belong in Core or a Shared feature rather than the module.

| Library entity | Module table | Match | Fields found | Library fields not found |
| --- | --- | --- | --- | --- |
| Personnel action | Personnel Action (Workforce Foundation) | confirmed | employee → Employee; source → Action Source; natureOfAction → Action Type; authority → Legal Authority; remarks → Remarks; effectiveAt → Effective Date; requestedBy → Requested By; requestedAt → Requested On; preparedBy → Prepared By; approvedBy → Approved By; approvedAt → Approved On; notifiedAt → Notified On; filedAt → Filed On; reportedAt → Reported On; correctsActionId → Corrects Action; status → Action Status | noac, accommodationId, signingAuthorityId |
| Task | Action Item (Core) | confirmed | dueAt → Due Date | ownerId, state, remindedAt, accommodationId, personnelActionId, kind, probationId |

No table: Medical documentation (Shared record); Funding confirmation (Shared record); Service agreement (Shared record); Debt (Debts owed to the agency); Balance entry (Shared record); Payment received (Shared record); Repayment plan (Shared record); Waiver request (Shared record); Signing authority (Shared record); Message (Letters); Suggestion (AI assistance); Retention (Records retention); Records schedule item (Shared record); Records hold (Shared record); Held record (Shared record); Records search (Records searches and holds); Performance rating (Shared record).

### Library entities with no table

"Confirmed" means the .json file records that the module has no table for it; the others have no table the script could suggest.

| Library entity | Fields | Note |
| --- | --- | --- |
| Award | kind, basis, justification, nominatedBy, approvedBy, opmApprovalAt, signingAuthorityId, groupName, totalAmount, totalHours | confirmed |
| Award recipient | awardId, employee, performanceRatingId, amount, hours, useBy, personnelActionId, notifiedAt, paidAt, reportedAt | confirmed |
| Incentive | employee, kind, group, position, basis, factors, worksiteBefore, worksiteAfter, residenceEstablishedAt, annualPay, rate, amount, limitWaiver, paymentSchedule, requestedBy, requestedAt, approvedBy, approvedAt, paidToDate, reviewDueAt, reviewedAt, endedAt, endReason, personnelActionId, status, performanceRatingId, startsAt | confirmed |
| Within-grade increase | employee, nextStep, waitingPeriodEndsAt, determination, determinedBy, noticeAt, reconsiderationRequestedAt, reconsiderationDecidedAt, outcome, nextReviewAt, personnelActionId, performanceRatingId, delayedOrWaived, delayReason | confirmed |
| Temporary assignment | employee, kind, position, grade, reason, reimbursable, startedAt, notToExceed, priorDaysInYear, competitive, orderedBy, noticeAt, extendedTo, endedAt, personnelActionId | confirmed |
| Probationary period | employee, kind, positionTitle, startsAt, plannedEndAt, daysCredited, daysAdded, extensionReason, endsAt, supervisorView, supervisorViewAt, meetingDueAt, meetingAt, metBy, decisionDueAt, performanceRatingId, decision, decidedBy, decidedAt, decisionReason, certifiedAt, noticeAt, formerPosition, personnelActionId, status | confirmed |
| Leave transfer case | recipient, representative, familyMember, leaveReason, expectedHours, certificationRequired, receivedAt, decidedAt, decision, reason, announcementConsent, endedAt, endReason, lifetimeDaysUsed, lifetimeLimitDays | confirmed |
| Family and medical leave case | employee, reason, familyMember, foreseeable, noticeAt, invokedAt, retroactive, periodStartsAt, hoursEntitled, hoursUsed, schedule, substitution, paidParental, certificationRequestedAt, certificationDueAt, certificationReceivedAt, provisional, secondOpinion, thirdOpinion, confirmedAt, returnedAt, fitnessForDuty, positionOnReturn | confirmed |

### Module columns with no library field

Columns of the matched tables that no library field found. Some are the module's additions, some hold a library field under a name too different to match, which a pin in the .json file fixes.

| Module table | Columns |
| --- | --- |
| Accommodation Request | Accommodation Type, Approved By, Documentation Date, Effectiveness Evaluation, End Date, Implementation Cost, Implementation Cost (Base), Is Temporary, Medical Documentation Provided, Notes, Privacy Consent, Review Date, Security Classification, Supporting Document |
| Telework Agreement | Agreement Signed, Approval Date, Approval Status, Business Justification, Equipment Needs, Frequency, Internet Speed Available, Notes, Request Date, Safety Checklist Completed, Start Date, Supervisor, Telework Address |
| Personnel Action (Workforce Foundation) | Action Number, Adverse Action, From Employment Type, From FTE, From Location, From Organization Unit, From Pay Grade, From Position, From Salary, From Salary (Base), From Step, Justification, Prepared On, Return Reason, To Employment Type, To FTE, To Location, To Organization Unit, To Pay Grade, To Position, To Salary, To Salary (Base), To Step |
| Action Item (Core) | (Deprecated) Process Stage, (Deprecated) Traversed Path, Activity Additional Parameters, Activity Type, Actual Duration, Actual End, Actual Start, BCC, Category, CC, Customers, Date Delivery Last Attempted, Date Sent, Delay activity processing until, Delivery Priority, Description, Exchange Item ID, Exchange WebLink, From, Is Billed, Is Private, Is Regular Activity, Is Workflow Created, Last On Hold Time, Last SLA applied, Left Voice Mail, On Hold Time (Minutes), Optional Attendees, Organizer, Outsource Vendors, Parent Action Item, Priority, Process, Recurring Instance Type, Regarding, Required Attendees, Resources, Scheduled Duration, Sender's Mailbox, Series Id, SLA, Social Channel, Sort Date, Start Date, To, Virtual Regarding ID, Virtual Regarding Type |
| Leave Donation | Approval Date, Approval Status, Approved By, Conversion Rate, Donor Balance After, Donor Balance Before, Hours Received, Justification, Leave Type Donated, Leave Type Received, Notes, Processing Status, Recipient, Recipient Balance After, Recipient Balance Before |

### Module tables with no library entity

| Module table | Columns | Description |
| --- | --- | --- |
| Service Milestone (`appbase_personnelservicemilestone`) | 12 | A date in an employee's service, such as the end of probation or a service anniversary, and the recognition that goes with it. |

### Relationships

Of the library's 2 relationships between two matched entities, the module has 0 as lookups, 0 as lookups the other way round, and lacks 2.

| Library relationship | In the module |
| --- | --- |
| Personnel action → Accommodation request (`accommodationId`) | missing: Personnel Action (Workforce Foundation) has no lookup to Accommodation Request |
| Task → Personnel action (`personnelActionId`) | missing: Action Item (Core) has no lookup to Personnel Action (Workforce Foundation) |

### Lifecycles

**Accommodation request**: Requested, In discussion, Approved, In place, Denied, Withdrawn.

- Accommodation Request, Approval Status: has Approved; lacks Requested, In discussion, In place, Denied, Withdrawn; adds Pending Submission, Review In Progress, Rejected, Returned, Recalled, Withdrawn / Cancelled, On Hold.

**Personnel action**: Requested, Prepared, Returned, Approved, Processed.

- Personnel Action, Action Status: has Requested, Prepared, Returned, Approved, Processed; adds Cancelled.

**Incentive**: Requested, Declined, Approved, In service, Completed, Ended early, Settled.

No table matches this lifecycle's entity.

**Probationary period**: Under way, Decision due, Passed, Ended, Moved back.

No table matches this lifecycle's entity.

<!-- crosswalk:end -->
