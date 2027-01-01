# Design: System authorization and security compliance

[Backlog](../backlog.md) · [Internal controls](internal-controls.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Patterns across domains](../patterns.md) · [List of domains](../domain-list.md)

**Written December 30, 2026, for the backlog.** **The maintainer approved its recommendations on December 30, 2026.** Nothing here is built. The domain is new to the library. The apps have a start in IT Service Management. *Added December 31, 2026:* the [columns](system-authorization-columns.md) are approved.

**System authorization** is how an agency decides that a computer system is safe enough to use. Someone writes down how the system is protected and someone else tests it. Then a senior official accepts the risk that's left. After that, the agency keeps checking and fixes what it finds.

## In short

- **The new Corrective Action record passes its test.** It holds the fix for a security weakness without any new columns. The weakness itself stays in this module.
- **Risk Acceptance should move to Core.** Agencies here accept risks as often as they fix them.
- **IT Service Management splits in three:** a Technology foundation that holds the list of systems, a new System Authorization module, and IT services, which keeps the rest.
- **System Authorization has 10 tables, in three rounds.** *Changed December 30, 2026:* [nine](it-services.md#the-technology-foundation-gains-one-table). Three come from IT Service Management. Weaknesses, exceptions and approvals come first, because agencies have them even without a formal approval process.
- **It isn't a scanner.** Security tools find the holes. This records the ones that weren't fixed in time, and who decided what.

## What the rules say

| Topic | Federal | States |
| --- | --- | --- |
| Know your systems | [A list](https://www.law.cornell.edu/uscode/text/44/3505) of major systems and what they connect to, updated every year | Virginia has agencies [classify each system](https://www.vita.virginia.gov/media/vitavirginiagov/it-governance/psgs/pdf/SEC530_Information_Security_Standard.pdf) by how sensitive its data is |
| Approve a system | A senior official [accepts the risk](https://www.whitehouse.gov/wp-content/uploads/legacy_drupal_files/omb/circulars/A130/a130revised.pdf) before it's used, then again on a schedule or when something big changes | In Virginia, a security officer approves the security plan of each sensitive system |
| Test it | [At least once a year](https://www.law.cornell.edu/uscode/text/44/3554), and more often where the risk is higher | Texas requires a schedule of risk assessments |
| Fix weaknesses | A plan of action for each weakness, unless the agency has accepted the risk | [Texas](https://www.law.cornell.edu/regulations/texas/1-Tex-Admin-Code-SS-202-24) requires a process for documenting fixes |
| Accept a risk | The authorizing official | In [Texas](https://www.law.cornell.edu/regulations/texas/1-Tex-Admin-Code-SS-202-25), the agency head for anything high, and the security officer for the rest |
| Break a rule on purpose | Covered by accepting the risk | An exception, with an end date. [New York](https://its.ny.gov/system/files/documents/2026/07/nys-p13-001-information-security-exception-policy.pdf) allows one extension. |

**How one agency does it.** The General Services Administration's [August 2026 guide](https://www.gsa.gov/system/files/Managing-Enterprise-Cybersecurity-Risk-%5BCIO-IT-Security-06-30-Rev-27%5D.pdf) approves most systems for up to three years, unless they're checked continuously. Holes that attackers already use get three to 60 days. Other serious ones get 30.

### The federal rules are moving

- **The government's cloud program dropped plans of action in 2026.** [FedRAMP](https://www.fedramp.gov/2026/providers/updating/changes/), which certifies cloud services for federal agencies, replaced them with a list of accepted weaknesses. It said the plans were mostly used to accept a weakness for a long time anyway.
- **There were no yearly security instructions for 2026,** so [auditors used the 2025 ones](https://www.oversight.gov/sites/default/files/documents/reports/2026-07/AUD-2026-004.pdf).
- **Federal agencies themselves still need plans of action.** The 2016 rule that requires them stands, as far as I can tell.

**What this means for a design:** record the weakness once, and let it end in a fix or an acceptance. Then neither side of this change breaks it.

## What goes wrong

**Approvals get extended instead of earned.** The [Federal Housing Finance Agency](https://www.oversight.gov/sites/default/files/documents/reports/2026-07/AUD-2026-004.pdf) hadn't done yearly tests on three of the four systems its auditors picked. They ran on extended approvals, and no plan tracked the missing tests.

**Plans of action go stale.** At the [General Services Administration](https://www.gsaig.gov/sites/default/files/audit-reports/Independent%20Auditors'%20FISMA%20Audit%20Report%20-%20Fiscal%20Year%202026.pdf), two items marked "Delayed" hadn't been updated since August 2022. They had no reason and no new date.

**Weaknesses are written down only when someone asks.** The [Consumer Financial Protection Bureau](https://oig.federalreserve.gov/reports/cfpb-information-security-program-oct2026.pdf) created plans for overdue weaknesses after its auditors asked. Staff cuts had slowed the reviews. Its tool also hadn't been updated for control rules that took effect in 2020.

**Nobody knows which rules are being broken.** [Wisconsin's auditors](https://legis.wisconsin.gov/lab/media/3cafxcea/25-33full_84596113.pdf) found that the state office in charge couldn't say which security policies weren't followed, or by which agencies.

**The first step is missing.** [Nevada](https://www.leg.state.nv.us/Division/Audit/Full/BE2026/LA26-07%20Multi-Agency%20IT%20Audit%20Report%20ABBY.pdf) audited four agencies, and none had a full, documented risk assessment.

**Agreements run out.** The [Education Department's](https://www.oversight.gov/sites/default/files/documents/reports/2026-10/FY26%20A26IT0281%20%289.30.26%29v100_508_SECURED.pdf) agreement for sharing student loan data with the Census Bureau had expired.

## What agencies ask for

| Who | What they want |
| --- | --- |
| [West Virginia, 2026](https://www.state.wv.us/admin/purchase/Bids/FY2027/B_0231_OOT2700000002_05.pdf) | One central office and 125 separate agency spaces, questionnaires, a list of risks, tracking of plans of action, exception requests, security plans as files, and links to security tools |
| [Universal Service Administrative Company, 2026](https://www.usac.org/wp-content/uploads/about/documents/Procurement/RFP-IT-26-073-Enterprise-Cybersecurity-and-Monitoring-Services-Revision-1.pdf) | A contractor to track plans of action and accepted risks, check the proof before closing, and report what's open, overdue and aging |
| [University of California, 2025](https://media.governmentnavigator.com/media/bid/1764802313_12-03-2025_UC-wide_RFP_for_Governance,_Risk_and_Compliance_%28GRC%29_platform.pdf) | Reviews of vendors and its own systems across 10 campuses, with shared vendor records and local differences |

I read West Virginia's requirements through one bidder's reply, not the state's own document. That bidder offered it for about $101,000 in the first year.

**The central office with many agencies is the common shape.** Each agency sees its own systems, and the state sees them all.

## What the library should cover

People: the system owner, the system's security officer, the assessor, the authorizing official, the chief information security officer, and the privacy officer.

| Process | Steps |
| --- | --- |
| Describe the system | List it, name its owner, say what information it holds, and set how much protection it needs |
| Protect it | Pick the controls, note which ones another system provides, and write the security plan |
| Test it | Plan the test, test each control, report |
| Decide | Weigh the risk, then approve, approve with conditions, or refuse |
| Keep watch | Test some controls each year, review big changes, renew agreements |
| Fix or accept | Record each weakness, then fix it by a date or accept it with an end date |

**What stays out:** scanning and patching, responding to attacks, access requests (IT services), privacy assessments (Privacy program), and the background checks on people (Personnel vetting).

## Does Corrective Action hold up?

Yes. I tested the [record approved for Core](internal-controls.md#core-one-record-for-fixing-what-was-found) against these rules and audits:

| What a plan of action needs | Where it goes |
| --- | --- |
| Who, what and by when | Corrective Action |
| Milestones | Action Items under it |
| Each new date, with a reason | Corrective Action Date Change. It answers the audit of the General Services Administration. |
| Proof, checked by someone else | Corrective Action |
| Severity, where it came from, the control that failed | Security Weakness, here |
| What protects the system until it's fixed | Security Weakness, here |
| Money and people needed | Security Weakness, here |
| "We'll live with it" | Risk Acceptance |

**One thing works differently here.** One patch can fix 20 weaknesses. So each weakness points to its corrective action, instead of the other way around. An agency that wants one plan for each finding, as the General Services Administration does for its assessments, can still do that.

**One fix can answer two reviewers.** When an Inspector General's audit finds a security weakness, the recommendation and the weakness can share one corrective action.

## Core: move Risk Acceptance there

The [Internal controls design](internal-controls.md#internal-controls-in-three-rounds) put Risk Acceptance in its own module. This domain needs the same record, and modules can't share each other's tables.

It nearly passes the [test for Core](patterns-and-build-order.md#how-i-decided). Only two designed domains need it so far. Policy and directives is a likely third, since New York's form is an exception to a policy. *Checked December 30, 2026:* [it fits](policy-and-directives.md#exceptions-fit-risk-acceptance), with one more lookup. But Core already holds the risks that three modules use, and "accept" is one of the four answers to a risk. Its record belongs beside them.

**Risk Acceptance holds:** what isn't being fixed or followed, why, what protects the agency meanwhile, the risk that's left, who asked, who decided, when it ends, and the acceptance it extends. An exception to a security rule is the same record with a different type. *Changed December 30, 2026:* it also looks up [the rule that isn't being followed](policy-and-directives.md#exceptions-fit-risk-acceptance).

**Compliance Requirement loses its status.** It says whether a rule is met, but that's different for every system and office. This answers the question the [Regulatory design](regulatory.md#decisions) left.

## A Technology foundation

IT services and System Authorization both work on the same systems, so the list of systems goes below them. All seven tables come from IT Service Management:

- **IT System,** with a parent, so one approval can cover a group. It loses its compliance framework, and gains whether it's in use and how much protection it needs.
- **System Component** and its type.
- **Technology,** its type, and which systems use it.
- **Hosting Location.**

*Changed December 30, 2026:* the [IT services design](it-services.md#the-technology-foundation-gains-one-table) adds an eighth, System Change, and a few columns on IT System. *Changed December 31, 2026:* System Connection [moves here too](system-authorization-columns.md#system-connection), which makes nine.

Privacy could sit on it later. Emergency Management wouldn't need to, because its Function Need can name a system in words.

## System Authorization, in three rounds

| Round | Record | What it holds | Where it comes from |
| --- | --- | --- | --- |
| 1 | Security Weakness | One problem in one system: how it was found, how serious it is, when it's due, what protects the system meanwhile, and how it ended | POAM Item |
| 1 | System Authorization | One decision to let a system run: who made it, how much risk they accepted, when it ends, and the earlier one it extends. It can rest on an outside certification, such as FedRAMP's. | System Accreditation |
| 1 | Authorization Condition | One thing the official requires, by when, and whether it was done *Changed December 30, 2026:* named [System Condition](table-review.md#names-used-twice). | New |
| 2 | Control Baseline | A set of requirements for a level of protection, linked to Core's Compliance Requirements | New |
| 2 | System Control | How one system meets one requirement: who's responsible, the other system that provides it, and when it was last tested | New |
| 2 | System Information Type | A kind of information the system holds, and the harm if it leaked, changed or vanished | New |
| 2 | System Connection | A link to another system, the agreement behind it, and when that ends. *Changed December 31, 2026:* it moves to the foundation. | New |
| 3 | Security Assessment | One round of testing: the scope, the assessor and the report | Compliance Assessment |
| 3 | Control Assessment Result | One control tested: how, the evidence, and the result | New |
| 3 | System Change Review | *Changed December 30, 2026:* not built. The foundation's [System Change](it-services.md#the-technology-foundation-gains-one-table) replaces it, which leaves nine tables here. | New |

**The security plan is a document made from these records,** not something typed twice.

**Security controls stay apart from Internal Controls' controls.** One is a rule applied to a system, often hundreds for each. The other is a step someone does in a program. They share the fix and the acceptance, and that's enough.

**IT services keeps eight tables:** the catalog, service requests, access requests and entitlements. It's priority 3. *Changed December 30, 2026:* its [design](it-services.md) keeps five of the eight.

## Rules to build in

1. **Every weakness ends in a fix or an acceptance.** Neither one can be blank once it's past due.
2. **A scanner's finding becomes a weakness only when it's late or serious.** Otherwise the list drowns.
3. **An extension is a new decision.** Count them, and show every system that's running on one.
4. **A test that wasn't done is a weakness too.** That's what the housing agency's auditors asked for.
5. **Accepted risks always end.** Warn before the date, and limit how often one is extended.
6. **The higher the risk, the higher the person who accepts it.** Hold those levels as data.
7. **The person who owns the system can't be its assessor or approve it.**
8. **A provided control passes on its failures.** When it fails, list every system that relies on it.
9. **Keep each set of requirements by version,** and show which systems still use an old one.
10. **Work out the counts** from the records. The current tables type them in.
11. **Hold the days to fix as data,** by seriousness, because they change often.

## Who sees what

A list of an agency's unfixed weaknesses is a map for an attacker. New York marks its exception form confidential.

- **A weakness is seen by the security team and the people who run that system.** Everyone else gets counts.
- **Its fix needs the same care.** Corrective Action is in Core, so the security team has to own these rows, with a title such as "Fix for W-0123".
- **Each agency sees its own.** For a state office serving many agencies, Dataverse's business units suit this better than sharing records one at a time.
- **No classified systems.** The records about them don't belong here either.

**Decide first whether the list belongs in Dataverse at all.** Some agencies will say no. The module should let them keep a weakness's number and date here, and the details in their own tool.

## What the module wouldn't do

- **Scan, patch or watch systems.** It takes in what those tools find.
- **Exchange packages in the government's standard file format.** Federal agencies may need it later.
- **Collect proof automatically from cloud services.** West Virginia asks for this, and dedicated products do it better.
- **Certify vendors.** It records that FedRAMP or a state did.
- **Give outside contractors a way in.** They often run the systems, and would update weaknesses and upload proof. That goes on the [list for portals](../backlog.md#portals).

**A large federal department should buy a dedicated product.** This suits a state, a smaller agency or a county that tracks all this in spreadsheets.

## What it does to the patterns and the build order

- **Fixing what was found:** tested against the hardest case, and unchanged.
- **Accepting a risk** becomes a shared pattern, with one record in Core.
- **A decision that runs out** gets three more cases: an authorization, an acceptance and a connection.
- **Things to prove** gets the authorization's conditions.
- **Add step 13: the Technology foundation and System Authorization.** Round 1 needs Core's Corrective Action, from step 4, and Risk Acceptance. It could follow step 4 too.

## Library changes

| Change | Why |
| --- | --- |
| Add the domain, as outlined above | It doesn't exist |
| Add risk acceptance to the shared records | Internal controls and this domain both need it |

## Decisions

Every decision is approved except 10, which is undecided. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Keep Corrective Action as approved,** and point each weakness to its fix. *Approved.*
2. **Move Risk Acceptance to Core.** *Approved.* This changes the approved Internal controls design, which drops from 11 tables to 10.
3. **Take the status column off Core's Compliance Requirement.** *Approved.*
4. **Create a Technology foundation** with seven tables from IT Service Management. *Approved.* The other choice is to put IT System in Core.
5. **Build System Authorization as a new module,** and leave eight tables for IT services. *Approved.*
6. **Do weaknesses, acceptances and approvals first,** then controls, then testing. *Approved.*
7. **Keep security controls apart** from Internal Controls' controls. *Approved.*
8. **Aim it at states, counties and smaller agencies.** *Approved.*
9. **Add it as step 13** of the build order. *Approved.*
10. **Decide whether to use business units** for one office serving many agencies. *Undecided.* It's the clearest case yet for something other than sharing, so I'd settle it together with [access to Oversight's records](oversight.md#who-sees-the-shared-records).

## What hasn't been checked

- **Homeland Security's 2026 audit.** Its site wouldn't let me read it. It covers the most plans of action of any I found.
- **The federal memos that list what a plan of action must contain.** I used the General Services Administration's guide and the audits.
- **The Defense Department's new process,** announced in 2025. I read only summaries.
- **Rules for police, tax and health data.** They have their own security standards, which many counties follow.
- **Size.** Fifty systems with 300 controls each make 15,000 rows. That should be fine, but nobody has tried it.
- **Texas's move of its security program to a new agency.** The rules I read may have a new number.
