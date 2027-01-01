# Columns: Projects and Portfolios

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Projects design](projects-and-benefits.md#projects-and-portfolios) · [Core's columns](core-columns.md) · [Benefits Enrollment columns](benefits-enrollment-columns.md) · [Strategic Planning columns](strategic-planning-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 19 in the build order: all three rounds of Projects and Portfolios, which reworks today's Project Tracking. That's 13 tables and 250 columns, with 11 new choices. What a project was expected to cost is in Core's [Initiative Estimate](core-columns.md#initiative-estimate), which is already approved.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** All 13 tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **A project shows its first estimate beside its latest one.** Nobody can edit either. That's what lawmakers in Vermont couldn't see.
- **The row for a report exists before the report does,** with a due date. So a missing one shows.
- **Staff hours from other offices count,** because auditors in Michigan found they were left out.
- **More than a third of today's columns go away.** Most repeat what the initiative, the estimates or the reports already say.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means the column exists today, sometimes under another name, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns. The agency owns two lists, Project Criterion and Project Work Item Type. A user or team owns the rest.

## First round: oversight

Six tables. It needs only Core.

### Project

**The project manager owns it,** or their team. Everyone who uses the app can read it.

**Name:** a title, such as "New licensing system".

| Column | Type | Notes |
| --- | --- | --- |
| Project Code, M | Text | |
| Organization Initiative, R, M | Lookup to Core's Organization Initiative | The goals, the parent and the estimates are there |
| Project Type, R, M | Choice, kept as it is | |
| Project Risk Level, R | Core's Simple Degree | |
| Is Major Project, R | Yes or no | It needs an answer from outside the agency before it starts |
| Organization Unit, R, M | Lookup | Whose project it is |
| Delivery Organization Unit, M | Lookup | Who does the work |
| Project Manager Person, R, P, M | Lookup to Contact | |
| Sponsor Person, R, P, M | Lookup to Contact | |
| Business Owner Person, P, M | Lookup to Contact | |
| Oversight Reviewer, R, P | Lookup to User | Never the manager. They review each report. |
| Vendor Account, P, M | Lookup to Account | |
| Agreement, M | Lookup to Core's Agreement | |
| Project Request, M | Lookup | In round 2 |
| Legal Authority, M | Lookup | |
| Project Scope, R, M | Long text | |
| What's Out Of Scope | Long text | |
| Assumptions And Limits, M | Long text | |
| Charter Document, Plan Document, M | Lookup to Core's Document | |
| Project Site URL, Repository URL, M | Link | |
| Actual Start Date, Actual End Date, M | Date | |
| Cost So Far, M | Money | Worked out from the newest reviewed report |
| Project Health, M | Core's Item Health Status | Worked out in the same way |
| Current Project Phase, M | Lookup to Project Phase | Worked out. Text today. |
| Report Frequency, R | Core's Schedule Frequency | |
| Is Public, R | Yes or no | For a list of major projects online |
| Project Stage, R, M | Choice, changed | Planned, Under Way, Paused, Finished, Stopped |
| Stop Reason | Long text | Required for Paused and Stopped |
| Closing Summary, M | Long text | |
| Lessons Learned, M | Long text | |

The first and latest cost and finish date, and how far each has slipped, show from [Organization Initiative](core-columns.md#changes-to-tables-already-in-core). *Moved there January 1, 2027.*

**A project can't be Finished** while a milestone is open or a benefit has no result date. Arizona's auditors [asked for that check](https://www.azauditor.gov/sites/default/files/23-104_Report.pdf).

### Project Phase

**The project manager owns it.**

**Name:** a title, such as "Detailed planning".

| Column | Type | Notes |
| --- | --- | --- |
| Project, R | Lookup | |
| Sort Order, R | Whole number | |
| Project Phase Kind, R | New choice | Starting, Planning, Building, Testing, Going Live, Closing, Other |
| Planned Start Date, Planned End Date, R | Date | |
| Actual Start Date, Actual End Date | Date | |
| Money Asked For, Money Released | Money | |
| Money Released Date | Date | |
| What Has To Be True, R | Long text | Before the next phase can start |
| Outside Review | Lookup to Core's Document | What an independent reviewer found |
| Phase Decision | New choice | Go On, Go On With Conditions, Change It, Pause, Stop |
| Phase Decision Notes | Long text | Required, except for Go On |
| Phase Decided By, P | Lookup to User | Never the manager |
| Phase Decision Date | Date | |
| Project Phase Status, R | New choice | Waiting, Under Way, Decision Needed, Finished, Stopped |

**The next phase can't start** until this one has a decision to go on.

### Project Milestone

**The project manager owns it.** One row is one result.

**Name:** a title, such as "Old records moved over".

| Column | Type | Notes |
| --- | --- | --- |
| Project, R, M | Lookup | |
| Project Phase | Lookup | |
| Project Milestone Type, M | Choice, kept as it is | |
| Milestone Description, M | Long text | |
| How We'll Know It's Done, R, M | Long text | |
| First Planned Date, R, M | Date | Copied when the phase starts, and locked |
| Planned Date, R, M | Date | |
| Actual Date, M | Date | |
| Days Late, M | Whole number | Worked out from the first planned date |
| Why It's Late, M | Long text | |
| Is Key Milestone, R, M | Yes or no | It moves the finish date |
| Waits For Milestone, M | Lookup to Project Milestone | Text today |
| Contract Deliverable Number | Text | The number in the contract |
| Payment Amount | Money | What the vendor gets for it |
| Accepted By, P, M | Lookup to User | |
| Accepted Date, M | Date | |
| Acceptance Notes | Long text | Required when it's sent back |
| Document, M | Lookup to Core's Document | |
| Project Milestone Status, R, M | New choice | Planned, Delivered, Accepted, Sent Back, Dropped |

**It can't be Accepted without How We'll Know It's Done.** An audit in Vermont [found gaps](https://wcax.com/2026/12/17/vermont-ditches-80-million-it-project/) in what was due and when.

### Project Report

**The project manager owns it, and the oversight reviewer after it's sent.** A flow makes the row when the period ends. **It locks once it's reviewed.**

**Name:** parts. The project's code and the end of the period.

| Column | Type | Notes |
| --- | --- | --- |
| Project, R | Lookup | |
| Period Start Date, Period End Date, R | Date | |
| Due Date, R | Date | Worked out |
| Report Health | Core's Item Health Status | The whole project. Required to send it. |
| Cost Health, Schedule Health, Scope Health | Core's Item Health Status | |
| Cost This Period, Cost So Far | Money | From the finance system |
| Cost Checked Against Finance | Yes or no | The reviewer's check |
| Staff Hours | Decimal | Worked out from approved time entries |
| Staff Cost | Money | Worked out. Only the total shows. |
| Other Offices' Staff Cost | Money | For those who don't record time here |
| What Got Done | Long text | |
| What's Next | Long text | |
| What's Stuck | Long text | Required when any health is off track |
| What Changed | Long text | Since the last report |
| Initiative Estimate | Lookup to Core's Initiative Estimate | This period's forecast |
| Written By Person, P | Lookup to Contact | |
| Sent Date | Date | |
| Reviewed By, P | Lookup to User | Never the writer |
| Reviewed Date | Date | |
| Review Notes | Long text | |
| Project Report Status, R | New choice | Due, Late, Sent, Sent Back, Reviewed |

### Project Change Request

**The person looking into it owns it,** then whoever decides.

**Name:** a title, such as "Add online payments".

| Column | Type | Notes |
| --- | --- | --- |
| Change Request Number, R, M | Text, numbered automatically | |
| Project, R, M | Lookup | |
| Change Request Type, R, M | Choice, kept as it is | |
| Change Description, R, M | Long text | |
| Change Reason, R, M | Long text | It goes on the new estimate |
| Requested By Person, P, M | Lookup to Contact | |
| Requested Date, R, M | Date | |
| Needed By Date, M | Date | |
| Cost Change, M | Money | |
| Yearly Cost Change | Money | After it's finished |
| Days Added, M | Whole number | |
| Effect On Scope, M | Long text | |
| Other Effects, M | Long text | On quality, staff and milestones |
| Options Considered, M | Long text | |
| If We Don't, M | Long text | |
| Studied By Person, P, M | Lookup to Contact | |
| Studied Date, M | Date | |
| Change Size, R, M | Core's Degree | Reports count the high ones |
| The approval, M | Four columns | Never the person who asked |
| Initiative Estimate | Lookup to Core's Initiative Estimate | Worked out. What the approval added. |
| Agreement | Lookup to Core's Agreement | The contract change, if it needs one |
| Made Date, M | Date | When the change was carried out |
| Document, M | Lookup to Core's Document | |
| Change Request Status, R, M | New choice | Asked, Being Studied, Waiting For A Decision, Approved, Turned Down, Done |

### Project Benefit

**The person who answers for the result owns it,** and that's rarely the project manager, who'll have moved on.

**Name:** a title, such as "Licenses issued faster".

| Column | Type | Notes |
| --- | --- | --- |
| Project, R | Lookup | |
| Project Benefit Kind, R | New choice | Better Service, Faster Work, Money Saved, Cost Avoided, Better Quality, Less Risk, Required By Law |
| How It's Measured, R | Long text | |
| Benefit Unit, R | Text | Such as "days" |
| Starting Number, R | Decimal | Before the project |
| Starting Number Date, R | Date | |
| Target Number, R | Decimal | |
| Target Date, R | Date | |
| Result Number | Decimal | |
| Result Date | Date | |
| Benefit Result | New choice | Too Early, Met, Partly Met, Not Met, Can't Tell |
| Result Evidence | Long text | |
| Look Again Date | Date | Required for Too Early |
| What We'll Do About It | Long text | Required for Not Met |
| Result Person, R, P | Lookup to Contact | |

**The starting number comes first.** A project can't leave Planned without one, because nobody can measure it afterward.

## Second round: choosing projects

Three tables.

### Project Request

**The person asking owns it,** then the office that chooses.

**Name:** a title.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, R, M | Text, numbered automatically | |
| Project Type, R, M | Choice, kept as it is | |
| Organization Unit, R, M | Lookup | |
| Submitted By Person, R, P, M | Lookup to Contact | |
| Sponsor Person, P, M | Lookup to Contact | |
| Submitted Date, M | Date | |
| Problem, R, M | Long text | Three boxes today |
| Needs Were Studied, R | Yes or no | Before anyone picked a product |
| Proposed Solution, M | Long text | |
| Options Considered, M | Long text | |
| If We Don't, M | Long text | |
| Expected Benefits, M | Long text | They become Project Benefits |
| One-Time Cost, M | Money | |
| Yearly Operating Cost | Money | |
| Staff Hours Needed, M | Decimal | |
| Planned Start Date, Planned Finish Date, M | Date | |
| Funding Source, M | Lookup to Core's Funding Source | Text today |
| Fiscal Period | Lookup to Core's Fiscal Period | The year they want the money |
| Risk Summary, M | Long text | |
| Depends On, M | Long text | |
| Is Required By Law, R | Yes or no | |
| Legal Authority | Lookup | Required with a yes |
| Strategic Goal, M | Lookup to Core's Strategic Goal | Text today |
| Total Score, M | Decimal | Worked out. Empty until every criterion has a score. |
| Request Decision, M | New choice | Fund It, Fund Part, Wait, Change And Ask Again, Turned Down |
| Decision Reason, M | Long text | Required, even when it goes against the score |
| Decided By, P, M | Lookup to User | |
| Decision Date, M | Date | |
| Organization Initiative, M | Lookup to Core's Organization Initiative | Made once it's funded |
| Document, M | Lookup to Core's Document | |
| Project Request Status, R, M | New choice | Draft, Sent, Being Scored, Waiting For A Decision, Decided, Withdrawn |

**Funding it makes three things:** the initiative, the project, and the first estimate from One-Time Cost and the finish date.

**An answer from outside the agency** is Core's Review Request, with its own due date. Washington allows [30 days](https://app.leg.wa.gov/RCW/default.aspx?cite=43.105.255).

### Project Criterion

**The agency owns it.** One row is one thing requests are judged on.

**Name:** a title, such as "Lowers risk".

| Column | Type | Notes |
| --- | --- | --- |
| Criterion Question, R | Text | |
| Scoring Guide, R | Long text | What a low, a middle and a high score look like |
| Highest Score, R | Decimal | |
| Weight Percent, R | Decimal | All of them add up to 100 |
| Sort Order | Whole number | |
| Start Date, R | Date | |
| End Date | Date | A new weight is a new row |

### Project Request Score

**The judge owns it.** One row is one judge's score on one criterion.

**Name:** parts. The request's number and the criterion.

| Column | Type | Notes |
| --- | --- | --- |
| Project Request, R | Lookup | |
| Project Criterion, R | Lookup | |
| Judge, R, P | Lookup to User | Never the person asking |
| Score, R | Decimal | |
| Weight Used, R | Decimal | Copied, and locked |
| Score Reason, R | Long text | |
| Scored Date, R | Date | |

## Third round: daily work

Four tables, all here today. An agency that already has a task tool can skip this round.

### Project Work Item

**The person doing it owns it.**

**Name:** a title.

| Column | Type | Notes |
| --- | --- | --- |
| Work Item Number, R, M | Text, numbered automatically | |
| Project, R, M | Lookup | |
| Project Work Item Type, R, M | Lookup | |
| Parent Work Item, M | Lookup to Project Work Item | |
| Project Iteration, M | Lookup | Empty means it isn't scheduled. That's the backlog. |
| Project Milestone, M | Lookup | |
| Sort Order | Whole number | Its place in the backlog |
| Work Item Description, M | Long text | |
| Done When, M | Long text | |
| Work Item Priority, M | Core's Priority | |
| Bug Severity, M | Core's Severity Level | |
| Points, M | Whole number | |
| Estimated Hours, Hours Left, M | Decimal | |
| Start Date, Due Date, Done Date, M | Date | |
| Is Blocked, R, M | Yes or no | |
| Blocked Reason, M | Long text | |
| Blocked Since Date, M | Date | |
| Found In Version, Fixed In Version, M | Text | |
| Test Result, M | Core's Pass Fail Status | |
| Tested By Person, P, M | Lookup to Contact | |
| Tested Date, M | Date | |
| Risk Item, M | Lookup to Core's Risk Item | |
| Tags, M | Text | |
| Document, M | Lookup to Core's Document | |
| Work Item Stage, R, M | Choice, kept as it is | |
| Work Item Resolution, M | Choice, kept as it is | |
| Resolution Notes, M | Long text | |

### Project Work Item Type

**The agency owns it.**

**Name:** a title, such as "Bug".

| Column | Type | Notes |
| --- | --- | --- |
| Type Code, M | Text | |
| Work Item Category, R, M | Choice, kept as it is | |
| Type Description, M | Long text | |
| Default Priority, M | Core's Priority | |
| Needs Done When, R, M | Yes or no | |
| Can Have Parts, R, M | Yes or no | |
| Sort Order | Whole number | |

### Project Iteration

**The project manager owns it.** One row is one short stretch of work.

**Name:** a title, such as "Sprint 12".

| Column | Type | Notes |
| --- | --- | --- |
| Project, R, M | Lookup | |
| Iteration Number, M | Whole number | |
| Start Date, End Date, R, M | Date | |
| Iteration Goal, M | Long text | |
| Planned Hours, M | Decimal | |
| Items Planned, Items Finished, M | Whole number | Worked out |
| Points Planned, Points Finished, M | Whole number | Worked out |
| Review Notes, M | Long text | |
| What To Do Differently, M | Long text | |
| Iteration Stage, R, M | Choice, kept as it is | |

### Project Assignment

**The project manager owns it.** One row is one person in one role.

**Name:** parts. The project's code and the role.

| Column | Type | Notes |
| --- | --- | --- |
| Project, R, M | Lookup | |
| Assigned Person, R, P, M | Lookup to Contact | |
| Project Role, R, M | New choice | Manager, Sponsor, Business Lead, Technical Lead, Team Member, Tester, Trainer, Advisor, Vendor |
| Is Main One, R, M | Yes or no | |
| Organization Unit | Lookup | Their own office |
| Employer Account, P | Lookup to Account | For a contractor |
| Start Date, R, M | Date | |
| End Date, M | Date | |
| Planned Hours Per Week, M | Decimal | |
| Hours Worked, M | Decimal | Worked out from approved time entries |
| Assignment Notes, M | Long text | |

## What goes away

| Today | Where it goes |
| --- | --- |
| Project Backlog, the whole table | Work items with no iteration |
| Project Role, the whole table | The Project Role choice |
| Project: the budget, planned dates, priority, objectives and parent | The initiative, and its estimates |
| Project: forecast date, cost variance and schedule variance | The estimates |
| Project: budget left, health summary, percent complete and hours | The reports, and time entries |
| Project: key deliverables and success criteria | Milestones and benefits |
| Project: customer, dependencies, technical lead, confidential and visibility | Assignments have the technical lead. The rest goes. |
| Milestone: category, parent, forecast date, second approval status and stage | One status, one planned date |
| Change request: three statuses, two review columns and three about carrying it out | One status and Made Date |
| Project Request: evaluation notes, score and evaluator | Project Request Score |
| Work item: completed hours, first estimate, business value, discussion and target dates | Time entries, the timeline and Due Date |
| Work item type: color, icon and time tracking | Nothing |
| Assignment: billing and cost rates, billable, percent and stage | Hours Per Week. Rates stay on time entries, where they're hidden. |

## Links and columns these add

| Table | Gains |
| --- | --- |
| Risk Item, in Core | Project, added by this module |

That's one column. Time entries already reach a project through a [time code](core-columns.md#time-code) for its initiative.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Washington's business case](https://app.leg.wa.gov/RCW/default.aspx?cite=43.105.255):** first and ongoing costs, before any commitment | Yes |
| An answer within 30 days: yes, no or change it | Yes, with Review Request |
| **[Washington's phases](https://app.leg.wa.gov/RCW/default.aspx?cite=43.105.245):** separate ones that money can depend on | Yes |
| A way to pause or stop a project | Yes, with a reason |
| **[Arizona's status reports](https://www.azauditor.gov/sites/default/files/23-104_Report.pdf):** an update, the money, milestones, risks and health | Yes. Cost This Period was added by this test. |
| At the end, the change in service, productivity, savings and costs avoided | Yes. Those are the kinds of benefit. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Vermont](https://legislature.vermont.gov/Documents/2026/Workgroups/Senate%20Institutions/Bills/H.458/Witness%20Documents/H.458~Tim%20Ashe~IT%20Project%20Oversight~3-28-2025.pdf): reports compared projects with revised estimates | Yes. Both show. |
| [Vermont, 2026](https://www.vermontpublic.org/local-news/2026-12-17/scott-administration-abandons-technology-project-after-4-years-and-18m): a product was chosen before anyone studied the needs | Yes. Needs Were Studied was added by this test. |
| Nobody was sure who was responsible for what | Yes, in round 3. Round 1 names four people. |
| [Maryland](https://dls.maryland.gov/pubs/prod/NoPblTabPDF/DoIT24.pdf): nobody could explain the increases | Yes. An estimate needs a reason. |
| [Arizona](https://www.azauditor.gov/sites/default/files/23-104_Report.pdf): reports missing, or not reviewed | Yes |
| Costs in reports that nobody checked against the finance system | Partly. Someone says they checked, and nothing proves it. |
| Projects closed with milestones still open | Yes. The rule on closing was added by this test. |
| Risks with no plan | Mostly. Core's Risk Item has a place for one, and a view shows the gaps. |
| [Michigan](https://audgen.michigan.gov/wp-content/uploads/2026/04/r171051024-918736.pdf): other agencies' staff costs left out | Yes. Other Offices' Staff Cost was added by this test. |
| [Virginia's report](https://www.vita.virginia.gov/media/vitavirginiagov/it-governance/quarterly-it-project-status-reports/pdf/COV-March-2026-ITProjectStatusReport.pdf): phase, risk, health, large changes, latest cost and comments | Yes. Change Size stayed because of this test. |
| [Oregon's retirement system, 2026](https://www.highergov.com/sl/contract-opportunity/or-pmo-software-63495098/) (summary): replace Microsoft Project Online, which ended in September 2026 | Partly. There's no scheduling chart, and no import from it. |
| [Michigan, 2026](https://www.highergov.com/sl/contract-opportunity/mi-enterprise-project-portfolio-management-63367016/) (summary): how busy people are across projects | Partly. A view adds up planned hours for each person. Nothing balances them. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Work Item, Work Item Type, Iteration and Request Score keep or gain "Project" in their names | [Our rule](../design-conventions.md) is that a module's tables start with its subject. Three have those names today. |
| A phase and a milestone each have a status of their own | The design only described what they hold |
| Everyone who uses the app can read every project | Is Confidential never limited who could open anything. A project that has to be secret needs its own team and role. |
| The last approver is never the person who asked | The design had that rule for reports only |

## Library changes

The domain isn't in the library yet. Its outline gains four things:

| Process | Add |
| --- | --- |
| Choose projects | Whether the needs were studied before a product was picked |
| Oversee a project | A report that exists, with a due date, before anyone writes it |
| Manage a change | The new estimate, and the contract change |
| Close a project | No open milestones, and a date to check each result |

## Decisions

Every decision is approved.

1. **Build the first round,** six tables, with these columns. *Approved.*
2. **Build the second round,** three tables. *Approved.*
3. **Build the third round,** four tables. *Approved.*
4. **Remove what's listed under [What goes away](#what-goes-away).** *Approved.*
5. **Keep a starting number for every benefit,** and don't start a project without one. *Approved.* It's strict. Some projects won't have a number, and someone will type a guess.
6. **Let everyone who uses the app read every project.** *Approved.*
7. **Add Project to Risk Item.** *Approved.*
8. **Add the 11 new choices,** and change the values in Project Stage. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.**
- **The first estimate on projects already under way.** It has to come from old papers. Copying today's budget would hide any growth so far.
- **Totals from time entries.** A flow has to read other people's hours without showing them.
- **A full request for a project tool.** Michigan's and Oregon's are short summaries on another site.
- **Forms, views, roles and flows.** Those come with the build.
