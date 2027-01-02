# Proposal: The remaining domains, and what they share

[Backlog](../backlog.md) · [List of domains](../domain-list.md) · [Patterns across domains](../patterns.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day.** Nothing here is built. Of the 55 domains on the [list](../domain-list.md) to add, 19 are designed. This page sketches the other 36, compares all 76 domains against the records they could share, and says which ones to design next.

**These are sketches, not designs.** Each one rests on one or two rules and on judgment about the rest. A sketch can show that a shared record might be needed. It can't settle its columns.

## In short

- **Six shared records come out of this.** Three are new: hours worked, payments out and service plans. The other three change something already approved: where a regulated site lives, where public comments live, and who a debt is owed to.
- **Fees and Debts needs a small change before it's built,** and it's second in the build order. A court collects money that belongs to a victim, and one payment can cover several debts.
- **Oversight's Time Charge should wait.** Nine domains need to record hours, and one design should serve them all.
- **Design 13 of the 36 next, and check five against one shared record each.** The other 18 can wait until someone is close to building them.
- **Eight other candidates aren't ready or aren't worth it.** Three may already have an answer in Core. A household looked likely to be shared, and turned out not to be.
- **The tables already built have few real duplicates left.** The main one is how approvals are recorded, which is done several ways.

## What they'd share

A shared table has to pass [two tests](patterns-and-build-order.md#how-i-decided): three designed domains need the same fields, and something gains from having the rows together. A sketch can't pass the first test, so these are leads.

| Record | Have or designed | Sketched | Areas | What I'd do |
| --- | --- | --- | --- | --- |
| Hours worked | 4 | 5 | 6 | **Share it.** Design it with Time and attendance. |
| Site | 3 | 8 | 5 | **Probably share it.** The question is which layer. |
| Payments out | 4 | 8 | 5 | **Probably share it.** Design it with the money domains. |
| Public notice and comment | 2 | 4 | 3 | **Share it in the Regulatory foundation.** |
| Service plan | 0 | 7 | 2 | **Share it in a new Human services foundation,** once those domains are designed. |
| Money owed to someone else | 0 | 4 | 2 | **Add it to Fees and Debts,** before that feature is built. |
| Outside money | 2 | 4 | 3 | **Not sure yet.** Core's Funding Source may do. |
| Agreement between organizations | 2 | 5 | 5 | **Not sure yet.** Core's Agreement exists, and needs a look. |
| Project | 2 | 5 | 5 | **Not sure yet.** Core's Organization Initiative may do. |
| Outside party's commitment | 7 | 6 | 6 | **Keep it a rule.** Many domains need the shape, and nobody needs the rows together. |
| Report owed | 3 | 5 | 5 | **Keep it a rule.** An Action Item with a due date does this. |
| Household | 1 | 5 | 4 | **Keep it in each module.** Each program counts a household its own way. |
| Bond or deposit | 2 | 4 | 3 | **Keep it in each module for now.** Look again with Capital projects. |
| Reservation | 1 | 2 | 2 | **Keep it in each module.** Too few domains need it. |

The two number columns count domains.

### Hours worked

**Who needs it:** investigations, audits, legal matters, facilities maintenance, projects and portfolios, time and attendance, grants received, interagency agreements, disaster assistance.

The [Oversight design](oversight.md#the-oversight-foundation) puts a Time Charge in its foundation. The [Legal matters design](correspondence-and-legal-matters.md#time-charged-to-a-case) says to design time once, with Time and attendance. Those two disagree. The module we have, Time, Travel & Expenses, already has a Time Entry, but no other module can point to it from where it sits.

The strongest reason to share comes from grants. Pay charged to a federal award needs records that [cover all of a person's paid work](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-430.xml), not only the hours on the award. After a disaster, [the regular pay of a government's own staff](https://www.govinfo.gov/content/pkg/CFR-2024-title44-vol1/xml/CFR-2024-title44-vol1-sec206-228.xml) can count toward the cost of permanent repairs. Separate time records in each module can't show either one.

### A site

**Who needs it:** licensing, permits, inspections, planning and zoning, environmental review, real property, capital projects, land leases, disaster assistance, housing, 311 requests.

The approved Regulated Site is a place or parcel, kept [apart from Core's Location](regulatory.md#whats-regulated) so that thousands of restaurants don't swamp the agency's own buildings. That reason still holds. What changes is who needs it: six of the sketched domains are outside the Regulatory area.

| Choice | For | Against |
| --- | --- | --- |
| Leave it in the Regulatory foundation | Already approved. A module in another area [may depend on a foundation](../design-conventions.md#foundation-solutions). | A 311 app would install all 17 regulatory tables to get an address |
| Move the site, and who runs it, to Core | Every module can use one list of places | Two more tables in Core |

**I'd lean toward Core,** and settle it when Planning and zoning and Real property are designed. New York's 311 data shows why it needs care. A request can be at an address, an intersection or a point on a map, and not only a parcel.

### Payments out

**Who needs it:** contract administration, grants, legal matters, benefit claims, claims against the government, travel and expenses, interagency agreements, loans, disaster assistance, victim services, jury management, court financials.

Fees and Debts covers money coming in. No shared record covers asking for money to go out. The Financial foundation's [Financial Posting](financial.md#the-financial-foundation) holds amounts that come back from the finance system, for budgets, contracts and awards. Four designs each made their own request: an invoice, a payment request, a benefit payment and a settlement. The common part is small: who's paid, how much, from which fund, what for, when it was sent to the finance system, and its reference when it's paid.

**The gain is one connection to the finance system instead of one for each module.** That also bears on a question still open in the [handoff](../handoff.md): how amounts arrive from a finance system. The approval would stay in each module, because approving a benefit and approving an invoice are different work.

### Public notice and comments

**Who needs it:** boards and public meetings, permits, rulemaking, planning and zoning, environmental review, land leases.

The [Regulatory design](regulatory.md#permits-first) gives Permits a Public Notice and a Permit Comment. Rulemaking, zoning and environmental review need the same two, and all four are in the Regulatory area. So they'd move to its foundation, with a way to group similar comments under one answer. A board's Public Speaker stays where it is, because it belongs to an agenda item. Land leases need the notice only.

### A service plan

**Who needs it:** victim services, community supervision, service coordination, adult protective services, employment services, housing, child welfare.

These follow one path: assess the person, agree on goals, arrange services, refer them to someone, and check progress. The Medicaid and job training rules both ask for a written plan with the services, and the second also asks who provides them and how progress is judged. All but two are in the Human services area, and nothing is designed there yet. That suggests a Human services foundation. The participation tables in Programs and Services, which we [kept for this](public-services.md#decisions), are a start.

**Privacy needs settling first.** An abuse report, a disability and a home address in a shelter can't be open to everyone who works with the person. Core's Privacy Consent says what someone agreed to, but it has no column for who may receive the information.

### Money owed to someone else

**Who needs it:** victim services, community supervision, criminal case processing, court financials.

The approved [Fees and Debts](public-services.md#fees-and-debts) feature assumes the agency is owed the money. In Washington, a court clerk splits each payment on a criminal sentence [in a set order](https://app.leg.wa.gov/RCW/default.aspx?cite=9.94A.760):

1. Restitution to victims who haven't been fully paid.
2. Restitution to an insurer or anyone else who paid the victim.
3. The crime victims' assessment.
4. Costs, fines and everything else.

So the feature needs three things: who a debt is owed to, one payment that covers several debts, and an order to apply it in. Benefits and courts could both use the second. Adding these before the feature is built costs little, and adding them later means changing live balances.

**The library has the same gap.** Its account entry and debt, published today, assume one debt and one creditor.

### Where Core may already have the answer

- **Outside money.** The [Financial design](financial.md#core-three-records) says a federal grant the agency receives is a Funding Source. But the agency also has to track its conditions, its reports and what it passed on. Either Funding Source grows, or Grants received adds an award that points to it.
- **An agreement between organizations.** Core's Agreement has the two sides, the dates, one total and a document. It has no amendments, and no way to say who pays whom.
- **A project.** Core's Organization Initiative has a budget, dates, a manager and a parent. A road project may fit it, with the details in Capital projects.

### What I'd leave alone

- **An outside party's commitment** is a condition on a permit, a grant, a sentence or a loan. It's the most common shape here, with 13 domains. An [earlier decision](../patterns.md#candidate-patterns) was not to share it, and nothing here changes that. I'd write the shape into the design conventions: what's promised, by when, the proof, who checked it, and what happened if it wasn't kept.
- **A household** means different things. A housing voucher list records how many bedrooms a family qualifies for. Food assistance has its own rule for who counts. Sharing one would also show one program what another knows.
- **A reservation** has only three domains. A vehicle, a picnic shelter and a meeting room don't compete with each other. *Changed January 1, 2027:* an event permit and a picnic can want the same park, so places now share Core's [Place Booking](recreation.md#core-one-record-for-who-has-a-place-and-when). Vehicles stay in Fleet.
- **A report the agency owes** needs a due date and an owner, which an Action Item has.

## The 36 sketches

**Next** says what I'd do now:

- **Design** means a full design, because it could change Core, a foundation or a shared feature.
- **Check** means comparing it with one shared record, and no more.
- **Wait** means leaving it until building gets close.

### Regulatory

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Rulemaking and public comment | 2 | Rule Project, Rule Draft, comment, answer, final rule | Washington has to [hold a hearing and take written comments](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.325). Federal agencies [publish a notice, take views and explain the final rule](https://www.law.cornell.edu/uscode/text/5/553). | **Design** |
| Consumer complaints and protection | 2 | Complaint, the business's answer, mediation, referral, refund | The answer to a consumer has to cover [the company's response and any follow-up](https://www.law.cornell.edu/uscode/text/12/5534), for federal financial regulators | Wait |
| Planning and zoning | 2 | Land Use Case, staff report, zone, variance, hearing | In Washington, the public gets [14 to 30 days to comment](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.110), and a project gets [one open hearing and one appeal](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.060) | **Design** |
| Environmental and historic review | 3 | Review, alternative, effect, consulting party, promise to reduce harm | The notice has to [ask for public comment, and most statements have a 150-page limit](https://www.law.cornell.edu/uscode/text/42/4336a). Historic review [invites consulting parties](https://www.law.cornell.edu/cfr/text/36/800.3). | **Check** |

### Administration

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Claims against the government | 3 | Claim, settlement | The [Legal matters design](correspondence-and-legal-matters.md#legal-matters) already has both | Wait |
| Legislative affairs | 3 | Bill, position, fiscal note, testimony, request from a legislator | Washington's agencies estimate [what a bill would cost, by year](https://app.leg.wa.gov/RCW/default.aspx?cite=43.88A.020) | Wait |
| Projects and portfolios | 3 | Project, milestone, change, status report | Federal agencies choose technology projects by [set criteria, and check the results](https://www.law.cornell.edu/uscode/text/40/11312) | Wait |

### Workforce

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Benefits enrollment | 2 | Plan, option, enrollment, life event, dependent | A federal employee can change a health plan in [open season or after a life event](https://www.law.cornell.edu/cfr/text/5/890.301) | Wait |
| Time and attendance | 2 | Schedule, time entry, leave request, pay period, correction | Employers in Washington keep [set facts about each employee and workweek](https://app.leg.wa.gov/WAC/default.aspx?cite=296-128-010) | **Design** |

### Oversight

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Privacy program | 3 | Privacy assessment, notice, breach, people affected | Washington agencies tell people within [30 days of finding a breach](https://app.leg.wa.gov/RCW/default.aspx?cite=42.56.590) | Wait |
| Campaign finance and lobbying disclosure | 3 | Filer, report, contribution, late fee | Federal reports name each donor who gives [more than $200 in a year](https://www.law.cornell.edu/uscode/text/52/30104) | Wait |

### Financial

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Grants received | 2 | Award received, condition, report due, claim for payment | The agency has to [identify every federal award and compare its spending with its budget](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-302.xml), and [pass the award number on](https://www.govinfo.gov/content/pkg/CFR-2025-title2-vol1/xml/CFR-2025-title2-vol1-sec200-332.xml) to anyone it funds | **Design** |
| Travel and expenses | 2 | Trip, expense, receipt, advance, reimbursement | Washington's budget office [sets the allowances](https://app.leg.wa.gov/RCW/default.aspx?cite=43.03.050), so they're data | **Design** |
| Interagency agreements | 2 | Agreement, order, bill, amendment | A federal agency gives back [money the other agency didn't commit in time](https://www.law.cornell.edu/uscode/text/31/1535). Washington's agreements [have to state set terms](https://app.leg.wa.gov/RCW/default.aspx?cite=39.34.030). | **Design** |
| Loans and business incentives | 3 | Application, terms, collateral, disbursement, promise such as jobs | Small Business Administration lenders look at [credit history, cash flow and collateral](https://www.law.cornell.edu/cfr/text/13/120.150) | Wait |

### Property

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Real property and space | 2 | Building, parcel, lease, space request, sale | Before buying land with federal money, an agency has to [appraise it and make a fair offer](https://www.law.cornell.edu/cfr/text/49/24.102). One office [leases for all of Washington's agencies](https://app.leg.wa.gov/RCW/default.aspx?cite=43.82.010). | **Design** |
| Capital projects | 2 | Project, funding, phase, change order, inspection, acceptance | Many Washington counties and cities need [an inventory, a forecast and a six-year plan](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70A.070) that names where the money comes from | **Design** |
| Supplies and stockrooms | 3 | Stock item, bin, receipt, issue, count | None read | Wait |
| Public land and resource leases | 3 | Offering, bid, lease, rent, use report | A federal grazing lease sets [the number of animals and the season, and can be cancelled](https://www.govinfo.gov/content/pkg/CFR-2025-title43-vol2/xml/CFR-2025-title43-vol2-sec4130-3-1.xml). Washington gives [30 days' notice of an auction](https://app.leg.wa.gov/RCW/default.aspx?cite=79.13.120). | **Check** |

### Safety

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Disaster assistance and recovery | 2 | Damage report, application for aid, repair project, cost, closeout | Local governments ask for aid within [30 days, with a worksheet for each project](https://www.law.cornell.edu/cfr/text/44/206.202). Aid to a person depends on [what insurance paid](https://www.law.cornell.edu/cfr/text/44/206.113). | **Design** |
| Victim services and compensation | 2 | Victim, claim, loss, service, notice of a hearing | State programs pay for [medical costs, lost wages and funerals](https://www.law.cornell.edu/uscode/text/34/20102). Federal victims have a [right to notice of court dates](https://www.law.cornell.edu/uscode/text/18/3771). | **Check** |
| Facility security and visitors | 3 | Visit, guard post, assessment, protective measure | The offices in a federal building [decide together on protective measures, and share the cost](https://www.law.cornell.edu/cfr/text/41/102-81.25) | Wait |
| Community supervision (library only) | 3 | Supervision case, condition, contact, violation | Conditions can include [reporting to an officer and allowing visits](https://www.law.cornell.edu/uscode/text/18/3563) | Wait |

### Human services

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Service coordination | 2 | Assessment, service plan, goal, referral, contact | A Medicaid service plan has to follow [an assessment of what the person needs](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol4/xml/CFR-2025-title42-vol4-sec441-301.xml) | **Design** |
| Adult protective services | 2 | Report, screening, investigation, finding, protective plan | States need [at least two response speeds, with 24 hours for immediate danger](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/xml/CFR-2025-title45-vol5-sec1324-402.xml) | **Design** |
| Employment services and vocational rehabilitation | 2 | Assessment, employment plan, service, placement | The plan names [the job goal, the services, who provides them and how progress is judged](https://www.govinfo.gov/content/pkg/CFR-2025-title34-vol2/xml/CFR-2025-title34-vol2-sec361-46.xml) | **Design** |
| Housing and homelessness services | 3 | Assessment, waiting list entry, unit, placement, stay | A voucher waiting list holds [family size, date applied and any preference](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol4/xml/CFR-2025-title24-vol4-sec982-204.xml). Homeless services share [one first assessment](https://www.govinfo.gov/content/pkg/CFR-2024-title24-vol3/xml/CFR-2024-title24-vol3-sec578-7.xml). | **Design** |
| Child welfare (library only) | 3 | Report, investigation, family plan, placement | Washington needs a [permanent plan within 60 days](https://app.leg.wa.gov/RCW/default.aspx?cite=13.34.136) of taking responsibility for a child | Wait |
| Public health investigations (library only) | 3 | Case, exposure, outbreak, lab result | Local health officers [review each reported case and outbreak](https://app.leg.wa.gov/WAC/default.aspx?cite=246-101-505) | Wait |

### Adjudication

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Criminal case processing | 2 | Charge, bail, plea, sentence, on the Adjudication foundation | A judge may need [a report before sentencing](https://app.leg.wa.gov/RCW/default.aspx?cite=9.94A.500) | Wait |
| Jury management | 3 | Juror, summons, excuse, service day | Washington courts [set the length of a jury term, then select and summon a panel](https://app.leg.wa.gov/RCW/default.aspx?cite=2.36.093) | Wait |
| Court financials | 3 | Fine, restitution, payment, money held, payout | A clerk has to split each payment [in a set order, with victims first](https://app.leg.wa.gov/RCW/default.aspx?cite=9.94A.760) | **Check** |
| Prosecution and public defense (library only) | 3 | File, charge decision, evidence shared, assignment | Counties adopt [standards that include caseload limits](https://app.leg.wa.gov/RCW/default.aspx?cite=10.101.030) | Wait |

### Public services

| Domain | Priority | Main records | A rule that shapes it | Next |
| --- | --- | --- | --- | --- |
| Community service requests (311) | 2 | Request, place, job, duplicate, update to the resident | [New York City's requests](https://data.cityofnewyork.us/api/views/erm2-nwe9.json) hold an address, cross streets, a parcel number, map coordinates and a due date | **Check** |
| Recreation programs and reservations | 3 | Class, booking, enrollment, waiting list, fee | Washington's parks agency [collects fees, issues permits and rents out land](https://app.leg.wa.gov/RCW/default.aspx?cite=79A.05.070) | Wait. *Changed January 1, 2027:* moved to priority 2, and [designed](recreation.md). |
| Vital records (library only) | 3 | Record, correction, request for a copy | A [certified copy counts as the original, and an informational one doesn't](https://app.leg.wa.gov/RCW/default.aspx?cite=70.58A.530) | Wait |

**Two of these may not be domains of their own.** Legal Matters already has a claim and a settlement, so Claims against the government could fold into it. Consumer complaints could be a module on the Regulatory foundation, which already has a complaint, with the business's answer added.

## What to design next

The order follows the [build order](patterns-and-build-order.md#a-build-order), so each answer comes before the step that needs it. The first step, the shared layers, doesn't depend on any of this.

| Group | Design | Check | Settles | Needed before |
| --- | --- | --- | --- | --- |
| 1, [done](time-and-travel.md) | Time and attendance, Travel and expenses | Court financials | Hours worked, and money owed to someone else | Step 2, Fees and Debts, for the check. Step 4, the Oversight foundation, for the rest. |
| 2, [done](money-in-and-out.md) | Grants received, Interagency agreements, Disaster assistance | Victim services, for its payments | Payments out, outside money, agreements | Step 5, the Financial foundation |
| 3, [done](places-and-public-comment.md) | Rulemaking, Planning and zoning, Real property, Capital projects | Environmental review, Public land leases, 311 | Sites, public notice and comments, projects | Step 6, the Regulatory foundation |
| 4, [done](human-services.md) | Service coordination, Adult protective services, Employment services, Housing | Victim services again, for its service plan | The service plan, and a Human services foundation | Nothing yet. Step 8, Public Benefits, should know where the household lands. |

**Building doesn't have to wait for all four.** Once Court financials is checked, Fees and Debts and Public Records can go ahead.

## The tables already built

I compared the columns of all 366 tables in Core, the features, the foundations and the modules, two at a time. Most pairs that look alike are already settled by an approved design. Three aren't:

| What | What I found | What I'd do |
| --- | --- | --- |
| Approvals | 51 tables record an approval or a decision on one. 19 have an Approval Status and 24 have a Decision Status, and only one has both. The date is Approval Date in 26 tables and Approved Date in six. | Pick one set of names in the design conventions, and use it as each module is worked on |
| Learning's requirements | A certificate's requirement and a course's requirement have 14 columns each and share 10. The [approved design](personnel-and-learning.md) keeps both. | Look at merging them when Learning's columns come for review |
| Shift assignments | One person's shift and a team's shift share 9 of the team table's 10 columns | Look at merging them when Shift Scheduling is next worked on |

Some tables look alike and aren't. An IT request, a purchase request and a request to hire share columns for who asked and why, but they lead to different work.

## Every domain, compared

**Uses** lists the approved shared records each domain needs, from its design or its library page. For a sketch, it's a judgment. **Adds to** lists the candidates above. Letters, tasks, records retention and records searches are left out, because nearly every domain uses them.

| Short name | Means |
| --- | --- |
| Appeal | Core's Decision Appeal |
| Conflict | Core's Conflict Declaration or Recusal |
| Contact | The Public Contact feature |
| Decision | Core's Formal Decision or Public Body |
| Fees | The Fees and Debts feature |
| Fix | Core's Corrective Action |
| Funds | Core's Funding Source or Funding Confirmation |
| Incident | Core's Safety Incident |
| Item | Core's Item Held |
| Quality | Core's Quality Review |
| Release | Records Management's Public Release |
| Review | Core's Review Request |
| Risk | Core's Risk Acceptance |

Emergency and Goal are Core records with those names.

| Area | Domain | Stands | Uses | Adds to |
| --- | --- | --- | --- | --- |
| Workforce | Positions | Designed or built | Appeal, Funds | – |
| Workforce | Hiring | Designed or built | Appeal, Funds, Conflict, Contact, Release | – |
| Workforce | Personnel | Designed or built | Funds, Fees | – |
| Workforce | Learning | Designed or built | Funds, Fees | – |
| Workforce | Performance | Designed or built | Appeal, Goal | – |
| Workforce | Separations | Designed or built | Appeal, Fees, Contact, Item | – |
| Workforce | Retirement | Designed or built | Contact | – |
| Workforce | EEO | Designed or built | Appeal, Conflict | Report owed |
| Workforce | Misconduct | Designed or built | Appeal, Conflict | – |
| Workforce | Labor relations | Designed or built | Appeal | – |
| Workforce | Personnel vetting | Designed or built | Appeal | – |
| Workforce | Benefits enrollment | Sketched | Appeal | Household |
| Workforce | Time and attendance | Sketched | Funds | Hours worked |
| Financial | Budget | Designed or built | Funds, Release | Outside money |
| Financial | Acquisition | Designed or built | Funds, Review, Conflict | – |
| Financial | Contract administration | Designed or built | Funds, Fees, Conflict | Payments out |
| Financial | Grants | Designed or built | Funds, Fees, Conflict, Contact | Payments out, Outside party's commitment, Outside money |
| Financial | Grants received | Sketched | Decision, Fix, Funds | Hours worked, Project, Report owed, Outside money |
| Financial | Travel and expenses | Sketched | Emergency, Funds | Payments out |
| Financial | Interagency agreements | Sketched | Funds, Review | Payments out, Hours worked, Agreement between organizations, Report owed, Outside money |
| Financial | Loans and business incentives | Sketched | Conflict, Decision, Fees, Funds | Payments out, Outside party's commitment, Agreement between organizations |
| Oversight | Investigations | Designed or built | Conflict, Fees, Release | Hours worked |
| Oversight | Audits | Designed or built | Conflict, Fees, Fix, Release | Hours worked |
| Oversight | Ethics | Designed or built | Conflict, Fees | Report owed |
| Oversight | Internal controls | Designed or built | Fix, Goal, Review, Risk | – |
| Oversight | Privacy program | Sketched | Fix, Review, Risk | Agreement between organizations, Report owed |
| Oversight | Campaign finance and lobbying disclosure | Sketched | Appeal, Fees, Release | – |
| Administration | Strategic planning | Designed or built | Decision, Goal, Review | – |
| Administration | System authorization | Designed or built | Fix, Risk | Agreement between organizations |
| Administration | IT services | Designed or built | Item, Review, Risk | – |
| Administration | Policy and directives | Designed or built | Decision, Fix, Review, Risk | – |
| Administration | Boards and public meetings | Designed or built | Decision, Conflict | Public notice and comment, Report owed |
| Administration | Executive correspondence | Designed or built | Review, Contact | – |
| Administration | Legal matters | Designed or built | Fees, Incident, Review | Payments out, Hours worked |
| Administration | Claims against the government | Sketched | Appeal, Incident, Review | Payments out |
| Administration | Legislative affairs | Sketched | Decision, Review | Report owed |
| Administration | Projects and portfolios | Sketched | Decision, Funds, Goal | Hours worked, Project |
| Adjudication | Appeals | Designed or built | Conflict, Contact, Fees, Quality, Release | Outside party's commitment |
| Adjudication | Court case management | Designed or built | Fees, Quality | Bond or deposit, Outside party's commitment |
| Adjudication | Criminal case processing | Sketched | – | Outside party's commitment, Bond or deposit, Money owed to someone else |
| Adjudication | Jury management | Sketched | – | Payments out |
| Adjudication | Court financials | Sketched | Fees | Payments out, Bond or deposit, Money owed to someone else |
| Adjudication | Prosecution and public defense | Sketched | – | – |
| Public services | Contact center | Designed or built | Contact, Quality, Release | – |
| Public services | Benefit claims | Designed or built | Appeal, Contact, Fees, Quality | Payments out, Household |
| Public services | Public records | Designed or built | Appeal, Contact, Fees, Release | – |
| Public services | Civil rights | Designed or built | Appeal, Conflict, Contact, Release, Review | Outside party's commitment |
| Public services | Community service requests (311) | Sketched | Contact | Site |
| Public services | Recreation programs and reservations | Sketched | Fees | Reservation |
| Public services | Vital records | Sketched | Fees | – |
| Regulatory | Licensing | Designed or built | Appeal, Decision, Fees | Site, Bond or deposit, Outside party's commitment |
| Regulatory | Permits | Designed or built | Appeal, Fees | Site, Public notice and comment, Outside party's commitment, Project |
| Regulatory | Inspections | Designed or built | Appeal, Fees | Site, Outside party's commitment |
| Regulatory | Rulemaking and public comment | Sketched | Decision, Review | Public notice and comment |
| Regulatory | Consumer complaints and protection | Sketched | Contact, Release | – |
| Regulatory | Planning and zoning | Sketched | Appeal, Decision, Fees, Review | Site, Public notice and comment, Outside party's commitment |
| Regulatory | Environmental and historic review | Sketched | Review | Site, Public notice and comment, Outside party's commitment, Project |
| Property | Agency property | Designed or built | Fees, Funds, Item | – |
| Property | Facilities maintenance | Designed or built | Emergency, Funds | Hours worked, Project |
| Property | Fleet | Designed or built | Funds, Incident, Item | Reservation |
| Property | Real property and space | Sketched | Decision, Funds | Site, Agreement between organizations, Reservation |
| Property | Capital projects | Sketched | Decision, Emergency, Funds, Goal | Site, Project, Bond or deposit, Outside money |
| Property | Supplies and stockrooms | Sketched | Emergency, Item | – |
| Property | Public land and resource leases | Sketched | Appeal, Fees | Site, Outside party's commitment, Agreement between organizations, Bond or deposit, Public notice and comment |
| Safety | Emergency management | Designed or built | Decision, Emergency, Fix | Agreement between organizations |
| Safety | Workplace safety | Designed or built | Emergency, Fix, Incident | – |
| Safety | Disaster assistance and recovery | Sketched | Appeal, Emergency, Fees, Funds | Payments out, Site, Hours worked, Project, Household, Report owed, Outside money |
| Safety | Victim services and compensation | Sketched | Appeal, Contact, Fees | Payments out, Service plan, Money owed to someone else |
| Safety | Facility security and visitors | Sketched | Fix, Incident, Item, Risk | – |
| Safety | Community supervision | Sketched | – | Outside party's commitment, Service plan, Money owed to someone else |
| Human services | Service coordination | Sketched | Appeal, Contact | Service plan, Household |
| Human services | Adult protective services | Sketched | Appeal, Contact | Service plan |
| Human services | Employment services and vocational rehabilitation | Sketched | Appeal, Funds | Service plan |
| Human services | Housing and homelessness services | Sketched | Appeal, Contact | Site, Service plan, Household |
| Human services | Child welfare | Sketched | – | Service plan, Household |
| Human services | Public health investigations | Sketched | – | – |

**7 of the 36 sketches add to no candidate:** consumer complaints and protection, campaign finance and lobbying disclosure, supplies and stockrooms, facility security and visitors, public health investigations, prosecution and public defense, vital records. That's a good reason to leave them for later.

## Decisions

The maintainer agreed to all 11 as recommended on December 30, 2026.

1. **Check Fees and Debts against Court financials** before its columns come for review, and add who a debt is owed to and one payment across several debts. *Approved.*
2. **Make the same change in the library's** debt and account entry afterward. *Approved.*
3. **Design hours worked once, with Time and attendance,** and take Time Charge out of the Oversight foundation until then. *Approved.*
4. **Move Public Notice and the public's comments from Permits to the Regulatory foundation.** *Approved, then changed the same day:* they're [a shared feature](places-and-public-comment.md#public-notice-and-comments-a-shared-feature).
5. **Reopen where a regulated site lives,** and settle it with Planning and zoning and Real property. *Approved.* Settled: it's [in Core](places-and-public-comment.md#sites-move-to-core).
6. **Design payments out as one record,** with group 2. *Approved.*
7. **Plan on a Human services foundation,** and decide what it holds with group 4. *Approved.*
8. **Don't share a household, a reservation, a bond or a report owed** for now, and write the outside party's commitment into the design conventions as a shape. *Approved.* A bond has since [moved to Core](places-and-public-comment.md#bonds-and-insurance-one-table-in-core), and so has a [reservation of a place](recreation.md#core-one-record-for-who-has-a-place-and-when).
9. **Design 13 domains, check five and leave 18,** in the four groups above. *Approved.* *Later the same day,* two of the 18, Projects and portfolios and Benefits enrollment, [got a design](projects-and-benefits.md).
10. **Fold Claims against the government into Legal Matters,** so the list has 54 domains to add. *Approved.*
11. **Choose one set of names for approvals,** and add it to the design conventions. *Approved.* I'd propose the names separately, after checking which choice each column uses.

## What hasn't been checked

- **Nobody's requirements.** The designs test themselves against what agencies ask for. These sketches don't.
- **Most of each domain.** One rule can show a record is needed. It can't show what's missing. I read no rule for Supplies and stockrooms.
- **Other states.** Most of the state rules here are Washington's, because its site is easy to read. Another state may do it differently.
- **How far the sketches count.** A domain is counted when I judged it would need the record. Someone else might count one or two differently, so a total of five and a total of six mean the same thing.
- **The columns.** I compared names, not meanings. Two tables that say the same thing in different words wouldn't show up.
