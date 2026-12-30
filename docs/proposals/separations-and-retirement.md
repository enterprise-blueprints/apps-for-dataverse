# Design: Separations and Retirement

[Backlog](../backlog.md) · [Patterns across domains](../patterns.md) · [Personnel and Learning design](personnel-and-learning.md) · [Performance design](performance.md) · [Workforce foundation](workforce-foundation.md) · Library: [Separations](https://enterprise-blueprints.github.io/#separations), [Retirement](https://enterprise-blueprints.github.io/#retirement)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Decision 8 is still open. Nothing here is built. It says what each side should become, and the build waits until the rest of the domains are designed.

Separations covers everyone who leaves: clearing them out, paying them and, in a layoff, deciding who goes. Retirement covers the months of counseling and paperwork before one kind of leaving. Neither has a module or any tables, so there's no crosswalk to generate. This page compares the library's domains with the modules around them instead.

It finishes the Workforce domains the library already has. It builds on the recommendations in the earlier designs, which the maintainer is using as working assumptions.

## In short

- **They stay two modules.** Most people who leave don't retire, and most retirement work happens before anyone leaves. A personnel action joins them.
- **The shared records hold up.** Separations uses the rating, the service agreement and the personnel action as designed.
- **Two more records belong in the foundation:** the priority a laid-off employee has for other jobs, and medical documents.
- **Several others don't.** The foundation doesn't need an employee's service history, the separation itself or the layoff records.
- **Three retirement records aren't needed.** Seminars and counselor training are Learning's work, and a credential in Core says who may counsel.
- **Retirement should name any retirement system,** not only OPM.
- **The library's exit survey isn't anonymous.** It promises that answers are read without a name, but the record links to the person's separation.

## How leaving works across the modules

| Step | Who does it | What the others see |
| --- | --- | --- |
| 1. Someone gives notice, or a decision ends their job | Separations opens a case. Or an adverse action, a failed probation, a layoff or a retirement asks for the personnel action. | A personnel action of the Separation category, with its effective date |
| 2. The case opens | Separations, from that action if it didn't start the case itself | |
| 3. Open promises are checked | Separations searches the foundation's service agreements for the employee | Personnel or Learning settles what's owed |
| 4. They hand over, return what they hold and lose access | Separations | |
| 5. The action takes effect | Personnel processes it | The foundation ends the assignment and marks the position Vacant |

**The signal is the request, not the processed action.** Clearing someone out has to start before their last day. So a module that cares about departures watches for a Separation action being *requested*, and acts on its effective date. That works for modules outside Workforce too, such as Asset Management, if they choose to depend on the foundation.

## The foundation

### Placement Priority (new)

Separations records who has priority after a layoff. Hiring has to check it before filling a job. The library has both halves, but nothing joins them:

| | Separations: placement eligibility | Hiring: priority claim |
| --- | --- | --- |
| Who | `employee` | Only through the application |
| Program | `program` | `program` |
| Where and at what grade | `commutingArea`, `grades` | `commutingArea`, `lastGrade` |
| Until when | `expiresAt` | Not recorded |

**Placement Priority** holds the person, the program or list, the job classes or grades, the area, and when it starts and ends. A person can have priority at an agency that didn't lay them off, so Hiring needs the record even where Separations isn't installed. Hiring's Priority Claim stays, and points to it.

States do the same under another name. [Washington](https://app.leg.wa.gov/WAC/default.aspx?cite=357-46-070) puts laid-off employees on a layoff list for the classes they've held, for two years.

### Medical Documentation (moved from Personnel's design)

Retirement needs medical evidence too, for a disability retirement, and the library says it must stay apart from the rest of the case. A second table for it would mean two sets of roles protecting the same kind of paper. One table in the foundation, with one role, Workforce - Medical Reviewer, is easier to get right. Personnel and Retirement each add their own lookups.

### Workforce Appeal (wider than Performance's design)

The [Performance design](performance.md) moves Misconduct's appeal table to the foundation as Adverse Action Appeal. A layoff can be appealed too, and so can a denied step increase, a classification and a decision about a retirement plan. The facts are the same each time: where it was filed, when, its number there, the result and the reason. So the table gets a wider name and a lookup to each thing that can be appealed. It adds no table.

*Changed December 29, 2026:* one [Decision Appeal](public-services.md#decision-appeal) in Core replaces it, for every area.

### What stays out

| Record | Why it stays in its module |
| --- | --- |
| Service history | Earlier work raised it as a possible shared record. Only Retirement needs the periods and their evidence. A layoff needs one date, checked and frozen on the day. |
| Separation | The personnel action already tells everyone else. |
| Layoff notice | It isn't an adverse action. Nobody proposes it, and the employee doesn't reply. |
| Requests to reconsider | Neither domain has one, so the question from the last design closes: leave them where they are. |

**The foundation ends at 16 tables,** two more than the Performance design counted. With every existing Workforce domain now designed, that should be close to its final size. *Later the same day, the designs for two new domains proposed one more each: a [bargaining unit](labor-relations.md#bargaining-unit-new) and a [vetting request](personnel-vetting.md#the-foundation-vetting-request-new). Then the appeal moved to Core, which leaves 17.*

## Separations, first round: everyone who leaves

| Record | What it holds |
| --- | --- |
| Separation | The kind, the notice, the last day, the reason in the employee's words, final pay and leave, the papers given, where the personnel folder went, and any request to withdraw with its answer |
| Clearance Item | One thing to return or end: what it is, who checks it in, when it was cleared, or that it's missing |
| Handover Item | One piece of open work: who takes it over, where its files are, who the contacts are |
| Exit Survey | Why they left and whether they'd come back, **with no link to the separation** |
| Survivor Claim | One survivor's claim to a deceased employee's pay *Changed December 30, 2026:* named [Survivor Pay Claim](table-review.md#names-used-twice). |

**Keeping the survey anonymous takes more than hiding a name.** Dataverse records who created each row and when. So a flow creates the row under a service account, and copies in only the organization, the kind of departure and a range for length of service. The separation records that a survey was offered, not whether it was answered. *Changed December 30, 2026:* the survey is a [form with no sign-in](staff-without-a-license.md#what-id-recommend). Reports leave out any group with fewer than five answers.

**The checklist needs a source.** The library builds it from the property and card records. Here those belong to Asset Management and Personnel Security, which Separations can't depend on. The first round builds it from a standard list by kind of departure, and each owner confirms their own item. *Changed December 29, 2026:* it also adds an item for each [Item Held](agency-property.md#how-the-clearance-list-learns-what-someone-holds) in Core.

**What's owed** waits for the shared Fees and Debts feature.

## Separations, second round: layoffs

| Record | What it holds |
| --- | --- |
| Reduction In Force | The reason, the approval, the estimated cost, the dates, and the review afterwards |
| Reduction Position | One position to be abolished, the work it does and whether a law requires it |
| Competitive Area | The part of the agency that employees compete within |
| Competitive Level | Jobs similar enough to compete for each other |
| Retention Entry | One employee's place in a level: each fact that decided it, the date it was true, the rank, who confirmed it and any exception |
| Reduction Notice | What the employee was told, any position offered and their answer |
| Severance | How it was worked out, and what's been paid |
| Transition Service | One kind of help offered to one person, whether they came and whether it helped |

**The ranking rule isn't built in.** Federal agencies rank by tenure group, then ratings and veterans' preference, then service date. [Washington](https://app.leg.wa.gov/WAC/default.aspx?cite=357-46-050) ranks by seniority alone. The entry holds the facts and the final rank, and the agency's own rule works out the order. The three ratings are lookups to the foundation's Performance Rating.

## Retirement, first round: the application

| Record | What it holds |
| --- | --- |
| Retirement Plan | Reference data: the system, the plan and how many days the agency has to send an application |
| Retirement Case | One retirement: the plan, the dates, the counselor, the status, and when it was signed, certified and sent |
| Retirement Estimate | One estimate for one date, with what it assumes |
| Service Period | One stretch of work or military service, its evidence, and whether it counts |
| Service Deposit | A payment to make a period count |
| Retirement Election | One choice, such as a survivor benefit or insurance, with a spouse's consent |
| Application Document | One document the application needs, who checked it and the result *Changed December 30, 2026:* named [Retirement Document](table-review.md#names-used-twice). |
| Final Pay Record | One payroll office's certified record of deductions, final pay and unused leave |
| System Request | One question or error the retirement system sent back: what it wants, who owns it, when it's due and how it was fixed |

**Second round:** Disability Statement, for what the supervisor and agency certify, and Coverage Review, for an employee who was put in the wrong plan.

**OPM is one retirement system among many.** The library's OPM request, OPM error and Individual Retirement Record are the federal names for things every agency does:

- [New York](https://www.osc.ny.gov/retirement/employers/when-employees-retire/processing-retirement-applications) makes agencies send each retiree's final payments and unused leave.
- [CalPERS](https://www.calpers.ca.gov/employers/policies-and-procedures/employment-certification) asks agencies to certify past service within 30 days when an employee buys credit for it.

**Requests and errors become one table.** Both arrive from the retirement system about one case, need an owner and end with an answer.

## What other modules do instead

| The library's record | Here |
| --- | --- |
| Seminar | A class in Learning, with its enrollments and ratings. An audience can't pick people by age and service, so the benefits officer sends the invitations. |
| Retirement counselor, and their training | A credential in Core that expires after a year. Learning's training renews it, and Retirement checks it before an estimate goes out, without needing Learning. |
| Contact | The shared Public Contact feature, when it's built |
| Benefit coverage history | Typed in or brought from payroll, as [already decided](../backlog.md) |

**That credential check needs something Core lacks.** Credentials belong to a Contact. A counselor is a user, because they work in the app. Nothing links a user to their own contact today. Learning needs the same link to show a supervisor their employees' overdue training, and Performance needs it to share an appraisal with the supervisor. It's a small addition to Core, and worth settling before any of these are built.

## Library changes

| Domain | Change | Why |
| --- | --- | --- |
| Separations | Take the link to the separation off the exit survey | `req.exitsurvey` promises answers are "read without their name", but the record has a `separationId`. |
| Separations | Give a handover an item for each piece of work | `req.handover` lists "each open project with its successor and where its files are". The record has one field for each. |
| Separations | Give a reduction a record for each position it abolishes | `req.decide` wants the work each position does and whether the law requires it. The record has one `positionsAbolished` field. |
| Separations | Record a request to withdraw, and why it was refused | `req.givenotice` requires a written reason. The record has only a Withdrawn state. |
| Separations, Hiring | Join placement eligibility to the priority claim | Hiring checks a priority that Separations records, and nothing links them. |
| Separations | Say which layoff rules are federal, and allow a ranking by seniority | Washington ranks that way. |
| Retirement | Turn the OPM records into requests from any retirement system, and add the plan | Already in the library's backlog. New York and CalPERS show what the general form needs. |
| Retirement | Use Learning's class for seminars, and a credential for counselors | `seminar` repeats the class session with fewer fields. |
| Retirement | Record who gave a second review | `req.certifypackage` records both names. The case has one counselor. |
| Several | Share one record for an appeal outside the agency | Misconduct, Separations, Positions and Hiring each have their own version. |

## Decisions

Every decision is approved. The columns still go to the maintainer for review before anything is built.

1. **Keep Separations and Retirement as two modules.** *Approved.*
2. **Put placement priority in the foundation.** *Approved.*
3. **Put medical documentation in the foundation** instead of Personnel. *Approved.*
4. **Widen the appeal table** to cover anything in Workforce that can be appealed. *Approved.*
5. **Link each user to their contact in Core.** *Approved.* Learning, Performance and Retirement all need it.
6. **Keep the exit survey apart from the separation,** even though nobody can then follow up on an answer. *Approved.* The promise matters more.
7. **Use "Reduction In Force" for layoffs.** *Approved.* The library uses it. Washington says "layoff", so the description should too.
8. **Decide how the clearance list learns what someone holds.** *Settled December 29, 2026:* an [Item Held](agency-property.md#how-the-clearance-list-learns-what-someone-holds) record in Core. Asset Management stays off the foundation.
