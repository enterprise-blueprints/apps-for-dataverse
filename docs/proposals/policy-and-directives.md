# Design: Policy and directives

[Backlog](../backlog.md) · [Internal controls](internal-controls.md) · [System authorization](system-authorization.md) · [Correspondence and Legal matters](correspondence-and-legal-matters.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 30, 2026, for the backlog.** **The maintainer approved its recommendations on December 30, 2026.** Nothing here is built. The domain is new to the library, and no module covers it. This page also checks something the System authorization design assumed: that an exception to a policy fits Core's Risk Acceptance. *Added December 31, 2026:* the [columns](policy-and-directives-columns.md) are approved.

**A directive** is a written rule an agency sets for itself: a policy, an order, a manual or a procedure. The domain covers writing it, clearing it, issuing it, making sure people have read it, looking at it again on time, and ending it.

## In short

- **The list of rules already exists.** Core's Legal Authority holds laws, and its types include Policy, Directive and Guideline. More than 40 lookups point to it. It should stay the one place every module cites a rule.
- **What's missing is the work around a policy.** Nothing holds its versions, its owner, its next review, or who has read it.
- **Policy and Directives is a small new module of seven tables, in two rounds.** It needs only Core.
- **An exception to a policy fits Risk Acceptance.** NASA's waivers and New York's exceptions both match, so that record now has its third user.
- **The clearest failures are old policies and unread ones.** I found audits of both.
- **It should be built late.** Many police departments buy a finished product that comes with the policy text.

## What the rules say

I found no single law on how an agency manages its own policies. Each agency writes a policy about policies, and they agree on more than I expected.

| Topic | Federal agencies | States and cities |
| --- | --- | --- |
| Review | At least every five years at [Treasury](https://home.treasury.gov/about/general-information/orders-and-directives/td00-05) and [NASA](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_1400_001I_&page_name=Chapter2). Every two at the [National Archives](https://www.oversight.gov/sites/default/files/documents/reports/2026-01/OIG%20Management%20Letter%20-%20FY25%20NARA%20Financial%20Statement%20Audit.pdf). | Every five years at [Oregon's corrections department](https://www.oregon.gov/doc/rules-and-policies/Documents/10-4-1-directive-development.pdf) |
| When the date passes | At Treasury the directive **stays in force**. At [NASA](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_1400_001I_&page_name=Chapter5) it **expires**, unless the office gets an extension. | Oregon's owners get a status report every quarter |
| Clear a draft | NASA's lawyers have to answer on every directive. An office that [doesn't answer in time](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_1400_001I_&page_name=Chapter2) is taken to agree. | Oregon gives staff a chance to comment first. [Cape Coral, Florida](https://www.capecoral.gov/Documents/Government/City%20Auditor/Audit%20Reports/FY%202021/20-05%20Administrative%20Regulations%20Audit.pdf?t=202503210702180) sends drafts to its unions. |
| Small fixes | Treasury allows edits that keep the signature and the date | Oregon sends a change back to its executive team only if it changes the meaning |
| Temporary rules | The National Archives gives interim guidance one year to become a real directive | Oregon can issue one at once, with written reasons |
| Exceptions | NASA lets only the directive's owner approve one, and only for a set time | [New York](https://its.ny.gov/system/files/documents/2026/07/nys-p13-001-information-security-exception-policy.pdf) allows one extension of a security exception |
| Show the public | Staff manuals that affect the public [must be available](https://www.justice.gov/oip/freedom-information-act-5-usc-552), or the agency can't rely on them against someone who didn't know | [California](https://california.public.law/codes/penal_code_section_13650) makes police post their policies and training materials online |

**What this means:** the steps are the same everywhere. How often, who signs, who has to be asked, and what happens when a date passes have to be data.

## What goes wrong

**Nobody reads them.** Salt Lake City police have to confirm they've read each policy. [Utah's legislative auditor](https://le.utah.gov/interim/2025/pdf/00004565.pdf) found that since 2020, fewer than half the staff had confirmed all of them in any year.

**They go out of date.** The same audit found policies that name positions that don't exist and give duties to units that were disbanded. In Cape Coral, some of the 66 citywide rules dated back to 1992. The auditor there found no sign that the process for managing them was regularly reviewed.

**Nobody can tell what a document is.** In January 2026, the [National Archives' Inspector General](https://www.oversight.gov/sites/default/files/documents/reports/2026-01/OIG%20Management%20Letter%20-%20FY25%20NARA%20Financial%20Statement%20Audit.pdf) described procedures with no number or effective date. One was dated "XXXX", and another was called interim with no final version to be found.

**The public sees the wrong version.** In 2026, auditors of the Twin Cities' [Metro Transit police](https://www.lrl.mn.gov/docs/2026/mandated/261638.pdf) found two copies of the body camera policy online. One was the old one.

**Checking a box isn't understanding.** The same auditors noted that officers confirm a policy change by ticking a box. No refresher training or quiz follows, though the policy itself requires the training.

**Cleaning up is a big job when it's left too long.** In December 2026, the Education Department [withdrew 118 guidance documents](https://thefederalregister.org/documents/2026-24677/notice-of-the-rescission-of-guidance-documents) at once. It gave age as one reason, along with conflicts with the law and presidential priorities.

### An agency that makes it hard to forget

NASA's directives have an expiration date. Reminders go out every month in the last year. An office can ask for two extensions of a year each, and there's no third. If it doesn't answer the final notice within a month, the directive is canceled.

**That's strict, and it won't suit everyone.** A safety rule that vanishes because someone missed an email is worse than an old one. So the design lets an agency choose, for each kind of directive.

## What agencies ask for

**This is the thinnest part.** I found no full request for a policy system. The best was an early notice, also from 2026:

| Who | What they want |
| --- | --- |
| [Atlanta's police department](https://discover.govdash.com/solicitations/019e8783-8535-7559-b592-5bd3de786eb5--pre-advertisement-notice-cloud-based-saas-policy-management-system) (summary) | Write, review, approve, send out, acknowledge and archive policies and forms, and meet police security and accreditation standards |

**Police departments often buy this ready-made.** Metro Transit's police use Lexipol, which also supplies the policy text and updates it. Cape Coral's auditor told the city to use a product called PowerDMS. A module here can't replace the text those companies write. It suits agencies that write their own.

## What the library should cover

People: the policy's owner, the policy office, the person who drafts it, the offices that review it, the official who signs it, the employee who has to follow it, and the union.

| Process | Steps |
| --- | --- |
| Decide to write one | Say what's prompting it, check what already exists, name an owner |
| Draft and clear it | Write it, ask the offices affected, take comments from staff and the union, answer them |
| Issue it | Sign it, number it, set the date it starts, replace the old one, post it |
| Get it read | Send it to the people it covers, follow up with those who haven't confirmed |
| Look at it again | Check it on schedule, then keep it, edit it, rewrite it or cancel it |
| Allow an exception | Take the request, weigh the risk, decide, set an end date |
| End it | Cancel it, tell people, keep the record |

**What stays out:**

- **Rules that bind the public,** in Rulemaking. Oregon handles both with one process, but the public's rights in a rulemaking need their own design.
- **Ordinances and resolutions,** in [Boards](boards-and-commissions.md).
- **How-to articles,** in Knowledge Management. An article helps, and a directive binds.
- **Training and quizzes,** in Learning.
- **Punishing someone for breaking a policy,** in Misconduct.
- **Bargaining over a change,** in [Labor relations](labor-relations.md).

## Core: one list of rules to cite

A policy matters to other modules when someone breaks it, relies on it or asks for a way around it. For that they need one place to point to, and it's there.

| Where | Today | What would change |
| --- | --- | --- |
| Misconduct's allegation | Policy Violated looks up a Legal Authority | Nothing |
| Investigations, five records in Personnel Security, and Service | A text box for the policy. Seven of the nine records also have a lookup to Legal Authority. | The lookup names the rule. The text box is for the section only. Investigation Finding and Investigation Issue gain the lookup. |
| Core's Compliance Requirement | Looks up a Legal Authority | Nothing. A "shall" in a directive becomes a requirement here, if the agency wants to track it. |

**Issuing is the handoff.** When a directive is issued, a flow writes or updates its Legal Authority. A new version also adds a Legal Amendment, with its date, what changed and the document. *Changed December 31, 2026:* the first version adds one too. Other modules read those and never need to know this module is installed. [Performance](performance.md#performance-first-round-the-yearly-cycle) hands off its ratings the same way.

**That answers "what did the rule say on the day?"** Someone looking into an allegation needs the version in force when it happened, not today's.

**The cost is two records for one policy:** the working record in the module, and the entry everyone cites. I think that's right. Drafts stay out of Core's list, and an agency without this module can still type its policies in.

**A policy's own sources** use Core's Legal Cross Reference, which joins it to the law it carries out. When the law changes, the agency can list every policy that depends on it.

### Exceptions fit Risk Acceptance

| What they ask for | NASA's waiver | New York's exception | [Risk Acceptance](system-authorization.md#core-move-risk-acceptance-there) |
| --- | --- | --- | --- |
| The rule not being met | Yes | Yes | Yes, in text |
| Why | Yes | Yes | Yes |
| The risk, and what protects the agency meanwhile | Yes | Yes | Yes |
| Who decided | The directive's owner | The security officer | Yes |
| When it ends | Always | Always, with one extension | Yes, and the acceptance it extends |

**It needs one more column:** a lookup to the Legal Authority that isn't being followed. Then a policy's owner can see every exception to it. A policy with a dozen exceptions probably needs rewriting.

## Policy and Directives, in two rounds

The module goes in `administrative/`.

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Directive | One policy: its number, title, type, owner, who it applies to, the next review date, its status, and its entry in Core |
| 1 | Directive Type | The agency's own kinds, such as order, policy or procedure: who signs, how many years between reviews, what happens when the date passes, which offices have to be asked, and whether silence counts as agreement. *Changed December 31, 2026:* [two lists of offices](policy-and-directives-columns.md#directive-type) say that. |
| 1 | Directive Version | One version, from draft to replaced: the document, what changed and why, whether the meaning changed, who signed, the dates it was in force, whether it's temporary, and a copy that's safe to publish |
| 1 | Directive Review | One scheduled look: when it was due, who did it, and the answer: keep, edit, rewrite or cancel |
| 2 | Directive Comment | One comment on a draft from staff, a union or anyone else, and how it was answered |
| 2 | Reading Assignment | One version sent to one group of people, with a due date |
| 2 | Directive Acknowledgment | One person and one version: when it was sent, when it was due, and when they confirmed |

**Reused, not rebuilt:**

- **An office's answer on a draft** is Core's [Review Request](correspondence-and-legal-matters.md#core-one-table-for-asking-another-office). That design expected this one.
- **A board that adopts a policy** gets Core's Formal Decision.
- **Work to put a policy in place,** such as training or a new form, is Core's Action Items.
- **An audit finding that says to fix a policy** is Core's [Corrective Action](internal-controls.md#core-one-record-for-fixing-what-was-found), with a lookup to the directive.

**Why isn't the acknowledgment shared?** Records Management's Hold Notice also asks a person to confirm something. But a hold has reminders, an end and legal weight of its own, and nothing is gained by listing the two together. A computer system's rules of behavior are a directive, so they can use this one.

**Who sees it:** everyone sees what's in force. Drafts are for the authors and reviewers. Some directives, such as police tactics, are limited to the people who need them, so the public copy is a separate document. Supervisors see who on their own team hasn't confirmed.

## Rules to build in

1. **No directive without an owner, a number, a start date and a review date.** That's the National Archives' finding, turned around.
2. **One version in force at a time.** Issuing a new one ends the old one on the same day.
3. **Never change an issued version.** Even a small edit is a new version, marked as one that didn't change the meaning.
4. **Ask people to confirm again only when the meaning changed.** Otherwise they learn to tick without reading.
5. **Say what changed, in a sentence or two,** at the top of what people are asked to read.
6. **Start reminders a year before a review is due,** and keep a count of what's late for each owner.
7. **When the date passes, follow the type's rule.** Expiring needs a warning first, and a person to confirm it.
8. **A temporary directive always has an end date.**
9. **Every comment gets an answer,** even if one answer covers ten of them.
10. **Only the rule's owner can approve an exception,** and it always ends.
11. **Give new employees the policies for their job,** and people who change jobs the ones they're missing.
12. **Publish from the record,** so the website can't show an old copy.

**The license question matters most here.** Every employee has to confirm, and most won't have a license to open the app. This is the third design that depends on testing an emailed form or a Teams message, after [Internal controls](internal-controls.md#rules-to-build-in) and [Strategic planning](strategic-planning.md#rules-to-build-in). Test it before building round 2. *Changed December 30, 2026:* [Staff Question](staff-without-a-license.md#one-shared-table-staff-question) answers this, once its test passes.

## What the module wouldn't do

- **Write the policy,** or supply model text.
- **Replace Word.** The document is written there and stored with its version.
- **Prove anyone understood.** That's a course in Learning.
- **Prove accreditation.** An agency can link requirements to directives, but a police accreditation file needs more.
- **Give the public a website.** California's police have to post their policies. That goes on the [list for portals](../backlog.md#portals).

## What it does to the patterns and the build order

- **Risk Acceptance has its third user,** so it now passes the test for Core in full.
- **Review Request gets another user,** as expected.
- **"A review that repeats"** gets a record here, since each review decides whether to keep the policy.
- **Add step 15: Policy and Directives.** It needs only Core, but nothing waits for it, and other modules help more agencies sooner.

## Library changes

| Change | Why |
| --- | --- |
| Add the domain, as outlined above | It doesn't exist |
| Add an exception to a policy as a use of the shared risk acceptance | The System authorization design adds that record. This shows it's wider than security. |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Keep Core's Legal Authority as the one list of rules to cite,** for laws and for the agency's own policies. *Approved.* The other choice is a separate Policy table in Core, which would need a second lookup everywhere.
2. **Fill it in when a directive is issued,** with a Legal Amendment for each new version. *Approved.*
3. **Use lookups for the rule and text only for the section** in Investigations, Personnel Security and Service. *Approved.*
4. **Use Risk Acceptance for exceptions,** and add a lookup to the rule. *Approved.*
5. **Build Policy and Directives as a new module** in `administrative/`, with seven tables. *Approved.*
6. **Start with directives, versions and reviews,** then comments and acknowledgments. *Approved.*
7. **Let each type say what happens when a review is missed.** *Approved.*
8. **Keep acknowledgments in the module,** apart from Hold Notice. *Approved.*
9. **Leave out rules that bind the public,** and design them with Rulemaking. *Approved.*
10. **Add it as step 15.** *Approved.*

## What hasn't been checked

- **A real request for a policy system.** I found none I could read, so the second round rests on audits and agencies' own rules. *Changed December 31, 2026:* two turned up, and the [columns](policy-and-directives-columns.md#tested-against-real-rules) are tested against both.
- **Statewide policy offices.** Some states set policies for every agency. I read one department's rules, not a state's.
- **Police accreditation standards.** Atlanta names them, and I didn't read them.
- **How agencies treat guidance they give the public.** A federal order from 2019 required an online list of it. I didn't confirm whether that still applies.
- **Whether Legal Amendment fits a new version of a policy.** Its columns look right, but nothing was tried in Dataverse.
- **Changing who has to read a policy** as people move between jobs. The rule is easy to say, and may be slow to run in a large agency.
