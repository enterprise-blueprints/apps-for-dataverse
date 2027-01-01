# Design: Emergency management and continuity

[Backlog](../backlog.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 29, 2026, for the backlog.** **The maintainer approved its recommendations on December 29, 2026.** *Added December 31, 2026:* the [columns](emergency-and-recovery-columns.md) are written and wait for review. Nothing here is built. The domain is new to the library. The apps have a start in the Operational Excellence module, which has exercises, and in Core, which has an after-action report. This page covers what the rules say, what goes wrong, what the library should cover and what the module would hold.

The domain has three parts:

- **Getting ready:** plans, exercises, and fixing what they turn up.
- **Continuity:** keeping the agency's own most important work going when its building, systems or people aren't available.
- **Response:** opening an operations center, asking for help and tracking it.

## In short

- **Every agency needs the first two parts.** Only an emergency management office runs an operations center, and it may have to use its state's system. So response comes last.
- **The clearest gap is after the event.** Agencies write good reports, and then nobody can show what was fixed.
- **Core gains one record, Emergency.** Contracts, timesheets, equipment and later disaster aid can all point to it, so costs can be added up by disaster.
- **It's a new module of 20 tables, in three rounds.** *Changed December 30, 2026:* 19, since improvement items use Core's [Corrective Action](internal-controls.md#core-one-record-for-fixing-what-was-found). Four of Operational Excellence's tables feed it. The rest wait for Internal controls.
- **It won't dispatch anyone, send alerts or draw live maps.** It records what was decided, and when.

## What the rules say

### Plans and exercises

| Who | Rule |
| --- | --- |
| [Washington](https://app.leg.wa.gov/WAC/default.aspx?cite=118-30-060) cities and counties | Update the plan at least every five years, and test it at least every five years in an exercise or a real activation. The current head signs it. |
| [Goochland County, Virginia](https://goochlandfire-rescue.org/wp-content/uploads/2026/05/Goochland-EOP-Base-Plan-Final-2025-v1.pdf) | Adopt the plan again every four years, and update and test it every year |
| Any community that wants [federal mitigation grants](https://www.law.cornell.edu/cfr/text/44/201.6) | Have an approved hazard mitigation plan, made with the public |
| [Washington's after-action reviews](https://app.leg.wa.gov/RCW/default.aspx?cite=38.52.070) | Look at how well safety messages reached people, and tell the state what got in the way |

### Continuity

Federal agencies follow a set of continuity directives. I worked from the Energy Department's [order of August 2026](https://www.energy.gov/documents/doe-o-150-1-ccontinuity-programs2026-07-23pdf), which carries them out for its own offices:

- Certify each year that the office has a continuity plan, and hold a yearly exercise that moves people to another site.
- Be able to work from the other site for at least 30 days.
- After a real activation, account for the continuity team within 12 hours, and for everyone else in the affected area within five days.
- Set up the fixes within 45 days of the final report on an exercise or event.
- Keep lists of essential functions, who takes over from whom, and which records are needed.

### Response

| Topic | Rule |
| --- | --- |
| Declaring a local emergency | In [Florida](https://www.flsenate.gov/Laws/Statutes/2025/252.38), it lasts seven days and can be extended seven at a time. It lets the local government set aside some purchasing rules. |
| Asking for a federal disaster declaration | The governor asks [within 30 days](https://www.law.cornell.edu/cfr/text/44/206.36) of the event, and can appeal a denial [within 30 days](https://www.law.cornell.edu/cfr/text/44/206.46) |
| Help from another state | The two states can agree [by word of mouth](https://mil.wa.gov/asset/6920a34ed8674/EMAC-Operations-Manual-2023.pdf), but have to sign within 30 days |
| Working together | Washington's plans must use the [incident command system](https://app.leg.wa.gov/RCW/default.aspx?cite=38.52.070). It has [standard forms](https://training.fema.gov/emiweb/is/icsresource/icsforms/) for objectives, assignments, logs and requests. |

## What goes wrong

**Plans are old, and people don't know their part.** California's [State Auditor](https://www.auditor.ca.gov/reports/2025-114/) looked at the Palisades and Eaton fires of January 2025:

- The Los Angeles County Sheriff had last updated its emergency procedures 20 years earlier. They still gave it duties the county had moved to another office in 2020.
- The Los Angeles police didn't write a required traffic plan, because staff thought it was the fire department's job.
- Sierra Madre had no adopted citywide emergency plan.

**Lessons don't get fixed.** The same auditor checked 12 recommendations from three of the after-action reports. Only two were done or settled 18 months later, and there was no public plan for the rest. In 2020, federal auditors said FEMA had no formal way to track lessons and fixes, as a [2026 summary for Congress](https://www.everycrsreport.com/files/2026-07-21_IF11879_21612effeba03f3a835024e73be0adf33fd99ff8.html) recalls.

**Alerts come late, or not at all.** Three evacuation areas in the Palisades fire never got a phone alert. In the Eaton fire, one zone never did, and nine groups of zones got one only when the fire was within half a mile.

**Help sits idle, and gets paid for.** One staffing firm billed [Illinois](http://www.auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Performance-Audits/2026_Releases/26-IEMA-OHS-Contracts-Staffing-Perf-Full.pdf) $220.3 million over two years. Of that, $78.5 million was for time on standby.

**Costs can't be proved.** Louisiana's auditors questioned 19 percent of the $1.81 billion in disaster costs they checked in a year, [mostly for missing paperwork](https://www.wafb.com/2026/09/28/state-audit-flags-345m-disaster-reimbursement-paperwork-gohsep-works-resolve-exceptions/).

## What agencies ask for

| Who | What they want |
| --- | --- |
| [Somerville, Massachusetts, 2026](https://s3.amazonaws.com/somervillema-live/s3fs-public/2026-05/RFP%2026-78%20Emergency%20Management%20Online%20Platform.pdf) | One system for everything: incidents with a log, forms, status boards and live maps; alerts; staff qualifications, training and an exercise planner; equipment; and cost recovery |
| [Florida's emergency agency](https://www.bidnetdirect.com/florida/solicitations/open-bids/statewide/WebEOC/443957940312) | Support for the product it already has, WebEOC: activations, requests from start to finish, situation reports and action plans |

**I found only these two that fit,** so the response part also leans on county plans from Virginia and [Wisconsin](https://cms2.revize.com/revize/eauclairecountywi/Documents/Departments/Emergency%20Management/Plans/EOP_20252027Redacte.pdf?t=202509150958170&t=202509150958170).

**Those plans show a real limit.** Goochland County uses the copy of WebEOC that Virginia provides, and has to send the state its requests through it. Eau Claire County does the same in Wisconsin. A second system would mean typing things twice. The first two rounds don't have that problem.

## What the library should cover

People: the emergency manager, the elected or appointed official who declares, the office with a duty in the plan, the exercise planner, the operations center's staff, the continuity lead, and mutual aid partners.

| Process | Steps |
| --- | --- |
| Plan | Study the hazards, write the plan, give each office its duties, adopt it, review it |
| Exercise | Pick what to test, set objectives, run it, rate each objective |
| Improve | Hold the review, list what to fix, assign it, prove it's fixed, tell the public |
| Keep essential work going | List the functions, what each one needs and who takes over; activate, account for staff, return to normal |
| Declare and activate | Declare, open the center, staff it, extend or end the declaration |
| Coordinate a response | Set objectives for each period, log events, report the situation, warn the public |
| Get and return resources | Ask, approve, find a source, track it, release it, keep the proof of cost |

**What stays out:**

- **Damage assessment, aid to people and repayment of costs,** in Disaster assistance and recovery, a priority 2 domain. This domain hands it the emergency, the declaration and the cost records.
- **911 calls, dispatch and police or fire records.**
- **Injuries to staff,** in Workplace safety.
- **IT outages and cyberattacks,** in IT services, unless they're serious enough to activate a plan.
- **A list of residents who need help to evacuate.** California's auditor suggests requiring cities and counties to do more for them. But the state's emergency office advises against voluntary lists, partly because few people sign up and those who do may count on help that doesn't come.

## Core: one new table

**Emergency** would hold one disaster, emergency or planned event: its name, the kind of hazard, the dates, the area, its status, and the federal disaster number if there is one. A storm and the flood after it can share a parent.

**Why Core?** The [test for sharing](../design-conventions.md#shared-patterns) is three domains that need the same fields, and something gained from having the rows together. Contracts, Time and travel, Asset Management, Grants and Disaster assistance would each add a lookup to their own cost records. Then anyone can add up what a storm cost. Today every module would type the storm's name.

**It also means no foundation is needed yet.** Disaster assistance can share the emergency through Core.

**One table leaves Core.** After Action Report is there now, but only Operational Excellence uses it. It fails the same test, so it should move to this module.

## The Emergency Management module

A new module in a new `safety/` folder.

| Round | Record | What it holds | Where it comes from |
| --- | --- | --- | --- |
| 1 | Emergency Plan | One plan or annex: its type, the version, who adopted it and when, and the next review | New |
| 1 | Plan Duty | One thing the plan expects, the office that does it, a backup, and when that office last confirmed it | New |
| 1 | Exercise | One exercise: the type, the plans it tests, the scenario and the dates | Operational Event |
| 1 | Exercise Objective | What it tests, how well it went, and what the evaluator saw | Operational Event Objective, merged with Outcome |
| 1 | Exercise Participant | Who took part, and as what | Operational Event Participant |
| 1 | After-Action Review | What went well and what didn't, for an exercise or a real emergency | Core's After Action Report |
| 1 | Improvement Item | One thing to fix: the office, the due date, whether it was accepted, the proof, and whether the public can see it | New. *Changed December 30, 2026:* uses Core's [Corrective Action](internal-controls.md#core-one-record-for-fixing-what-was-found) instead. |
| 2 | Essential Function | Work that can't stop: the office, how soon it has to be back, and where it can move | New |
| 2 | Function Need | One thing it depends on, such as a system, record, supplier or team, and what to do without it | New |
| 2 | Succession Entry | Who takes over a role, in what order, and what they can sign | New |
| 2 | Staff Check-In | Whether one person has been reached, when, and whether they can work | New |
| 3 | Emergency Declaration | Who declared, when it ends, the powers used, each extension, and any request to the state or federal government | New |
| 3 | Activation | One opening of the operations center: its level, whether it's real or an exercise, and when it opened and closed | New |
| 3 | Activation Assignment | One person in one position for one shift | New |
| 3 | Operational Period | The action plan for one stretch of time: the objectives, and who approved them | New |
| 3 | Situation Report | One numbered report: what's known, and when it went out | New |
| 3 | Activity Log Entry | One thing that happened: when, who recorded it, and in which position | New |
| 3 | Resource Request | What's needed, how many, where, by when, how urgent, and who approved it | New |
| 3 | Resource Assignment | What was sent to fill it: the source, the agreement, arrival, release, hours used and on standby, and the cost | New |
| 3 | Public Alert | One warning: the area, the message, the channel, when it was decided and when it went out | New |

**Rules to build in:**

1. **Ask each office to confirm its duties** when a plan changes, and once a year. That's what Los Angeles was missing.
2. **Open a review when an exercise ends or an activation closes.** Don't leave it to memory.
3. **Don't close an improvement without proof,** and keep the reason when an office turns one down.
4. **Warn before a declaration runs out,** and before the 30 days to ask for federal help end. The days are data, because each state sets its own.
5. **Never edit a log entry.** Correct it with a new one.
6. **Keep exercises apart from the real thing,** in every list and total.
7. **Flag resources on standby,** so someone decides whether to keep paying for them.
8. **Show areas with an evacuation order and no alert.**
9. **Collect proof of cost as it happens:** who, what hours, which equipment, and the invoice.

**Who sees what:**

- **Plans** can show weak points, so they aren't open to everyone. An office always sees its own duties.
- **Staff check-ins** hold where people are and how to reach them. Only the continuity team sees them, and they're deleted on a schedule.
- **Improvement items marked public** are the only ones a portal could show.

**Reused, not rebuilt:**

- **Mutual aid agreements:** Core's Agreement, with the [columns added December 30, 2026](money-in-and-out.md#what-changes-in-cores-agreement).
- **Training and qualifications:** Core's Credential Assignment.
- **Work to do on an improvement:** Core's Action Item.
- **Equipment the agency owns:** Asset Management.
- **Adoption by a council or board:** Core's [Formal Decision](boards-and-commissions.md#core-one-new-table-and-a-wider-one).
- **Rosters for a long event:** the Shift Scheduling feature.

## What happens to Operational Excellence

Four of its 11 tables come here: the event, objective, outcome and participant. The other seven aren't about emergencies.

| Tables | Where they'd go |
| --- | --- |
| Finding, Recommendation, Inspection, Readiness Assessment, Operational Item | Wait for Internal controls, priority 2 |
| Operational Incident | Wait too. Its types are equipment failures, safety and quality, which suit Workplace safety, IT services or Internal controls. |
| Operational Impact | Wait. It collects staff ideas and savings, and no domain on the list covers that. |

The module keeps those seven until then, and retires once they have homes.

## What the module wouldn't do

- **Send alerts.** Phone and broadcast warnings go through a national system with its own approved software.
- **Draw live maps or track vehicles.** It keeps a place and an area name.
- **Replace the state's system.** Where the state requires its own, use rounds 1 and 2.
- **Work without a connection.** Paper copies of the standard forms are still the backup, and the plan should say so.
- **Prepare federal repayment claims.** That's Disaster assistance.
- **Give the public a website.** People could report damage, find a shelter, offer to volunteer and follow what's been fixed. That goes on the [list for portals](../backlog.md#portals).

**I'd say plainly that round 3 needs a real test before anyone relies on it.** An operations center can't wait for a slow screen, and nobody has tried this design under load.

## What it does to the patterns and the build order

- **A new pattern: naming the emergency on a cost.** Core's Emergency answers it.
- **Fixing what was found** comes up for the third time: corrective actions in Oversight, milestones for security weaknesses in IT Service Management, and improvement items here. They may deserve one shared record. Internal controls is where they'd meet, so I'd decide it there.
- **Review again each year** gets another case, the plan. It stays a date and a task.
- **Add step 11: Emergency Management.** Its first round needs only Core, so it could go earlier if you want something small.
- **Build Emergency in Core with round 1,** and add the lookups to other modules as each is built.

## Library changes

| Change | Why |
| --- | --- |
| Add the domain, as outlined above | It doesn't exist |
| Add an emergency to the shared records, and name it on contracts and grants | Costs have to be totaled by disaster |
| Separations and Personnel: nothing | Staff check-ins only need the person |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Build a new Emergency Management module** in a `safety/` folder, not a bigger Operational Excellence. *Approved.*
2. **Put Emergency in Core.** *Approved.*
3. **Move After Action Report out of Core** and into the module. *Approved.*
4. **Build plans, exercises and improvements first,** then continuity, then response. *Approved.*
5. **Give each plan a list of duties,** confirmed by the office that has them. *Approved.*
6. **Merge the exercise's outcomes into its objectives.** *Approved.*
7. **Include continuity here,** not as a domain of its own. *Approved.*
8. **Record public alerts without sending them.** *Approved.*
9. **Leave damage, aid and repayment to Disaster assistance.** *Approved.*
10. **Leave Operational Excellence's other seven tables alone** until Internal controls is designed. *Approved.* [It now is](internal-controls.md#what-happens-to-operational-excellence), and the module retires.
11. **Add the module as step 11** of the build order. *Approved.*
12. **Decide whether to share one record for fixing what was found.** *Approved December 30, 2026.* It's [Corrective Action, in Core](internal-controls.md#core-one-record-for-fixing-what-was-found).

## What hasn't been checked

- **The federal continuity directives and exercise guidance themselves.** FEMA's site wouldn't let me read it, so I used the Energy Department's order and other agencies' documents.
- **Whether federal disaster law has changed.** Several bills in 2026 would change the deadlines. I didn't find one that passed.
- **Louisiana's audit report.** I read a news story about it.
- **State rules beyond Washington and Florida.**
- **Security rules on response plans,** such as which ones public records laws protect.
- **Speed and offline use.** Nothing was tried in Dataverse.
