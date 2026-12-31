# Research and design: Labor relations and grievances

[Backlog](../backlog.md) · [Full list of domains](../domain-list.md) · [Patterns across domains](../patterns.md) · [Personnel vetting design](personnel-vetting.md) · [Performance design](performance.md) · [Workforce foundation](workforce-foundation.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Decision 7 is still open. Nothing here is built. *Changed December 31, 2026:* the library's domain is [written](https://github.com/enterprise-blueprints/enterprise-blueprints.github.io/blob/main/data/federal-labor.json), and published. The first round's [columns](performance-separations-retirement-labor-columns.md#labor-relations) are approved, and [what the library adds](performance-separations-retirement-labor-columns.md#what-writing-labor-relations-adds) is approved too. The domain is new to both projects, so this page covers what the library should say first, then what a module would hold.

Labor relations is how an agency deals with its employees' unions: agreeing on a contract, living by it, and settling disputes about it. This page also covers grievances from employees with no union. Pay, safety and general grievances have had no home since Dispute Resolution was removed.

## In short

- **The contract sets the rules, so the app can't.** Each contract has its own steps and deadlines. The module holds them as data.
- **The domain is the agency's side.** The boards that decide disputes, such as the Federal Labor Relations Authority (FLRA) or a state board, do the work the Appeals domain describes.
- **One new shared record: the bargaining unit.** The foundation's Position holds it as text today, and at least three other modules need it.
- **A grievance about discipline has to show up in Misconduct** without either module depending on the other. The foundation's Workforce Appeal does that.
- **Whether a federal unit has bargaining rights can change.** Units and contracts need a status with dates.

## What the rules say

| Topic | Federal | States |
| --- | --- | --- |
| Grievances | Every contract must have a [grievance procedure](https://www.flra.gov/resources-training/resources/statute-and-regulations/statute/statute-subchapter-iii-grievances-0) that ends in binding arbitration, which either side can ask for. | [Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=41.80.030) requires the same ending. |
| Choosing a route | A removal can be appealed or grieved, not both. The first one filed on time counts. | Set by state law and the contract |
| After an award | Either side has [30 days](https://www.flra.gov/resources-training/resources/statute-and-regulations/statute/statute-subchapter-iii-grievances-2) to file exceptions with the FLRA. After that, the award is final. | Differs |
| Union's rights | To be [at formal discussions, and at an interview](https://www.flra.gov/resources-training/resources/statute-and-regulations/statute/statute-subchapter-ii-rights-and-3) that could lead to discipline when the employee asks. To get information it needs to bargain. | Differs |
| Approving a contract | The agency head has 30 days. Without an answer, it takes effect. | In Washington, the [governor's office bargains](https://app.leg.wa.gov/RCW/default.aspx?cite=41.80.010), and funding requests are due October 1 before the session. |
| Deadlock | Mediation, then the [Federal Service Impasses Panel](https://www.flra.gov/resources-training/resources/statute-and-regulations/statute/statute-subchapter-ii-rights-and-8) | [Ohio](https://codes.ohio.gov/ohio-revised-code/section-4117.14) uses mediation, then fact-finding that either side can reject. Police and firefighters then go to a binding decision, and most others may strike. |
| Unfair labor practices | A charge must be filed [within 6 months](https://www.flra.gov/resources-training/resources/statute-and-regulations/statute/statute-subchapter-ii-rights-and-7). | [Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=41.80.120) also uses 6 months. |

**Contracts differ even more than laws do.** Two show it:

| | [Oregon's proposed terms, 2025](https://www.oregon.gov/das/HR/Bargaining%20Session%20Updates/A21%20Grievance%20and%20Arb%20Procedure%20TA.pdf) | [Connecticut, 2021 to 2025](https://portal.ct.gov/opm/-/media/opm/olr/contracts/full---ar-contract--july-1-2021-expiring-june-30-2025--clean-v01_24_2023.pdf?rev=93c85d949f594975a7c348ec4b41bf87&hash=181900C80478BF1E2D10E19E63CD04CC) |
| --- | --- | --- |
| Steps before arbitration | Three: the supervisor, the agency head, then the state's labor relations office | Two: the agency head, then the state's labor relations office |
| Where discipline starts | Not checked | At the second step, within 15 days |
| Asking for arbitration | Within 45 calendar days | Within 10 working days |

**Federal bargaining rights are in dispute.** Executive Order 14251 of March 2025 excluded many agencies from the federal labor law. In December 2026, two courts [ruled days apart](https://www.fedsmith.com/2026/12/15/federal-union-contracts-court-decisions/). One found the Defense Department had wrongly ended its contracts. The other lifted three orders that had blocked the exclusions, without deciding whether they're lawful. The library should say this is unsettled and give the date it was checked.

## What the library domain should cover

**People:** the labor relations specialist, the supervisor, the chief negotiator, agency leadership, the employee, the union representative and the arbitrator.

| Process | Steps |
| --- | --- |
| Recognize a bargaining unit | Respond to a petition, record the unit, keep up with who's in it |
| Negotiate an agreement | Prepare, exchange proposals, agree on each article, settle a deadlock, approve and fund it |
| Bargain over a change | Tell the union, answer its request to bargain, reach an agreement, make the change |
| Give the union information | Take the request, decide what can be given, answer |
| Settle a grievance | File it, hear and answer each step, settle it or move it up |
| Arbitrate | Choose an arbitrator, prepare, get the award, challenge it or carry it out |
| Answer an unfair labor practice charge | Take the charge, respond, settle or go to a hearing, carry out the order |
| Manage time for union work | Name the representatives, approve the time, report it |
| Learn from disputes | Report grievances by article, office and result, and use them to prepare the next contract |

**Handoffs with other domains:**

- Misconduct, Performance and Separations lead here when an employee grieves a decision.
- An award that changes a decision leads to Personnel, to correct the action.
- Separations tells the union about a layoff.
- Position management keeps the unit each position belongs to.

**What it leaves out:** the labor board's own work, a union's internal business, and discrimination complaints, which EEO covers.

## The foundation

### Bargaining Unit (new)

It holds the unit's name, its union, the agency it covers, when it was recognized, and a status with dates: Recognized, Excluded or Ended.

It has to sit in the foundation because Position does. Position's Bargaining Unit is text today, so two spellings make two units. Misconduct needs it for the right to a representative, Performance for whether a rating can be grieved, and Separations for the layoff notice.

### Workforce Appeal (already approved)

When a grievance challenges a removal, the module adds a Workforce Appeal with the forum Negotiated Grievance. Misconduct then sees which route was filed first and how it ended, and the steps stay in Labor Relations.

*Changed December 29, 2026:* the record is now the [Decision Appeal](public-services.md#decision-appeal) in Core, and works the same way.

This takes the foundation to 17 tables. [Personnel vetting](personnel-vetting.md) adds one more, for 18. With the appeal in Core, it's 17.

## The module, first round: contracts and grievances

It would be a new module, Labor Relations, in `workforce/`.

| Record | What it holds |
| --- | --- |
| Agreement (Core) | The contract itself. Core's table already has its dates, status, document and parent agreement. It needs one new type, Collective Bargaining Agreement, and a lookup to the unit. |
| Agreement Article | One numbered article, its text and what it covers |
| Grievance Procedure | The steps for one contract, or for employees with no union |
| Procedure Step | Its order, who answers, the days to file and to answer, whether they're calendar or working days, and the kinds of grievance that start there |
| Grievance | Who filed it, for whom, what happened, the remedy asked for, the current step, and the result |
| Grievance Article | One article the grievance says was broken |
| Grievance Step | One step taken: when it was filed, when the answer is due, the meeting, and the answer |
| Arbitration | The arbitrator, the hearing, the award, the date to challenge it, and when it was carried out |
| Labor Representative | A person who speaks for the union or the agency, for which unit, and when |

**The next deadline comes from the contract's step.** When a grievance moves up, a flow reads the step, works out the due date and adds an Action Item. If both sides agree to more time, the step records the new date and who agreed.

**Grievances for a group** list each person, because an award may owe each one a different amount. That's a second-round table, unless the first agency to use it needs it sooner.

## The module, second round: bargaining

| Record | What it holds |
| --- | --- |
| Negotiation | One round of bargaining: the contract, the teams, the ground rules and the dates |
| Bargaining Proposal | One side's wording for one article, and whether it was agreed |
| Impasse Step | Mediation, fact-finding or a binding decision, with who helped, what they recommended and how each side answered |
| Change Notice | A change management plans, when the union was told, whether it asked to bargain, and what was agreed |
| Union Information Request | What was asked for and why, what was given, and why anything was held back |
| Labor Charge | An unfair labor practice charge, by either side, with the board's number, dates and result |
| Official Time | Time approved for union work, by purpose. Hours worked stay in Time, Travel & Expenses. *Changed December 31, 2026:* it's now Union Time Request, and [six more tables](performance-separations-retirement-labor-columns.md#tables-for-the-second-round) join this round. |

## Decisions

Every decision is approved except 7, which is undecided. The columns still go to the maintainer for review before anything is built.

1. **Cover grievances with no union in the same domain.** *Approved.* The steps work the same way, and nothing else covers them.
2. **Put the bargaining unit in the foundation,** and turn Position's text column into a lookup. *Approved.*
3. **Keep each contract's steps and deadlines as data.** *Approved.*
4. **Use Core's Agreement for the contract,** with a new type. *Approved.*
5. **Use Workforce Appeal to show a grievance to other modules.** *Approved.*
6. **Build contracts and grievances before bargaining.** *Approved.* Grievances come in all year. Bargaining comes round every few years.
7. **Decide how to show who can see a grievance.** Employees, the union and management each have private notes. *Undecided.* It depends on whether agencies let unions into the app at all.

## What hasn't been checked

- **No procurement has tested this yet.** The searches found no public request for a labor relations system. The library's [source list](https://github.com/enterprise-blueprints/enterprise-blueprints.github.io/blob/main/docs/rfi-sources.md) has one from the FAA, but its pages are marked For Official Use Only, so it can't be used.
- **California's fact-finding rules** couldn't be read, because the state's site refused the request.
- **The Protect America's Workforce Act,** which would restore federal bargaining rights, [passed the House](https://golden.house.gov/media/press-releases/golden-s-bill-to-restore-federal-workers-collective-bargaining-rights-passes-house-in-bipartisan-231-195-vote) in December 2025, according to its sponsor. Its status in the Senate isn't confirmed.
- **Oregon's page is a marked-up proposal,** not a signed contract. Read the final contract before the library cites it.
