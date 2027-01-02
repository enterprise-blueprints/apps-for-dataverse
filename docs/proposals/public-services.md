# Design: Public services

[Backlog](../backlog.md) · [Patterns across domains](../patterns.md) · [Domain alignment](domain-alignment.md) · [Contact center crosswalk](../crosswalks/contact-center.md) · [List of domains](../domain-list.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Decision 12 is still open. [What the requester sees](#what-the-requester-sees) was added on December 30, 2026, and the maintainer approved its decisions, 13 to 18, the same day. The [columns](public-services-columns.md) for everything but Public Records and most of Fees and Debts were written and approved on December 31, 2026. Nothing here is built. It covers Contact center, Benefit claims, Public records and Civil rights, and two shared features they need: Public Contact, and Fees and Debts. Table names are working names.

## In short

- **The four domains need no foundation.** They share records with every area, not only with each other, so those records go in Core or in shared features.
- **One appeal record in Core can serve every area.** That answers the question Workforce and Regulatory left open.
- **Benefit claims fits a veteran's disability claim, and not a family applying for food assistance.** Its library content never mentions a household, income, an interview or a renewal. That's the largest gap here.
- **Public Records is the best one to build first.** It's the smallest, every government has the work, and it reuses the most.
- **Fees and Debts gets its design here,** because records fees and benefit overpayments ask the most of it.

## What exists today

| Domain | In the library | In the apps |
| --- | --- | --- |
| Contact center | Yes, tested against five buyers | [Compared](../crosswalks/contact-center.md). One of its 9 own records has a table, besides the contact. |
| Benefit claims | Yes, tested against New Jersey, Hawaii, Social Security and Tennessee, all on disability benefits | Programs and Services has rules, participation and results, but no claim, evidence or decision on each issue |
| Public records | Yes | Only the shared records search, public release and retention. Request Tracker is a general request form. |
| Civil rights | Yes, tested against six procurements | Nothing. EEO's complaint and settlement look similar, but they're for an agency's own employees. |

**Benefit claims, Public records and Civil rights have no module of their own to compare,** so this page is their comparison.

## What the rules say

### Public records

| Topic | Federal | States |
| --- | --- | --- |
| First answer due | [20 working days](https://www.law.cornell.edu/uscode/text/5/552), and 10 more in unusual circumstances | [5 business days](https://app.leg.wa.gov/RCW/default.aspx?cite=42.56.520) in Washington. [10 working days](https://www.scstatehouse.gov/code/t30c004.php) in South Carolina, or 20 if the record is over two years old. |
| Stopping the clock | Once to ask for information, and as needed to settle fees | Washington's agency can ask what an unclear request means, and gives a new estimate |
| Missing the deadline | The agency usually loses its search fees | In South Carolina, the request counts as approved, except for exempt records |
| Deposit | | Up to [10%](https://app.leg.wa.gov/RCW/default.aspx?cite=42.56.120) in Washington and 25% in South Carolina |
| Releasing in parts | Commonly done | In Washington, the agency can stop if nobody collects a part |
| Challenge | An appeal within at least 90 days, then court | In Washington, [court](https://app.leg.wa.gov/RCW/default.aspx?cite=42.56.550) within a year, with up to $100 a day |

**The work is growing.** Federal agencies received [1,707,197 requests](https://www.justice.gov/oip/blog/summary-fiscal-year-2025-annual-foia-reports-published) in fiscal year 2025, up 13.7%. The [full summary](https://www.justice.gov/oip/media/1450791/dl) shows a backlog of 339,671, up 27%. About 30% of the requests closed because no records were found. Of those decided on their contents, 75% were released in part, so marking what to withhold is the everyday case. Fees covered 0.38% of the cost.

### Benefits

| Program | Decision due | What happens next |
| --- | --- | --- |
| Food assistance | [30 days](https://www.law.cornell.edu/cfr/text/7/273.2), or 7 in an emergency | A hearing if asked for [within 90 days](https://www.law.cornell.edu/cfr/text/7/273.15), and a decision within 60. Benefits can continue meanwhile. |
| Medicaid | [45 days](https://www.govinfo.gov/link/cfr/42/435?link-type=pdf&sectionnum=912&year=mostrecent), or 90 for a disability | Renewed every 12 months. Adults in the expansion group move to [every six months](https://www.naco.org/news/cms-issues-guidance-six-month-medicaid-renewals) in January 2027. |
| Unemployment | 87% of first payments on in-state claims [within 14 or 21 days](https://www.law.cornell.edu/cfr/text/20/640.5), depending on the state | A hearing for anyone denied |

A food assistance overpayment has one of [three causes](https://www.law.cornell.edu/cfr/text/7/273.18): the household's mistake, the agency's mistake, or fraud. The cause sets how much the agency can hold back each month. It's the greater of 20% or $20 for fraud, and of 10% or $10 for the rest.

### Civil rights

| Topic | Federal | States |
| --- | --- | --- |
| Time to file | [180 days](https://www.law.cornell.edu/cfr/text/28/42.107) for most complaints about funded programs, and [one year](https://www.law.cornell.edu/uscode/text/42/3610) for housing | [Six months](https://app.leg.wa.gov/RCW/default.aspx?cite=49.60.230) in Washington, and one year for housing |
| Who it covers | Organizations the agency funds, and its own programs | Often private employers, landlords and businesses too |
| Two agencies at once | An agency without authority sends the complaint on | [Hawaii's commission](https://labor.hawaii.gov/wp-content/uploads/2025/12/2024-2025-HCRC-Annual-Report-FINAL.pdf) took 379 complaints in its 2025 fiscal year. 188 came from the EEOC or HUD and were filed under state law too. |

**The federal rules changed recently.** The Justice Department [removed](https://www.govinfo.gov/content/pkg/FR-2025-12-10/html/2025-22448.htm) the parts of its Title VI rules about unintended effects on December 10, 2025, and other agencies have followed. So the law, the basis and the legal standard have to be data, each with its dates.

## Core: two records

### Decision Appeal

**One record for a decision someone challenges, whoever decides the challenge.**

| It holds | Details |
| --- | --- |
| Who and where | The person or organization appealing, the forum, and its number for the case |
| The dates | When notice went out, the last day to file, when it was filed, and any reason for lateness |
| Meanwhile | Whether the decision waits, or the benefits continue |
| The result | The outcome, its date, what the agency has to do, and when it was done |

Each module adds its own lookup to the decision being appealed. [Records searches](../design-conventions.md#handoffs-between-domains) already work this way.

**Every area with this question needs the same facts:**

| Area | What gets appealed |
| --- | --- |
| Workforce | A removal, a layoff, a denied step increase, a classification |
| Regulatory | A refused license, a penalty |
| Public services | A denied benefit, withheld records, a civil rights decision on the agency's own program |

It takes the place of the Workforce Appeal, which was designed and not built. That one would have started from Misconduct's Disciplinary Appeal, which is built. So Misconduct's table moves to Core instead of the Workforce foundation. EEO's own appeal table is built and holds more, so it stays for now.

**It connects to Appeals without a dependency.** When the same government runs the hearing, the Appeals case can point to the Decision Appeal. Both sides then see the dates and the result, and neither module needs the other.

**What to watch:** an employee's appeal and a stranger's appeal would sit in one table. Who can see which rows is [a separate choice](oversight.md#who-sees-the-shared-records), and it has to be made before the first area uses it. The reasons for a decision stay in each module.

### Quality Review

This was already planned for Core. Contact center, Benefit claims, Appeals and Audits all sample finished work, score it and record errors. It should hold **only samples of finished work**. A second person's check before a decision stands is a step in that case, and stays in its module. That settles the "[second look](../patterns.md#candidate-patterns)" question. *Changed December 30, 2026:* each error gets [a row of its own](core-review.md#quality-review-needs-a-second-table).

## Two shared features

### Public Contact

| Record | What it holds |
| --- | --- |
| Public Contact | One call, letter, email, chat or visit: who, how, the topic, the program, how far their identity was checked, and how it ended. It comes from Contact Center's External Interaction table. |
| Contact Topic | The topics, with parent topics. It moves from Contact Center. |
| Contact Handoff | What a program office has to answer, by when, and the answer. Each module adds a lookup to its own case. |

An office with no contact center can use this alone, to log questions about a case.

### Fees and Debts

| Record | What it holds |
| --- | --- |
| Fee Schedule Item | What's charged, per what, how much is free, and from when |
| Fee | One charge: the estimate, the amount, any deposit, its status, and why it was dropped |
| Debt | What someone owes and why, the months it covers, the notices, the balance, and any referral for collection |
| Account Entry | A payment, refund, offset, interest or write-off, on a fee or a debt |
| Repayment Plan | Equal payments, or an amount held back from benefits |
| Waiver Request | A request to waive a fee or a debt, the decision and the reason |

*Changed December 30, 2026:* the feature also gets a [Payment](time-and-travel.md#what-changes-in-fees-and-debts), so one payment can cover several debts. A debt says who it's owed to, and fees and debts have an order to be paid in. Several people owing one debt comes before Public Benefits. The [columns](fees-and-debts-columns.md) are approved too, and rename Account Entry to Balance Entry and Payment to Payment Received.

**It records money. It doesn't take it.** A payment service takes the card, and the feature keeps its reference. Alabama's requirements for its food assistance system ask for all of this: causes, balances, plans, late notices, referral to the Treasury and write-offs. They also ask for what the agency owes the household, which an account entry can hold.

Regulatory, Financial, Oversight and Workforce designs already plan to use this feature.

## Public Records Requests

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Public Records Request | The request, who asked, the track, the due date and the status |
| 1 | Request Track | A kind of request and its days: working or calendar, and what starts the clock |
| 1 | Request Pause | Why the clock stopped, when, and when it started again |
| 1 | Request Message | What was sent to the requester, the reply, and any new date. *Added December 30, 2026.* |
| 1 | Responsive Record | One record found, where it came from, and what was decided |
| 1 | Withholding | One thing held back, the exemption, and the harm or reason |
| 1 | Exemption | The list of exemptions, for each law |
| 1 | Consultation or Notice | Another agency or a business asked for its view, and the answer |
| 1 | Release | One part of the answer: what was sent, when, and whether it was collected |
| 2 | Appeal Point | Each thing the requester challenges, and the decision on it |
| 2 | Exclusion | A federal exclusion, seen only by the people who decide it |
| 2 | Annual Report, Program Improvement | The yearly numbers, and each change that follows *Changed December 30, 2026:* both dropped, for Core's [Required Report](table-review.md#two-tables-for-core) and Corrective Action. |

**Reused, not rebuilt:** the records search, public release and retention from [Records Management](../../features/records-management/DESIGN.md), plus the fee, the contact and the Decision Appeal.

**It marks what to withhold, and doesn't black it out.** Redacting a file needs a specialized tool. The module keeps the list of what was withheld and the finished copy.

### What the requester sees

**Added and approved December 30, 2026.** The [portals proposal](portals.md#what-order) starts with Public Records, and this design never said what the person asking would see. Most of it applies without a website too, because the same facts go out by email, by mail and over the phone.

**What the rules ask for:**

| Topic | Rule |
| --- | --- |
| A number | Federal agencies [give one](https://www.law.cornell.edu/uscode/text/5/552) to every request that will take over ten days. The Justice Department also [repeats what was asked for](https://www.law.cornell.edu/cfr/text/28/16.6), so people can tell their requests apart. |
| Status | Federal agencies offer it by phone or online, with the date the request arrived and an estimated finish date |
| The estimate | California gives [an estimated date](https://california.public.law/codes/government_code_section_7922.535) for the records. Washington's has to be reasonable, and [its guidance](https://app.leg.wa.gov/WAC/default.aspx?cite=44-14-04003) says not to send everyone the same one. |
| A refusal | It says why, and how to challenge it |

**The estimate is where agencies fall short.** The federal records ombudsman [checked 21 agency websites](https://www.archives.gov/files/ogis/documents/2026-website-assessment-report.pdf) in March 2026. Only nine clearly explained how to get both a status and an estimated date. Another eight sent people to portals the reviewers couldn't fully open, so the real number may be better.

#### One status, in two wordings

Staff and requesters share one status. The website and the letters hold the public words, so they can be translated without touching the module.

| Staff see | The requester reads | What they can do |
| --- | --- | --- |
| Received | We have your request. | Add details, or withdraw it |
| Waiting for Answer | We need your answer by this date. | Answer the question |
| Waiting for Payment | We need a payment, or your OK on the cost, by this date. | Agree, pay, ask for a waiver, or ask for less |
| Searching | We're looking for the records. | |
| Reviewing | We're checking what we can release. | |
| Answered | Here's our answer. | Collect the records, or challenge it by this date |
| Under Appeal | Someone else is looking at our answer. | |
| Closed | This request is closed, and here's why. | Ask us to reopen it |

**Every status also shows** the number, what they asked for, the date it arrived, the legal due date, the estimated finish date, and who to ask. Records that are ready appear as a list of their own, because one part can be ready while the search goes on.

**The legal due date and the estimate are different dates.** The estimate is a person's judgment. The module can suggest one from how long recent requests on the same track took. When it moves, staff give a reason and the requester is told.

#### One more table: Request Message

The design had nowhere to keep what was said to the requester. The library does: its Message, and the offer and new date on its Extension. One table here can do both jobs.

| It holds | Details |
| --- | --- |
| What it is | Acknowledgment, question, cost estimate, new date, records ready, answer, or something the requester sent |
| The words | Exactly as sent, with the date and how it went out |
| A reply | When it's due, what the requester said, and when |
| A new date | The new estimate and the reason for it |

- **A question can open a pause.** The pause keeps the dates that count, and the message keeps the words. Washington's law asks for a new estimate instead, so not every question opens one.
- **The requester reads the messages as a history.** Staff notes stay on the timeline, which the website never shows.
- **It isn't Public Contact.** That feature logs calls and visits on any subject, and it comes later in the build order.

The request itself gains an estimated finish date, a short public description, and how the person wants to be reached.

#### Following a request without an account

**This would clash with a rule for portals.** Nobody can read Dataverse without signing in, so a page can't look up a number and show the status.

**So the answer goes by email.** Someone types their number and email address. If both match a request, the status goes to the address already on file. The page says the same thing either way, so nobody can use it to find out who asked for what. People without email can call.

People who sign in see all their requests in one place. An account is never required to ask.

#### What never shows

1. **An exclusion.** Federal law lets an agency treat a few law enforcement records as if they don't exist. Nothing the requester sees can hint at one: not a status, a delay or a count. So the website never shows how many records were found. The answer still says how much was withheld under an exemption, as federal law asks. The Justice Department tells offices that hold criminal law enforcement records to put [the same notice](https://www.justice.gov/oip/blog/foia-guidance-6) in every answer.
2. **Staff notes,** including the harm a specialist expects from a release. The requester sees the exemption and the reason written for them.
3. **What another agency or a business said** when asked for its view.
4. **Anyone else's request.** San Mateo County's transit district [shows requests to everyone](https://samtrans.nextrequest.com/faqs) and warns people to leave out birth dates. I'd keep each request private, and publish a list instead.

**The list is a published copy,** approved like any other public release. The federal ombudsman suggests 13 facts for each request, and one is the requester's name, except when people ask for their own records. Leave names out unless the agency decides otherwise.

**Don't collect identity documents through the website.** In 2024, a researcher found [flaws in GovQA](https://www.nextgov.com/cybersecurity/2024/03/flaws-public-records-management-tool-could-let-hackers-nab-sensitive-data-linked-requests/394755/), a widely used request tool, that could have exposed files people uploaded to prove who they were. Its owner said nobody broke in. Staff can check identity another way, then record only that they did.

## Public Benefits

**The decision to decide each issue separately holds up.** For a veteran, an issue is a condition. For a family, it's a program: one application can ask for food and cash assistance, each with its own deadline and answer.

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Benefit Filing | An application, claim, renewal, reported change or statement that someone plans to file |
| 1 | Benefit Issue | One program or condition to decide, its due date and its status |
| 1 | Household Member | Who lives together, how they're related, and who counts for each program |
| 1 | Financial Item | One income, expense or asset: whose, how much and how often |
| 1 | Verification Item | One fact to prove, the source, the due date, and whether it matched |
| 1 | Evidence Item | A document, who sent it and what it supports *Changed December 30, 2026:* named [Benefit Evidence](table-review.md#names-used-twice). |
| 1 | Interview | When it was set, how, and whether the person came *Changed December 30, 2026:* named Benefit Interview. |
| 1 | Eligibility Rule | One test for a program, its limit, and its dates |
| 1 | Eligibility Result | How one issue did on one test, and who confirmed it |
| 1 | Benefit Decision | The decision, the reasons and the notice |
| 1 | Award | The amount, the period, and when to renew *Changed December 30, 2026:* named Benefit Award. |
| 1 | Proposed Change | A plan to reduce or stop a benefit, the notice, and the date it takes effect |
| 1 | Representative | Who can act for the person, from when to when *Changed December 31, 2026:* named Benefit Representative. |
| 1 | Benefit Type, Counted Member | *Added December 31, 2026,* with the [columns](public-services-columns.md): each kind of help and its deadlines, and who counts for it |
| 2 | Exam Request | A medical exam and its report |
| 2 | Survivor Claim | A survivor taking over a pending claim *Changed December 30, 2026:* named Substitute Claimant. |
| 2 | Payment Manager | Someone who manages the money for the person |
| 2 | Decision Review | A second look by the same agency *Changed December 30, 2026:* dropped, for Core's [Decision Appeal](table-review.md#tables-a-shared-one-already-covers), with a column for the conference. |
| 2 | Disqualification | Who can't take part, why, and until when |
| 2 | Benefit Payment | Each payment's date and reference *Changed December 30, 2026:* Core's [Disbursement](money-in-and-out.md#core-money-going-out) replaces it. |

*Changed December 30, 2026:* a disaster program adds [Loss Item and Other Help](money-in-and-out.md#helping-people-two-more-tables-in-public-benefits).

**It isn't a rules engine.** It records each test, the numbers used and the result, and a person confirms it. Alabama's system works out food assistance amounts, issues them to benefit cards and matches data with other agencies. This module shouldn't try to replace that. It suits **smaller programs**: rent, energy or emergency help, property tax relief, or a state's own payments.

**Fair hearings go to Appeals.** Alabama lists about 150 requirements for hearings, orders and petitions. Appeals and the Adjudication foundation are the place for them.

**Programs and Services:** its eligibility rules and results give ideas for two tables here. Its participation and activity tables fit [Service coordination](../domain-list.md) better, so keep them until that domain is designed.

## Civil Rights

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Civil Rights Case | A complaint, review or investigation, its status and its dates |
| 1 | Case Party | Each complainant, organization, representative and witness |
| 1 | Allegation | The law, the basis, what happened, whether it's on time, and the result |
| 1 | Mediation | The offer, the mediator and the outcome, closed to investigators *Changed December 30, 2026:* named [Civil Rights Mediation](table-review.md#names-used-twice). |
| 1 | Data Request | What was asked for, when it's due, and what's missing |
| 1 | Evidence Item | An interview, visit or document, and what it supports *Changed December 30, 2026:* named Civil Rights Evidence. |
| 1 | Statement of the Case | The facts and conclusions, and the legal review. *Changed December 29, 2026:* the review is a [Review Request](correspondence-and-legal-matters.md#core-one-table-for-asking-another-office) in Core. |
| 1 | Agreement Term | One thing the organization will do, by when, and the proof |
| 1 | Monitoring Report | Each report it sends, and whether it's enough *Changed December 30, 2026:* named Agreement Report. |
| 1 | Civil Rights Rule | *Added December 31, 2026,* with the [columns](public-services-columns.md): each law's deadlines |
| 2 | Review Priority, Review Finding, Finding Comment | The year's reviews, each requirement checked, and each comment on the draft |
| 2 | Enforcement Action | The warning, any funds held back, the hearing or referral |
| 2 | Program Decision | The decision on a complaint about the agency's own program |
| 2 | Other Agency Filing | The same complaint at another agency: its number, who investigates, and notices sent |

**The agreement itself fits Core's Agreement table,** because it's between the agency and another organization. Only the terms need a table. EEO's settlement is with an employee, so it stays where it is. That settles the "[agreement to keep](../patterns.md#candidate-patterns)" question: there's no shared one.

**A review checks Core's Compliance Requirements,** so the review guide is data.

**Human rights commissions are the open question.** New Jersey's Division on Civil Rights published its [business rules](https://www.nj.gov/treasury/purchase/noa/attachments/a2251-g.pdf) for a case system. It's an old document, but it shows how a state commission differs:

| New Jersey needs | Does the design have it? |
| --- | --- |
| Several complainants and respondents in one case | Yes, with Case Party |
| Filing with a federal agency too | Yes, in round 2 |
| The respondent's answer, admitting or denying each claim | No |
| A fact-finding conference, and subpoenas | No |
| A settlement within 45 days of finding probable cause, between the two sides | Partly. A mediation comes earlier. |
| Motions, and a hearing before a judge | Through Appeals |
| The complainant taking the case to a hearing after 180 days | No |

## Contact Center

It rebuilds on Public Contact and keeps what only a contact center does.

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Callback | The promise, the attempts and the result |
| 1 | Service Complaint | A complaint about the service, who answers it and the cause |
| 1 | Identity Check | How the caller was checked, and the result |
| 2 | Language Service | The languages a program offers, and why |
| 2 | Survey Response | What people said |
| 2 | Article Flag | A wrong or missing answer, and what was done |
| 2 | Service Improvement | A cause of repeated contacts, its owner and a date *Changed December 30, 2026:* dropped, for Core's [Corrective Action](table-review.md#tables-a-shared-one-already-covers). |

Dataverse's queues, Knowledge Management and Shift Scheduling cover the rest. **Routing and phones stay with a product made for them.** The module records only the results.

## Rules to build in

1. **Hide a complainant's name.** A lookup shows it even to people who can't open the record, so cases are named by number.
2. **Keep mediation apart from the investigation.** Investigators can't open it.
3. **Check who's calling before showing a case.**
4. **Send the notice before the change.** A benefit doesn't drop until the notice period ends.
5. **Say when a search found nothing.** It's still an answer, with where people looked.
6. **Count the reports from the records.**
7. **Keep deadlines, fees, exemptions and laws as data,** each with its dates.

## Library changes

**The Public records changes are written.** *December 30, 2026:* the library's copy has all six, and is published. It also gained the date an answer is due, the date records are collected, and a page for checking a request without an account. Publishing a list of requests is still on its backlog.

**The shared appeal and the fees and debts changes are written too,** *December 30, 2026,* and are published. Eight domains now keep one Decision appeal: Civil rights, EEO, Public records, Hiring, Performance, Positions, Separations and Misconduct. Fees and debts stay two patterns, because a debt has rights and deadlines a fee doesn't. They share the balance entry and the waiver request, and debts have a repayment plan. A second change, written the same day and published, adds the payment received and the fee schedule item.

**The changes to Benefit claims, Civil rights and Contact center are written too,** *December 31, 2026,* and are published. The [columns page](public-services-columns.md#library-changes) has the list.

**Benefit claims needed the most.** Add the household member, the income, expense or asset, the verification item, the interview and the disqualification, and a state example such as food assistance. The backlog already asks for applications as well as claims.

**Eight times, the domain needs a record it doesn't have:**

| Domain | Add | Why |
| --- | --- | --- |
| Benefit claims | A proposed change | The agency proposes it, says why and allows time to answer (`req.continue`). |
| Public records | A pause | The clock can stop more than once, and the request has one count of paused days. |
| Public records | An appeal point | The officer decides each point appealed, and the appeal has one decision (`req.appeal`). |
| Civil rights | An agreement term | The agreement lists each step and its date (`req.agreement`). |
| Civil rights | A review requirement | The guide lists each one, its standard and its evidence (`req.review`). |
| Civil rights | A comment on a finding | The investigator answers each one (`req.reviewcomment`). |
| Contact center | An article flag | The agent sees when the article changes (`req.flag`). |
| Contact center | A cause to fix | Each one gets an owner and a date (`req.causes`). |

**Other changes:**

| Domain | Change | Why |
| --- | --- | --- |
| Civil rights | Let a case have several parties | A case has one field for each side. |
| Public records | Use the records search for the locations, terms and result, and drop them from the task | Two records hold the same facts. |
| Public records | Add the exemption list and release in parts | States have their own exemptions, and Washington ends a request when a part isn't collected. |
| Public records | Put the estimated finish date on the request, and say how someone without an account follows one | The date is only on a contact and an extension. The library says nobody needs an account to ask, and not how they check. |
| Public records | Remove a sentence that appears three times | "How it varies" repeats its last sentence on the public site. |
| Every domain with an appeal | *Written:* share one appeal record | Workforce, Regulatory and Public services need the same facts. |
| Fees and debts patterns | *Written:* share entries, a repayment plan and a waiver request, and keep the two patterns | Overpayments and records fees use the same ones. |

## Decisions

Every decision is approved except 12, which is undecided. The columns still go to the maintainer for review before anything is built.

1. **Put one Decision Appeal in Core,** in place of the Workforce Appeal. *Approved.* It changes an approved design. Misconduct's built appeal table moves to Core instead of the Workforce foundation.
2. **Use Core's Quality Review only for samples of finished work.** *Approved.*
3. **Build Public Contact with three tables,** two of them moved from Contact Center. *Approved.*
4. **Build Fees and Debts with six tables,** which record money and don't take payments. *Approved.*
5. **Give the area no foundation.** *Approved.*
6. **Aim Public Benefits at smaller programs,** and don't try to replace a state's food assistance or Medicaid system. *Approved.*
7. **Record eligibility tests and let a person confirm them,** without a rules engine. *Approved.*
8. **Keep Programs and Services' participation tables** until Service coordination is designed. *Approved.* It's designed now, and they become part of the [Human Services foundation](human-services.md#the-human-services-foundation). The rest is replaced, as already decided.
9. **Use Core's Agreement for a civil rights agreement,** with its terms in the module. *Approved.*
10. **Keep call routing and phones out of Contact Center.** *Approved.*
11. **Build Public Records first,** with Fees and Debts, then Public Contact and Contact Center, then Public Benefits, then Civil Rights. *Approved.*
12. **Decide whether Civil Rights should also serve a state human rights commission.** *Decided January 2, 2027: no.* Commissions joined the [domain list](../domain-list.md) as a domain of their own. Most of that work is about private employers and landlords. The library left it out on purpose. It would need the respondent's answer, conferences and a different kind of settlement.
13. **Use one request status with eight values,** and keep the public wording in the website and the letters. *Approved.*
14. **Add a Request Message table to Public Records' first round,** which then has nine tables. *Approved.*
15. **Show an estimated finish date apart from the legal due date,** and tell the requester why when it moves. *Approved.*
16. **Email the status to the address on file** when someone has no account. *Approved.*
17. **Keep each request private, and publish a list without names** unless the agency decides otherwise. *Approved.*
18. **Never show an exclusion or a count of records found, and never collect identity documents on the website.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.**
- **How to send large files to someone with no account.** Email won't carry them, and a link anyone can open isn't safe enough for some records.
- **What the requester sees hasn't been shown to anyone who makes requests.** The status words are mine.
- **Public Records hasn't been tested against a state procurement.** I found one from Chula Vista, California, but couldn't read its requirements. The library tested its version against others.
- **Alabama's [requirements](https://dhr.alabama.gov/wp-content/uploads/2022/04/Appendix-F-Functional-Requirements.pdf) weren't scored line by line.** I read the parts on eligibility, overpayments and hearings, and only some of case management. I didn't read those on employment and training or case sampling.
- **New Jersey's rules have no date,** and mention the year 2000 problem. Its current process may differ.
- **The six-month Medicaid renewal comes from the counties' association.** The federal site refused the download.
- **Privacy rules for benefit data weren't studied.** Tax, health and immigration data each have their own.
