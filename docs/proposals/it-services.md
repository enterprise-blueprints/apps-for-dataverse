# Design: IT services

[Backlog](../backlog.md) · [System authorization](system-authorization.md) · [Agency property](agency-property.md) · [Correspondence and Legal matters](correspondence-and-legal-matters.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 30, 2026, for the backlog.** **The maintainer approved its recommendations on December 30, 2026.** Nothing here is built. The domain is new to the library. The apps have a start in IT Service Management. The System authorization design split that module and left eight tables for this page. *Added December 31, 2026:* the [columns](it-services-columns.md) are written and wait for review.

**IT services** is the work an IT office does for the agency's own staff. It covers asking for equipment, software or help, giving and removing access to systems, counting software licenses, and dealing with outages.

## In short

- **The Technology foundation holds up, with one addition.** A planned change to a system matters to both the IT office and the security office, so its record moves down there.
- **Access is the part to get right.** Auditors keep finding that people who left still have accounts, and that nobody reviewed who has access to what.
- **One request form replaces two.** Today a new employee's laptop and accounts are two kinds of request in two sets of tables.
- **IT Service Management keeps five of its eight tables, drops three and gains seven.** That makes 12, in three rounds.
- **It suits a small IT office.** A large one probably has a finished product, and this wouldn't replace it.

## What the rules say

I found federal rules for the lists an agency has to keep, and none for how it runs a help desk.

| Topic | Federal agencies | State and local |
| --- | --- | --- |
| List the systems | [Every system](https://www.law.cornell.edu/uscode/text/44/3505), and what each connects to, updated at least once a year | Washington keeps a [statewide list](https://sao.wa.gov/sites/default/files/audit_reports/PA_Controls_to_Manage_Outdated_Computer_Applications_ar-1033149.pdf) |
| Count software licenses | A list covering [80 percent](https://www.law.cornell.edu/uscode/text/40/11302) of what the agency spends on them, with how much each is used | Not found |
| Buy technology | At the large agencies, the chief information officer [approves the contract](https://www.law.cornell.edu/uscode/text/40/11319) first | Varies |
| Remove access | Each agency [sets its own deadline](https://csf.tools/reference/nist-sp-800-53/r5/ps/ps-4/) for when someone leaves | Also set by policy: two days at one Illinois university, seven at Guam's hospital |
| Review access | [On a schedule the agency sets](https://csf.tools/reference/nist-sp-800-53/r5/ac/ac-2/) | The same |
| List uses of AI | [Every year](https://www.whitehouse.gov/wp-content/uploads/2025/02/M-25-21-Accelerating-Federal-Use-of-AI-through-Innovation-Governance-and-Public-Trust.pdf) | [Connecticut](https://www.cga.ct.gov/2026/rpt/pdf/2026-R-0146.pdf) lists every system that uses it, and publishes the list |

## What goes wrong

**People leave and their accounts don't close.** This was the most common finding by far:

| Where | What auditors found |
| --- | --- |
| [Southern University System, Louisiana, 2026](https://wisevoter.com/world/us/la/2026/11/30/southern-university-system-delayed-employee-access-deactivation) (news report) | 45 percent of people who left kept access for between three and 257 days. It was the second year in a row. |
| [Northern Illinois University](http://www.auditor.illinois.gov/Audit-Reports/Compliance-Agency-List/NIU/FY24-NIU-Comp-Digest.pdf), fiscal 2024 | Three of six people checked kept access to the finance system for up to 182 days too long |
| [DeKalb County, Georgia, Probate Court](https://dekalbcountyga.gov/sites/default/files/2026-07/Final%20Report%20-%20Audit%20of%20Termination%20and%20Transfer%20of%20Employees%20Process-%20Probate%20Court-IA-2022-077-IT.pdf) | All six people checked kept access to the case system for three to 104 days. People who changed jobs kept theirs too. |

**One cause is easy to miss.** A [Louisiana college](https://lla.la.gov/publicreports.nsf/0/db541040f9efdf98862587f2005b1ddb/$file/00026012a.pdf) held back the date someone left so HR could process their final pay. IT was waiting for that date, so the accounts stayed open.

**Reviews can't be shown to have happened.** [Guam Memorial Hospital's auditors](https://www.gmha.org/wp-content/uploads/Finance_Folder/Financial_Audit_Reports/FY2026/GMHA-FY25-ML-Final-07.16.2026.pdf) couldn't tell in 2026 whether anyone had done the access reviews its policy requires.

**The list of systems has holes.** Washington's auditor looked at 5,904 applications on the state's list. For 43 percent, nobody had recorded when they started.

**Someone changes something and nobody notices.** In 2026, [North Carolina's auditor](https://www.auditor.nc.gov/documents/reports/infosystems/isa-2026-558/open) traced Rocky Mount's late utility bills to changes in the billing schedule that nobody had approved or spotted.

**Help is slower than promised.** [New York City's hospital system](https://comptroller.nyc.gov/wp-content/uploads/documents/SI17_079A.pdf) took more than twice its own target to fix the more urgent problems with one hospital's records system, in a 2018 audit. In [San Diego's 2021 survey](https://www.sandiego.gov/sites/default/files/21-013_audit_of_it_service_delivery_effectiveness.pdf), staff liked the IT office overall, but 22 percent said their problem generally wasn't fully fixed.

**A list is only as good as its question.** New York State's first list of AI uses had [13 of about 100 agencies](https://www.route-fifty.com/artificial-intelligence/2026/07/new-york-struggling-track-its-own-ai-use/415113/) on it. It left out the facial recognition its motor vehicle office has used since 2010.

**One fix worth copying:** Southern University now closes accounts with a job that runs every day and reads the date each person left. Nobody has reported yet whether it works.

## What agencies ask for

| Who | What they want |
| --- | --- |
| [Ann Arbor, Michigan, 2026](https://www.a2gov.org/media/b2gno2i0/rfp_26-38_document.pdf) | One place for staff to report problems, ask for things and see where their request stands. A catalog, help articles, approval for changes, and a map of how systems relate. IT staff can change it without the vendor. |
| [Tampa, 2025](https://media.governmentnavigator.com/media/bid/1740774942_2025-02-28_25-P-00113.pdf) | The same, plus approvals by department, budget checks, and warnings when licenses are running out or barely used |
| [Los Angeles County, 2025](https://media.governmentnavigator.com/media/bid/1746833643_01_RFP_ESMS_5825.docx.pdf) | Separate parts for the catalog, requests, incidents, major incidents, underlying problems, help articles, changes and assets. It has to be able to serve HR and facilities too. |
| [Kentucky's community colleges, 2025](https://opportunity-to-bid.kctcsweb.com/storage/735/RFP-0333.pdf) | Tickets that can move between colleges, equipment tied to tickets, promised times, surveys, and warnings about tickets nobody is working on |

**They agree on the shape:** a catalog, a request, a problem to fix, a change and the equipment. IT Service Management has the first two. It has nothing for an outage, an underlying cause or a change.

**None of the four asks for help reviewing access,** though auditors keep raising it. Los Angeles County only makes its vendor review who can get into the new system. That's a reason to build this part well.

## What the library should cover

People: the employee, their manager, the help desk, the system owner, the security officer, the license manager, and the chief information officer.

| Process | Steps |
| --- | --- |
| Ask for something | Pick it from a list, get the approvals, deliver it, check that it worked |
| Get help | Report a problem, sort it by how urgent it is, fix it, confirm it with the person |
| Give and remove access | Ask, approve, turn on, change when the job changes, turn off when the person leaves |
| Review access | List who has what, ask the owner about each person, remove what isn't needed |
| Manage licenses | Record what was bought, compare it with what's used, decide before it renews |
| Change a system | Say what and why, weigh the risk, plan how to undo it, approve, do it, check it |
| Handle an outage | Spot it, tell people, restore the service, find the cause, stop it from happening again |

**What stays out:**

- **Cyberattacks.** The security office's tools handle those.
- **Laptops and other equipment,** in [Asset Management](agency-property.md). A request can lead to one.
- **Buying software and hardware,** in Acquisition.
- **Building new systems,** in Project Tracking.
- **Watching servers and networks.** Other tools do that.
- **The public's questions,** in Contact Center.

## The Technology foundation gains one table

The [foundation](system-authorization.md#a-technology-foundation) has seven tables. The System authorization design also has a System Change Review in its last round, which asks whether a planned change needs a new security approval.

**That's the same change the IT office plans and carries out.** Domain modules can't see each other's records, so two modules would each type it in. I'd replace the review with one record in the foundation:

**System Change** holds one planned change to a system: what and why, how risky it is, who it affects, how to undo it, when it's planned, who approved it, whether it was an emergency, and how it went. The security office answers through Core's [Review Request](correspondence-and-legal-matters.md#core-one-table-for-asking-another-office), and says there whether a new approval is needed.

**IT System also gains a few columns:**

- when someone last confirmed the entry is right, and who
- whether the system uses AI, and whether that helps decide something about a person
- when the AI's effects were last assessed

**That isn't AI governance,** which [stays on hold](../domain-list.md). It answers the question the laws ask, on a list the agency keeps anyway.

## IT services, in three rounds

The module stays in `operations/it-service-management`.

| Round | Record | What it holds | Where it comes from |
| --- | --- | --- | --- |
| 1 | IT Catalog Item | One thing staff can ask for: who can ask, who approves, who delivers it | Kept |
| 1 | IT Request | One request or report of a problem: who it's for, how urgent it is, who's working on it, and whether it was solved | IT Service Request |
| 1 | IT Request Item | One thing asked for. It can be equipment, software or access, with its own yes or no. | IT Service Request Item |
| 1 | IT Entitlement | One kind of access to one system: what it allows, how risky it is, who approves it, how often it's reviewed | Kept |
| 1 | IT Access Assignment | One person's access: who approved it, when it started, when it ends, and when it was really turned off | IT Entitlement Assignment |
| 2 | Access Review | One round of checking one system: who reviews it, when it's due, when it was finished | New |
| 2 | Access Review Item | One person's access in that round: keep, change or remove, who said so, and when it was done | New |
| 2 | Software License | What was bought: how many, the cost, the agreement, when it renews, and how many were in use on what date | New |
| 3 | Service Target | How fast to answer and to fix, by kind and urgency, and the dates the target is in force | New |
| 3 | IT Request Pause | One stop of the clock, such as waiting for the person to reply, with the reason | New |
| 3 | Service Outage | One outage: the systems, when it started, when it was found and fixed, who was affected, and the change that caused it, if one did | New |
| 3 | Known Problem | One cause behind many requests: what's wrong, how to get by, and the change that will fix it | New |

**Three tables go:**

- **IT Access Request and its items.** An access request is a request with a line for each kind of access. The approvals were typed into columns that allow only a manager and a security reviewer.
- **IT Catalog Item Technology.** It lists the technologies behind a catalog item, and nothing uses it.

**Reused, not rebuilt:**

- **A manager's or security officer's opinion** is a Review Request. The line keeps the final yes or no.
- **What someone has to give up when they leave** is Core's [Item Held](agency-property.md#how-the-clearance-list-learns-what-someone-holds).
- **Help articles** are in the shared Knowledge Management feature.
- **An exception to a security rule** is Core's Risk Acceptance.

**Why not one request table for IT, HR and facilities?** Los Angeles County wants that. But Facilities already has its Maintenance Request, and HR's requests lead to personnel actions. An agency that wants one front door can use a page with links to each. Request Tracker stays as it is, for teams with no module of their own.

**Billing other offices** stays out. The [Facilities design](facilities-maintenance-and-fleet.md) asked whether its Internal Charge would be needed here. I found no request for it, so it can stay where it is.

**Who sees what:** everyone sees their own requests and access. A manager sees their team's. A system owner sees who can use their system. The full list of who has high-risk access is only for the IT and security offices, because it would help an attacker.

## Rules to build in

1. **Start from the last day someone works,** not the day HR finishes the paperwork. The Separations design already watches for the request to leave.
2. **Record when access was really turned off,** apart from when it should have been. That's what every auditor compares.
3. **Treat a new job like a departure.** Ask the new manager what to keep, and remove the rest.
4. **Use one Item Held for each account,** not one for each permission. Otherwise someone's clearance list has 40 lines about IT.
5. **Nobody reviews their own access.**
6. **"Remove" isn't finished until it's off.** A review stays open until then.
7. **Temporary access needs an end date,** and turns off on it.
8. **Compare licenses bought with licenses used 90 days before they renew.**
9. **Ask the owner once a year whether a system's entry is right.**
10. **The person who asked decides whether it's fixed.** Closing a request without asking hides the problem San Diego found.
11. **An emergency change can skip the approval, not the record.** Review it within days.

**The license question, a fifth time.** Every employee needs to ask for help, and most won't have a license to open the app. Three of the four requests want a page where staff can do that. Five designs now wait for the same test, so it should happen before any of them is built. *Changed December 30, 2026:* a [form](staff-without-a-license.md#one-shared-table-staff-question) answers this, once its test passes. Seeing your own requests waits for a staff website.

## What the module wouldn't do

- **Turn accounts on and off.** It tells someone to do it and records that they did. A flow could do it later.
- **Find software on people's computers.** A license count comes from another tool or is typed in.
- **Replace a finished product.** An agency that has one could still use the access and license records.

## What it does to the patterns and the build order

- **The foundation test worked.** Two modules need the same system and the same change. Both belong below them.
- **System Authorization goes from 10 tables to nine,** and the foundation from seven to eight.
- **System Change comes with the first of the two modules that needs it.**
- **Add step 17: IT services,** after the Technology foundation in step 13. Item Held and Review Request are built well before that.

## Library changes

| Change | Why |
| --- | --- |
| Add the domain, as outlined above | It doesn't exist |
| Share the system and the change with System authorization | Both domains work on them, and neither is in the library yet |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Put System Change in the Technology foundation,** in place of System Authorization's System Change Review. *Approved.* This changes an approved design.
2. **Merge access requests into IT requests,** and drop three tables. *Approved.*
3. **Add access reviews, with a record for each person reviewed.** *Approved.*
4. **Add Software License.** *Approved.* The other choice is to count licenses in Asset Management, which the property design left out.
5. **Add outages, known problems, targets and pauses, last.** *Approved.*
6. **Record on IT System whether it uses AI,** and leave the rest of AI governance on hold. *Approved.*
7. **Keep IT requests apart** from Facilities, HR and Request Tracker. *Approved.*
8. **Keep Internal Charge in the Property foundation.** *Approved.*
9. **Aim it at small IT offices,** and don't try to match the finished products. *Approved.*
10. **Add it as step 17** of the build order. *Approved.*

## What hasn't been checked

- **Whether Microsoft's own tools already do part of this.** Microsoft Entra has access reviews and requests for the systems it controls. Look at those before building round 2.
- **Federal license audits.** One in 2026 looked at the Department of Veterans Affairs, but I couldn't open it.
- **Southern University's audit itself.** I read a news report about it.
- **State laws on AI lists,** other than a summary of Connecticut's.
- **How many small agencies run without a product.** I assumed there are enough to make this worth having.
- **A nightly check between access and Item Held.** Nothing was tried in Dataverse.
