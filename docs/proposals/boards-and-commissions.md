# Design: Boards, commissions and public meetings

[Backlog](../backlog.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Nothing here is built. The domain is new to the library, and the apps have the Member Organizations module. This page covers what the rules say, what agencies ask for, what the library should cover and what each side should become.

It covers city councils, licensing boards, advisory committees, planning commissions and every other group that a law or an official sets up to decide or advise.

*Added January 1, 2027:* the [columns for Boards and Commissions](boards-and-commissions-columns.md) are written and wait for review.

## In short

- **The work has two halves:** keeping every seat filled with someone qualified, and running meetings that hold up in court.
- **The module today is built for clubs.** It has dues, sponsors and membership applications. It has no seats, meetings, agendas or attendance.
- **Votes stay in the module, and results go in Core.** A domain module asks a board for a decision through Core's Formal Decision, and reads the answer there. That settles the question left open in [Shared patterns](patterns-and-build-order.md#decisions-by-a-group).
- **Core needs one new table:** Public Body, a list of the boards themselves.
- **Meeting rules have to be data.** Texas changed its notice period in 2025, and federal advisory committees used to need 15 days instead of 7.

## What the rules say

| Topic | Federal | States |
| --- | --- | --- |
| Notice of a meeting | An advisory committee gives [7 calendar days](https://www.law.cornell.edu/cfr/text/41/102-3.150) in the Federal Register. A federal board or commission gives [one week](https://www.law.cornell.edu/uscode/text/5/552b). | [Three business days](https://capitol.texas.gov/tlodocs/89R/billtext/html/HB01522F.HTM) in Texas, up from 72 hours. [24 hours](https://app.leg.wa.gov/RCW/default.aspx?cite=42.30&full=true) in Washington for a special meeting. |
| Minutes | The chair certifies an advisory committee's within [90 days](https://www.law.cornell.edu/cfr/text/41/102-3.165) | Open to the public within [three working days](https://www.azleg.gov/ars/38/00431-01.htm) in Arizona |
| Votes | A board's vote to close a meeting is published within a day, with [each member's vote](https://www.law.cornell.edu/uscode/text/5/552b) | Arizona's minutes name who made each motion and how each member voted. Washington bans secret ballots. In [Florida](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0286/0286.html), a member who's present has to vote unless they have a conflict. |
| Closed sessions | An advisory committee needs [written reasons](https://www.law.cornell.edu/uscode/text/5/1009), and a report each year | Illinois [records them](https://illinoisattorneygeneral.gov/Page-Attachments/FOIAOMA-Training-Registration/5ILCS120s206.pdf), and reviews the minutes every six months to see what can be released. [Texas](https://www.texasattorneygeneral.gov/openmeetings_hb.pdf) needs a certified agenda or a recording, kept for two years. |
| Training | The agency's officer makes sure members [get it](https://www.law.cornell.edu/cfr/text/41/102-3.120) | Within 90 days of taking office in Texas and Washington, and at least every four years after that in Washington |
| When a board ends | An advisory committee ends after [two years](https://www.law.cornell.edu/uscode/text/5/1013) unless it's renewed | Often a date in the law that created it |

**What this means:** each kind of board needs its own set of rules, with the days, how they're counted, and the dates the rules are in force. The [Holiday table](patterns-and-build-order.md#deadlines-and-the-days-they-count) approved for Core is needed here too.

## What goes wrong

**Seats sit empty.** [Illinois' Auditor General](https://auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Performance-Audits/2024_Releases/24-Boards-Commissions-Mgmt-Audit-Vol-I-Digest.pdf) reported on 339 boards in 2024, using figures from 2022:

- 64 percent had at least one vacancy, and 27 percent had someone serving past the end of their term.
- 101 of the 390 boards reviewed were inactive. For 50 of them, one reason was too few members to do business.
- 57 of the 202 boards that had to hold a set number of meetings didn't.
- The appointments office said each board's law is different, so staff have to study every one before they can find a candidate.

**Nobody knows which boards are alive.** [Louisiana's Legislative Auditor](https://lla.la.gov/publicreports.nsf/0/7fe2e9ccf28218c386258d1600677fa4/$file/summary00008cf2.pdf) counted 489 in 2025. Of those, 37 called themselves active but had reported no meeting notices or minutes since 2021.

**Meetings break the rules.** An [audit of Arizona's chiropractic board](https://www.azauditor.gov/sites/default/files/2024-12/24-115_Report_0.pdf) in 2024 found:

- Closed sessions with the wrong reason, or none on the agenda.
- Minutes posted late, or not at all.
- Recordings altered before they were posted, with no notice that anything had been removed.
- Three of five members with no conflict of interest form.

## What agencies ask for

| Agency | Boards and seats | Meetings |
| --- | --- | --- |
| [Ogden, Utah, 2026](https://www.ogdencity.gov/DocumentCenter/View/36987/Boards-and-Commissions-Software-Platform-RFP_FINAL-02-11-2026) | Applications, appointments, seats and terms, for more than 15 boards | Meetings and documents |
| [Healdsburg, California, 2024](https://healdsburg.gov/DocumentCenter/View/18349/RFP-12-024_Agenda-Management-Software?bidId=) | Applications made for each board, vacancies, seated members | Agendas, live recording of motions and votes, minutes, speakers who sign up ahead |
| [Worcester, Massachusetts, 2021](https://www.worcesterma.gov/sites/default/files/bids/7676-W2-RFP-Software-Agenda-Management-City-Clerk.pdf) | Reports on who serves, including demographics and district | One number that follows a matter from petition to committee to ordinance, and a list of what each committee still has pending |
| [Santa Fe County, New Mexico, 2026](https://www.santafecountynm.gov/documents/solicitations/2026-0391-CMO_RFP_Agenda_and_Meeting_Software.pdf) | No | Approval of agenda items, voting, minutes, video, a public site, a full history of changes |
| [Capitola, California, 2026](https://cityofcapitola.gov/DocumentCenter/View/3161/RFP---Agenda-Management-System-7-20-26?bidId=) | No | Staff reports in sections, approval routes, minutes that start from the agenda |
| [Rochester, New York, 2024](https://cityofrochester.gov/sites/default/files/2024-11/Legislation%20and%20Agenda%20Management%20RFP.pdf) | No | Legislation from first draft through committee to a numbered ordinance |

**What stands out:**

- **A matter outlives a meeting.** It goes to a committee, comes back, waits, and then goes to a vote. An agenda item is only one stop.
- **Minutes should start from the agenda,** with the expected motions already filled in.
- **Many want video and a public website.** This project has neither.

## What the library should cover

**People:** the clerk or board liaison, the chair, the member, the applicant, the appointing official, the staff member who brings a matter, the board's attorney and the public.

| Process | Steps |
| --- | --- |
| Set up a board | Record the law behind it, its seats and its rules; renew it or close it |
| Fill a seat | Announce the vacancy, take applications, check qualifications and conflicts, appoint, confirm, swear in |
| Keep the seats filled | Watch terms, attendance, training and disclosures; plan for the next vacancy; follow someone who stays past their term |
| Prepare a meeting | Take matters in, review the staff report, build the agenda, post the notice on time |
| Hold the meeting | Take attendance, check the quorum, hear the public, note who steps aside, move and vote, close a session properly |
| Record it | Draft the minutes, approve or certify them, post them, and mark any correction |
| Follow through | Send the result back to whoever asked, number what was adopted, deliver required reports |

**It leads to** Rulemaking, Licensing, Permits, Budget and Records management, which all wait on boards or keep their records. Ethics collects members' disclosures, and Personnel vetting may check candidates.

**It leaves out** elections, how a legislature passes laws, and panels that decide one case, which Appeals covers.

## The module today

Member Organizations has 13 tables and no security roles.

| Table | What happens to it |
| --- | --- |
| Organization | **Moves to Core** as Public Body, without its typed counts or its four officer lookups |
| Organization Type | Becomes Meeting Rules |
| Organization Term | **Removed.** It gives the whole board one term, but members' terms are usually staggered. |
| Member | Becomes Board Member, tied to a seat |
| Member Type | Replaced by Board Seat |
| Member Role, Role | Become one table, Board Officer |
| Member Application | Becomes Board Application, split so one person can apply to several boards |
| Member Fee | **Removed.** Public boards don't charge dues. |
| Motion | Kept, and holds its own result |
| Vote | **Merged into Motion.** Its counts are typed today, and could disagree with the members' votes. |
| Vote Response | Becomes Member Vote |
| Resolution | Becomes Adopted Measure, which also covers ordinances |

**Two choices don't suit a public board.** Vote Method offers a secret ballot and a proxy vote. Washington bans the first. I didn't check the rules on proxies, but the module shouldn't offer them by default.

Process Automation also has Meeting Agenda and Meeting Agenda Item tables. Each holds only a name, so they can go.

## Core: one new table and a wider one

**The question from the patterns page:** other modules need a board's decision, and can't point to anything in this module. So what moves down?

| Option | For | Against |
| --- | --- | --- |
| Everything becomes a Shared feature | Any module can link to a meeting or a vote | Every module that needs one decision has to install 16 more tables |
| Only the board's name, as text, as now | Nothing to build | Nobody can list what's waiting for a board, and results get typed twice |
| **The board and the decision go in Core, and the votes stay here** | Works with or without the Boards module | One new table in Core, and a change to one that five modules use |

**The third is approved.**

**Public Body** holds the name, the kind (decides, advises or both), the law behind it, the parent board, the organization unit that supports it, the dates it began and ends, and its status. Core's Organization Unit doesn't fit, because it's the agency's own structure, with a manager and a unit code.

**Formal Decision** already holds the decision, its date, the reason, a status and the body's name as text. It would gain:

- A lookup to Public Body, in place of the text.
- Who asked, the date it's needed by, and the staff recommendation.
- The result in a few words, such as "passed 5 to 1, one recused", and any conditions.

**How it works, with a license as the example:**

1. Licensing creates a Formal Decision for the board, with a lookup to its own case.
2. The clerk sees it on the list of matters waiting for that board, and puts it on an agenda.
3. The board votes. A flow writes the result and the date to the Formal Decision.
4. Licensing watches for the result and carries it out.

An agency without the Boards module fills in the result by hand. Either way, Licensing never sees the meeting.

**Formal Decision is also the matter that outlives the meeting.** It can sit on several agendas, one for each stop. A matter with no meeting ahead of it is pending.

**A sensitive matter is named by its number,** and its link to the case is hidden, as [EEO does](../../workforce/eeo/DESIGN.md#hidden-links-to-cases). Most decisions are public, so I'd let staff read them and hold back only the sensitive ones. That's the access choice this table needs before it's built.

## The module: Boards and Commissions

It would replace Member Organizations, stay in `administrative/`, and need Core, Records Management and Process Automation.

### First round: boards, seats and members

| Record | What it holds |
| --- | --- |
| Meeting Rules | Reference data for a kind of board: days of notice and how they're counted, when minutes are due, what counts as a quorum, whether members may abstain, and how a closed session is recorded |
| Board Seat | One seat: who appoints, whether anyone confirms, the qualifications, the length of a term, whether it votes, and when it became vacant |
| Board Member | One person's time in one seat: when they were appointed, confirmed and sworn in, when the term ends, when they left and why. It shows when someone is serving past their term. |
| Board Officer | Who was chair, vice chair or secretary, and when |
| Board Application | One person's application: their background, and where they live if a seat depends on it |
| Application Choice | One board they'd serve on, how it was reviewed and the answer |
| Member Requirement | One thing a member has to do, such as the oath, a disclosure or training: when it's due, when it was done and when it's due again |

**This round answers most of what the Illinois audit found.** It shows every vacancy and how long it's lasted, terms that end in the next six months, and boards without enough members for a quorum.

### Second round: meetings and votes

| Record | What it holds |
| --- | --- |
| Board Meeting | One meeting: when, where, how to join, regular, special or emergency, its status, and when the minutes were drafted, approved and certified |
| Agenda Item | One item on one agenda: its order, its section, the matter it's about, and what happened to it |
| Meeting Attendance | One member at one meeting: present, absent or remote, with the times they came and left |
| Motion | One motion on an item: its words, who made it, who seconded it, the votes it needs, and the result *Changed December 30, 2026:* named **Board Motion**, because the Adjudication foundation has a Motion. |
| Member Vote | How one member voted, or that they stepped aside |
| Closed Session | One closed part of a meeting: the legal reason for each item, the times, who was there, and when its record was last reviewed |
| Public Speaker | One person's comment, spoken or written: the item, their name as given, and how they took part *Changed December 30, 2026:* replaced by the Public Comment in [Notice and Comment](places-and-public-comment.md#public-notice-and-comments-a-shared-feature), with a lookup to the agenda item. Meeting notices use that feature's Notice Delivery. |

### Third round

| Record | What it holds |
| --- | --- |
| Adopted Measure | One ordinance or resolution: its number, its text, when it takes effect, and what it changes or repeals |
| Required Report | One report a board owes, to whom, by when, and when it was delivered *Changed December 30, 2026:* it goes to [Core](table-review.md#two-tables-for-core), for every module that owes a report. |

**That's 16 tables, and one in Core.**

**Reused, not rebuilt:**

- **Posting:** Records Management's Public Release already keeps the approver, the time, the address and what each edition corrects. An altered recording would show as one.
- **Review of a staff report:** [tasks from a standard list](patterns-and-build-order.md#checklists), one for each reviewer.
- **Stepping aside:** Core's Conflict Declaration for one item, and Core's Recusal for a standing one.
- **Training and disclosures:** Learning and Ethics if they're installed. The requirement here holds only the dates.

## Rules to build in

1. **Work out the latest time to post a notice,** and warn the clerk before it passes. Don't let a late one look on time.
2. **Count the quorum from who's in the room,** at each vote and not only at the start.
3. **Let the clerk record a whole vote at once, then change the exceptions.** Nothing is filled in until the clerk confirms it, and only for members who are present. Count the result from the members' votes.
4. **Don't close a session without a legal reason for each item.** The reason has to be on the posted agenda first, unless the rules allow otherwise.
5. **Keep closed sessions in a role of their own.** A person who can edit the agenda shouldn't see them by default.
6. **Never replace a posted file.** Post a new edition that says what changed.
7. **Show a board with no meeting for a year,** and ask whether it should be closed.

## What the module wouldn't do

- **Stream or edit video.** It keeps a link.
- **Write long documents.** Staff reports stay in Word, linked to the item. Building one packet from many files needs a tool or a flow that nobody has tried here.
- **Be the public website.** Residents need to see agendas and apply for seats. That's a job for a [portal](../backlog.md#portals).
- **Keep demographics on the application.** Worcester reports on them. If an agency needs that, the answers should be voluntary and kept apart, as Hiring's survey will be.
- **Pay members.** Stipends and travel go through payroll and expenses.

## What it does to the patterns and the build order

- **Decision by a group is settled.** The board and the result are in Core, and the votes are here.
- **Smaller groups don't need this.** A hiring panel or a review board that never meets in public keeps its result on its own request.
- **Appeals keeps its own panels,** because a panel decides one case.
- **Build the first two rounds before Licensing,** in [step 6](patterns-and-build-order.md#a-build-order). Licensing works without them, but licensing boards are the best test. Public Body and the wider Formal Decision come with the first round.

## Decisions

Every decision is settled. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put Public Body in Core, and widen Formal Decision** so any module can ask a board for a decision. *Approved.*
2. **Keep meetings, motions and votes in the module.** *Approved.*
3. **Rework Member Organizations as Boards and Commissions,** for public bodies only, and drop dues and terms for the whole board. *Approved.*
4. **Give each seat its own record.** *Approved.*
5. **Let one application name several boards.** *Approved.*
6. **Merge the vote into the motion,** and count the members' votes. *Approved.*
7. **Keep each kind of board's meeting rules as data.** *Approved.*
8. **Use Records Management's Public Release for agendas, minutes and recordings.** *Approved.*
9. **Have the clerk record votes,** instead of giving every member a login. *Approved.* Members are often volunteers from outside the agency. Santa Fe County does ask for members to vote on screen.
10. **Remove Process Automation's two empty meeting tables.** *Approved.*
11. **Build seats first, then meetings,** both before Licensing. *Approved.*
12. **Treat public websites as a separate kind of app.** *Decided.* The maintainer wants to build portals, possibly in a repository of their own. The [backlog](../backlog.md#portals) keeps what each one needs.

## What hasn't been checked

- **Only a few states' laws.** Texas, Washington, Arizona, Florida and Illinois are covered, and only the parts above.
- **California's rules.** Healdsburg has to follow the Brown Act and the Maddy Act, which covers lists of local appointments. The sites with the text refused automated reading.
- **Virtual meetings.** Several states have rules on remote members that could affect the quorum.
- **The five modules that use Formal Decision today.** Each needs a look before its text column goes.
- **Nothing was tried in Dataverse.** The flow that returns a result is the first thing to test.
