# Design: Service coordination, Adult protective services, Employment services and Housing

[Backlog](../backlog.md) · [The remaining domains](remaining-domains.md) · [Public services](public-services.md) · [Money in and out](money-in-and-out.md) · [Places and public comment](places-and-public-comment.md) · [Shared patterns and build order](patterns-and-build-order.md) · [Design conventions](../design-conventions.md) · [List of domains](../domain-list.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day.** Nothing here is built. This is the last of the four groups in [the remaining domains](remaining-domains.md#what-to-design-next). It also checks the services side of Victim services.

## In short

- **These four domains do the same work:** find out what a person needs, agree on a plan, arrange services, and check back. So they share a new Human Services foundation of 11 tables.
- **Each module on top is small,** with three to six tables.
- **One program can't see another's cases by default.** Someone looking for a job shouldn't have to wonder who knows about an abuse report.
- **Core's consent record needs three more columns:** who may receive the information, what it covers in plain categories, and which program asked.
- **Programs and Services can retire completely.** Its participation tables become part of the foundation, which settles why we kept them.
- **Some information shouldn't be in a shared system at all.** Services for survivors of domestic violence need their own environment.

## What the rules say

| Domain | Rule |
| --- | --- |
| Service coordination | A Medicaid home care plan has to be [reviewed at least every 12 months](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol4/xml/CFR-2025-title42-vol4-sec441-301.xml), when things change, or when the person asks |
| Adult protective services | A visit [within 24 hours for immediate risk, and seven days for the rest](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/xml/CFR-2025-title45-vol5-sec1324-402.xml). The adult has to hear at first contact that they may refuse. |
| Adult protective services | Reports are taken [day and night, with at least one way to report online](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/xml/CFR-2025-title45-vol5-sec1324-405.xml) |
| Adult protective services | At the end, record [the risk that's left and why the case closed](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol5/xml/CFR-2025-title45-vol5-sec1324-403.xml) |
| Vocational rehabilitation | Decide eligibility [in 60 days](https://www.govinfo.gov/content/pkg/CFR-2025-title34-vol2/xml/CFR-2025-title34-vol2-sec361-41.xml), and finish the plan [in 90 more](https://www.govinfo.gov/content/pkg/CFR-2025-title34-vol2/xml/CFR-2025-title34-vol2-sec361-45.xml), unless the person agrees to a new date. Both sides sign it and review it yearly. |
| Housing vouchers | Choose people [from the waiting list, by the published rules](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol4/xml/CFR-2025-title24-vol4-sec982-204.xml). The top family can't be skipped because it needs more bedrooms than there's money for. |

**Privacy rules are stricter than usual:**

- **Survivors.** Programs funded under the Violence Against Women Act [can't share who they serve](https://www.govinfo.gov/content/pkg/USCODE-2023-title34/html/USCODE-2023-title34-subtitleI-chap121-subchapIII-sec12291.htm), even encrypted, without written consent that ends on a set date.
- **Housing providers** [can't put a survivor's details in a shared database](https://www.govinfo.gov/content/pkg/CFR-2025-title24-vol1/xml/CFR-2025-title24-vol1-sec5-2007.xml), with narrow exceptions.
- **Drug and alcohol treatment** needs [a written consent that names who gets the information](https://www.govinfo.gov/content/pkg/CFR-2025-title42-vol1/xml/CFR-2025-title42-vol1-sec2-31.xml) and why.

## What goes wrong

- **Visits happen late.** In [New York City's adult protective services](https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2025-23s7.pdf), auditors read the files for 179 referrals. They found 43 late first or follow-up visits, and 46 files with something missing.
- **Yearly reviews get missed, and spending passes the plan.** In [Nevada's vocational rehabilitation program](https://leg.state.nv.us/audit/Full/BE2024/LA24-02%20Rehabilitation%20Division%20Report%20FINAL%20WEBSITE.pdf), 15% of cases tested had no yearly review. Nine of 16 cases spent more than the plan allowed without the right approval. The system sent reminders, but they were easy to overlook.
- **Serious incidents aren't reported.** [Connecticut](https://oig.hhs.gov/documents/audit/11902/OAS-25-01-072.pdf) didn't make sure that 70 incidents involving 61 people in home support were reported and recorded.
- **Nobody can show why someone was chosen.** The housing authority in [Annapolis, Maryland](https://www.hudoig.gov/sites/default/files/2019-08/2019-PH-1004.pdf) had no record of why it admitted one applicant ahead of others on the list.
- **Stays overlap.** In [Sacramento's motel shelter program](https://www.cityofsacramento.gov/content/dam/portal/auditor/Audit-Reports/Audit%20of%20the%20City%27s%20Homeless%20Response%20City%20Motel%20Program.pdf), 115 people had stays whose dates overlapped, and it often wasn't clear where people went when they left.

## The Human Services foundation

| Table | What it holds | Comes from |
| --- | --- | --- |
| Service Case | One person in one program: the worker, the dates, the next review, and why it closed | Service Participation |
| Case Team Member | A relative, guardian, advocate or provider who takes part, and what they can decide | New |
| Needs Assessment | One assessment: the tool, the date, the score and the summary | New |
| Assessed Need | One need or risk it found, and how serious | New |
| Service Plan | One version of the plan: who signed it and when, and the date of the next review | New |
| Plan Goal | What the person wants, in their own words, and how it's going | New |
| Planned Service | One service for a goal: who provides it, how much, how often, and the most it can cost | New |
| Service Referral | One request to a provider, the answer and the reason, and what came of it | New |
| Service Delivered | One service on one date: how much, who gave it, and what it cost | Service Activity |
| Case Contact | One visit or call: when it was due, when it happened, and whether the worker saw the person *Changed December 30, 2026:* named [Case Visit](table-review.md#names-used-twice), because a contact here is a person. | New |
| Waiting List Entry | One person waiting for one program: the date and time, any preference, and why they were chosen or passed over | New |

**Rules to build in:**

1. **A plan isn't active until the person signs it,** or their record says why not. A change is a new version.
2. **Late visits and reviews go on the supervisor's list,** not only in a reminder to the worker.
3. **Stop a service that would pass its approved cost** until someone approves more.
4. **Choosing out of order needs a reason,** and the list at that moment is kept.
5. **An attempted visit isn't a visit.** The record says whether the person was seen.

**What it reuses:** a paid service becomes Core's Disbursement. A request to change a decision is Core's Decision Appeal. Case reviews use Core's Quality Review.

## Privacy

**Who can see what is a separate choice from the tables.** Each program's team would own its cases, and nothing would show one program that another has a case. How to do that in Dataverse stays open, along with [the same question for Oversight](oversight.md). *Settled December 31, 2026:* each program gets [its own office in Dataverse](human-services-columns.md#keeping-programs-apart). It still needs a test.

**What the design does settle:**

1. **Core's Privacy Consent gains three columns:** the organization or person who may receive the information, the kinds of information it covers, and the program that asked. Sharing with two organizations takes two rows, so either can be taken back. Its end date becomes required for this use.
2. **A referral can't go out without a consent that covers it,** unless the law allows it and someone records which law.
3. **A safe address stays on the case, never on the contact.** Every module reads the same contact, so a shelter's address there would be open to all of them.
4. **Services for survivors run in their own environment.** A secured table in a shared system still shows administrators that the person is there.

## The modules

They'd go in a new `human-services/` folder. The foundation does most of the work for each.

### Service Coordination: first

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Critical Incident | A serious event: what happened, who had to be told and by when, and what was done |
| 1 | Rights Restriction | A limit on what someone can do, the need behind it, what was tried first, and when it's reviewed |
| 2 | Provider Service | One service a provider offers, where, for whom, and whether there's room |

**Why not Core's Safety Incident?** That one is about workplaces and vehicles, and the safety, fleet and legal offices read it. This one is about a client.

### Adult Protective Services: second

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Abuse Report | One report: how it came in, how urgent, whether it was taken on, who decided and why. The reporter's name is kept apart. |
| 1 | Abuse Allegation | One kind of harm, the person said to have done it, the finding and the reasons |
| 1 | Case Evidence | One interview, photo, bank record or observation, and what it supports |
| 1 | Outside Notice | Police, a licensing office or another agency that was told, when, and what they said |
| 2 | Protective Action | An emergency step such as a court order: why nothing less would do, who approved it, and when it ends |

**It doesn't share with Investigations.** That module is for inspectors general. The adult here can refuse help, and the aim is safety instead of discipline.

### Employment Services: third

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Employment Eligibility | The decision, its due date, any extension the person agreed to, and the priority group |
| 1 | Training Enrollment | One course or credential: the school, the dates and the result *Changed December 30, 2026:* named [Client Training](table-review.md#names-used-twice). |
| 1 | Job Placement | One job: the employer, the pay, the hours, and whether the person is still there at each check |
| 2 | Skill Gain | One measured step forward, of the kind federal reports count |
| 2 | Employer Account | One employer the agency works with, the contact, and the jobs it has |

### Housing: fourth

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Housing Unit | One unit or shelter bed: size, access features, the landlord, and whether it's free |
| 1 | Housing Stay | One person's or family's time in it: the dates, why they left, and where they went |
| 1 | Housing Member | Who's in the family for this program, and how many bedrooms they qualify for |
| 2 | Voucher | One voucher: when it was issued, when it runs out, and the unit it was used for |
| 2 | Rent Share | What the family pays and what the agency pays, from when to when |
| 2 | Unit Inspection | One check before move-in or later: the result, the repairs and the deadline |

**Two stays for one person can't overlap** (*changed December 31, 2026:* they get [flagged, not blocked](protective-employment-housing-columns.md#housing-stay)), and a stay can't end without saying where the person went, even if the answer is unknown.

**The household stays separate** from the one in Public Benefits, [as already decided](remaining-domains.md#decisions).

## Victim services

**The compensation side fits Public Benefits,** as [the money design](money-in-and-out.md#helping-people-two-more-tables-in-public-benefits) suggested. A person applies, lists losses and gets a decision.

**The services side fits this foundation:** a case, a plan, referrals and contacts. It would add notices of hearings and releases, and a victim's choice of what to be told.

**Don't build it yet.** The privacy rules above matter most here, so it should wait until one of the four modules has shown that the separation holds.

## What these modules wouldn't do

- **Bill Medicaid.** That takes certified systems with their own rules.
- **Replace the shared homeless services system.** A community that gets federal homeless funds has [one it has to run](https://www.govinfo.gov/content/pkg/CFR-2024-title24-vol3/xml/CFR-2024-title24-vol3-sec578-7.xml). Housing could send data there.
- **Produce the federal vocational rehabilitation report.** One state's request counts [over 400 data elements](https://www.governmentcontracts.us/government-contracts/opportunity-details/40825776427314408.htm). A small program could use this module, and a state agency probably needs a dedicated product.
- **Score a person's risk.** The module records the tool's score and the worker's judgment.

## Tested against what agencies ask for

| Who asked | What they want | This design |
| --- | --- | --- |
| [Alameda County, California, 2025](https://www.acgov.org/gsaapp/purchasing/bidContent_ftp/rfpDocs/3042_RFP%232025-SSA-AAS-APSCM.docx) | Referrals to a contractor with a reason for each refusal, a first visit in seven business days, a plan the client can change, and consent first | Meets it |
| [Atlanta Regional Commission, 2026](https://procurement.atlantaregional.org/wp-content/uploads/2026/06/Request-for-Proposals-2.pdf) | Intake to closure, approvals, units of service, outcomes, consent and billing checks | Mostly. It wants family cases, and a case here has one person. |
| [Iowa Department for the Blind, 2022](https://bidopportunities.iowa.gov/Home/GetBidOpportunityDocument/26bd24eb-58dd-460b-a4b5-1049faf4d478) | Referrals, services given in-house or by others, skill gains and training for the federal report | Mostly. It doesn't build the report. |

**Alameda was buying a service, not software,** so it shows how the work runs and not what a system has to do.

## What it changes

| Where | Change |
| --- | --- |
| Foundations | An eighth one, with 11 tables. Two of the other seven are built, Adjudication and Workforce. |
| Core | Three columns on Privacy Consent |
| Programs and Services | Retires completely, once this foundation and Public Benefits are built |
| Build order | A new step 18, after Public Benefits: the foundation with Service Coordination, then the other three in the order above |
| The library | Four new domains, with one shared record for a service plan |

**What the public would need online:** report abuse at any hour, ask for help, see and sign a plan, and check a place on a waiting list. Providers would answer referrals and record what they delivered.

## Decisions

The maintainer agreed to all 11 as recommended on December 30, 2026.

1. **Add a Human Services foundation** of 11 tables. *Approved.*
2. **Give each program its own case,** and don't show one program that another has one. *Approved.*
3. **Add three columns to Core's Privacy Consent,** with one row for each recipient. *Approved.*
4. **Keep a safe address on the case,** never on the contact. *Approved.*
5. **Run services for survivors in their own environment.** *Approved.*
6. **Add a Service Coordination module** of three tables, first. *Approved.*
7. **Add an Adult Protective Services module** of five tables, apart from Investigations. *Approved.*
8. **Add an Employment Services module** of five tables, aimed at smaller programs. *Approved.*
9. **Add a Housing module** of six tables. *Approved.*
10. **Retire Programs and Services completely** once its replacements are built. *Approved.*
11. **Leave Victim services for later,** with compensation in Public Benefits and services on this foundation. *Approved.*

## What hasn't been checked

- **The columns.** They come for review before anything is built. *Added December 31, 2026:* the columns for the [foundation and Service Coordination](human-services-columns.md) and the [other three modules](protective-employment-housing-columns.md) are approved.
- **How to keep programs apart in Dataverse.** Nothing here has been tried, and it's the biggest risk. It needs a real test before any of these modules holds a real person's record.
- **Health privacy law.** Some of these programs fall under it, and I haven't read it for this.
- **State law.** States set their own rules on who has to report abuse and who can see a report.
- **Family cases.** Atlanta asks for them. A shared plan for a family would need a second look at the case.
