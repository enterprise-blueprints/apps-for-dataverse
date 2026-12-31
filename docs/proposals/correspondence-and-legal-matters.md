# Design: Executive correspondence and Legal matters

[Backlog](../backlog.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Nothing here is built. The [columns](correspondence-and-legal-columns.md) were written on December 31, 2026, and wait for review. Both domains are new to the library. The apps have the Executive Coordination module for the first and nothing for the second. This page covers what the rules say, what goes wrong, what the library should cover and what each module would hold.

- **Executive correspondence and tasking** gets a letter or an assignment to the right office, and gets a cleared, signed answer out on time.
- **Legal matters** is the file the agency's own lawyers keep: advice, claims, lawsuits, subpoenas and settlements.

## In short

- **The two meet at one record: a request for another office's review.** Letters need it, and so do solicitations and civil rights findings. I'd put it in Core.
- **Executive Coordination tracks assignments but not letters.** It has no sender, reply, signature or clearance.
- **Legal Matters is a new module of 12 tables.** The hard part is money: auditors keep finding settlements and law firm bills that nobody approved in writing.
- **Records Management needs one more table,** for telling people to keep records and showing that they were told.
- **Hours spent on a case come up for the third time.** Investigations and Audits want them too, so they need one shared answer.

## What the rules say

### Letters and assignments

No single law sets the time to answer a letter. Each agency writes its own rules, so the days have to be data.

| Agency | Rule |
| --- | --- |
| [Veterans Affairs, 2025](https://department.va.gov/policies/wp-content/uploads/sites/93/2026/09/VA_Directive_6320_Correspondence_Business_Rules_and_Policy_24_Mar_25.pdf) | A package reaches the Executive Secretary 10 business days before it has to be signed. An office has one business day to say an assignment isn't its own. An office's agreement expires after 90 days. |
| [State Department](https://fam.state.gov/fam/05fah01/05fah010510.html) | Letters from Congress are answered in 7 business days. If a reply will take more than 21, an interim one explains why. |
| [National Park Service, 2018](https://www.nps.gov/subjects/policy/upload/NPS_Correspondence_Manual_6-2018_508.pdf) | 15 calendar days, or an interim reply |
| [IRS lawyers](https://www.irs.gov/irm/part33/irm_33-003-005) | 20 business days |
| [Washington's governor](https://wsdot.wa.gov/sites/default/files/2021-02/Executive%20Correspondence%20Guidelines_2020.pdf) | Agencies answer a referral within two weeks |
| [General Services Administration, 2025](https://www.gsa.gov/directives/files?file=2026-06%2FCopy+of+CC049778_final+directive_OAS+1804.1A%2C+GSA+Executive+Correspondence+%28March+2025%29+%281%29.pdf) | Agency lawyers review every executive letter. Another office clears those to Congress and governors. |

**VA uses one kind of record for everything.** Letters, hearing questions, required reports, memos, policies and White House requests are all cases with a type. Two of its types are marked sensitive, and nobody can change that.

### Legal matters

| Topic | Federal | States |
| --- | --- | --- |
| Claims for injury or damage | The person has [two years](https://www.law.cornell.edu/uscode/text/28/2401) to file, and must ask for [an exact amount](https://www.law.cornell.edu/cfr/text/28/14.2). The agency has [six months](https://www.law.cornell.edu/uscode/text/28/2675) before they can sue. | In [Washington](https://app.leg.wa.gov/rcw/default.aspx?cite=4.92.110), they can sue 60 days after filing |
| Denying a claim | In writing, by [certified or registered mail](https://www.law.cornell.edu/cfr/text/28/14.9). It starts six months to sue. | Not checked |
| Answering a lawsuit | [60 days](https://www.law.cornell.edu/rules/frcp/rule_12) for a federal agency | 21 days in federal court for most others. State courts have their own rules. |
| Who goes to court | [The Justice Department](https://www.law.cornell.edu/uscode/text/28/516), unless a law says otherwise | Often the attorney general, or county counsel |
| Keeping evidence | A court can [penalize a party](https://www.law.cornell.edu/rules/frcp/rule_37) that loses electronic records it should have kept | The same in federal court |
| Subpoena for an employee, in someone else's case | At the [Justice Department](https://www.law.cornell.edu/cfr/text/28/16.22), nobody testifies or hands over files without approval, and the other side has to say what it wants and why | Not checked |

## What goes wrong

**Letters go unanswered.** Homeland Security's [Inspector General](https://www.oversight.gov/sites/default/files/oig-reports/OIG-20-56-Jul20.pdf) reported in 2020 that 49 percent of 2,832 closed letters from Congress missed the 15-day goal. Of 30 that took more than 60 business days, 12 never got an interim letter.

**Nobody knows what outside lawyers cost.** [Maryland's auditors](https://dls.maryland.gov/pubs/prod/NoPblTabPDF/OAG26.pdf) reported in October 2026 on 120 contracts with 97 law firms:

- They couldn't work out what each agency paid for outside lawyers, or the total paid in settlements.
- Seven invoices for about $6.4 million covered several cases, with no cost for each.
- Seven invoices charged about $419,400 for people who weren't on the contract.
- The attorney general's office paid $1.8 million for a case management system that some divisions still don't have.

**Settlements get paid without approval.** [Corpus Christi's auditor](https://corpuschristitx.gov/media/5jrlsl2t/ctyaud-reports-fy2015-au14-007.pdf) found that 78 percent of the fiscal year 2014 settlement payments tested had no written approval at the right level. Approval was usually spoken. In 13 of 25 payments, the check was requested before the person signed the release.

**The cause doesn't get fixed.** [San Diego's auditor](https://www.sandiego.gov/sites/default/files/20-015_public_liability.pdf) counted $220 million in claim costs over nine years, and told the city to record what it changed after each loss.

## What agencies ask for

**Legal offices ask for much the same things:**

| Office | What it wants |
| --- | --- |
| [King County, Washington](https://cdn.kingcounty.gov/-/media/king-county/depts/pao/documents/rfp-use-cases/kc001265/kc001265-rfp.pdf?rev=52802680350742ee99245be632605870&hash=07395A5EBEA49A358D08C2A6C098FE1A) | Advice and lawsuits as two processes, where advice can turn into a lawsuit |
| [Santa Clara County, California, 2025](https://media.governmentnavigator.com/media/bid/1753293461_2025-07-23_RFP-PRC-FY26-0394.pdf) | Advice, lawsuits, contracts, court dates, time and billing, and walls between teams that can't see each other's cases |
| [San Diego County, California, 2025](https://media.governmentnavigator.com/media/bid/1742325349_RFP_1284_-_Legal_Case_and_Document_Management_System.pdf) | Lawsuits, advice and claims in one place, with costs by matter and payment vouchers |
| [White Plains, New York, 2026](https://www.cityofwhiteplains.com/DocumentCenter/View/12026/RFP-Records-Management-Final) | Everything a small office does, with reminders, and contracts for every department |
| [Tulsa, Oklahoma, 2023](https://www.cityoftulsa.org/media/21665/rfp-23-934-plus-addendum-2.pdf) | Claims, lawsuits, contracts and property, with filing deadlines worked out |

**None of the five mentions a litigation hold.** I'd still build it, because the court rule applies to all of them.

**I found little to go on for correspondence.** Most offices seem to buy a finished product. [Hawaii's 2012 contract](https://spo.hawaii.gov/wp-content/uploads/2015/12/13-20-CR3.pdf) covers logging, assigning, reminders and form letters. So that half rests on the agencies' own directives.

## What the library should cover

**Executive correspondence and tasking.** People: the executive secretary, the office's correspondence contact, the writer, the reviewer, the signer and the sender.

| Process | Steps |
| --- | --- |
| Take it in | Log it, choose the type, decide who signs, set the date |
| Assign it | Name one lead office and any others; an office can send it back quickly |
| Write and clear | Draft, ask each office to review, settle disagreements, check quality |
| Sign and send | Sign, send, close and file |
| Keep it on time | Remind, allow an extension with a reason, send an interim reply, report what's late |

**Legal matters.** People: the attorney, the paralegal, the office asking, the claims adjuster, the official who approves a settlement, and outside counsel.

| Process | Steps |
| --- | --- |
| Advise | Take the question, check for conflicts, answer it, keep the answer where it can be found |
| Decide a claim | Log it, investigate, decide, mail the answer, watch the last day to sue |
| Handle a lawsuit | Open the matter, keep the evidence, track court dates, work with whoever represents the agency, close it |
| Answer a subpoena or demand | Log it, decide whether to comply or object, approve testimony, send |
| Settle | Recommend, approve at the right level, sign, pay, fix the cause |
| Use outside counsel | Agree the scope and rates, check each bill, track the cost |

**What stays out:** Legislative affairs covers bills and testimony. Public Contact covers ordinary letters from the public that no leader has to sign. Prosecution and public defense is its own domain.

## Core: one table for asking another office

**Today each design keeps its own review.** The library gives Acquisition and Civil rights a legal review each. Correspondence needs several for one letter. Rulemaking and Policy, still to come, will need the same.

**Review Request** would hold:

- Which office is asked, by whom, and what kind of review it is, such as legal, policy or budget.
- When it's due and when it was answered.
- The document and version reviewed.
- The answer: agree, agree with comments, or disagree with comments. A disagreement needs a reason.
- When the answer expires, if it does.

**It passes the [test for sharing](../design-conventions.md):** more than three domains need the same columns, and each office gains one list of everything waiting for its review.

**It isn't the same as three neighbors:**

| Record | What it's for |
| --- | --- |
| Formal Decision | The final answer, from a person or a board. A review is advice before that. |
| Quality Review | A check of finished work, chosen as a sample |
| Action Item | Work to do, with no answer to record |

**It also connects Legal Matters to everything else.** Any module can ask the lawyers without needing the Legal module. The lawyers answer on the request, or open a matter from it when it takes real work.

## Correspondence and Tasking

It would replace Executive Coordination and stay in `administrative/`.

| Record | What it holds | Where it comes from |
| --- | --- | --- |
| Executive Item | One letter, assignment or package to sign: the type, who sent it, the date received, the due date, who signs, how sensitive it is, and its status | Executive Action, with fewer columns |
| Item Type | The days to answer, how they're counted, who usually signs, which offices review, and whether it's always sensitive | Executive Action Type |
| Item Assignment | One office's part: lead or helper, when it accepted or sent it back, the first and current due dates, and why the date moved | New |
| Reply | One answer sent, interim or final: the signer, the dates, how it went and the document | New |
| Status Update | Progress on an assignment that runs for months | Kept |

**Two tables go:**

- **Decision Log,** because Core's Formal Decision does its job.
- **Action Dependency,** which belongs in Project Tracking.

The links to Core's risks, impacts and analyses go too. Risk and impact planning is project work.

**Rules to build in:**

1. **Ask for an interim reply before the due date passes,** not after.
2. **Give each item one lead office.** Others can help, but one answers for it.
3. **Don't let an item go for signature** with a review missing, expired or done on an older version.
4. **Keep the first due date when it moves,** so the numbers stay honest.
5. **Keep many letters on one subject under one parent item,** with a standard reply from Core's Content Template.

## Legal Matters

A new module in `administrative/`. It needs Core and Records Management.

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Legal Matter | One piece of legal work: the type, the client, the lead attorney, the status, the court and case number, who represents the agency, and the result. An advice matter can be the parent of a lawsuit. |
| 1 | Matter Type | The kinds of matter, with parent types |
| 1 | Matter Party | A person or business in the matter, and which side they're on |
| 1 | Matter Date | A deadline, hearing or deposition: the date, what set it, and who's responsible |
| 1 | Legal Advice | The question, the answer, the law it rests on, and whether it can be shared |
| 2 | Claim | A claim against the agency: what happened, the amount asked, the date to decide by, the decision, when it was mailed, and the last day to sue. *Changed December 30, 2026:* it looks up Core's [Safety Incident](workplace-safety.md#core-one-record-for-what-happened) when someone was hurt or lost something. |
| 2 | Settlement Authority | Who can approve how much, and from when *Changed December 30, 2026:* dropped. Core's [Signing Authority](table-review.md#two-tables-for-core) holds it. |
| 2 | Settlement | The amount, the terms, the approval, the signed release, the payment and what should change *Changed December 30, 2026:* the payment is Core's [Disbursement](money-in-and-out.md#core-money-going-out). |
| 2 | Legal Demand | A subpoena or request for records or testimony: who asked, for what, the dates to object and answer, and who approved |
| 3 | Counsel Engagement | One outside firm on one matter: the scope, the budget and the contract |
| 3 | Counsel Rate | A named person at the firm, and their rate |
| 3 | Matter Cost | One cost on one matter: the invoice, who, the hours, the rate and the amount |

**Rules to build in:**

1. **Block a settlement's payment** until the right person has approved it in writing and the release is signed. If a council or board approves it, use Core's [Formal Decision](boards-and-commissions.md#core-one-new-table-and-a-wider-one).
2. **Make each cost belong to one matter,** and flag a name or rate that isn't in the engagement.
3. **Search the parties of every matter** when a new one opens, and show possible conflicts. A person decides. Core's Conflict Declaration records it.
4. **Never move a court date without keeping the old one.**
5. **Set the first deadlines from the type,** and have an attorney confirm them. The module doesn't know every court's rules.
6. **Turn "what should change" into Action Items** for the office where the loss happened.

**Who sees a matter:** only its team. Within the module, access can cascade from the matter, because every record belongs to one matter. The office that asked sees its own Review Request and the answer on it, and nothing else. That also gives Santa Clara the walls it wants between teams.

**It can serve one agency's lawyers or a whole government's.** A county counsel or attorney general has many clients. So the client is an organization unit or an outside organization, the usual pair of lookups.

**Reused, not rebuilt:**

- **Contracts with outside firms:** Core's Agreement.
- **Money others owe the agency,** such as for damaged property: the Debt in [Fees and Debts](public-services.md#fees-and-debts).
- **Searching for records:** Records Management's Records Search.

**It doesn't use the Adjudication foundation.** That's for whoever decides a case. Here the agency is one of the sides, often in a court that keeps its own file.

**It can't link to another module's case.** When an EEO complaint or a records request ends up in court, the matter keeps that case's number as text.

## Records Management: one more table

**Records Hold already says what to keep and why.** Nothing shows who was told. **Hold Notice** would hold one person told to keep records: when it was sent, when they confirmed, any reminder, and when the hold ended.

EEO, Misconduct, Investigations, Appeals and Public Records can all use it, so it belongs there and not in Legal Matters.

## Time charged to a case

Santa Clara and King County want attorneys' hours by matter. The library already has time entries for Investigations and Audits. That makes three domains, which is enough to share a record.

**I'd leave it out of Legal Matters for now,** and design it once with Time, attendance and travel. Outside counsel's hours are different, because they arrive on a bill, and Matter Cost holds them.

## What these modules wouldn't do

- **Take in a mailbox.** Someone logs the letter. Reading a shared mailbox takes a flow, and nobody has tried it here.
- **Work out court deadlines.** Products sell those rules for each court.
- **Search email for a lawsuit,** or mark up what's found. Offices use separate tools for that.
- **Manage every contract.** White Plains wants that in its legal system. Contract Administration covers it.
- **Pay anyone.** They keep the payment's date and reference.
- **Give the public a website.** People might file a claim online, or write to an official and follow the reply. Both go on the [list for portals](../backlog.md#portals).

## What it does to the patterns and the build order

- **A new pattern: asking another office.** Review Request answers it.
- **Second look, already settled, doesn't change.** That's one person checking another's work in the same office.
- **Build Review Request with Acquisition,** in [step 5](patterns-and-build-order.md#a-build-order), because that's the first module to need it.
- **Add the two modules as step 9,** after Contact Center and Civil Rights. Correspondence and Tasking comes first, because it's small and tests Review Request the hardest.
- **Build Hold Notice with Legal Matters' first round.**

## Library changes

| Change | Why |
| --- | --- |
| Add both domains, as outlined above | Neither exists |
| Add a shared review record, and use it in Acquisition and Civil rights | Each has its own legal review |
| Add a hold notice beside the records hold already proposed | A hold has to reach people |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put Review Request in Core** for any office's review of another's work. *Approved.*
2. **Rework Executive Coordination as Correspondence and Tasking.** *Approved.*
3. **Use one record for letters, assignments and packages,** with a type. *Approved.*
4. **Drop the decision log, dependencies and risk links.** *Approved.*
5. **Build Legal Matters as a new module, in three rounds.** *Approved.*
6. **Use one matter record for advice and lawsuits.** *Approved.*
7. **Let it serve one agency or a whole government's lawyers.** *Approved.*
8. **Show a matter only to its team.** *Approved.*
9. **Hold settlement approval levels as data,** and block payment without approval and a release. *Approved.*
10. **Add Hold Notice to Records Management.** *Approved.*
11. **Design time charged to a case once,** with Time, attendance and travel. *Approved.* *Done December 30, 2026:* it's Core's [Time Entry](time-and-travel.md#core-hours-worked), and Legal Matters adds a lookup to the matter.
12. **Add both modules as step 9 of the build order.** *Approved.*

## What hasn't been checked

- **State rules on claims,** beyond Washington's 60 days. I looked for California's and Texas's and couldn't read them.
- **State and local rules on testimony and subpoenas.**
- **Lawyers' own ethics rules** on conflicts and confidentiality. They matter most for who can see a matter, including system administrators.
- **Santa Clara's detailed checklist.** I read the scope and the questions, not every line.
- **How well a flow can check that a review matches the latest version.** Nothing was tried in Dataverse.
