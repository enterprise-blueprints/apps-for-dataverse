# Design: Internal controls, risk and audit response

[Backlog](../backlog.md) · [Oversight](oversight.md) · [Emergency management](emergency-management.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 30, 2026, for the backlog.** **The maintainer approved its recommendations on December 30, 2026.** *Added December 31, 2026:* the [columns](internal-controls-columns.md) are written and wait for review. Nothing here is built. The domain is new to the library. The apps have a start in Operational Excellence and in Core's risks and compliance requirements. This page also answers two questions earlier designs left open: whether modules should share one record for fixing what a review found, and where the rest of Operational Excellence goes.

**Internal controls** are the checks an agency builds into its own work so that money, data and services don't go wrong. A second person approving a payment is one. The domain covers three jobs: answering auditors, knowing the risks and the controls that cover them, and telling the agency head each year whether those controls work.

## In short

- **Yes, share one record for fixing what was found.** Corrective Action goes in Core, because at least four domains in different areas need it, and leaders need one list.
- **"The office says it's done" and "someone checked" are separate facts.** The clearest failures come from treating them as one.
- **Internal Controls is a new module of 11 tables, in three rounds.** *Changed December 30, 2026:* 10, since Risk Acceptance [moves to Core](system-authorization.md#core-move-risk-acceptance-there). It sits on the Oversight foundation and uses its Recommendation.
- **Answering audits comes first.** Every government gets audited. Fewer keep a list of controls.
- **Operational Excellence can retire.** Every table has a new home or isn't worth keeping.

## What the rules say

| Topic | Federal | States and grants |
| --- | --- | --- |
| Judge your own controls | [Every year](https://www.whitehouse.gov/wp-content/uploads/2026/03/OMB-Circular-No.-A-123-2026.pdf), with a signed statement from the agency head | In [California](https://dof.ca.gov/media/docs/programs/osae/state-leadership-accountability-act-slaa/GLSLAAOverview.pdf), a report by the end of each odd-numbered year. [New York](https://www.osc.ny.gov/files/state-agencies/guidance/pdf/agencies-ictf-docs-internal-control-act.pdf) requires a review program and an internal control officer in each agency. |
| Rate the risks | By likelihood and impact, marking those about fraud, improper payments, information security or a big change | [South Dakota](https://bfm.sd.gov/sbic/docs/State%20of%20South%20Dakota_Internal%20Control%20Framework.pdf) refreshes them at least once a year |
| Answer an audit | A decision on each recommendation, generally within [180 days](https://www.whitehouse.gov/wp-content/uploads/2024/11/M-25-01-Revised-Circular-A-50.pdf). A senior official makes sure it happens. | Anyone audited on federal grants writes a [corrective action plan](https://www.law.cornell.edu/cfr/text/2/200.511) with a name, an action and a date for each finding |
| Fix what's wrong | Find the cause, name who's responsible, and track it | California wants a plan every six months until it's fixed |
| Call it fixed | Only after someone has checked, in writing, with evidence | An audited grantee lists each old finding again until it's corrected or no longer needs action |

**Both federal circulars are recent.** The one on controls was rewritten in March 2026, and the one on audit follow-up in November 2024. Older copies are still online.

**Not every state requires this.** [Vermont's auditor](https://ljfo.vermont.gov/assets/Meetings/Joint-Fiscal-Committee/2026-07-28/Common-Audit-Findings-Report.pdf) said in May 2026 that the state has no required process and no control officer. Of 59 performance audits there since 2013, 50 found problems with policies and processes.

## What goes wrong

**Agencies call things fixed that aren't.** In January 2026, Social Security's [Inspector General](https://oig.ssa.gov/~assets/uploads/002612.pdf) counted 183 recommendations that hadn't been carried out. The agency had already closed 89 of them.

**Fixes don't last.** The Bay Area's transit system, BART, had its [Inspector General](https://oig.bart.gov/files/26e3bd2a3/OIG+Status+Update+on+Recommendations+%E2%80%93+May+2026.pdf) test 31 finished recommendations in 2026. Six were reopened. One was training given once in 2021 and never repeated.

**Dates slip.** [San Diego's auditor](https://www.sandiego.gov/sites/default/files/2026-09/recommendation-follow-up-report-period-ending-june-30-2026.pdf) reviewed 189 recommendations in mid-2026, and 107 were past due.

**Doing nothing becomes the decision.** In [Milwaukee](https://city.milwaukee.gov/ImageLibrary/Groups/cityComptroller/Reports/Internal-Audit/Audit-Reports/2026/1.-Report-of-Audit-Finding-Follow-Up-for-the-Year-Ended-12.31.2025_allSignatures_updated.pdf), auditors treat a finding left open for four years as a risk that management has accepted.

**Risks get listed but not rated.** In June 2026, outside examiners gave the Federal Election Commission's [2024 control program](https://www.fec.gov/resources/cms-content/documents/IPA-Examination-Report-of-FEC-OMB-A-123-and-ERM-Programs-Final.pdf) a failing opinion. Nobody had scored the likelihood or impact of fraud, and risks weren't linked to controls, tests or fixes.

**Follow-up depends on a few people.** The Education Department's [Inspector General](https://oig.ed.gov/sites/default/files/reports/2026-08/FY26%20I25DC0239%20(8.17.26)v100_508_SECURED.pdf) found the work done well until early 2025. Then the office that did it was cut, and none of the office's outside audits has been closed since.

### A state that does it

[South Dakota](https://boardsandcommissions.sd.gov/bcuploads/Draft%206-29-26%20SBIC%20minutes.pdf) is the best example I found. Its draft minutes from June 2026 show the scale:

- 28 agencies, with 14,035 risks. Of those, 2,763 are rated high or critical, and 3,779 controls cover them.
- Twice a year, each control's owner confirms that it worked. The last round sent 2,670 requests to 548 people, and 98.4 percent answered.
- Those answers turned up 175 problems.

**Two lessons for a design.** People misread the questions: the state universities reported 17 failures, and seven were wrong answers. And confirming isn't testing: the state is only now starting to test controls independently.

## What agencies ask for

This part is thin. I read one full request and two summaries, and none came from a state's control office.

| Who | What they want |
| --- | --- |
| [New York City's school retirement system, 2025](https://www.bers.nyc.gov/assets/bers/downloads/pdf/requests-for-proposals/rfp_2025-003_audit_mgmt._software_solution.pdf) | Yearly risk ratings, a plan, work papers, severity ratings, and a place for managers to answer findings and attach proof |
| [A Tennessee university system, 2026](https://www.rfpmart.com/1160623-usa-tennessee-governance-risk-and-compliance-software-rfp.html) (summary) | Risks and controls at any level of the organization, control results that change the risk, simple questionnaires, and a small central team |
| [Texas State Technical College, 2026](https://starbridge.ai/rfp/enterprise-grc-for-tstc) (summary) | One system for audits, risks, compliance, policies and corrective actions |

**West Virginia is a warning.** Its technology office bought risk software with a new security program, and [never used it past a pilot](https://www.wvlegislature.gov/legisdocs/reports/perd/OFFICE_TECH_JANUARY_2026.pdf). The auditor wants the state to buy it again. A small first round is safer than a full system nobody fills in.

## What the library should cover

People: the internal control officer, the audit follow-up official, the manager who owns a program, the person who owns a control, the tester, and the agency head.

| Process | Steps |
| --- | --- |
| Answer an audit | Log it, send records, comment on the draft, decide on each recommendation, plan the fix |
| Fix it | Find the cause, name an owner and a date, do it, prove it, have someone check, check again later |
| Know the risks | List what could go wrong in each program, rate it, decide what to do about it |
| Keep the controls | Write down each control and who does it, link it to its risks, update it when work changes |
| Check the controls | Ask owners, test the important ones, record what failed |
| Report | Judge the whole system, sign the yearly statement, tell the people above |

**What stays out:**

- **Doing the audit,** in [Audits](oversight.md#audits). An agency's own internal auditors would use that module.
- **Security controls on computer systems,** in System authorization, a later design.
- **Writing policies,** in Policy and directives.
- **Injuries and hazards,** in Workplace safety.

## Core: one record for fixing what was found

Four designs have the same shape: something is wrong, an office agrees to fix it by a date, and someone checks the proof.

| Domain | What it calls it today | What would change |
| --- | --- | --- |
| Oversight | Corrective Action, in the foundation | Moves to Core. The foundation adds a lookup to its Recommendation. |
| Emergency management | Improvement Item | Uses Core's record, so the module drops from 20 tables to 19 |
| IT Service Management | The action half of a security weakness | Uses Core's record once System authorization is designed. The weakness stays there. |
| Internal controls | Nothing yet | Uses it from the first round |

**It passes [both tests](patterns-and-build-order.md#how-i-decided).** At least three domains need the same fields. And something is gained by having the rows together: the federal rules want leaders told how all the fixes are going, wherever each one came from.

**Corrective Action holds:**

- what's wrong, in plain words, and its cause
- what will be done, the office, the person and the priority
- the first due date and the current one
- when the office said it was done, and the proof
- who checked, when, and what they found
- when to check again
- whether the office turned it down, and why
- whether the public can see it

**Corrective Action Date Change** holds each move of the date: the old date, the new one, the reason and who allowed it. That follows the [rule for dates that move many times](../design-conventions.md#shared-patterns).

Steps along the way are Core's Action Items. Each module adds its own lookup to say where the problem came from.

**The auditor's verdict stays apart.** The agency marks its action done and checked. The auditor closes the Recommendation, in the foundation, on their own evidence. When the two disagree, as they do 89 times at Social Security, the system should show it.

**Only for what this agency has to fix.** What a contractor, a grantee or a regulated business has to fix stays in its own module. So does discipline: Misconduct's Corrective Action Decision is about a person, and has nothing to do with this.

**Who sees it:** the office that has to fix it, whoever checks it, and the follow-up official. A security weakness belongs to the security team, so the follow-up official sees a count and not the details. Titles have to stay plain, because a lookup shows a record's name even to someone who can't open it.

### Core's risk record needs work

Three modules already use Risk Item. It has one rating and no history. It needs a response (accept, reduce, share or avoid), an owner, the next review date, and marks for fraud, improper payments, information security and change.

**Two related tables could go.** Only Executive Coordination shows Core's Analysis and Impact in its app, and its [rework](correspondence-and-legal-matters.md) is already approved. Risk ratings and corrective actions cover what they were for.

## Internal Controls, in three rounds

The module goes in `oversight/` and needs the Oversight foundation.

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Audit Received | One audit of this agency by anyone: the auditor, the number, the key dates, who coordinates, and the comments on the draft |
| 1 | Risk Acceptance | A decision not to fix something, or not yet: who decided, why, and when it ends. *Changed December 30, 2026:* it goes to [Core](system-authorization.md#core-move-risk-acceptance-there) instead. |
| 2 | Assessable Unit | A program or office judged as one piece: its manager, how much money it handles, and when it was last reviewed |
| 2 | Control | One check: what's done, how often, who owns it, who does it, whether it prevents or catches problems, and the proof it leaves |
| 2 | Risk Rating | One rating of a risk on a date, before and after its controls: likelihood, impact, who rated it and why |
| 3 | Assessment Cycle | One period's work: what's in scope, when requests go out, and when answers are due |
| 3 | Control Self-Check | One owner's answer for one control in one period, with a note on any problem |
| 3 | Control Test | One test by someone else: the sample, the result and the evidence |
| 3 | Control Deficiency | One weakness: whether the control was missing, badly designed or not followed, how serious it is, and how it was found |
| 3 | Principle Evaluation | A yearly judgment on one of the 17 standard principles |
| 3 | Assurance Statement | A signed statement by a manager or the agency head, with the weaknesses it reports |

**Reused, not rebuilt:**

- **Recommendation and Records Request,** from the [Oversight foundation](oversight.md#the-oversight-foundation). The module adds a lookup from each to the audit received.
- **The 17 principles and any other standard,** as Core's Compliance Requirements.
- **Reviewing a draft reply,** as Core's [Review Request](correspondence-and-legal-matters.md#core-one-table-for-asking-another-office).

**Why use the foundation's Recommendation?** The Inspector General writes it and management answers it, so it's one record with two sides. The Oversight design expected this. For an outside auditor, the agency types it in. It needs a few more columns: the auditor's own number, the year it was first reported, and the earlier one it repeats.

**The cost is real.** An agency with no Inspector General would install 11 foundation tables and use two. They don't have to appear in the app, but they're there.

**A control can cover several risks,** and a risk can need several controls. A plain many-to-many link is enough.

**A risk points to the goal it threatens.** *Changed December 30, 2026:* the goal is a record in [Core](strategic-planning.md#core-one-new-table). It was going to be text.

## What happens to Operational Excellence

Four of its 11 tables already go to Emergency Management. Here are the other seven:

| Table | Where it goes |
| --- | --- |
| Finding | Control Deficiency |
| Recommendation | The Oversight foundation's Recommendation |
| Inspection | Control Test. Safety inspections go to [Workplace Safety](workplace-safety.md). |
| Operational Item | Assessable Unit |
| Operational Incident | Nowhere as a table. Broken equipment is a work order, an outage belongs to IT, an injury to [Workplace Safety](workplace-safety.md), and a failed control is a deficiency. |
| Readiness Assessment | Nowhere. Its parts are typed-in totals, and tests and plan reviews cover the subject. |
| Operational Impact | Nowhere. It collects staff ideas, savings and awards, and no domain covers that. |

**Then the module retires.** The one real loss is a place for staff ideas. If you want to keep that, say so before it goes.

## Rules to build in

1. **Nobody checks their own fix.** The person who says it's done can't be the person who confirms it.
2. **No proof, no closing.** Turning down a recommendation needs a reason, and the legal basis if that's the reason.
3. **Check again later.** Set a date when an important fix is confirmed. BART's results show why.
4. **Never write over the first due date.** Every move is a record.
5. **Make silence visible.** Accepting a risk is a decision with a name and an end date. A date that passes isn't one.
6. **Ask for the cause,** not only the symptom.
7. **Ask each owner about their own controls only,** in a short question that says what "worked" means.
8. **An unanswered self-check is a problem to list,** not a yes.
9. **Test the riskiest controls first,** and compare the results with what the owners said.
10. **Work out the after-controls rating from tests where there are any.** Warn when a rating relies on a control that failed.
11. **Block a clean yearly statement** while a serious weakness is open.
12. **Keep the days as data:** 180 days for a federal decision, six months for a California plan.

**The license question.** South Dakota asks 548 people two short questions a year. Each might need a paid license to open the app. Test whether an emailed form can do it before building round 3. *Changed December 30, 2026:* [Staff Question](staff-without-a-license.md#one-shared-table-staff-question) answers this, once its test passes.

## What the module wouldn't do

- **Watch transactions for fraud.** It records the control, not the payments.
- **Test controls automatically.** The federal rules encourage it, and it's a later step.
- **Predict or price risks.** Ratings stay simple, on a scale the agency sets.
- **File with the federal audit clearinghouse.** It produces the list to file.
- **Replace the auditors' own system.** An Inspector General may keep a separate one. Then recommendations arrive by hand or as a file.
- **Give the public a website.** San Diego and BART publish which recommendations are done. That goes on the [list for portals](../backlog.md#portals).

## What it does to the patterns and the build order

- **"Fixing what was found" is settled:** Corrective Action, in Core.
- **"Second look" gets a clear case:** the office's word, the check, and a later check are three facts.
- **Rules held as data** gets the rating scale, the self-check questions and the deadlines.
- **Build Corrective Action in [step 4](patterns-and-build-order.md#a-build-order), with Oversight,** instead of moving Investigations' table to the foundation and then to Core.
- **Add step 12: Internal Controls.** Its first round needs only Core and the Oversight foundation, so it could follow step 4.

## Library changes

| Change | Why |
| --- | --- |
| Add the domain, as outlined above | It doesn't exist |
| Add a shared corrective action, and use it in Audits | Audits has nowhere to record each action. The [Oversight design](oversight.md#library-changes) found this too. |
| **Correct the audit follow-up rule** in Audits, Contract administration and Grants. *Done December 30, 2026.* | All three cited the 1982 circular, which was replaced in November 2024. The six months for a decision stay, because [a law](https://www.law.cornell.edu/uscode/text/5/405) sets them too. The new circular has no 30 days for recording a debt, and no longer asks the follow-up official for a report of their own twice a year. |

The last one was a mistake on the live site, so it didn't wait for the build.

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put Corrective Action in Core,** with a record for each change of date. *Approved.* It closes [decision 12](emergency-management.md#decisions) of the Emergency management design.
2. **Take Corrective Action out of the Oversight foundation,** which drops from 12 tables to 11. *Approved.* This changes an approved design.
3. **Replace Emergency Management's Improvement Item** with it. *Approved.* This changes an approved design too.
4. **Keep what outsiders have to fix in each module.** *Approved.*
5. **Build Internal Controls as a new module** on the Oversight foundation, and use its Recommendation for outside audits. *Approved.* The other choice is a second recommendation table.
6. **Answer audits first,** then risks and controls, then checks and the yearly statement. *Approved.*
7. **Leave internal auditors' work in Audits.** *Approved.*
8. **Rework Core's Risk Item,** and drop Analysis and Impact when Executive Coordination is reworked. *Approved.*
9. **Retire Operational Excellence,** without carrying over incidents, readiness assessments or staff ideas. *Approved.*
10. **Add Internal Controls as step 12,** and build Corrective Action in step 4. *Approved.*
11. **Correct the audit follow-up rule in the library now.** *Approved.*

## What hasn't been checked

- **Relief for whistleblowers.** Investigations also uses its corrective action for a reprisal complaint. That's about one person, so it may need to stay in Investigations.
- **The federal standards themselves.** The Government Accountability Office's site wouldn't let me read its 2025 edition. I used the circular, which lists the same 17 principles.
- **Requests from a state's control office.** I found none. South Dakota's guide says it uses shared folders and SharePoint, and that may be out of date.
- **How a security weakness fits.** *Checked December 30, 2026:* it fits [without new columns](system-authorization.md#does-corrective-action-hold-up).
- **Payment integrity.** Federal agencies estimate improper payments each year. I left it out and didn't read those rules.
- **Whether the follow-up official can see a count without the details.** Nothing was tried in Dataverse.
