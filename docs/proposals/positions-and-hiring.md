# Design: Positions and Hiring

[Backlog](../backlog.md) · [Patterns across domains](../patterns.md) · [Positions crosswalk](../crosswalks/positions.md) · [Hiring crosswalk](../crosswalks/hiring.md) · [Workforce foundation](workforce-foundation.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Decision 6 was settled later that day. Nothing here is built. The maintainer wants both projects designed across all their domains before anything else is built, so this page says what each side should become, and the build waits.

Positions and Hiring are designed together because one hands its work to the other. A manager gets approval for a position to exist, the position is classified and released, and only then does a manager ask to fill it. This design covers the records on both sides of that line, what the modules should change, and what the library should change.

## In short

- **The position is the handoff.** Positions releases a position for filling, and Hiring starts from a released position. Neither module needs the other installed.
- **Positions gains the work before a position exists:** the request, its funding check, the vacancy review and the classification.
- **Hiring is reshaped around the library's records.** The candidate becomes a Contact, three scoring tables become one rating, and a certificate says who was referred, in what order and what happened to each person.
- **The library has gaps too.** Its position request says it can cover several positions but holds only one. Its certificate says it keeps the order of referral but has nowhere to put it. State and local eligible lists have no record at all.

## The handoff

| Step | Who does it | What changes on the position |
| --- | --- | --- |
| 1. A request for a new position is approved | Positions | The position is created as Approved |
| 2. The position is classified | Positions | Series, grade and title are set, and it becomes Vacant |
| 3. It's released for filling | Positions, or a specialist by hand | Released For Filling Date is set |
| 4. A manager asks to fill it | Hiring | Nothing. Hiring reads the position. |
| 5. The person is appointed | Hiring requests a personnel action, and the foundation applies it | It becomes Filled |
| 6. The person leaves | The foundation | It becomes Vacant, and Positions opens a vacancy review |

An agency that installs Hiring without Positions sets the release date by hand, and everything after step 3 works the same.

**One gap in the foundation today:** nothing clears Released For Filling Date when a position is filled. When the person leaves, the position still carries the old date and would look released before anyone reviewed the vacancy. The foundation's flow should clear the date when it marks a position Filled.

## Positions, first round

| Record | Change | What it holds |
| --- | --- | --- |
| Position Request | New | The kind (establish, change, move, abolish, change funded hours, reorganize), who asked, the reason, whether the staffing plan includes it, when it should take effect, its status, and the decision with its reason and date |
| Position Request Item | New | One position the request covers, with what it is now and what it should become: organization, supervisor, series, grade or job class, and funded hours |
| Funding Check | New | The program and fund, the cost this year and next, the hours remaining, and the result: confirmed, confirmed from a date, or declined. *Changed December 29, 2026:* Core's [Funding Confirmation](financial.md#core-three-records) replaces this table. The hours remaining become a column that Positions adds. |
| Vacancy Review | New | When the position became vacant, what the manager wants (fill as is, restructure, abolish), the decision, and any exception that applies |
| Classification Action | New | One request to classify a position, why it's needed, and the dates that say how long it took |
| Classification Evaluation | New | How one version of the description was classified: the standard, the factors and points, the duties that decided the grade, the result, and a second reviewer |
| Position Description | Changed | Gains the manager's certification, the standards used and the description it replaces |

**Why the request needs items.** The library's rules let one request cover several positions, and a reorganization moves a whole group. A single lookup to a position can't hold either one.

**Two ways to classify.** An evaluation ends in a federal series and grade, or in a job class for a state or local agency. The foundation's Job Classification stays, and the evaluation points to whichever applies.

**Not every request goes to a board.** The kind of request sets its route, as the library says: a change in funded hours goes only to the budget analyst, and a change of title only to the specialist. The design records the decision and who made it, and doesn't assume a board exists.

**Later rounds** hold risk designation, desk audits, accuracy reviews and classification appeals, then the staffing plan, structure reviews, standard duties and differences with the personnel system. Risk designation comes first among them, because Hiring's checks depend on it. *Added January 1, 2027:* the staffing plan now has a [design](workforce-planning.md).

## Hiring, first round

| Record | Today | Becomes |
| --- | --- | --- |
| Hiring Request | HR Workforce Request | Asks to fill one released position. "New Position" and "Expansion" leave its types, since those are position requests now. |
| Vacancy | HR Requisition | The opening, with its hiring path: the public, current employees, veterans and so on. Its own copies of title, series and grade go, because the position has them. |
| Vacancy Posting | HR Requisition Posting | Stays a table of its own, one for each place the vacancy is posted |
| Assessment Plan | None | How applicants are ranked (quality categories or score), the hurdles, the cutoff and who approved it |
| Assessment Requirement | HR Requisition Requirement | One thing the plan measures, with its weight |
| Applicant | HR Candidate | **Removed.** The person is a Contact. Details that belong to one application, such as the résumé and the veterans' preference claim, move there. |
| Application | HR Application | One status, with the library's nine states, in place of Stage and Decision Status. Gains the preference decision and its proof, the quality category, and consent to share. |
| Rating | HR Application Skill Assessment, HR Evaluation, HR Application Evaluation | One rater's score for one requirement on one application, made under a conflict declaration |
| Priority Claim | None | A displaced employee's claim to be considered first, with a second reviewer when it's turned down |
| Certificate | None | The list issued to the manager, when it was returned, and the certificate it amends |
| Certificate Candidate | None | One application on one certificate: its order, its category and preference, and what the manager did with it |
| Interview | HR Interview | Gains the question set, the scores and any accommodation. The panel becomes people instead of text. *Changed December 30, 2026:* named [Applicant Interview](table-review.md#names-used-twice). |
| Reference | None | What one reference said, and the finalist's consent to ask |
| Selection | HR Selection Decision | One choice from one certificate. Its nine approval columns go. |
| Selection Review | None | One review of a selection, by a committee or an executive. A selection that's returned can have more than one. |
| Offer | HR Offer | Gains the kind, tentative or final. Keeps the expiry date and the reason it was declined. |
| Pre-Employment Check | HR Pre-Hire Requirement | Renamed. It already matches. |

**Conflict declarations** use Core's table, with a lookup to the vacancy that Hiring adds.

**Private sector wording goes.** Choices such as "Cultural Fit", "LinkedIn", "Company Website" and "Strong Hire" don't belong in a merit system, where every rating has to rest on something the job requires.

**Later rounds** hold pass-over requests, suitability, onboarding, employment eligibility and shared certificates. Applicant survey answers come last, because they need strict access rules of their own.

## State and local hiring

The library's Hiring domain ends each vacancy with a certificate. Many states and cities work differently: they test applicants for a job class, rank those who pass on an **eligible list**, and send names from that list to departments for as long as it lasts.

- New Jersey says [most of its lists last three years](https://nj.gov/csc/authorities/faq/seekers/certifications.html), and one list can supply many certifications.
- San Francisco's rule for its police department sets [24 to 48 months](https://sf.gov/node/6568).

So the eligible list isn't another name for the certificate. It sits above it: the list ranks everyone who passed, and each certificate takes names from it. The design allows for this by keeping a certificate's candidates in their own table, so a certificate can come from a vacancy or, later, from a list.

The library's own tests point the same way. California's courts asked for written exams and pass points, and the test left them out because federal agencies hire differently. New York's request showed that the state grades about 3,000 job titles, not individual positions. Before the eligible list is designed, it needs a test against a state or city procurement.

## Library changes

*Changed December 30, 2026:* the first six are written in the library, with [four more from the columns](positions-hiring-vetting-columns.md#library-changes). The last two are still to do.

| Domain | Change | Why |
| --- | --- | --- |
| Positions | Let a position request cover several positions, with an item for each | `req.request` says one request can cover several and a reorganization moves a group. The record has one `positionId`, and its relationship says "one position". |
| Positions | Add who holds a position over time | The employee record names only the current position. |
| Positions | Add the job class and a frozen status | State and local agencies classify by job class. Alameda County freezes a position until its deletion takes effect. |
| Hiring | Add a certificate candidate: order, category, preference and what the manager did | `req.certify` says the certificate keeps who was referred, in what order and why, and `req.select` records an action for every candidate. No record holds either. An application names only one certificate, though a certificate can be amended or shared. |
| Hiring | Separate the vacancy from each place it's announced | A vacancy can be open inside the agency and to the public with different dates. California's courts asked for internal and external postings. |
| Hiring | Add an offer's expiry date and why it was declined | A declined offer sends the manager back to the certificate. |
| Hiring | Test a state or local civil service procurement, then design eligible lists, exams and pass points | They were left out as not federal, and the library now serves states too. |
| Both | Drop "federal" as the only setting in the wording, and say which steps are federal rules | Notices to OPM, USAJOBS and PIV cards are federal. Requests, funding, classification, certificates and offers aren't. |

## Decisions

Every decision is approved. The [columns](positions-hiring-vetting-columns.md) were approved on December 30, 2026, with [five changes](positions-hiring-vetting-columns.md#where-this-differs-from-the-designs) to this design and Personnel vetting's.

1. **Use the position as the only handoff,** with no link between the two modules. *Approved.*
2. **Give a position request its own items.** *Approved,* on both sides.
3. **Remove the candidate table,** and keep the person as a Contact. *Approved.* It follows the rule for people.
4. **Call the record a certificate,** with "referral list" in its description. *Approved.* San Francisco, New Jersey and federal agencies all use certification for this step.
5. **Rename the tables** without "HR", such as Hiring Vacancy and Hiring Application. *Approved.*
6. **Decide where suitability lives.** Hiring's suitability decision overlaps with the Personnel Security module's adjudications and background investigations. *Approved: in [Personnel vetting](personnel-vetting.md),* with Hiring seeing only a status.
