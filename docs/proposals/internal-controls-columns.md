# Columns: Internal Controls

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Internal controls design](internal-controls.md) · [Core's columns](core-columns.md) · [Oversight foundation columns](oversight-audits-ethics-columns.md#the-oversight-foundation) · [Staff without a license](staff-without-a-license.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 12 in the build order: all three rounds of Internal Controls, and the two shared tables that come with it. That's 13 tables and 238 columns, with 27 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** Its ten tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **One gap is in Core, and it affects every module.** A corrective action has room for one check. Checking again later would write over the first result, so I'd give each check its own row.
- **Risk levels come from a small table the agency fills in.** Then two people who rate the same risk the same way get the same level.
- **Each owner gets one question for each control, with four answers.** One answer is "Not My Control", because lists of owners go out of date.
- **Staff Question gets its columns here,** since this is the first step that needs it. Its test still has to pass before round 3 is built.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means it's in Operational Excellence today, sometimes under another name, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

A user or team owns every table here except Risk Level Rule, which the agency owns. Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

## First round: answering audits

It needs Core and the Oversight foundation. **The recommendations themselves are the foundation's** [Recommendation](oversight-audits-ethics-columns.md#recommendation), which gains [four columns](#links-and-columns-these-add). Each fix is Core's Corrective Action.

### Audit Received

**The person who coordinates the audit owns it.** One row is one audit of this agency, by anyone. Offices that have to answer see it once the coordinator shares it.

**Name:** a title, such as "2026 single audit".

| Column | Type | Notes |
| --- | --- | --- |
| Auditor Kind, R | New choice | Inspector General, State Or Local Auditor, Federal Auditor, Accounting Firm, Funder, Internal Auditor, Other |
| Auditor Account, P | Lookup to Account | |
| Auditor Contact Person, P | Lookup to Contact | |
| Oversight File | Lookup, in the Oversight foundation | For the agency's own Inspector General |
| Audit Kind, R | New choice | Financial, Federal Grants, Performance, Compliance, Security, Other |
| Auditor Report Number | Text | |
| Organization Unit, R | Lookup | |
| Program | Lookup | |
| Audit Subject, R | Long text | |
| Period Start Date, Period End Date | Date | What the audit looks at |
| Fiscal Period | Lookup to Core's Fiscal Period | |
| Told Date, R | Date | |
| First Meeting Date | Date | |
| Last Meeting Date | Date | |
| Draft Received Date | Date | |
| Draft Comments Due Date | Date | |
| Draft Comments | Long text | The agency's side, for the final report |
| The approval | Four columns | For the comments |
| Draft Comments Sent Date | Date | |
| Report Date | Date | |
| Report Received Date | Date | The federal 180 days run from here for an outside auditor |
| Auditor Opinion | New choice | Clean, Clean With Exceptions, Adverse, No Opinion, Not That Kind Of Audit |
| Fix Plan Due Date | Date | |
| Fix Plan Sent Date | Date | |
| Audit Received Status, R | New choice | Told, Under Way, Draft In, Report In, Closed |
| Closed Date | Date | Not while a recommendation is open |
| Report URL | Link | |
| Document | Lookup to Core's Document | |

## Second round: risks and controls

It needs only Core. The risk is Core's [Risk Item](core-columns.md), which three modules already use.

### Assessable Unit

**The manager who runs it owns it.** It's Operational Item today.

**Name:** a title, such as "Payroll" or "Road repair grants".

| Column | Type | Notes |
| --- | --- | --- |
| Unit Code, M | Text | |
| Organization Unit, R, M | Lookup | |
| Parent Assessable Unit, M | Lookup | |
| Program | Lookup | |
| Unit Purpose, R, M | Long text | |
| Legal Authority, M | Lookup | |
| Yearly Spending | Money | |
| What It Handles | New choice, several allowed | Payments, Money Coming In, Grants, Payroll, Contracts, Private Data, Property, Public Safety |
| Is Critical, R, M | Yes or no | |
| Outside Provider Account, P | Lookup to Account | A company that does part of the work |
| Recent Changes | Long text | New law, system, leader or money. Change is a risk in itself. |
| Last Reviewed Date, M | Date | |
| Next Review Date, R, M | Date | |
| Is Active, R | Yes or no | |

### Control

**The person who answers for it owns it.** One row is one check the agency does.

**Name:** parts. The number and the title, such as "PAY-014 Second person approves overtime".

| Column | Type | Notes |
| --- | --- | --- |
| Control Number, R | Text | |
| Control Title, R | Text | |
| Assessable Unit, R | Lookup | |
| Organization Unit, R | Lookup | |
| What Is Done, R | Long text | |
| What Working Means, R | Long text | One plain sentence. The self-check shows it. |
| What It Uses | Long text | The reports or forms it needs |
| Limits | Text | Such as "every payment over $5,000" |
| When Something Is Wrong | Long text | What the person does next |
| Proof It Leaves, R | Long text | |
| Control Kind, R | New choice | Approval, Split Duties, Comparing Records, Limited Access, System Check, Supervision, Physical Protection, Keeping Records, Reporting |
| Control Purpose, R | New choice, several allowed | Operations, Reporting, Compliance |
| Prevents Or Catches, R | New choice | Prevents, Catches |
| Done By Kind, R | New choice | A Person, A System, Both |
| Schedule Frequency, R | Core's choice | |
| Done By Title | Text | The job, since people move |
| Done By Person, P | Lookup to Contact | |
| Done By Account, P | Lookup to Account | When a company does it |
| System Used | Text | |
| Is Key Control, R | Yes or no | The ones that matter most |
| Legal Authority | Lookup | |
| Start Date | Date | |
| Next Review Date, R | Date | |
| Last Self-Check Date, Last Self-Check Answer | Date, choice | Worked out |
| Last Tested Date, Last Test Result | Date, Core's Pass Fail Status | Worked out |
| Control Status, R | New choice | Planned, In Use, Retired |
| Document | Lookup to Core's Document | The written procedure |

**Two many-to-many links:** one to the risks it covers, and one to the principles it supports.

### Risk Rating

**Whoever rated it owns it.** One row is one rating on one date. It's locked once it's saved as final, so the history stays true.

**Name:** parts. The risk's number and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Risk Item, R | Lookup | |
| Rated Date, R | Date | |
| Likelihood Before Controls, R | Core's Degree | |
| Impact Before Controls, R | Core's Degree | |
| Level Before Controls | Core's Degree | Worked out from the [rules](#risk-level-rule) |
| Likelihood Reason, R | Long text | |
| Impact Reason, R | Long text | |
| Likelihood After Controls | Core's Degree | |
| Impact After Controls | Core's Degree | |
| Level After Controls | Core's Degree | Worked out the same way |
| After Rating Basis | New choice | Judgment, Self-Checks, Tests |
| Relies On Failed Control, R | Yes or no | Worked out. It warns, and doesn't block. |
| Is Final, R | Yes or no | |

**The latest final rating copies to the risk.** Core's likelihood, severity and overall level always show the newest one. They show the level after controls when there is one.

### Risk Level Rule

New. **The agency owns it.** One row turns a likelihood and an impact into a level, and says what that level calls for.

**Name:** parts. The likelihood and the impact.

| Column | Type | Notes |
| --- | --- | --- |
| Likelihood, R | Core's Degree | |
| Impact, R | Core's Degree | |
| Risk Level, R | Core's Degree | |
| Needs A Control, R | Yes or no | |
| Self-Check Every Months | Whole number | |
| Test Every Months | Whole number | |
| Effective Start Date, R; Effective End Date | Date | |

## Third round: checking and reporting

It needs Process Automation, for the questions.

### Assessment Cycle

**The internal control officer owns it.** One row is one period's work.

**Name:** a title, such as "Spring 2027 self-checks".

| Column | Type | Notes |
| --- | --- | --- |
| Assessment Cycle Kind, R | New choice | Self-Checks, Tests, Yearly Evaluation |
| Organization Unit, R | Lookup | |
| Fiscal Period | Lookup to Core's Fiscal Period | |
| Period Start Date, Period End Date, R | Date | |
| Lowest Risk Level | Core's Degree | It includes this level and above |
| Scope Notes | Long text | What's left out, and why |
| Compliance Framework | Lookup to Core's Compliance Framework | Where the principles come from |
| Question Text | Long text | For self-checks |
| Send Date | Date | |
| Due Date, R | Date | |
| Remind Every Days | Whole number | |
| Sent Count, Answered Count, Problem Count | Whole number | Worked out |
| Assessment Cycle Status, R | New choice | Planned, Open, Closed |
| Closed Date | Date | |

### Control Self-Check

**The control's owner at the time owns it.** One row is one control in one cycle.

**Name:** parts. The control's number and the cycle's period.

| Column | Type | Notes |
| --- | --- | --- |
| Assessment Cycle, R | Lookup | |
| Control, R | Lookup | |
| Control Text Asked, R | Long text | Copied, because the control can change later |
| Staff Question | Lookup, in Process Automation | |
| Due Date, R | Date | |
| Self-Check Answer, R | New choice | Waiting, Worked, Didn't Always Work, Wasn't Done, Not My Control |
| Answer Comment | Long text | Required for every answer except the first two |
| Answered By Person, P | Lookup to Contact | |
| Answered Date | Date | |
| Checked By, P | Lookup to User | Someone in the control office who reads each problem |
| Was Misread | Yes or no | The owner picked the wrong answer |
| Control Deficiency | Lookup | |

**No answer stays "Waiting",** and the officer's list shows it as a problem.

### Control Test

**The tester owns it, and the tester can't be the control's owner.** Operational Inspection's reviews move here.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Test Number, R, M | Text, numbered automatically | |
| Control, R | Lookup | |
| Assessment Cycle | Lookup | |
| Control Text Tested, R | Long text | Copied |
| Tested By Kind, R | New choice | Control Office, Internal Auditor, Outside Auditor, Provider's Own Report |
| Tester Person, P, M | Lookup to Contact | One of these two is filled in |
| Tester Account, P | Lookup to Account | |
| Test Date, R, M | Date | |
| Period Start Date, Period End Date | Date | |
| Test Methods, R | New choice, several allowed | Asked, Watched, Read The Records, Did It Again, Checked All By System |
| Test Steps, R, M | Long text | |
| Items In All | Whole number | |
| Items Tested | Whole number | |
| How Items Were Picked | Long text | |
| Items With Problems | Whole number | |
| Design Result, R | Core's Pass Fail Status | Would it work if people followed it? |
| Working Result | Core's Pass Fail Status | Do people follow it? |
| Result Notes, M | Long text | |
| Agrees With Self-Check | Yes or no | Worked out |
| Reviewed By, P | Lookup to User | |
| Reviewed Date | Date | |
| Next Test Date, M | Date | |
| Control Test Status, R | New choice | Planned, Under Way, In Review, Final |
| Document, M | Lookup to Core's Document | |

### Control Deficiency

**The manager who has to fix it owns it.** It's Operational Finding today.

**Name:** a number. What's wrong stays out of every list of names.

| Column | Type | Notes |
| --- | --- | --- |
| Deficiency Number, R, M | Text, numbered automatically | |
| Control | Lookup | Empty when there was no control at all |
| Assessable Unit, R, M | Lookup | |
| Organization Unit, R, M | Lookup | |
| Risk Item, M | Lookup | |
| Deficiency Description, R, M | Long text | |
| Deficiency Kind, R | New choice | Missing, Badly Designed, Never Put In Place, Not Followed |
| Deficiency Cause, M | Long text | Required before a fix gets planned |
| Deficiency Effect, M | Long text | |
| Money Affected | Money | |
| Other Controls That Help | Long text | What lowers the harm meanwhile |
| Deficiency Level, R | New choice | Minor, Significant, Material |
| Level Reason | Long text | Required for the last two |
| Level Decided By, P | Lookup to User | |
| Part Of Deficiency, M | Lookup to Control Deficiency | Several small ones can add up to a big one |
| How It Was Found, R, M | New choice | Self-Check, Control Test, Audit, Daily Work, Report From Someone, Other |
| Control Test | Lookup | |
| Recommendation | Lookup, in the Oversight foundation | When an auditor found it |
| Found Date, R, M | Date | |
| Told Leaders Date | Date | |
| Told Inspector General Date | Date | |
| Repeats Deficiency | Lookup to Control Deficiency | |
| Deficiency Status, R, M | New choice in Core, Weakness Status | Open, Being Fixed, Fixed, Accepted, Not A Problem |
| Closing Evidence, M | Long text | Required for Fixed |
| Closed By, P | Lookup to User | Not its owner |
| Closed Date, M | Date | |
| Document, M | Lookup to Core's Document | |

**"Fixed" needs a corrective action that passed its check.** "Accepted" needs an approved Risk Acceptance that hasn't run out.

### Principle Evaluation

**The internal control officer owns it.** One row is one principle in one year.

**Name:** parts. The principle's number and the year.

| Column | Type | Notes |
| --- | --- | --- |
| Assessment Cycle, R | Lookup | |
| Compliance Requirement, R | Lookup to Core's Compliance Requirement | The principle. Its parent is the component. |
| Applies Here, R | Yes or no | |
| Does Not Apply Reason | Long text | Required for a no |
| Is Well Designed | Yes or no | |
| Is In Place | Yes or no | |
| Is Working | Yes or no | |
| Evaluation Summary, R | Long text | |
| The approval | Four columns | |
| Document | Lookup to Core's Document | |

A many-to-many link lists the deficiencies that count against it.

### Assurance Statement

**The manager who signs it owns it.** It's locked once it's signed.

**Name:** parts. The office and the year.

| Column | Type | Notes |
| --- | --- | --- |
| Assessment Cycle, R | Lookup | |
| Organization Unit, R | Lookup | |
| Parent Assurance Statement | Lookup | The one it feeds, up to the agency head's |
| As Of Date, R | Date | |
| Assurance Result, R | New choice | Controls Work, Work Except As Listed, No Assurance |
| Result Basis, R | Long text | |
| Finance Systems Conform | New choice | Yes, No, Not Asked |
| Finance Systems Notes | Long text | |
| Statement Text, R | Long text | |
| Signed By Person, P | Lookup to Contact | |
| Signer Title | Text | Copied, because it can change |
| Signed Date | Date | |
| Due Date, R | Date | |
| Sent To | Long text | |
| Sent Date | Date | |
| Assurance Statement Status, R | New choice | Draft, Waiting For Signature, Signed, Sent |
| Public URL | Link | |
| Document | Lookup to Core's Document | The signed copy |

A many-to-many link lists the deficiencies it reports. **A rule blocks "Controls Work" while a material one is open,** in that office or one below it.

## Two shared tables

### Corrective Action Check

New, in Core. **Whoever did the check owns it, and it can't be the person who did the work.** It's locked once it has a result.

**Name:** parts. The kind of check and its date.

| Column | Type | Notes |
| --- | --- | --- |
| Corrective Action, R | Lookup | |
| Fix Check Kind, R | New choice | First Check, Later Check |
| Due Date | Date | |
| Checked By, P | Lookup to User | Never the person in Completed By |
| Checked Date | Date | |
| Check Result | Core's Pass Fail Status | |
| Check Notes | Long text | Required once there's a result |
| Document | Lookup to Core's Document | |

**A failed later check reopens the fix.** The Check columns already on Corrective Action stay, and show the latest check.

### Staff Question

New, in Process Automation. It replaces Interactive Prompt and Interactive Response. **The team that asked owns it.** The [design](staff-without-a-license.md#one-shared-table-staff-question) sets out what it's for.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Question Number, R | Text, numbered automatically | |
| Asked Person, R, P | Lookup to Contact | |
| Sent To Email, P | Text | Copied when it's sent |
| Question Text, R | Long text | It goes in an email, so nothing private |
| Answer Kind, R | New choice, Staff Answer Kind | Yes Or No, One From A List, Number, Words |
| Answer Choices | Long text | One on each line |
| Source Module, R | Text | |
| Source Record ID, R | Text | Each module's own record also has a lookup back |
| Source Record Link | Link | For people with a license |
| Send Date, R | Date | |
| Sent Date Time | Date and time | |
| Due Date, R | Date | |
| Last Reminded Date | Date | |
| Reminder Count | Whole number | |
| Answer Text | Long text | |
| Answer Number | Decimal | |
| Answer Comment | Long text | |
| Answered By Person, P | Lookup to Contact | |
| Answered By Email, P | Text | What the email system reported |
| Entered By, P | Lookup to User | When a supervisor typed in someone's answer |
| Answered Date Time | Date and time | |
| Staff Question Status, R | New choice | Waiting To Send, Sent, Answered, Ran Out, Canceled, Couldn't Send |

## What goes away

| Today | What happens to it |
| --- | --- |
| Item Type, Primary Location, Security Classification and Compliance Framework on Operational Item | Nothing in this module uses them |
| Inspection Frequency (Days) on Operational Item | The level of risk sets how often |
| The five counts of findings on Operational Inspection | Reports count them |
| Who checked a finding, and when | The check on its corrective action holds it |
| Finding types such as Best Practice and Lesson Learned | They aren't weaknesses, so they don't move |
| Recommendation | It moves to the Oversight foundation's table, as [approved](internal-controls.md#what-happens-to-operational-excellence) |

## Links and columns these add

| Table | Gains |
| --- | --- |
| Recommendation, in the Oversight foundation | Audit Received, Finding Text, Assistance Listing Number, Not Fixed Reason |
| Oversight Records Request, in the same place | Audit Received |
| Risk Item, in Core | Assessable Unit, Latest Risk Rating, Highest Level Allowed |
| Corrective Action, in Core | Control Deficiency, Times Reopened |
| Risk Acceptance, in Core | Control Deficiency |
| Review Request, in Core | Audit Received |

That's 12 columns. **Finding Text matters most.** A federal grant audit reports findings, and its rules ask for the status of each one. Without it, the agency would have the auditor's advice and not what the auditor found.

**Statements due on a schedule,** such as California's every odd year, use Core's Required Report. So does its update every six months.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Federal circular on controls](https://www.whitehouse.gov/wp-content/uploads/2026/03/OMB-Circular-No.-A-123-2026.pdf):** risks marked for fraud, improper payments, information security and change | Yes, with Core's Risk Marks |
| A level of risk the agency will accept | Yes. Added by this test. |
| Weaknesses in design, in putting it in place and in daily use | Yes. The second was added by this test. |
| Small weaknesses that add up to a serious one | Yes. Added by this test. |
| Each weakness told to the next supervisor and the Inspector General | Yes. The dates were added by this test. |
| A reason when a principle doesn't apply | Yes. Added by this test. |
| Whether the finance systems meet the standards, said separately | Yes. Added by this test. |
| Watching the controls of outside providers | Yes, as a control test from the provider's own report |
| "Corrected" only after a check, in writing, with evidence | Yes |
| **[Audit follow-up](https://www.whitehouse.gov/wp-content/uploads/2024/11/M-25-01-Revised-Circular-A-50.pdf):** a decision within 180 days | Yes. The clock starts at receipt for outside auditors, which this test added. |
| **[Federal grant audits](https://www.law.cornell.edu/cfr/text/2/200.511):** the auditor's number, and the year each finding started | Yes, already on Recommendation |
| Why an old finding came back or isn't fixed | Yes. Added by this test. |
| A contact, an action and a date for each fix | Yes |
| **[South Dakota](https://bfm.sd.gov/sbic/docs/State%20of%20South%20Dakota_Internal%20Control%20Framework.pdf):** a reason for each half of a rating | Yes. Added by this test. |
| Twenty required facts about each risk and control, from its number to the plan for fixing it | Yes. What a control is for, what it uses, and what to do when something's wrong were added by this test. |
| Impact judged separately for money, operations, rules and public trust | Partly. There's one impact, and its reason can say which. |
| Self-checks twice a year, and tests for high risks | Yes, with Risk Level Rule. Added by this test. |
| **[California](https://dof.ca.gov/media/docs/programs/osae/state-leadership-accountability-act-slaa/GLSLAAOverview.pdf):** a report every other year, and a plan every six months until it's fixed | Yes, with Required Report |
| **[New York](https://www.osc.ny.gov/files/state-agencies/guidance/pdf/agencies-ictf-docs-internal-control-act.pdf):** training, and a control officer | Training belongs to Learning. The officer is a role, not a record. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Social Security](https://oig.ssa.gov/~assets/uploads/002612.pdf): 89 recommendations closed but not done | Yes. The agency's fix and the auditor's verdict are separate. |
| [BART](https://oig.bart.gov/files/26e3bd2a3/OIG+Status+Update+on+Recommendations+%E2%80%93+May+2026.pdf): fixes that didn't last | Yes, with Corrective Action Check. Added by this test. |
| [Federal Election Commission](https://www.fec.gov/resources/cms-content/documents/IPA-Examination-Report-of-FEC-OMB-A-123-and-ERM-Programs-Final.pdf): nobody scored the likelihood or impact of fraud | Yes. Both are required. |
| Risks with no link to controls, tests or fixes | Yes |
| [South Dakota's universities](https://boardsandcommissions.sd.gov/bcuploads/Draft%206-29-26%20SBIC%20minutes.pdf): owners who misread the question | Yes. What Working Means, and a mark for a wrong answer, were added by this test. |
| [New York City's school retirement system](https://www.bers.nyc.gov/assets/bers/downloads/pdf/requests-for-proposals/rfp_2025-003_audit_mgmt._software_solution.pdf): managers answer findings and attach proof | Yes |
| Import from and export to spreadsheets | Dataverse does that |
| [Tennessee](https://www.rfpmart.com/1160623-usa-tennessee-governance-risk-and-compliance-software-rfp.html): control results that change the risk | Partly. A failed control flags the rating, and a person decides. |
| Risks and controls that pass down to lower offices | No. Each office keeps its own. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Corrective Action Check, new, in Core | The design says the office's word, the check and a later check are three facts. Core had room for two. |
| Risk Level Rule, new | The design asked for the scale to be data and gave it no table |
| One question for each control, not two | South Dakota's 548 owners got 2,670 requests. Two each would double the email. |
| Finding Text on Recommendation | Grant audits report findings, and the design only had advice |
| The five parts of a control system get no table | Each is the parent of its principles, so a report can judge it |

## Library changes

The domain isn't in the library yet. Its outline gains three things:

| Process | Add |
| --- | --- |
| Fix it | A record of each check, including the later ones |
| Check the controls | An answer for "this isn't mine", and a look at each reported problem before it counts |
| Know the risks | A rule that turns likelihood and impact into a level, and says what it calls for |

## Decisions

Every decision is approved.

1. **Build the first round,** one table, with these columns. *Approved.*
2. **Build the second round,** four tables. *Approved.*
3. **Build the third round,** six tables. *Approved.*
4. **Add Corrective Action Check to Core,** and build it with Corrective Action in step 4. *Approved.* This changes approved Core columns. The other choice is to rely on Dataverse's change history, which people can't easily report on.
5. **Add Risk Level Rule,** owned by the agency. *Approved.* The other choice is to let each person pick the level.
6. **Build Staff Question with these columns,** once its [test](staff-without-a-license.md#a-test-for-you-to-approve-later) passes. *Approved.*
7. **Ask one question for each control, with four answers.** *Approved.* This changes the approved design.
8. **Add the 12 columns to other tables.** *Approved.*
9. **Add the 27 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** The rule on the yearly statement has to look at offices below it, and that's the hardest one here.
- **Emailed questions.** The test hasn't run, and round 3 depends on it. Without it, each of those owners may need a license.
- **South Dakota's own form.** Its sample self-check is a picture that I couldn't read, so the question and its answers are mine.
- **The scale.** Core's Degree has six steps, and South Dakota uses four. An agency can leave some out of its rules, but the list still shows them.
- **Who should see a fraud risk.** Its description can teach someone how to steal. Sharing by office may not be tight enough.
- **The federal standards themselves,** as the design says. I used the circular.
- **The four ways to test a control.** They're the usual auditors' list, written from memory. Checking everything by system is my addition.
- **Forms, views, roles and flows.** Those come with the build.
