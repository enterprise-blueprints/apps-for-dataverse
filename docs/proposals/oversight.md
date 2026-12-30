# Design: Audits and Ethics, on an Oversight foundation

[Backlog](../backlog.md) · [Patterns across domains](../patterns.md) · [Domain alignment](domain-alignment.md) · [Investigations crosswalk](../crosswalks/investigations.md) · [List of domains](../domain-list.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Decision 11 is still open. Nothing new here is built. Investigations is built. Audits is in the library and has no module. Ethics and financial disclosure is new to both. Table names are working names.

## In short

- **Audits and Investigations share an office, so they need shared records.** Both make recommendations, recover money and feed one report. That was already decided.
- **An Oversight File ties the shared records together.** Each investigation and each audit has one, so a recommendation or a records request points to one place, whichever module it came from. Who can see them is [a separate choice](#who-sees-the-shared-records).
- **Investigators and auditors mustn't see each other's files by accident.** Sharing tables makes that easier to get wrong, so the roles come first.
- **Audits is a new module.** Its center is the engagement: one audit, inspection or evaluation, from planning to the last recommendation closed.
- **Ethics stands alone.** It belongs to a different office, and doesn't need the foundation.
- **A standing recusal belongs in Core.** Any module that assigns work should be able to ask whether someone has to stay out of it, without seeing their finances.

## What exists today

| Domain | In the library | In the apps |
| --- | --- | --- |
| Investigations | Yes | 45 tables of its own, five security roles. [Compared](../crosswalks/investigations.md) and largely built. |
| Audits | Yes, tested against Homeland Security's Inspector General and Miami-Dade County | No module |
| Ethics and financial disclosure | No | Only Core's Conflict Declaration |

**How Audits compares.** Leaving out the records most domains share, the library's Audits has 16 records of its own. Only three have a table in the apps, all in Investigations: the recommendation, the recovery and the records request.

| Library record | In the apps | Difference |
| --- | --- | --- |
| Recommendation | Investigation Recommendation | Has management's response and its date. It has no record of how a disagreement was settled, no proof for closing it, and no savings. |
| Recovery | Investigation Recovery Record | Records money or property recovered. The library's follows a debt: what's owed, collected, offset and written off. |
| Records request | Investigation Records Request | Nearly the same. It has no reason for a delay. |
| Finding | Investigation Finding | Different. An audit finding has criteria, a condition, a cause and an effect. An investigation's finding says whether an allegation was proved. |

**Operational Excellence isn't a good starting point after all.** The [backlog](../backlog.md) says Audits would start from its inspections, findings and recommendations. Its finding records a risk and a root cause, but not the criteria or the evidence. Its recommendation repeats Investigations'. They fit **Internal controls** better, which is the agency's side of an audit.

## What the rules say

| Topic | Federal | State and local |
| --- | --- | --- |
| Who does it | An Inspector General does both audits and investigations | The same in [Florida](http://www.leg.state.fl.us/Statutes/index.cfm?App_mode=Display_Statute&URL=0000-0099/0020/Sections/0020.055.html), where each state agency has an inspector general. In Washington, a [state auditor](https://app.leg.wa.gov/RCW/default.aspx?cite=43.09.260) examines every local government at least once every three years. |
| The office's own report | [Twice a year](https://www.law.cornell.edu/uscode/text/5/405), covering audits, investigations and peer reviews together | Once a year in Florida, by September 30 |
| The agency's reply to a draft | Commonly 30 days | 20 working days in Florida, and 30 days for a Washington performance audit |
| What the agency has to say | A decision on each recommendation within six months | In Washington, [each action](https://app.leg.wa.gov/RCW/default.aspx?cite=43.09&full=true) with a contact and a date, or the reason for disagreeing |
| A serious problem | A report to the agency head [at once](https://www.law.cornell.edu/uscode/text/5/405), and to Congress within 7 days. The law doesn't limit it to investigations. | Varies |

**What this means:** one foundation suits a state as well as a federal agency. The reporting period, the days to reply and the report's name have to be data.

## Core: one new record

**Recusal** says that a person has to stay out of anything involving a company, a person or a subject, from one date to another. It doesn't say why.

Ethics creates most of them. Acquisition, Grants, Permits, Audits and Investigations can check it when they assign someone. It differs from Core's Conflict Declaration, which a person signs about one case. A recusal stands until it ends.

It answers the "[status without the reasons](../patterns.md#candidate-patterns)" question for this area: the layer below holds the result, and the reasons stay with the ethics office.

## The Oversight foundation

| Record | Change | What it holds |
| --- | --- | --- |
| Oversight File | New | One investigation or engagement: its number, kind, office, dates and team. Its name is only a number, because a lookup shows a record's name even to people who can't open it. |
| Recommendation | Moved, with more columns | What should change, who has to decide and by when, the decision, any disagreement and how it was settled, and the savings |
| Corrective Action | Moved | One thing the agency will do, who will do it and by when. A recommendation can need several. *Changed December 30, 2026:* it goes to [Core](internal-controls.md#core-one-record-for-fixing-what-was-found) instead, and the foundation adds a lookup from it to the recommendation. |
| Recovery | Moved, with more columns | Money or property owed or recovered. Collecting a debt goes to the shared Fees and Debts feature. |
| Records Request | Moved, with a reason for delay | What was asked for, when it was due and what came |
| Interference | Moved | An attempt to limit or delay the office's work |
| Serious Problem Report | Moved | A problem the agency head has to hear about at once |
| Office Report | Semiannual Report, moved and renamed | The office's results for a period, which can be six months or a year |
| Peer Review, Peer Review Case | Moved | Another office's review, and each file it sampled |
| Time Charge | New | One person's hours on a file, or on training or leave. *Changed December 30, 2026:* taken out, because [nine domains need to record hours](remaining-domains.md#hours-worked) and one design should serve them. Core's [Time Entry](time-and-travel.md#core-hours-worked) does it. |
| Oversight Referral | New | A matter one side sends the other, and the answer |

That's 12 tables: nine moved from Investigations and three new. *Changed December 30, 2026:* 11, with eight moved, because Corrective Action goes to Core.

**Why have a file.** Recommendations, corrective actions, recoveries, records requests, interference, time charges, referrals and sampled cases all need to say which piece of work they belong to. With the file, each has one lookup, whichever module the work is in. Without it, each module adds its own lookup to every table, which also works. The office report and peer reviews cover the whole office, so they don't belong to one file.

### Who sees the shared records

In Investigations today, six of these tables get their access from the investigation, because its relationships cascade sharing. [Dataverse allows that](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-edit-entity-relationships) from only one parent table, so Investigations and Audits can't both do it directly. Cascading is only one of the ways to do it:

| Way | How it works | Suits | Cost |
| --- | --- | --- | --- |
| Cascade from the file | The team is on the file, and everything under it follows | Teams that change often, in one business unit | One more record for each case, and Investigations' case team moves to it |
| Business units | Auditors and investigators are in separate units, and roles reach only their own | Offices where all auditors can see all audits | It separates the two sides, not one case from another |
| Team ownership | A team for each case or office owns its records | Agencies that already manage teams | Someone has to make and maintain the teams |
| A flow or plug-in | It shares each new record with the right team | Rules the others can't express | Code to maintain, and a gap in access if it fails |

They can be combined. For example, Investigations could keep its own cascade, and Audits could use a business unit. So the file doesn't depend on cascading, and the choice can wait until the foundation is built and tried. *Added December 30, 2026:* the [access test](access-test.md#results) tried each of these on made-up tables, with a script in place of the flow.

**How a referral works.** An auditor who suspects fraud sends it to investigators. An investigator who finds a weak control sends it to auditors. While planning, an audit manager can also ask whether an investigation is under way. The answer says only **proceed**, **wait** or **talk to us**. The library already says those details stay with two people.

**From other areas,** a contract officer's or an ethics official's suspicion still arrives as a complaint. That was already decided.

## Audits

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Auditable Area | A program that could be audited, its risk score and when it was last reviewed |
| 1 | Audit Plan | The year's work, approved and published |
| 1 | Engagement | One audit, inspection or evaluation: its objectives, scope, standard, milestones and status |
| 1 | Engagement Template, Template Step | The usual procedures and milestones for one kind of engagement |
| 1 | Engagement Team Member | Who's on it, their role, and their hours planned |
| 1 | Work Paper | One test: its objective, source, result and conclusion. It locks when it's signed off. |
| 1 | Review Note | One question a reviewer asks about a work paper, and the answer |
| 1 | Audit Finding | The criteria, condition, cause and effect, and the costs questioned |
| 1 | Audit Report | Each draft and final version, the agency's comments and the dates |
| 1 | Report Statement | One fact in the draft, the work paper behind it, and whether an independent checker agreed |
| 2 | Management Challenge | One of the agency's most serious problems this year |
| 2 | Named Organization | A company named in a report, and its 30 days to reply |
| 2 | Quality Review, Quality Deficiency | A check of the office's own work, and each thing to fix *Changed December 30, 2026:* it's now [Audit Quality Check](core-review.md#three-names-clash), and each thing to fix is a Corrective Action in Core. |
| 2 | Follow-up Report | What's still unresolved, sent to the agency head twice a year *Changed December 30, 2026:* it goes to Core's [Required Report](table-review.md#two-tables-for-core). |

**Reused, not rebuilt:** Core's Conflict Declaration for independence, Core's Credential Assignment for certifications, Learning for training hours, and [Records Management](../../features/records-management/DESIGN.md) for publishing, keeping and searching. Milestones are Action Items.

## Investigations

- **Nine tables move down** to the foundation. That breaks existing data, but there are no installs to protect.
- **Its conflict declaration merges into Core's.** That was already planned, and this is the time to do it.
- **Each investigation gets an Oversight File.** Its case team moves there only if access cascades from the file.
- **Its findings and allegations stay.** They don't match an audit's.

## Ethics and financial disclosure

### What the work is

| Step | What happens | The rule |
| --- | --- | --- |
| Work out who files | Certain jobs have to report their finances. Human resources tells the ethics office about each one. | Within [15 days](https://www.law.cornell.edu/cfr/text/5/2638.105) of an appointment |
| Collect the reports | On starting, each year, on leaving, and after some trades | Public reports by [May 15](https://www.law.cornell.edu/cfr/text/5/2634.201), confidential ones by [February 15](https://www.law.cornell.edu/cfr/text/5/2634.903) |
| Review them | An official looks for conflicts, asks questions and certifies | Within [60 days](https://www.law.cornell.edu/cfr/text/5/2634.605), with 30 days to answer a question |
| Settle conflicts | The person stays out of it, sells, resigns, or gets a waiver | Within [three months](https://www.law.cornell.edu/cfr/text/5/2634.802) of agreeing |
| Answer questions | Advice, outside work and gifts | [Prior approval](https://www.law.cornell.edu/cfr/text/5/2635.803) of outside work where the agency requires it |
| Chase late reports | Reminders, then a fee | [$200](https://www.law.cornell.edu/cfr/text/5/2634.704) once a public report is over 30 days late |

**States differ on the dates, the fees and what's public.** In [South Carolina](https://www.scstatehouse.gov/code/t08c013.php), statements are due March 30, are public, and cost $100 when they're over five days late, with daily fines after a notice. In [Florida](http://www.leg.state.fl.us/Statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0112/Sections/0112.3145.html), they're due July 1, and the fine is $25 a day after September 1, up to $1,500. So these have to be data too.

**The review is where it goes wrong.** In 2022, the Office of Government Ethics (OGE) found that 59% of sampled public reports at Homeland Security's headquarters weren't certified on time. By [2025](https://www.oge.gov/Web/oge.nsf/Ethics%20Docs/7AB4BD574C98C23085258CE0006324E8/$FILE/DHS%20Program%20Review%20Report%2025-77.pdf), 93% were. The written procedures still weren't final.

**Most reports are confidential.** Federal agencies expected about 381,000 confidential reports in [2025](https://extapps2.oge.gov/web/oge.nsf/0/27B41CC5978F68EC85258DF60055D804/$FILE/U.S._OGE_Annual%20Agency%20Ethics%20Program%20Questionnaire%20(CY25).pdf), not counting special government employees. Every agency uses OGE's own system, Integrity, for at least some public reports, and 81 also use other systems. So a federal agency would use this module mainly for confidential reports, advice and outside work. It would only track the reports filed in Integrity.

### What the module holds

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Filing Requirement | Why a person has to file, which report, and from when to when |
| 1 | Disclosure Report | One report: its kind, period, due date, extension, dates filed and certified, and any late fee or waiver |
| 1 | Disclosed Interest | One asset, job, debt, gift or agreement, with its source and a range of values |
| 1 | Report Question | One question from the reviewer, and the answer |
| 1 | Conflict Remedy | One thing the person agreed to do, by when, and the proof. A recusal here creates the one in Core. |
| 1 | Outside Activity Request | The work, who it's for, the decision and when the approval ends |
| 1 | Advice Request | The question, the topic, the answer and who gave it |
| 2 | Gift Report | What was offered, by whom, its value, and whether it was kept, returned or paid for |
| 2 | Report Copy Request | Who asked to see a public report, and when they got it |
| 2 | Program Report | The yearly numbers the ethics office owes *Changed December 30, 2026:* it goes to Core's [Required Report](table-review.md#two-tables-for-core). |

**It needs only Core and Records Management.** Learning tracks ethics training. A person who has to file might be a board member or an elected official with no position in the Workforce foundation, so a filing requirement doesn't need one.

**What it leaves out:** campaign finance and lobbying, which is [its own domain](../domain-list.md#oversight), and deciding complaints against officials, which is an investigation and then a hearing.

## Rules to build in

1. **Security roles come first.** An agent or auditor sees only the files they're on. A supervisor sees their own side.
2. **Financial details stay with the ethics office.** A supervisor sees the recusal, not the shares behind it.
3. **A complainant's name never reaches the foundation.** It stays in Investigations, where it's already protected.
4. **Lock what's been signed.** A signed work paper or a certified report changes only as a new version.
5. **Nobody checks their own work.** The person who confirms a report's facts can't be on its team.
6. **Count the office's report from the records,** and keep what was signed.
7. **Close a recommendation only on evidence** that an auditor has checked.

## Library changes

**Ethics is a new domain.** Its six steps are above. The people are the filer, the reviewing official, the ethics official, the supervisor, the human resources specialist and a member of the public. It leads into Learning for training, Investigations for a false report and Misconduct for discipline.

*Changed December 30, 2026:* the Audits and Investigations changes below are written and published. The Ethics domain is written and published too. It shares the recusal with the state courts. The domains that declare conflicts still don't check it.

**Eight rules promised a record that wasn't there:**

| Domain | Add | Why |
| --- | --- | --- |
| Audits | An engagement team member | Each member has skills, hours and a declaration, and the engagement has one field for its team. |
| Audits | A review note | The auditor must answer each one. |
| Audits | A report statement | The checker marks each one supported or not. |
| Audits | A template step | Templates hold standard procedures and milestones in single fields. |
| Audits | A corrective action | A decision names the actions, who takes them and by when. |
| Audits | A quality deficiency | Each has a cause, a fix and an owner. |
| Audits | A comment on the proposed plan | The office records what each reviewer said. |
| Investigations | A sampled case in a peer review | Exceptions are recorded for each sampled file. |

**Other changes:**

| Domain | Change | Why |
| --- | --- | --- |
| Both | Share the recommendation, recovery, records request, interference, serious problem report, peer review and office report | One office does both kinds of work, and its report covers both. |
| Both | Add the referral between them, with an answer that hides the details | Audits asks investigators before it starts, and no record holds the answer. |
| Both | Let the office's report cover any period | Florida's inspectors general report once a year. |
| Every domain that assigns reviewers | Check a standing recusal, as well as the declaration for one case | A declaration depends on what the person remembers to say. |

## What it does to the patterns

| Pattern | What Oversight adds |
| --- | --- |
| Status without the reasons | Two more: a recusal, and the answer to "is there an investigation?" |
| Second look | Three more: the review of work papers, the fact check of a report, and an ethics review |
| Rules held as data | Filing dates, late fees and reporting periods |
| Checklist from a standard list | An engagement's steps |
| **Access to shared records** (new) | When modules share a table and only some people may see each row, choose how access works for that table: cascading, business units, team ownership or a flow. |

## Decisions

Every decision is approved except 11, which is undecided. The [columns](oversight-audits-ethics-columns.md) were approved on December 30, 2026. They add three tables, and settle decision 12.

1. **Add an Oversight File to the foundation,** as the one place shared records point to. *Approved.*
2. **Hold 12 tables in the foundation.** *Approved.* Now 11, since Corrective Action [goes to Core](internal-controls.md#decisions). The first plan had five. This adds the file, corrective actions, interference, serious problem reports, peer reviews with their cases, and referrals.
3. **Let auditors and investigators refer matters to each other,** with an answer that gives no details. *Approved.*
4. **Rename the Semiannual Report to Office Report,** with its period as data. *Approved.*
5. **Build Audits from the library,** not from Operational Excellence. *Approved.* It changes an earlier decision.
6. **Put a standing Recusal in Core.** *Approved.*
7. **Keep Ethics off the Oversight foundation.** *Approved.*
8. **Only track the federal reports filed in Integrity,** and hold the others in full. *Approved.*
9. **Build the foundation with Investigations' move, then Audits, then Ethics.** *Approved.*
10. **Leave Internal controls at priority 2.** *Approved.* It can use the foundation's recommendations and corrective actions when its turn comes.
11. **Decide whether Ethics should also serve a statewide ethics commission.** *Undecided.* A commission takes reports from thousands of officials outside its own staff and publishes them, which needs a public website.
12. **Choose how people get access to the shared records.** *Approved December 30, 2026:* [one team for each investigation or engagement](oversight-audits-ethics-columns.md#who-sees-what), shared with it and its file. The first answer was *undecided.* It can wait until the foundation is built. I'd try cascading from the file first, because Investigations and Adjudication already work with case teams.

## What hasn't been checked

- **Nothing was tried in Dataverse.** The limit on inherited access comes from Microsoft's documentation and from how Investigations is set up. Try the ways to give access in a development environment before moving any tables.
- **Ethics hasn't been tested against a procurement.** *Changed December 30, 2026:* the library's domain has been [tested against eight](oversight-audits-ethics-columns.md#what-testing-ethics-adds). The Maryland courts published one for a disclosure system in 2021, but their site refused the download. The Government Accountability Office's reports on ethics programs were refused too.
- **State rules come from Florida, Washington and South Carolina.** Washington's own financial disclosure rules weren't read closely enough to use.
- **OGE raised its reporting limits for gifts and travel** in [October 2026](https://www.federalregister.gov/documents/2026/10/28/2026-21997/executive-branch-financial-disclosure-and-standards-of-ethical-conduct-regulations). Amounts like that should be data.
