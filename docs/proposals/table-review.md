# Review: every table, side by side

[Backlog](../backlog.md) · [Review of Core](core-review.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved all ten decisions the same day.** Nothing here is built. The designs were made one area at a time, and only [Core's tables](core-review.md) had been checked together. This compares all of them once more, before the columns are written.

## In short

- **The structure holds.** The four layers, the eight foundations and the split into modules don't need to change.
- **Twelve tables can go, and Core gains two.** Most of the overlaps come from a design written before the shared table it could use.
- **Thirteen names are used for two different things.** Each needs a name of its own.
- **One choice affects every shared table:** how it says which case it belongs to. I'd keep what we do now, and add one column.

## What I compared

**About 760 tables:** roughly 170 that are built and staying, and 590 that are designed. No agency would install them all. Each one gets Core and the modules it picks.

I grouped them by what they do, such as pauses, inspections, evidence and reports, and looked at each group. The test is the [one already approved](patterns-and-build-order.md#how-i-decided): at least three domains need the same fields, and something is gained by having the rows together. Where a shared table already exists, one more use is enough.

## What I'd combine

### Two tables for Core

**Signing Authority** says who can sign what, up to how much, and until when. It's planned for the [Financial foundation](financial.md#the-financial-foundation), for Acquisition and Contract Administration. Legal Matters has a [Settlement Authority](correspondence-and-legal-matters.md#legal-matters-1) that holds the same thing, and can't see the first one. With one table in Core, there's one list to check, and one place to end someone's authority when they leave.

**Required Report** would hold one report the agency owes: the law that asks for it, the period, who gets it, when it's due, who approved it, when it went, and where it's posted. Four designs have their own:

| Module | Its table |
| --- | --- |
| Boards and Commissions | [Required Report](boards-and-commissions.md#third-round) |
| Public Records | [Annual Report](public-services.md#public-records-requests) |
| Ethics | [Program Report](oversight.md#what-the-module-holds) |
| Audits | [Follow-up Report](oversight.md#audits) |

- **The gain is one calendar of what's owed.** States keep such lists: [Virginia](https://law.lis.virginia.gov/vacode/title2.2/chapter6/section2.2-608/) has agencies post their yearly reports by October 1, and [Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=43.01.036) has an online site for every report sent to its legislature.
- **This changes an earlier answer.** I'd said [an Action Item was enough](remaining-domains.md#what-id-leave-alone). But an Action Item has no period, recipient or approval, and these four designs each have a table to hold them.
- **Three reports keep their own tables,** because they hold numbers: the Oversight foundation's Office Report, Strategic Planning's Performance Report and Workplace Safety's Yearly Injury Summary. Each can point to a Required Report, so the calendar is complete.

### Tables a shared one already covers

| Goes away | Use instead | Why |
| --- | --- | --- |
| Program Improvement, in Public Records | Core's [Corrective Action](internal-controls.md#core-one-record-for-fixing-what-was-found) | It holds a finding, a fix, an owner and a date. So does Corrective Action. |
| Service Improvement, in Contact Center | Core's Corrective Action | It holds a cause, an owner and a date |
| Decision Review, in Public Benefits | Core's [Decision Appeal](public-services.md#decision-appeal) | That table is for a challenge "whoever decides" it, so the agency itself can be the one deciding. All of a person's choices then sit in one list. The module adds a column for the conference. |
| Public Speaker, in Boards and Commissions | The [Notice and Comment](places-and-public-comment.md#public-notice-and-comments-a-shared-feature) feature's Public Comment | Zoning cases are heard by boards. Today's designs would record the same speaker twice. Boards adds a lookup to its agenda item. |
| Vehicle Class, in Fleet | The Property foundation's [Asset Type](agency-property.md#a-property-foundation) | Each vehicle has an asset, and each asset has a type. A class as well could disagree with it. Fleet adds its columns to Asset Type. |
| Interactive Prompt and Interactive Response, in Process Automation | [Staff Question](staff-without-a-license.md#one-shared-table-staff-question) | Both are built, but hold only a name, and nothing uses them |

**Boards gains something, too.** Its design posts notices with Public Release, which keeps when each one went up. The feature's Notice Delivery also keeps the last day allowed, and covers newspaper ads and signs.

**The totals:** Core goes from 57 tables to 59, with one moved there and one new. The Financial foundation goes from 12 to 11. Altogether there are 11 fewer.

## Names used twice

Two tables with one name can't be told apart in a list, a view or a flow. **Each table's name should be unique across the whole project,** even in modules that may never be installed together.

| Name | Used by | What I'd call them |
| --- | --- | --- |
| Accommodation Request | Adjudication foundation, Personnel | Hearing Accommodation, Employee Accommodation |
| Application Document | Retirement, Grants | Retirement Document, Grant Document |
| Authorization Condition | Regulatory foundation, System Authorization | The first stays. System Condition. |
| Award | Personnel, Public Benefits | Employee Award, Benefit Award |
| Case Party | Adjudication foundation, Civil Rights | The first stays. Civil Rights Party. |
| Evidence Item | Investigations, Public Benefits, Civil Rights | The first stays. Benefit Evidence, Civil Rights Evidence. |
| Interview | Hiring, Public Benefits | Applicant Interview, Benefit Interview |
| Mediation | Court Case Management, Civil Rights | The first stays. Civil Rights Mediation. |
| Monitoring Report | Permits, Civil Rights | Permit Monitoring Report, Agreement Report |
| Motion | Adjudication foundation, Boards and Commissions | The first stays. Board Motion. |
| Project Phase | Projects and Portfolios, Capital Projects | The first stays. Capital Project Phase. |
| Survivor Claim | Separations, Public Benefits | Survivor Pay Claim, Substitute Claimant |
| Training Enrollment | Learning, Employment Services | The first stays. Client Training. |

**One more would mislead.** The Human Services foundation's Case Contact is a visit or a call, but a contact here is a person. I'd call it **Case Visit**.

## How a shared record says what it's about

A shared table such as Corrective Action gets a lookup from each module that uses it. About 20 shared tables work this way. Dataverse also has a [lookup that can point to several tables](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/webapi/multitable-lookup). Changing from one to the other later would mean a new column and moved data, so it's worth deciding now.

| | A lookup for each module, as today | One lookup to many tables |
| --- | --- | --- |
| A list across modules | Can't show in one column what each row is about | Can |
| Hiding a sensitive case's name | Each module secures its own, as EEO and Misconduct do | One setting for everyone |
| Who can add one | Anyone, in the normal tools | Only a script, for now |
| Tried here | Yes | No |

**I'd keep a lookup for each module.** Hiding the name of an EEO case matters more than a tidier list. To fix the list, **add a short text column, Source Module,** to each shared table that people read across modules. Staff Question already plans one.

## Tables that look alike and should stay apart

| Tables | Why they stay apart |
| --- | --- |
| Auditable Area (Audits) and Assessable Unit (Internal Controls) | Auditors choose what to audit without relying on the managers they audit |
| Grants given and grants received | Five pairs match, such as a budget line and an amendment. But one side checks the rules and the other has to meet them. A state that passes money on links the two awards. |
| Three pauses: Permits, Public Records and IT | The fields match, but each one only moves its own due date. They should use the same column names. |
| Two project phases | One is a decision to release money, the other a stage of building. Only two domains have them. |
| Four inspections: regulated sites, workplaces, housing units and buildings | Different inspectors, rules and results |
| Evidence and allegations, in five modules each | The privacy rules differ too much |
| Contact Handoff, Item Assignment and Review Request | A caller waiting for an answer, one office's part of an assignment, and an opinion on a draft |
| Requests for IT, repairs, space and equipment | Different teams do the work |

## One link to fix

Facilities Maintenance's Building Need names "the work order or project that fixed it". A project there belongs to Capital Projects, and modules can't point to each other. It should point to Core's Organization Initiative, which every capital project already has.

## Decisions

Every decision is approved. The columns still go to the maintainer for review before anything is built.

1. **Move Signing Authority to Core,** and drop Settlement Authority. *Approved.*
2. **Add Required Report to Core,** in place of four module tables. *Approved.*
3. **Use Corrective Action** for Public Records' and Contact Center's improvements. *Approved.*
4. **Use Decision Appeal** for Public Benefits' reviews. *Approved.*
5. **Have Boards use Notice and Comment** for speakers and meeting notices. *Approved.*
6. **Fold Vehicle Class into Asset Type.** *Approved.*
7. **Remove Interactive Prompt and Interactive Response** when Staff Question is built. *Approved.*
8. **Give every table a unique name,** as listed, and make it a rule. *Approved.*
9. **Keep one lookup for each module,** and add Source Module. *Approved.*
10. **Point Building Need to the initiative.** *Approved.*

**What changes in the build order:** Required Report gets built with the first second round that needs it. Signing Authority is still built in step 5. Notice and Comment has to come before Boards, and both are already in step 6.

## What hasn't been checked

- **The columns.** I compared what the designs say each table holds. Writing the columns may show another overlap. *Added January 1, 2027:* a [review of every column](column-review.md) looked again, and found none to merge.
- **The library.** *Changed December 30, 2026:* its records now match, including Public records' program review and Benefit claims' decision review. That change is published.
- **The lookup to many tables.** I read Microsoft's page and tried nothing. It doesn't say what happens when one solution adds to another's lookup and is then removed.
- **The domains that are waiting.** Fifteen aren't designed, so they aren't here.
