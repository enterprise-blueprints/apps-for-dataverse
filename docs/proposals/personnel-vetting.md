# Research and design: Personnel vetting

[Backlog](../backlog.md) · [Full list of domains](../domain-list.md) · [Patterns across domains](../patterns.md) · [Labor relations design](labor-relations.md) · [Positions and Hiring design](positions-and-hiring.md) · [Workforce foundation](workforce-foundation.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Decision 9 is still open. Nothing here is built. The domain is new to the library, so this page covers what the library should say first. The apps already have a module, Personnel Security, so the second half says how it should change.

Personnel vetting is how an agency decides whether to trust someone with a job, with access to information, or with vulnerable people. It starts before they're hired and goes on for as long as they work there. It covers contractors and volunteers too.

## In short

- **Suitability belongs here, not in Hiring.** That settles decision 6 in the [Positions and Hiring design](positions-and-hiring.md#decisions). Hiring keeps only a status: waiting, may start, or not.
- **One new shared record** carries that status between the modules.
- **Vetting doesn't end when someone is hired.** Federal reinvestigations every few years are giving way to continuous vetting. The module can't handle that yet: it keeps only the last alert.
- **The module can't refuse someone fairly.** The rules require written reasons, the evidence and time to answer. It records little more than that a notice went out.
- **The module has no security roles,** though it holds the most sensitive records in the project. That comes first.

## What the rules say

| Topic | Federal | States and local |
| --- | --- | --- |
| How deep to look | The position's risk and sensitivity decide. The government is [moving from five levels to three](https://www.performance.gov/assets/files/Personnel_Vetting_QPR_(FY26-Q4).pdf): low, moderate and high. | The job decides. California sets [ten areas](https://post.ca.gov/portals/0/post_docs/publications/background-investigation-manual/Background_Investigation.pdf) to consider for every peace officer. |
| Earlier checks | Agencies [must look for an earlier decision](https://www.opm.gov/media/fcdmlxnn/final-sfpm-922026.pdf) they can accept before ordering a new check. | Differs |
| Starting early | An agency can decide someone may start once the first automated checks are back. | Differs |
| Decisions | Up to three, in order: suitability or fitness, then national security, then the ID card | Usually one |
| Afterwards | [Continuous vetting](https://www.govinfo.gov/content/pkg/FR-2026-06-30/html/2026-13154.htm), with the person's signed permission. The agency must make sure each check is done and decide whether the person can stay. | Child care staff are checked again [at least every five years](https://www.law.cornell.edu/cfr/text/45/98.43), under a federal rule that states carry out. |
| Refusing on suitability | Written reasons, the evidence on request and at least 30 days to answer. Since [September 2, 2026](https://www.govinfo.gov/content/pkg/FR-2026-08-03/html/2026-15650.htm), appeals go to the Office of Personnel Management (OPM) within 30 days. | In child care, the person can challenge a report that's wrong or incomplete. |
| Refusing a clearance | [A written explanation, the documents, a chance to reply, and an appeal](https://www.govinfo.gov/content/pkg/WCPD-1995-08-07/html/WCPD-1995-08-07-Pg1365.htm) to a panel of at least three people, two of them from outside security | Doesn't apply |

**Two new federal rules matter most for the design:**

- **An agency can't take a suitability action against a current employee.** Under the rule in force since July 30, 2026, it can [refer the case to OPM](https://www.govinfo.gov/content/pkg/FR-2026-06-30/html/2026-13154.htm), or use its ordinary disciplinary process instead. Applicants and recent hires are treated differently: the agency can act on those itself.
- **An alert isn't evidence.** OPM's [manual](https://www.opm.gov/media/fcdmlxnn/final-sfpm-922026.pdf) says the agency must confirm what happened before it decides anything.

## What the library domain should cover

**People:** the person being vetted, the personnel security specialist, the adjudicator, the official who decides a proposed refusal, the supervisor, the hiring specialist and the outside investigator.

| Process | Steps |
| --- | --- |
| Start vetting | Take the request, look for an earlier decision, send the forms, get signed permission |
| Investigate | Order the checks, follow them up, return an incomplete report |
| Decide on trust | Allow an early start, weigh each concern, decide, tell the person, report the decision |
| Refuse or take away trust | Propose it with reasons, share the evidence, hear the answer, decide, answer an appeal |
| Keep vetting current | Enroll the person, assess each alert, confirm it, act on it |
| Take reports from staff | Report travel, contacts, arrests and money troubles, and assess each one |
| Move or end trust | Pass a decision to another agency, raise the level for a new job, end it when someone leaves |

**Where it meets the other domains:**

| Domain | Where the line falls |
| --- | --- |
| Hiring | Asks for vetting and sees only the status. Its suitability decision and the proposal that follows move here. |
| Position management | Sets each position's risk and sensitivity. Vetting reads them. |
| Misconduct | Disciplines current employees. Vetting refers a confirmed concern, and shares only what it's allowed to. |
| Separations | Asks for trust and access to end |
| Investigations | Looks into wrongdoing. A background check isn't an accusation. |
| Facility security, a later domain | Badges and doors |

**What it leaves out:** the investigating agency's own work, such as the Defense Counterintelligence and Security Agency's.

## The foundation: Vetting Request (new)

It holds the person, the position if there is one, the level needed, who asked and why, a status, the date they may start, and the date the decision runs out. It never holds a reason. Hiring's rule already says that human resources and the manager "see statuses, never what the checks found".

Hiring creates one and waits. Vetting answers it. Neither depends on the other, and a contractor who never goes through Hiring gets one too.

With Labor relations' bargaining unit, the foundation comes to 18 tables. The [last design](separations-and-retirement.md#the-foundation) said 16 should be close to final. These two are for domains that weren't designed then.

## The module today

Personnel Security has seven tables and 344 columns, and depends only on Core.

| Table | What works | What doesn't |
| --- | --- | --- |
| Review | The case, and what started it | Also holds the appeal and interim eligibility, which other tables hold too |
| Background Investigation | Dates, who did it and the quality check | Counts the checks but doesn't list them. The five federal levels are a fixed choice. |
| Adjudication | The decision, conditions and guidelines | Concerns are blocks of text. There's no proposal, answer or evidence. |
| Eligibility | What the person holds, and until when | Counts suspensions but doesn't record each one |
| Continuous Evaluation | Enrollment and consent | Keeps only the last alert |
| Reportable Event | One report, well described | One long form for travel, contacts, arrests and money |
| Access Credential | Badges and their loss or return | It's facility security, not vetting |

## The module, first round

The module takes the domain's name, **Personnel Vetting**, moves to `workforce/` and depends on the foundation.

| Record | Change |
| --- | --- |
| Security roles | **First.** A specialist, an adjudicator, a deciding official and a manager who sees only counts |
| Vetting Standard | New reference data: a level, the checks it needs, the forms and how often to repeat them. It replaces the fixed levels, so a state can add its own. |
| Vetting Case | The Review table, without the appeal and interim columns |
| Vetting Check | New: one check, such as fingerprints or a former employer, with who was asked, when, and whether it raised a concern |
| Vetting Concern | New: one issue, the rule it falls under, where it came from, whether it's confirmed, what weighs in the person's favor, and how it was settled |
| Trust Determination | The Adjudication table, one for each kind of decision, including an early start |
| Proposed Denial | New: the reasons, the notice, the evidence shared, the answer, who decided and the decision |
| Eligibility | Kept, with a new record for each suspension or change |

**A concern is the center of the design.** A check, an alert or a report can each raise one. A decision weighs them, and a proposed denial has to name them. Today each of those holds its own block of text.

**Why Proposed Denial isn't an Adverse Action.** They look alike. But an adverse action disciplines an employee, and people being vetted may be applicants or contractors. The suitability rule also says its removals aren't that kind of action. Most of all, HR staff can open an adverse action, and they mustn't see what a check found.

**Appeals** use Core's [Decision Appeal](public-services.md#decision-appeal), which replaced the foundation's Workforce Appeal, with the reasons kept in the module. Before building, check that a shared record owned by the vetting team stays hidden from other HR staff.

## The module, second round

| Record | What it holds |
| --- | --- |
| Vetting Enrollment | The Continuous Evaluation table, without its alert columns |
| Vetting Report | The Reportable Event table, widened to take automated alerts, a supervisor's report and an internal investigation |
| Foreign Travel | A trip, which is approved beforehand rather than reported afterward |
| Outside Referral | A case sent to OPM or another body, with what was sent and what came back |

**Access Credential** stays as it is until Facility security is designed.

## Library changes

| Domain | Change | Why |
| --- | --- | --- |
| Hiring | Move the suitability decision and its proposal to the new domain, and lead there from Complete the checks | One investigation supports several decisions, and most of them aren't about hiring. |
| Position management | Lead from the risk designation to vetting | The designation decides which checks a person needs, and nothing links the two today. |
| Misconduct, Performance | Tell OPM when disciplining an employee for conduct that could make them unsuitable | The July 2026 rule requires it. |
| Separations | Lead to the new domain to end a person's eligibility | It leaves debriefing a clearance to the security office, which had no domain until now. |

*Changed December 30, 2026:* the library's Personnel vetting domain is written, and so are these changes, except for Performance. It's published. The rule covers discipline for conduct, and Performance removes people only for poor work, under a different law. So only Misconduct changed.

The library's domain covers both rounds of the module. It adds a process for overseeing the program. It also says that it isn't designed to hold classified information, though the wording in decision 9 is still open.

## Decisions

Every decision is approved except 9, which is undecided. The [columns](positions-hiring-vetting-columns.md#personnel-vetting) were approved on December 30, 2026.

1. **Move suitability from Hiring to Personnel vetting.** *Approved.* It settles decision 6 in the Positions and Hiring design.
2. **Put a vetting request in the foundation,** with a status and no reasons. *Approved.*
3. **Rename Personnel Security to Personnel Vetting,** and move it to `workforce/`. *Approved.* "Security" suggests clearances only, and most people who are vetted never need one.
4. **Keep the levels and checks as data.** *Approved.*
5. **Record each concern on its own.** *Approved.*
6. **Keep a proposed denial apart from Adverse Action.** *Approved.*
7. **Add security roles before anything else in the module.** *Approved.*
8. **Leave badges for Facility security.** *Approved.*
9. **Decide whether classified details could ever be entered.** *Undecided.* The module isn't built for them, so it should probably say so on its forms. A security officer should decide the wording.

## What hasn't been checked

- *Changed December 30, 2026:* **five procurements have tested the library's domain:** two from the Defense Counterintelligence and Security Agency, and one each from the Consumer Financial Protection Bureau, HUD and Tennessee. Of 142 items, 69 fit and 48 didn't fit well or at all. The other 25 were about the product or contract. The [columns page](positions-hiring-vetting-columns.md#what-the-procurement-test-adds) lists what that adds here.
- **No police department's request has tested it.** Washington's Metro transit agency asked for a [police background investigation system](https://usesettle.com/rfp-hunter/cloud-based-background-investigation-management-system-2329844) in 2026. Only a third party's summary could be read. It lists candidate forms, reference checks, investigators' findings and a full history of changes, which the first round covers in part.
- **The rules for what cleared staff must report** couldn't be read at their source, because the government sites refused the request. The second round needs them.
- **The FBI's service that reports new arrests** couldn't be read at its source either. The federal progress report confirms that agencies use it.
