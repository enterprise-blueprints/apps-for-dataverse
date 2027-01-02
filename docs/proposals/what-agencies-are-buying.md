# What agencies are buying

[Backlog](../backlog.md) · [Domain list](../domain-list.md) · [Everyday apps](everyday-apps.md) · [Build order](patterns-and-build-order.md)

**Written January 1, 2027.** **The maintainer approved its recommendations the same day.** Nothing here is built. Risk and insurance and Recreation programs now have approved designs, [here](risk-and-insurance.md) and [here](recreation.md). **[Federal agencies](#federal-agencies) were added later that day,** and decisions 6 to 8 are approved too. So are decisions 9 to 11, from [a closer look at one agency](#a-closer-look-at-the-nuclear-regulatory-commission).

After approving the [everyday apps](everyday-apps.md), the maintainer asked what line of business applications agencies are asking vendors for. This page compares that with our list.

## In short

- **Most of what agencies ask for is already on our list.** Case management, permits, licensing, legal files, records requests, contracts and audits come up again and again.
- **One clear gap: risk and insurance.** Seven local governments asked for a system that follows incidents, claims, insurance policies and insured property together. Our designs hold parts of it in four modules, and nothing brings it together.
- **One thing may deserve a higher priority: booking places.** New York City's schools and a Philadelphia recreation center both describe the problem, and other cities are buying software for it.
- **One variation is missing: event permits.** Tampa handles 300 to 400 events a year, and our Permits design doesn't mention them.
- **Three of the everyday apps have buyers.** Agencies asked for partner tracking, event management and volunteer software in 2026.

## How I looked

| Source | What it gave | How far to trust it |
| --- | --- | --- |
| Open data from seven governments: New York City, Los Angeles, Cook County, San Diego County, Montgomery County (Maryland), Delaware and Baton Rouge | About 8,900 notices. I searched the titles since 2024 for software, and 159 matched. | The governments' own records. Many of the 159 are renewals of software they already have. |
| Solicitations, read from the documents | Seven: three for risk, and one each for contracts, events, safety records and booking | The best evidence here. I read the parts on scope, not every page. |
| Bid listing sites | About 130 titles, most still open | Leads only. They often leave out the agency's name, and their dates sometimes conflict. |
| SAM.gov, the federal site | *Added later:* about 150 exact phrases, in notices changed since January 2025. I read 38 descriptions, and only the titles or summaries of the rest. | The agencies' own words, but I didn't open the attachments, which hold most requirements |
| USAspending.gov, which lists federal contracts | *Added later:* contracts since January 2025 that name a product or a kind of system | A one-line description each. The site stopped answering partway, so several kinds are missing. |

**This shows what agencies ask for, not how often.** Large cities publish the most, so they're counted the most.

## What's already on our list

The audit and hotline rows come from the governments' own records, and so does the one with a link. The rest come mostly from bid listing sites.

| What they're asking for | Examples | Where it goes |
| --- | --- | --- |
| Legal files | New Hampshire's Department of Justice, Providence, New Jersey's prison agency | Legal matters |
| Permits and compliance | Georgia's environmental agency | Permits; Inspections |
| Licensing | A Massachusetts agency | Licensing |
| Adult protective services | Utah | Adult protective services |
| Job training cases | New Jersey | Employment services |
| Public records requests | The DC housing finance agency | Public records |
| Letters to leaders | [New York City's water agency](https://a856-cityrecord.nyc.gov/RequestDetail/20240716126), on Microsoft Dynamics, to replace a system it calls outdated | Executive correspondence |
| Audit management | New York City's school construction authority and its education retirement board | Audits |
| Ethics hotline and its cases | San Diego County | Misconduct; Investigations |
| Fleet, work orders, learning, time | Several | Fleet; Facilities maintenance; Learning; Time and attendance |

**Two agencies asked for a set of apps, which is closest to what this project offers:**

- [The Bronx District Attorney](https://a856-cityrecord.nyc.gov/RequestDetail/20250425001) is replacing disconnected old systems with a suite for over 1,000 users. It includes a request portal with tracking, inventory, and language access plans. That's the same need as [Request Tracker](everyday-apps.md#requests).
- [A Florida agency](https://www.rfpmart.com/1083758-usa-florida-low-code-application-development-services-rfp.html) wanted six parts built on Power Apps and Dataverse, including a portal for fruit dealers, a log of mailed checks, and deposits. The listing doesn't name the agency.

## The gap: risk and insurance

**Many local governments pay their own claims up to a limit and buy insurance above it.** A small risk office runs that. It needs to know what happened, what it cost, which policy covers it, and who else should pay.

### What they asked for

I read the first three. The other four come from listings.

| Agency | What it asked for |
| --- | --- |
| [Port of Corpus Christi, 2023](https://media.governmentnavigator.com/media/bid/1700516644_11-20-2023_23-505A.pdf) | Incidents, claims, policies, insured property and vehicles, and proof of insurance from others. Three staff use paper forms, Word, Excel and SharePoint today. Each year they handle about 150 incidents and 50 claims, with 29 policies, 192 properties and proof of insurance from about 300 others. |
| [San Mateo County, 2024](https://media.governmentnavigator.com/media/bid/1727385945_2024-09-26_2024-RFP-00264.pdf) | Every kind of claim in one place, fed by the outside firms that handle them, with risks and the work to reduce them. It expects about 650 workers' compensation claims a year. |
| [East Bay Municipal Utility District, 2025](https://media.governmentnavigator.com/media/bid/1750187742_6_17_2025-Risk_Management_Information_System_%28RMIS%29_Replacement_Project.pdf) | Liability claims, incidents, site inspections, and getting money back from whoever caused the damage, with demand letters and reminders |
| [A Kentucky city, 2026](https://rfpplanet.com/sys-6417/risk-management-information-system) | Incidents, claims, assets, policies and insurance certificates. It makes some of its reports by hand. |
| [Calcasieu Parish, Louisiana, 2026](https://www.highergov.com/sl/contract-opportunity/la-request-for-proposal-risk-management-in-67149107/) | Claims, incidents, lawsuits and analysis of losses, with 3,400 old claims to bring in |
| [A Florida county, 2026](https://rfpplanet.com/sys-6985/risk-management-and-claims-administration) | Workers' compensation, liability claims and recovery |
| [Austin, Texas, 2026](https://starbridge.ai/rfp/risk-management-information-system-rmis) | A request for information only |

### What we have

| Part of the work | Where it is | Missing |
| --- | --- | --- |
| What happened | Core's Safety Incident | Nothing |
| A claim against the agency | [Legal Matters](correspondence-and-legal-columns.md#legal-claim) | The policy that covers it |
| An injured employee's claim | [Workplace Safety](workplace-safety-columns.md) | The policy that covers it |
| A vehicle crash | [Fleet](facilities-and-fleet-columns.md) | The policy that covers it |
| A risk, and the work to reduce it | Core's Risk Item, and [Internal Controls](internal-controls-columns.md) | Nothing |
| Proof of insurance from a contractor or tenant | Core's [Financial Assurance](core-columns.md#financial-assurance) | Which coverage is required, and who still owes proof |
| The agency's own policies | Nothing | All of it |
| The property each policy covers, and its value | Nothing | All of it |
| Money to get back from whoever caused the damage | One amount, on a vehicle crash | The demand, the reminders and the payments |
| What it all cost, by department and kind | Nothing | All of it |

### A first sketch

*Replaced January 1, 2027* by the [design](risk-and-insurance.md), which moves the loss to Core. These are names only.

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Insurance Policy | One policy the agency buys: the insurer, the period, the limit, what the agency pays first, and the premium |
| 1 | Insured Item | One building, vehicle or piece of equipment on a policy, and its value |
| 1 | Loss | One incident's cost to the agency: the policy that may cover it, what's been paid and what's set aside |
| 2 | Loss Recovery | One effort to get money back: from whom, how much, and what came in |
| 2 | Insurance Requirement | The coverage an outside party must show, checked against Financial Assurance |

**The hard part is the link to claims.** Domain modules can't depend on each other, so this one can't point to a claim in Legal Matters. A Loss could point to Core's Safety Incident, which three of our designs already use. A flow could then send it the amounts. That needs a proper design, because some claims don't come from any incident.

**What stays out:** paying workers' compensation benefits, required filings to states and insurers, and forecasting losses. Outside firms and specialized systems do those.

**It fails the tests for an [everyday app](everyday-apps.md),** because one office uses it and it needs several other modules' facts. So it would be a domain.

## Smaller findings

### Booking places

- [New York City's schools](https://a856-cityrecord.nyc.gov/RequestDetail/20250522042) want one place to request space, get a permit and pay the fee, for about 1,800 schools. It would flag groups that owe money or broke the rules before.
- [Philadelphia](https://www.phila.gov/media/20260814101830/rfi-oit-simons-rec-venue-management-solution-project-2026-08.pdf) runs bookings and permits at one recreation center with binders and spreadsheets.
- Tulsa, Walnut Creek and Lathrop, California, and Lee County, North Carolina, also asked for recreation or booking software. I saw those only as search results.

Recreation programs and reservations is at priority 3 and has only a sketch.

### Event permits

[Tampa](https://media.governmentnavigator.com/media/bid/1766104220_12_18_2025-_26-P-00042.pdf) has five coordinators for 300 to 400 events a year on city property. They handle site plans, road closures, insurance, police details and billing. Its current system covers only the last step, and applicants can't see where they stand.

This is a permit with several offices reviewing it, so it belongs in Permits. [Event Management](everyday-apps.md#events) is for events the agency runs itself.

### Partners

These two support [Partner Relationships](everyday-apps.md#partners), which rested on one agency's request from 2018.

- [A New York agency, 2026](https://rfpplanet.com/sys-6351/stakeholder-relationship-management-soluti) wanted to track its relationships in every region, separate from the Dynamics system it uses for customers. It asked for each one's role, influence, region and link to the agency's initiatives.
- New York City Emergency Management asked for a shared database for its work with community coalitions [in March](https://a856-cityrecord.nyc.gov/RequestDetail/20260311023) and [again in September](https://a856-cityrecord.nyc.gov/RequestDetail/20260825021).

**Our sketch leaves region to round 2,** in Partner Coverage, and doesn't say what kind of partner an organization is or which initiative it's part of. I'd put all three on the relationship in round 1. I'd leave out "influence". It's an opinion about a person or group, and it could be released under a public records law.

### Volunteers and events

- [Broward County, Florida](https://www.cleat.ai/government/contracts/volunteer-management-software-as-a-service-saas-zz1o) wanted volunteer software for just four staff and over 200 volunteers. Santa Clarita, California, also asked in 2026. This is small work, which fits priority 3.
- Montana asked for one event system for all its agencies. New York City [renewed a custom one](https://a856-cityrecord.nyc.gov/RequestDetail/20250709027) for its preparedness talks, with controls against overbooking.

### Contracts

[Napa County, California](https://media.governmentnavigator.com/media/bid/1773065013_03-09-2026_ITS032601.pdf) tracks contracts in emails and shared drives. Agreements that bring in money, or cost nothing, stay with each department, so nobody sees them all. Contract Administration and Core's Agreement should cover the tracking, though I didn't test them against Napa's list. Nothing covers writing a contract from approved clauses, and I'd leave that to Word and specialized tools.

### Safety records at schools

[Prince George's County's schools](https://www.pgcps.org/contentassets/ffd6c2605ab4472a888c64f7db7996c2/rfp-pur-26-014-electronic-records-compliance-systems-final.pdf) track staff certificates, drills, inspections and badges mainly in Excel. We have a home for each, but in four modules. That's an argument for a page that shows what's about to expire across modules, not for a new app.

### Ones to leave out for now

| Work | Who asked | Why not |
| --- | --- | --- |
| Police officers' paid work for private clients | [New York City](https://a856-cityrecord.nyc.gov/RequestDetail/20260701043), for about 6,500 officers; Essex County, New Jersey | Scheduling, billing and pay, for one kind of agency. Vendors sell it. |
| Lost and found | Broward County, for its airport | Too small for a module. It could be a request type. |
| Police records, jails, health records, land records | Many | Already on the [left out](../domain-list.md#left-out) list |

## Federal agencies

*Added January 1, 2027.* I looked because the first search found almost nothing federal.

**Federal agencies ask for the same things we've already designed.** I found no new domain to add.

### What they're asking for

| Where it goes | Who asked |
| --- | --- |
| [Policy and directives](policy-and-directives-columns.md) | [Court Services and Offender Supervision Agency, 2026](https://sam.gov/workspace/contract/opp/54acd668b6a9406589d62f0e2462ecb3/view): one system to write, review, approve and keep every directive. [The Indian Health Service in Oklahoma, 2025](https://sam.gov/workspace/contract/opp/b52f8fb206da41489def5ef2769af7c2/view). |
| [Legal matters](correspondence-and-legal-columns.md) | [Federal law enforcement training centers, 2026](https://sam.gov/workspace/contract/opp/32f8e66bfbc54232922aaaad2a4eed6c/view): replace an outdated app its own staff built. [The Justice Department's antitrust division, 2025](https://sam.gov/workspace/contract/opp/850a07437ad547c6afd483ce2e719139/view). |
| [Public records](public-records-columns.md) | [The Navy, 2026](https://sam.gov/workspace/contract/opp/0449387aca1647a2b0cb5b1d7556a520/view). [Treasury, 2025](https://sam.gov/workspace/contract/opp/b305104e82c041fe985e65e9b9b215c1/view), which uses several tools today and wants one. |
| Records, legal files and holds together | [The board that runs federal employees' retirement savings, 2026](https://sam.gov/workspace/contract/opp/b2a14fde343545228daa4ef01279e0d4/view), tied to Microsoft 365 |
| [Audits](oversight-audits-ethics-columns.md) | Inspectors general at [Housing and Urban Development, 2026](https://sam.gov/workspace/contract/opp/d46166330f5e4faf957c0bc737f6ce68/view) and [Transportation, 2025](https://sam.gov/workspace/contract/opp/ca9b1b82854a46e3a5b3dad19c970041/view) |
| [Ethics](oversight-audits-ethics-columns.md) | [Housing and Urban Development's inspector general, 2026](https://sam.gov/workspace/contract/opp/4648634e99044937b6be489ea98f3e66/view): confidential financial disclosure reports |
| Investigations | [Energy's inspector general, 2026](https://sam.gov/workspace/contract/opp/a6450fed71174b8091545b8cd91bf59f/view): investigations and a hotline, for 150 or more users |
| [Correspondence and tasking](correspondence-and-legal-columns.md) | [The Army, 2025](https://sam.gov/workspace/contract/opp/2918d2b9ee664355bf006a93843cbd78/view): assignments to staff, for every service and other agencies too |
| [Personnel vetting](positions-hiring-vetting-columns.md) | [The National Archives, 2025](https://sam.gov/workspace/contract/opp/91da516480eb445893c68cfefe7e58f6/view): security records for about 10,000 people |
| Requests for a change at work because of a disability | [Justice, 2026](https://sam.gov/workspace/contract/opp/f571a8b052e54d27a416ef0e20c22ae1/view): one database for the department |
| Workforce | [The Office of Personnel Management, 2025](https://sam.gov/workspace/contract/opp/1505ef4b1f8240abbeeaa298ebfc4f09/view): positions, personnel actions and self-service for the whole government |
| [Strategic planning](strategic-planning-columns.md) | [The Army, 2026](https://sam.gov/workspace/contract/opp/f67211e40e014f2cbc2f0dc21c06216d/view): support for the system that tracks its goals and measures |
| [Budget](grants-and-budget-columns.md) | [Veterans Affairs, 2026](https://sam.gov/workspace/contract/opp/52acd1081697407f9d48aac62d425d9c/view): replace its budget tracking tool |
| [Environmental and historic review](../domain-list.md) | [Agriculture, 2026](https://sam.gov/workspace/contract/opp/3f4e9f17bcfa455e9ff74f46d135e830/view): sort, track and write up reviews, and read public comments |

### The everyday apps

| App | What I found |
| --- | --- |
| Events | [The Army's protocol office, 2025](https://sam.gov/workspace/contract/opp/0fe75fb19b934c179ef584b15dbd7576/view) is losing both its invitation site and Microsoft Access. It makes invitations, guest lists, programs and seating charts. |
| Partners | The [Bureau of Ocean Energy Management](https://sam.gov/workspace/contract/opp/946e867e3195415db1bcf9dfe091ae8e/view) is buying a tool for its relationships. The notice says little more. |
| Volunteers | [The Library of Congress, 2026](https://sam.gov/workspace/contract/opp/63fcee4b1a3e40bab815da8417a0d6b7/view) has to report volunteers' hours every year, and can't accept more than $10,000 in donated work. |
| Communications | Many buy news tracking, and [one](https://sam.gov/workspace/contract/opp/746f893f2eff48a09b0e423376a0b313/view) wanted a list of news contacts. None asked to track press questions. |
| Requests and ideas | Nothing, under any of the phrases I tried |
| Recreation | Several Air Force bases use recreation software. [One](https://sam.gov/workspace/contract/opp/f9fb49c7bcb14a9db7292d78a4b671bb/view) wanted a sign-in system that counts visits. |

### They already build on this platform

**This may matter more than the list above.** These are new federal contracts since January 2025 whose description names the product:

| Product | Contracts |
| --- | --- |
| ServiceNow | 342 |
| Salesforce | 304 |
| Power Platform | 69 |
| Power Apps | 53 |
| Dynamics 365 | 10 |

Some contracts name two of them, and some only buy licenses or training.

- **[The Nuclear Regulatory Commission](https://sam.gov/workspace/contract/opp/e38325ac7f4d4490af52bdc11886ac7d/view)'s human resources office** asked in August 2025 for help building apps on Dataverse. It's the closest match to our Workforce modules that I found, so I [read its request](#a-closer-look-at-the-nuclear-regulatory-commission).
- **[A Coast Guard office](https://sam.gov/workspace/contract/opp/8b6a2a89c205493ea92526019cb23cb1/view)** wants help moving its apps to Dataverse and training people across its units.
- **NASA** planned to renew Power Apps [for the whole agency](https://sam.gov/workspace/contract/opp/63a933f72bef430cabac963241edf8a2/view) in 2026.

**Ready-made tables could save offices like these a lot of work.** They already have the licenses and the skills.

### A closer look at the Nuclear Regulatory Commission

*Added later that day.* I read the file attached to [its notice](https://sam.gov/workspace/contract/opp/e38325ac7f4d4490af52bdc11886ac7d/view), and two public pages about how it trains and plans its staff.

**It's a real match, and not a list of features.** The notice asks companies about their experience. It wants help building apps with Power Apps, Power Automate, Power BI and Dataverse, for six areas of human resources. It was market research, and answers were due in 2025. I don't know whether a contract followed.

| What the notice names | What we have |
| --- | --- |
| Hiring | [Hiring](positions-hiring-vetting-columns.md), designed |
| Classifying jobs | [Positions](positions-hiring-vetting-columns.md), designed |
| Developing employees | [Learning](personnel-and-learning-columns.md#learning), designed |
| Managing performance | [Performance](performance-separations-retirement-labor-columns.md#performance), designed |
| Qualification programs | Mostly. [See below](#qualification-programs). |
| Workforce planning | **Almost nothing.** Positions leaves the staffing plan for a later round. *Changed later that day:* it has a [design](workforce-planning.md). |
| Connecting to the official personnel systems | **Nothing shared.** Each design says which facts come from another system, and none says how they get here. *Changed later that day:* one [design](data-from-other-systems.md) covers all of them. |
| Reports that show trends and forecasts | **Nothing.** We've designed no Power BI reports for any module. *Changed later that day:* the [first two](first-reports.md) are sketched. |
| Protecting personal facts | Hidden columns and roles in every design. An agency's own security review comes on top. |

#### Qualification programs

The commission's [rules for training inspectors](https://www.nrc.gov/reading-rm/doc-collections/insp-manual/changenotices/2025/imc1245.docx) make a good test of Learning. They're its own, from June 2025.

| What the rules ask for | Our design |
| --- | --- |
| Levels, where a basic one allows limited work under supervision | Yes. Each level is a credential, and one can require another. |
| 24 months to finish | Yes, Days For New People |
| Two years to qualify again after changing jobs | Yes, with a new assignment |
| Courses, study on your own, and practice on the job, each signed off | **Partly.** A learning path can list an activity that isn't a course. Nothing records that one person finished it. |
| Credit for earlier experience, with the reason written down | **Partly.** A person can be excused from a whole requirement, and not from one activity. |
| Taking a course out of order, with permission | Yes, the waiver on Training Enrollment |
| A board of at least three people that says yes, try again or no | **No** |
| A signed memo, kept as proof | Yes. The credential points to the document. |
| Refresher training, or the qualification lapses | Yes, Certificate Renewal. I didn't read the appendix with the details. |

**Two columns fix the two partial ones:**

| Table | New column | Type | Notes |
| --- | --- | --- | --- |
| [Training Completion](personnel-and-learning-columns.md#training-completion) | Learning Path Course | Lookup | The activity that was finished, when it isn't a course |
| Training Completion | Credit Reason | Long text | Why earlier experience counts. Required when the method is Prior Learning Assessment. |

Verified By already holds who signed it.

#### Workforce planning

In 2017, [Congress's auditors](https://www.gao.gov/products/gao-17-233) told the commission to set goals for the size and skills of its workforce, track what its people can do, and train its managers in planning. The page says all three are done:

- It now forecasts its work five years ahead, and the skills it will be short of.
- Staff rate their own skills for their job every year, and managers see the gaps.

**We have a list of skills in Core, and nothing that says who has them.** Learning leaves skill gaps for its third round, and Positions does the same with the staffing plan. The [new design](workforce-planning.md) covers both.

### What they ask for that we can't answer yet

- **Proof of security.** At least five of the notices I read mention FedRAMP, the federal security review of cloud products. Our modules run inside an agency's own Microsoft environment, and I haven't checked what that means for the review.
- **A policy system that asks questions.** The offender supervision agency wants to check that staff understood a directive, not only that they read it. Our design stops at reading.
- **Work offline.** Housing and Urban Development's auditors want to review files without a connection.

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Add Risk and insurance to the domain list,** at priority 2, for both projects. *Approved.* Design it before naming any columns. The [design](risk-and-insurance.md) is written.
2. **Raise Recreation programs and reservations from priority 3 to 2,** and design it after Risk and insurance. *Approved.* The [design](recreation.md) is written.
3. **Add event permits to the Permits design** as a variation, and test the design against Tampa's request. *Approved,* and [tested](regulatory.md#a-variation-event-permits). The test added one table.
4. **Put region, kind of partner and initiative on Partner Relationship** in round 1, when its columns are written. Leave out influence. *Approved.*
5. **Leave out the rest:** officers' paid work, lost and found, and writing contracts from clauses. *Approved.*
6. **Add no new domain from the federal search,** and keep Environmental and historic review at priority 3. *Approved.* One agency asked, and it wants rules written as code, which isn't something tables can do.
7. **Look for the first trial among federal offices that already build on Power Platform,** starting with human resources. *Approved.* It doesn't commit us to contact anyone.
8. **Leave seating charts out of Event Management,** and keep the guest list and replies. *Approved.* A chart is a drawing tool, and the Army's office is the only one I found asking.
9. **Add the two columns to Training Completion.** *Approved.* Many jobs are learned partly on the job, so this isn't only for inspectors.
10. **Design workforce planning next in Workforce:** the staffing plan, the forecast and who has which skills. *Approved.* Two approved designs already put parts of it off, and it spans both. The [design](workforce-planning.md) is written.
11. **Leave qualification boards out for now,** until a second agency needs one. *Approved.* The board's memo can be the credential's document.

## What hasn't been checked

- **The other federal attachments.** Most requirements are in files I didn't download. I've read only the Nuclear Regulatory Commission's.
- **How that commission plans its workforce today.** Its inspector general audited the process in 2022, and I couldn't open the report. I read only a summary page from Congress's auditors.
- **Its training journals.** I read the main chapter, and not the appendices with each activity.
- **Some federal contract counts.** USAspending.gov stopped answering, so I have none for property, fleet, records, time, events or volunteers.
- **Words I didn't think of.** A notice counts only if it uses the exact phrase I searched for.
- **Whether the listed bids are still open,** or what most of them ask for. I saw only titles for most.
- **Policy management, meeting agendas and public comment.** One search on policy management found no government request for it.
- **The library.** Nobody has compared these requests with its domains.
