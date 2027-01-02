# Research and design: Licensing, Permits and Inspections

[Backlog](../backlog.md) · [Full list of domains](../domain-list.md) · [Patterns across domains](../patterns.md) · [Personnel vetting design](personnel-vetting.md) · [Workforce foundation](workforce-foundation.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** Decision 9 was settled later that day. Nothing here is built. All three domains are new to the library, and the apps have no module for any of them. This page covers what the library should say, and what a foundation and three modules would hold. Table names are working names.

*Added December 30, 2026:* the [columns](regulatory-columns.md) are approved. They add four tables to the foundation, which makes 19.

- **Licensing** decides whether a person or business is qualified to do something, and keeps that decision up to date.
- **Permits** decides whether something can be built, run or released at a place, and on what terms.
- **Inspections** checks whether people and places follow the rules, and acts when they don't.

## In short

- **Three domains, three modules and one foundation.** The three share most of their records: the place, the application, what was granted, its conditions, the inspection, the violation and the enforcement case.
- **Licenses and permits are the same record underneath.** Each is a permission with a holder, a type, a status, conditions and an end date. What differs is how the agency decides.
- **The clock on an application is the hardest part.** The law says how long an agency has, when the clock stops, and what a late decision costs. Those differ by state, so they have to be data.
- **Enforcement is one shape too.** Disciplining a nurse and fining a landlord both go from violation to notice, answer, decision and penalty.
- **Complaints are where agencies struggle.** Arizona's auditors found that its nursing and medical boards issued licenses on time, but not that they resolved complaints on time.
- **A public website is needed, and this project doesn't have one.** The modules would serve an agency's staff. *Changed December 29, 2026:* [portals](../backlog.md#portals) are planned separately.

## What the rules say

### Deciding on an application

| Topic | What the rule says |
| --- | --- |
| Is it complete? | Washington gives a local government [28 days](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.070) to say, and then to list what's missing. |
| How long to decide | Washington allows [65, 100 or 170 days](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.080), depending on whether the permit needs public notice and a hearing. A Texas city has [45 days](https://texas.public.law/statutes/tex._local_gov't_code_section_214.904) to decide, explain or agree a new date. |
| When the clock stops | In Washington, while the applicant owes information or a fee, while they've asked for a pause, and in several other cases |
| If the agency is late | Washington refunds 10 or 20 percent of the fee. [Florida](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0553/Sections/0553.792.html) takes 10 percent off the building permit fee for each business day. Texas refunds it all. |
| Several permits for one project | Washington lets the applicant choose [one combined review](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.120). For large federal projects, a lead agency publishes [one timetable](https://www.law.cornell.edu/uscode/text/42/4370m-2) for every agency involved. |
| Who can review | In Florida, a property owner can hire a [private provider](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0553/Sections/0553.791.html) to review plans and inspect. |
| Licensed somewhere else | Arizona [licenses a new resident](https://www.azleg.gov/ars/32/04302.htm) who has held a license in another state for at least a year, if they're in good standing. It waits if a complaint is open elsewhere. Under the [nurse compact](https://www.azleg.gov/ars/32/01660.htm), a multistate license from the nurse's home state works in every member state. |

### After it's granted

| Topic | What the rule says |
| --- | --- |
| Renewal | On the federal side, a license [doesn't run out](https://www.law.cornell.edu/uscode/text/5/558) while a renewal requested on time is still being decided. |
| Conditions | A federal water discharge permit sets limits, [and the holder must monitor and report](https://www.law.cornell.edu/cfr/text/40/122.41). It has to report anything dangerous within 24 hours. |
| Transfer | That permit can't pass to a new owner without telling the agency. |
| How often to inspect | Washington inspects a restaurant [at least every six months](https://app.leg.wa.gov/WAC/default.aspx?cite=246-215-08400), or less often under a written schedule based on risk. [Past violations, valid complaints and the kind of food](https://app.leg.wa.gov/WAC/default.aspx?cite=246-215-08405) all count. |
| Getting in | An inspector may need a [warrant](https://www.law.cornell.edu/supremecourt/text/387/523) if the owner refuses, except in an emergency. |

### Acting on a violation

| Topic | What the rule says |
| --- | --- |
| Notice first | A federal agency must give [written notice and a chance to comply](https://www.law.cornell.edu/uscode/text/5/558) before it moves to suspend or revoke a license, unless the violation was willful or public health or safety requires otherwise. |
| Time to fix it | Florida's code inspectors give [a reasonable time](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0162/Sections/0162.06.html), but don't have to for a repeat violation. |
| Contesting it | An employer has [15 working days](https://www.law.cornell.edu/uscode/text/29/659) to contest a federal workplace safety citation. After that it's final. |
| Deadline to act | That citation can't be issued more than [six months](https://www.law.cornell.edu/uscode/text/29/658) after the violation. |
| Proving it's fixed | The employer must [certify the correction](https://www.law.cornell.edu/cfr/text/29/1903.19) within 10 days of the date it was due, unless the inspector saw it fixed. |
| Setting the penalty | [Size, seriousness, good faith and history](https://www.law.cornell.edu/uscode/text/29/666) count at the federal level. Florida's fines can [run for each day](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0162/Sections/0162.09.html) and become a lien on the property. |
| Disciplining a licensee | Washington's health boards can order [one or several of a dozen sanctions](https://app.leg.wa.gov/RCW/default.aspx?cite=18.130&full=true), from a reprimand to revocation, and can put some on hold. After an emergency suspension, the person can have a hearing within 14 days of asking. |
| Protecting complaints | In Washington, a complaint about a health professional stays private until it's been assessed. Florida's code inspectors generally can't act on an anonymous one. |

## What agencies ask for, and where they fall short

| Source | What it adds |
| --- | --- |
| [Bismarck, North Dakota, 2026](https://www.bismarcknd.gov/DocumentCenter/View/54890/Permit-License-Asset-Mgmt---RFP) | One system for permits, licenses, inspections and code enforcement, linked to parcels that can be split. Licenses that all end on the same day, with a fee for part of a year. |
| [Gorham, Maine, 2022](https://www.gorhammaine.gov/sites/g/files/vyhlif4456/f/news/rfp_-_inspection_software_final_-_blf_revisions_91422.pdf) | Comments and answers for each round of plan review. Reviews that run at once or in order. Holds on an address. A checklist of common violations. |
| [Fargo, North Dakota, 2018](https://download.fargond.gov/0/rfp_-_permit_and_project_management_system.pdf) | Several violations on one case, each with its own status and dates. A case that stops new permits on the parcel. Only code officers see who complained. |
| [Texas's licensing agency, 2024](https://media.governmentnavigator.com/media/bid/1723835921_08-16-2024_452-24-BLC020.pdf) | Nearly 200 license types and 919,000 active licenses. People tied to businesses, supervised hours, exams, courses and bonds. It keeps its enforcement system separate. |
| [Arizona's nursing board audit, 2025](https://www.azauditor.gov/sites/default/files/2025-09/25-110_Report.pdf) | 2,177 open complaints, 1,543 of them older than 180 days. 51 of those were high risk. |
| [Arizona's medical board audit, 2026](https://www.azauditor.gov/sites/default/files/2026-08/26-109_Report.pdf) | 78 percent of the complaints it closed in fiscal year 2024 took longer than 180 days. |
| [Virginia's licensing agency audit, 2026](https://www.oversight.gov/sites/default/files/documents/reports/2026-03/DPOR%20Compliance%20and%20Investigations%20Audit%20Report.pdf) | About 300 complaints waiting for a first look, tracked in several systems that didn't agree |

**Agencies draw the line in different places.** Bismarck and Fargo want licenses, permits and enforcement in one system. Gorham wants permits, inspections and code enforcement. Texas wants licensing alone. Separate modules on one foundation suit all of them.

## Where the lines fall

| Question | Answer |
| --- | --- |
| Is a restaurant's "permit" a license or a permit? | Either word is fine, because the type is data. If the agency mostly checks the operator, it goes in Licensing. If it mostly checks the place or the plans, it goes in Permits. |
| Who inspects a building under construction? | Permits schedules the inspection and Inspections isn't needed. Both use the foundation's record. |
| Who disciplines a licensee? | Licensing. Inspections can hand it a violation. |
| Who hears an appeal? | The Appeals domain or an outside board. These domains track the outcome. |
| What about misconduct by the agency's own staff, or its own buildings? | Misconduct, Investigations and Operational Excellence. These domains look outward, at the public. |

## What the library should cover

**Licensing.** People: the applicant, the licensing specialist, the board member, the complaint investigator, the board's attorney and the public.

| Process | Steps |
| --- | --- |
| Apply for a license | Apply, pay, check it's complete, prove education, exams and experience, check the background, decide |
| Recognize a license from elsewhere | Confirm it with the other state, check for discipline there, decide |
| Renew a license | Remind the holder, take the application, check a sample for courses taken, renew or let it lapse |
| Handle a complaint | Take it in, set its priority, assess it, investigate, close it or bring charges |
| Discipline a licensee | Give notice, hear the answer, agree or hold a hearing, order sanctions, watch that they're followed |

**Permits.** People: the applicant, the permit technician, the plan reviewer, the permit coordinator, the building inspector, the neighbor and the hearing body.

| Process | Steps |
| --- | --- |
| Apply for a permit | Find which permits the project needs, apply, pay, check it's complete |
| Review the plans | Send them to each reviewer, gather comments, return them, take the next round, sign off |
| Tell the public | Post notice, take comments, hold a hearing if one's needed |
| Decide | Approve, approve with conditions, or refuse with reasons |
| Inspect the work and close | Request and hold each inspection, fix problems, give final approval |
| Keep an operating permit | Take the holder's reports, change, transfer, renew or end the permit |

**Inspections.** People: the inspector, the supervisor who schedules, the owner or operator, the person who complained, the enforcement officer and the official who decides.

| Process | Steps |
| --- | --- |
| Plan the inspections | List who must be inspected, rate the risk, set how often, assign inspectors |
| Respond to a complaint | Take it in, protect who made it, set its priority, inspect or refer it |
| Inspect | Get in, work through the checklist, collect evidence, review it with the owner, sign the report |
| Get violations fixed | Issue the notice, set a date, check the correction, close or go further |
| Enforce | Cite, propose a penalty, hear the answer, decide, collect, or go to court |

**Variations** are the same as in the [full list](../domain-list.md): health facilities, alcohol, child care and hunting for Licensing, and food, fire, environmental, workplace safety and code enforcement for Inspections.

## The Regulatory foundation

**A domain module can't see another domain module's records.** So whatever two of the three need has to sit below them. That puts 17 tables in the foundation, the same number as Workforce. (It was 18 until the appeal moved to Core.) *Changed December 30, 2026:* it's 15. The site and its parties [move to Core](places-and-public-comment.md#sites-move-to-core), and public notices and comments are [a shared feature](places-and-public-comment.md#public-notice-and-comments-a-shared-feature).

People are Contacts and businesses are Accounts, as everywhere else, so there's no "regulated party" table.

### What's regulated

| Record | What it holds |
| --- | --- |
| Regulated Site | A place or parcel: its address, parcel number, use, and the larger parcel it was split from. It's separate from Core's Location, which describes the agency's own places. *Changed December 30, 2026:* it's Core's [Site](places-and-public-comment.md#sites-move-to-core). |
| Site Party | Who owns, runs or works on a site, and from when to when. A repeat violation depends on who was in charge at the time. *Changed December 30, 2026:* it's in Core too. |

### Asking and granting

| Record | What it holds |
| --- | --- |
| Authorization Type | One kind of license or permit: how long it lasts, whether all of them end on one date, how many days the agency has, how the days are counted, and what happens if it's late |
| Authorization Requirement | One thing that type needs, such as an exam, a bond or a site plan |
| Regulatory Application | A request for a new license or permit, or to renew, change or transfer one: who, what, where, when it was complete, when it's due, the decision and the reasons |
| Application Requirement | One needed item on one application, with its status, the proof and who checked it |
| Application Pause | One stop of the clock, with the reason, the start and the end |
| Authorization | What was granted: its number, holder, site, status and dates |
| Authorization Condition | One term the holder must meet, whether it came from the approval or from discipline *Changed December 30, 2026:* it gains [four columns](places-and-public-comment.md#the-regulatory-foundation-does-most-of-it) for zoning. |
| Regulatory Hold | A stop on issuing or renewing, on a person, a site or an authorization. It says who to call, and not why. |

### Checking and enforcing

| Record | What it holds |
| --- | --- |
| Inspection Checklist Item | One thing to check in a kind of inspection, linked to the rule in Core's Compliance Requirement |
| Regulatory Inspection | One visit: why, who, when, how they got in, the result, and the inspection it follows up |
| Inspection Result | One item checked on one visit, and what the inspector found |
| Violation | One rule broken: how serious, when to fix it by, when it was fixed, who confirmed it, and the earlier violation it repeats |
| Regulatory Complaint | What was reported, about whom or where, its priority and what came of it |
| Enforcement Case | One or more violations taken forward: the notice, the date to answer, the answer, the hearing and the decision |
| Enforcement Sanction | One penalty or order in a case: a fine, a suspension, probation, whether it's on hold, and when it ends |
| Regulatory Appeal | Where a refusal or a sanction was appealed, its number there, the result and the reason. *Changed December 29, 2026:* Core's [Decision Appeal](public-services.md#decision-appeal) replaces it, which leaves 17 tables in the foundation. |

**Fees and fines** would use the Fees and Debts shared feature, which is planned and not built. **Letters, tasks and conflict declarations** come from Core, and **records retention** from Records Management.

**Why not reuse what's there?**

- **Core's Credential Assignment** records a license that someone holds, whoever issued it, so Hiring and Learning can check it. An Authorization is the agency's own decision, with a history. An agency that licenses nurses may also employ some.
- **Operational Excellence's inspection** covers the agency's own work. It has no owner, violation or penalty, and it counts findings in columns.
- **Investigations** is an inspector general's work, with its own rules and its own staff.

## The modules

### Permits: first

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Permit Project | Groups the applications for one piece of work, with one coordinator |
| 1 | Plan Submission | One round of plans, with its version and date |
| 1 | Plan Review | One reviewer's or department's part of a round, whether it waits for another, and the result |
| 1 | Plan Review Comment | One comment, the applicant's answer, and whether it's settled |
| 2 | Public Notice | How and when the public was told, and until when they can comment. *Changed December 30, 2026:* it's in [a shared feature](places-and-public-comment.md#public-notice-and-comments-a-shared-feature), with the comments, because rulemaking, zoning and environmental review need both. |
| 2 | Permit Comment | One comment from the public, and the agency's answer. *Changed December 30, 2026:* it's Public Comment, in the same feature. |
| 2 | Monitoring Report | What the holder of an operating permit measured and sent in, and whether it broke a limit *Changed December 30, 2026:* named [Permit Monitoring Report](table-review.md#names-used-twice). |

### A variation: event permits

*Added January 1, 2027.* The maintainer approved covering event permits here, after [Tampa](https://media.governmentnavigator.com/media/bid/1766104220_12_18_2025-_26-P-00042.pdf) asked for software in December 2025. Its special events office has five coordinators. In 2024 they handled 330 events, and the city requires a permit for any event on its property with 25 or more people.

An event permit is an Authorization like any other. What's different is that the event happens at set times, often in several places, and comes back every year.

| What Tampa asked for | This design |
| --- | --- |
| A short inquiry that can turn into an application | Partly. An application can start as a draft, but there's no lighter form for a question. |
| Site plans and road closures, checked by police, fire and solid waste | Yes. Each round of plans goes to each office. The list of reviewers needs Police, Parks, Solid Waste and Traffic. |
| Several spaces for one event | Yes, with Application Site |
| Insurance, a liquor license and other permits together | Yes, with Core's Financial Assurance, and a Permit Project that groups them |
| Bills for staff by the hour or a flat fee, changed on the day | Yes, with Time Entry and Fees and Debts |
| Money that goes to different departments | Yes. Each price names its own fund. |
| A calendar that tells setting up, the event and taking down apart | **No.** An application has no event times. |
| Events the office doesn't manage, on the same calendar | **No** |
| Copying last year's event | **No** |
| Applicants following their status, signing and paying online | That's a [portal](../backlog.md#portals) |
| Drawing the layout on a map | No, as with [other permits](#what-these-modules-wouldnt-do) |
| Renting picnic shelters | Recreation programs and reservations |

**One table closes the three gaps.** It's approved, as [decision 10](#decisions). *Changed January 1, 2027:* it's in Core, so other modules see the same times.

| Round | Record | What it holds |
| --- | --- | --- |
| 2 | [Place Booking](recreation.md#core-one-record-for-who-has-a-place-and-when), in Core | One stretch of an event at one place: setting up, the event or taking down, when it starts and ends, and how many people. It can stand alone, for an event someone else manages. Roads to close go on the application. |

- **It warns when two events want the same place at the same time.** A coordinator decides, because some can share.
- **A button copies last year's application,** with its places, times and conditions. Insurance and approvals have to be new.

### Inspections: second

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | Inspection Program | A kind of oversight, such as restaurants, with how often each risk level is visited |
| 1 | Site Risk Rating | A site's rating in a program, the reasons, and when the next visit is due |
| 1 | Inspection Evidence | A photo, sample or statement, who collected it, and the lab's result if there is one |
| 2 | Correction Plan | The owner's plan for a violation that takes a long time to fix, with its dates |

### Licensing: third

| Round | Record | What it holds |
| --- | --- | --- |
| 1 | License Qualification | One exam, degree, course or period of supervised work, and who confirmed it |
| 1 | License Relationship | Ties a person's license to a business, a supervisor or a school, with dates |
| 1 | Outside License | A license from another state, its standing, and any discipline there |
| 1 | Financial Assurance | A bond, insurance policy or deposit, its amount and when it ends *Changed December 30, 2026:* it [moves to Core](places-and-public-comment.md#bonds-and-insurance-one-table-in-core). |
| 2 | Education Audit | One renewal picked for a check of its courses, and the result |
| 2 | Monitoring Check | One check that a disciplined licensee is keeping to an order |

**Why this order.** Permits has the clearest evidence, with requirements from three local governments, and it uses the most of the foundation. Inspections adds enforcement. Licensing then needs the least that's new, but it has the most rules for each type.

**The foundation can be built in two parts.** Permits needs the first two groups, plus the inspection, its results, the checklist and the violation. The complaint, the enforcement case, the sanction and the appeal can wait for Inspections. That's 14 tables, then four. *Changed December 29, 2026:* with the appeal in Core, it's 14, then three. *Changed December 30, 2026:* with the site and its parties in Core too, it's 12, then three.

## Rules to build in

1. **Work out the due date from the pauses.** Staff shouldn't have to recalculate it by hand, and the applicant can ask why it moved.
2. **Keep an authorization in force while a renewal that arrived on time is being decided,** where the law says so. That's a setting on the type.
3. **A hold stops the decision, and only the office that placed it can lift it.**
4. **Hide who complained** from everyone but the staff handling the complaint. Hiding a column takes column security, because a form can't do it alone.
5. **Set a priority for every complaint on the day it arrives,** and show the oldest high-risk ones first. The nursing board and Virginia audits both point to this.
6. **Keep the violation when the site changes hands,** and show who was in charge when it happened.
7. **Record a visit where nobody let the inspector in.** It's a result, and it may lead to a warrant.
8. **Public lookup shows the status and any final discipline,** and never a complaint that's still being assessed. What's public differs by state.

## What it does to the patterns

| Pattern | What Regulatory adds |
| --- | --- |
| Extended deadline | The strongest case so far. A pause is a record of its own, because one application can have several. |
| Checklist from a standard list | Used twice here, for what an application needs and for what an inspector checks. Hiring, Separations and Retirement each have one too. |
| Proposed action | The same steps as an adverse action, but for the public. The Enforcement Case is its own table, because the rules and the people who see it differ. |
| Challenge outside the domain | The same facts as the Workforce Appeal. Two areas now need the same record. |
| Rules held as data | Deadlines, refunds, checklists and visit schedules all differ by state |
| Status without the reasons | A hold works the same way as a vetting request |
| Agreement to keep | A settled discipline case becomes conditions with someone checking them |

## What these modules wouldn't do

- **Give the public a website** to apply, pay, book an inspection or look up a license. Every procurement asks for one, and the project has no public site. An agency could add one with Power Pages. *Changed December 29, 2026:* portals are planned as a [separate kind of app](../backlog.md#portals).
- **Show maps.** All three local governments want parcels on their own mapping system. The site record keeps the parcel number so an agency can connect one.
- **Mark up drawings.** Gorham uses a separate product, Bluebeam, for this. The module would keep each version and the comments.
- **Work without a signal,** until someone tests it. All three local governments ask for it, and nobody has tried it with these modules.
- **Take card payments.** That belongs to the agency's payment service.

## Decisions

Every decision is approved, and 9 was settled by the Public services design. The columns still go to the maintainer for review before anything is built.

1. **Build one Regulatory foundation that holds applications, authorizations, inspections and enforcement.** *Approved.* The alternative is a thin foundation with only sites and violations, but then Licensing and Permits would each carry their own copy of the application.
2. **Use one Authorization record for licenses and permits.** *Approved.* The two stay separate domains and modules.
3. **Give regulated sites their own table,** apart from Core's Location. *Approved.* It's now Core's [Site](places-and-public-comment.md#sites-move-to-core). Thousands of restaurants would swamp the agency's own list of places.
4. **Use one Enforcement Case for fines and for discipline.** *Approved.*
5. **Keep deadlines, pauses and the cost of being late as data on the type.** *Approved.*
6. **Leave Core's credentials as they are,** and don't connect them to authorizations yet. *Approved.*
7. **Reuse Core's Compliance Requirement for the rules inspectors cite.** *Approved.* Check its status column first, since that describes how well the agency itself complies. *Changed December 30, 2026:* the status column [goes](system-authorization.md#core-move-risk-acceptance-there).
8. **Build Permits, then Inspections, then Licensing.** *Approved.*
9. **Use one appeal record in Core for every area.** *Approved,* as the [Decision Appeal](public-services.md#decision-appeal). Financial's bid protests [stay apart](financial.md#what-it-does-to-the-patterns).
10. **Add Permit Event Time to Permits,** in round 2, with four more kinds of reviewer. *Approved January 1, 2027.* Without it, an event permit has no dates of its own, and nobody can see that two events clash. *Changed the same day:* Core's [Place Booking](recreation.md#core-one-record-for-who-has-a-place-and-when) takes its place.

## What hasn't been checked

- **No full test against a procurement.** The requirements above were read for what they add, not scored line by line. Texas keeps its detailed list in a separate workbook that wasn't read.
- **California's permit deadlines** couldn't be read at their source, and summaries disagree on what happens when an agency is late. They aren't used here.
- **Food, health facility and environmental agencies' own procurements** weren't found, so Inspections rests more on law than on what agencies ask for.
- **New Hampshire's 2026 licensing procurement and Delaware's** couldn't be downloaded. New Hampshire's is the one most worth asking for.
- **Texas's permit deadline** was read from a copy made in May 2025, so check it again.
- **Federal penalty amounts** go up with inflation each year, so none are quoted.
