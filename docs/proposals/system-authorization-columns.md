# Columns: the Technology foundation and System Authorization

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [System authorization design](system-authorization.md) · [IT services columns](it-services-columns.md) · [Core's columns](core-columns.md) · [Internal Controls columns](internal-controls-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 13 in the build order: the Technology foundation, and all three rounds of System Authorization. That's 18 tables and 289 columns, with 23 new choices. [IT services](it-services-columns.md), step 17, has its own page.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** Every table in it is here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **Connections between systems move down to the foundation.** The IT office needs them too, to see what a change or an outage will reach. System Authorization can't share a table with it any other way.
- **The days allowed to fix a weakness get a small table.** The design asked for them to be data, and gave them nowhere to go.
- **Who may accept how much risk needs no new table.** Core's Signing Authority already says who can sign for what, and gains one column.
- **Nothing on the list of systems helps an attacker.** More people will read that list than any other table here, so network addresses leave it.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means it's in IT Service Management today, sometimes under another name, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

A user or team owns every table here, except the ones marked as the agency's. Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

## The Technology foundation

Nine tables. Seven come from IT Service Management. It needs only Core.

### IT System

**The team that keeps the entry up to date owns it.** One row is one system, or one group of them that gets approved together.

**Name:** a title, such as "Payroll".

| Column | Type | Notes |
| --- | --- | --- |
| System Code, R, M | Text | |
| Parent IT System | Lookup | One approval can cover the parent and everything under it |
| System Purpose, R, M | Long text | |
| Description, M | Long text | |
| System Type, R, M | Choice, moved as it is | |
| System Source, R | New choice | Built Here, Bought And Installed, Online Service, Shared By Another Agency |
| Organization Unit, R, M | Lookup | |
| System Owner Person, R, P, M | Lookup to Contact | One person, even when several offices use it |
| Technical Contact Person, P, M | Lookup to Contact | |
| Support Contact Person, P, M | Lookup to Contact | |
| Vendor Account, P, M | Lookup to Account | |
| Agreement, M | Lookup to Core's Agreement | |
| Contract Number | Text | |
| IT System Status, R | New choice | Planned, Being Built, In Use, Being Retired, Retired |
| Acquired Date | Date | |
| Go Live Date, M | Date | |
| Planned Retirement Date | Date | |
| Retirement Date, M | Date | |
| Yearly Operating Cost, M | Money | |
| User Count, M | Whole number | |
| System URL, Documentation URL, M | Link | |
| Hosting Location, M | Lookup | |
| Legal Authority, M | Lookup | |
| Is Mission Critical, R, M | Yes or no | |
| Longest Outage Allowed Hours | Whole number | |
| Contains Private Data, R, M | Yes or no | |
| Is On Internet, R, M | Yes or no | |
| Confidentiality Level, Integrity Level, Availability Level | Core's Simple Degree | How much harm if it leaked, was changed, or was down |
| Protection Level | Core's Simple Degree | Worked out as the highest of the three |
| Provides Controls, R | Yes or no | Other systems rely on its protections |
| AI Use, R | New choice in Core, Yes No Not Checked | Yes, No, Not Checked |
| AI Use Description | Long text | Required for a yes |
| AI Helps Decide About People | Yes or no | Required for a yes |
| AI Assessment Date | Date | When someone last studied its effects |
| AI Known Risks | Long text | |
| Uses Unsupported Technology, R | Yes or no | Worked out from the technologies under it |
| Entry Confirmed By, P | Lookup to User | |
| Entry Confirmed Date | Date | |
| Next Confirmation Date, R | Date | A year later, unless someone changes it |

**"Not Checked" is the point of AI Use.** New York State's list had [13 of about 100 agencies](it-services.md#what-goes-wrong) on it. A plain no would hide who never looked.

**Until round 2 of System Authorization,** someone types the three levels. After that, they're worked out from the kinds of information the system holds.

### System Component

**The same owner as its system.**

**Name:** a title, such as "Payroll web server".

| Column | Type | Notes |
| --- | --- | --- |
| Component Code, M | Text | |
| IT System, R, M | Lookup | |
| Component Type, R, M | Lookup | |
| Parent System Component, M | Lookup | |
| Description, M | Long text | |
| Component Contact Person, P, M | Lookup to Contact | |
| Vendor Account, P, M | Lookup to Account | |
| Component Version, M | Text | |
| Hosting Location, M | Lookup | |
| Is Critical, R, M | Yes or no | |
| Asset Number | Text | The number in Asset Management, which this can't look up |
| Start Date, End Date | Date | |

A many-to-many link lists the other components it depends on. It replaces a text column.

### Component Type

**The agency owns it.**

**Name:** a title, such as "Database".

| Column | Type | Notes |
| --- | --- | --- |
| Component Type Code, M | Text | |
| Component Category, R, M | Choice, moved as it is | |
| Description, M | Long text | |

### Technology

**The office that sets technology standards owns it.** One row is one product. A version that loses its support on its own date gets its own row, under the product.

**Name:** a title, such as "Windows Server 2022".

| Column | Type | Notes |
| --- | --- | --- |
| Technology Code, M | Text | |
| Technology Type, R, M | Lookup | |
| Parent Technology | Lookup | The product this version belongs to |
| Description, M | Long text | |
| Vendor Account, P, M | Lookup to Account | |
| Vendor URL, Documentation URL, M | Link | |
| License Type, M | Choice, moved as it is | |
| Technology Status, R, M | Choice, moved as it is | Approved, Evaluation, Deprecated, Restricted, End of Life, Not Approved |
| Restriction Reason, M | Long text | Required for Restricted |
| Approved By, P, M | Lookup to User | |
| Approval Date, M | Date | |
| Latest Version, Recommended Version, M | Text | |
| End Of Support Date, M | Date | After this, nobody fixes its holes |
| End Of Life Date, M | Date | |
| Support Checked Date | Date | When someone last looked up those dates |

**The support date has to be on the version.** The [Federal Reserve Board's auditors](https://oig.federalreserve.gov/reports/board-information-security-program-oct2026.pdf) found in 2026 that it had no good way to track software nearing that date. With this, one date warns every system that uses the version.

### Technology Type

**The agency owns it.**

**Name:** a title, such as "Operating system".

| Column | Type | Notes |
| --- | --- | --- |
| Technology Type Code, M | Text | |
| Parent Technology Type, M | Lookup | |
| Description, M | Long text | |

### System Technology

**The same owner as its system.** One row is one technology in one system.

**Name:** parts. The system and the technology.

| Column | Type | Notes |
| --- | --- | --- |
| IT System, R, M | Lookup | |
| System Component, M | Lookup | |
| Technology, R, M | Lookup | |
| Technology Role, M | Choice, moved as it is | |
| Exact Version, M | Text | |
| Is Production, R, M | Yes or no | |
| Usage Notes, M | Long text | |
| Installed Date, M | Date | |
| Removed Date | Date | |
| End Of Support Date | Date | Worked out from the technology |

### Hosting Location

**The agency owns it.** Everyone who uses the list of systems can read it, so it holds nothing sensitive.

**Name:** a title, such as "State data center".

| Column | Type | Notes |
| --- | --- | --- |
| Hosting Location Code, M | Text | |
| Hosting Type, R, M | Choice, moved as it is | |
| Environment Type, M | Choice, moved as it is | Production, Test and so on |
| Hosting Provider Account, P, M | Lookup to Account | Takes Cloud Provider's values too |
| Cloud Region, M | Text | |
| Location, M | Lookup to Core's Location | |
| Agreement, M | Lookup to Core's Agreement | |
| Contact Person, P, M | Lookup to Contact | |
| Description, M | Long text | |

### System Connection

**The same owner as its system.** One row is one link to another system. The [design](system-authorization.md#system-authorization-in-three-rounds) had it in System Authorization.

**Name:** parts. The system and the other one's name.

| Column | Type | Notes |
| --- | --- | --- |
| IT System, R | Lookup | |
| Connected IT System | Lookup | When it's on the list |
| Connected System Name | Text | When it isn't. One of these two is filled in. |
| Connected Account, P | Lookup to Account | Who runs it, when we don't |
| Connection Direction, R | New choice | We Send, We Receive, Both |
| What Is Shared, R | Long text | |
| Shares Private Data, R | Yes or no | |
| Needs Agreement, R | New choice in Core, Yes No Not Checked | Yes, No, Not Checked |
| Agreement | Lookup to Core's Agreement | |
| Agreement End Date | Date | Worked out from the agreement |
| The approval | Four columns | The official who answers for the system |
| Connection Status, R | New choice | Planned, Active, Ended |
| Start Date, End Date | Date | |
| Next Review Date, R | Date | |

**Auditors want three lists from this:** connections with no decision about an agreement, ones that need an agreement and have none, and ones whose agreement ran out. The [Consumer Financial Protection Bureau](https://oig.federalreserve.gov/reports/cfpb-information-security-program-oct2026.pdf) had columns for this in 2026, and its auditors found them marked "to be determined".

### System Change

**Whoever is making the change owns it.** One row is one planned change. It comes with whichever module is built first.

**Name:** parts. The number and the title, such as "CHG-0123 Move payroll to the new server".

| Column | Type | Notes |
| --- | --- | --- |
| Change Number, R | Text, numbered automatically | |
| Change Title, R | Text | |
| IT System, R | Lookup | The main one |
| Change Kind, R | New choice | Routine, Needs Approval, Emergency |
| What Changes, R | Long text | |
| Change Reason, R | Long text | |
| Organization Unit, R | Lookup | |
| Requested By, P | Lookup to User | |
| Change Risk Level, R | Core's Degree | |
| Who Is Affected | Long text | |
| Test Notes | Long text | Required before approval, except in an emergency |
| Undo Plan, R | Long text | |
| Planned Start Date Time, R; Planned End Date Time | Date and time | |
| Expects Outage, R | Yes or no | |
| People Told Date | Date | |
| The approval | Four columns | Not the person making the change |
| Affects Security, R | New choice in Core, Yes No Not Checked | Yes, No, Not Checked |
| Needs New Authorization | Yes or no | The security office's answer, when it does |
| Done By, P | Lookup to User | |
| Actual Start Date Time, Actual End Date Time | Date and time | |
| System Change Result | New choice | Worked, Worked With Problems, Undone, Failed |
| Result Notes | Long text | |
| Checked By, P | Lookup to User | Not the person who did it |
| Checked Date | Date | |
| Was Found Afterward, R | Yes or no | Someone noticed a change nobody had recorded |
| After Review Due Date | Date | For an emergency, or one found afterward |
| System Change Status, R | New choice | Draft, Waiting For Approval, Approved, Under Way, Done, Canceled |
| Document | Lookup to Core's Document | |

A many-to-many link lists the other systems it touches. **A routine change is approved once, as a kind,** so it skips the approval and not the record.

## System Authorization: first round

Four tables. It needs Core's Corrective Action and Risk Acceptance.

### Security Weakness

**The system's security officer owns it.** One row is one problem in one system. It's POAM Item today.

**Name:** a number. What's wrong stays out of every list of names.

| Column | Type | Notes |
| --- | --- | --- |
| Weakness Number, R, M | Text, numbered automatically | |
| IT System, R, M | Lookup | |
| System Component, M | Lookup | |
| Weakness Description, M | Long text | This or the next one is required |
| Details Kept In | Text | The tool and its number, for an agency that won't keep details here |
| Control Reference, M | Text | Until round 2 |
| Weakness Source, R | New choice | Scan, Security Test, Break-In Test, Audit, Security Incident, Missed Test, Someone Reported It |
| Audit Report Number | Text | |
| Found Date, R, M | Date | |
| Severity Level, R, M | Core's Severity Level | |
| Is Being Attacked, R | Yes or no | Attackers already use it somewhere |
| Is Reachable From Internet, R | Yes or no | |
| Affected Count | Whole number | How many machines |
| Fix Due Date, R, M | Date | Worked out from the [rule](#weakness-fix-rule) when it's found, then locked |
| Is Late, R | Yes or no | Worked out |
| Interim Protection | Long text | Required once it's late |
| Interim Protection Checked Date | Date | |
| Leaders Told Date | Date | |
| Corrective Action | Lookup to Core's Corrective Action | One fix can close many weaknesses |
| Risk Acceptance | Lookup to Core's Risk Acceptance | The same |
| Risk Item, M | Lookup to Core's Risk Item | |
| Repeats Weakness | Lookup to Security Weakness | |
| Weakness Status, R, M | New choice in Core, Weakness Status | Open, Being Fixed, Accepted, Fixed, Not A Problem |
| Closing Evidence, M | Long text | Required for the last two |
| Closed By, P, M | Lookup to User | Not the person who did the fix |
| Closed Date, M | Date | |
| Document, M | Lookup to Core's Document | |

**"Fixed" needs a corrective action that passed its check. "Accepted" needs an approved Risk Acceptance that hasn't run out.** When one runs out, the weakness opens again.

**Name the fix "Fix for W-0123",** because Core's Corrective Action shows its name in other modules.

### Weakness Fix Rule

New. **The agency owns it.** One row says how fast one kind of weakness has to be fixed.

**Name:** parts. The severity and the two answers, such as "High, being attacked, on the internet".

| Column | Type | Notes |
| --- | --- | --- |
| Severity Level, R | Core's Severity Level | |
| Is Being Attacked, R | Yes or no | |
| Is Reachable From Internet, R | Yes or no | |
| Days To Fix, R | Whole number | |
| Days Late Before Leaders Are Told | Whole number | |
| Longest Acceptance Days | Whole number | |
| Most Extensions | Whole number | |
| Effective Start Date, R; Effective End Date | Date | |

**These numbers differ and change.** The General Services Administration allows 30 days for a serious weakness and three to 60 when attackers already use it. The Federal Reserve Board allows 30 days for a critical one and 60 for a high one.

### System Authorization

**The security officer preparing it owns it.** One row is one decision, and it's locked once it's made. It's System Accreditation today.

**Name:** parts. The number and the system, such as "ATO-0042 Payroll".

| Column | Type | Notes |
| --- | --- | --- |
| Authorization Number, R, M | Text, numbered automatically | |
| IT System, R, M | Lookup | |
| Authorization Reason, R | New choice | First Time, Ran Out, Big Change, New Official, Extension |
| Extends System Authorization | Lookup to System Authorization | Required for an extension |
| Extension Count | Whole number | Worked out |
| Authorization Scope, R, M | Long text | What's covered, and what isn't |
| Protection Level | Core's Simple Degree | Copied when it's decided |
| Outside Certification, R | New choice | None, FedRAMP, A State's Program, Another Agency |
| Outside Certification Number | Text | |
| Outside Certification End Date | Date | |
| Last Tested Date, M | Date | |
| Late Weakness Count, Accepted Risk Count | Whole number | Worked out, then locked with the decision |
| Remaining Risk Level, R | Core's Degree | |
| Risk Summary, R, M | Long text | |
| Deciding Official Person, R, P, M | Lookup to Contact | |
| Organization Unit, R, M | Lookup | The official's office |
| System Decision, R, M | New choice | Waiting, Approved, Approved With Conditions, Approved For Testing, Refused |
| Decision Reason | Long text | |
| Decision Date, M | Date | |
| Start Date | Date | |
| Is Ongoing, R | Yes or no | It's checked all the time, so it has no end date |
| Expiration Date, M | Date | Required unless it's ongoing |
| Next Look Date, M | Date | Required when it's ongoing |
| Ended Date | Date | |
| End Reason | Long text | |
| System Authorization Status, R, M | New choice | Being Prepared, Waiting For Decision, In Force, Ended, Refused |
| Document, M | Lookup to Core's Document | The signed letter |

**A new official can't move the end date.** The federal circular says they sign a new decision, and may set new conditions. So a flow copies the old date, and nobody can edit it.

### System Condition

**Whoever has to meet it owns it.** One row is one thing the official requires.

**Name:** parts. The authorization's number and the condition's, such as "ATO-0042 condition 3".

| Column | Type | Notes |
| --- | --- | --- |
| System Authorization, R | Lookup | |
| Condition Number, R | Whole number | |
| Condition Text, R, M | Long text | Conditions is one long text today |
| Due Date, R | Date | |
| Security Weakness | Lookup | When it's about one |
| Corrective Action | Lookup to Core's Corrective Action | |
| System Condition Status, R | New choice | Open, Met, Not Met, Dropped |
| Met Date | Date | |
| Met Evidence | Long text | Required for Met |
| Checked By, P | Lookup to User | Not its owner |
| Checked Date | Date | |
| Document | Lookup to Core's Document | |

## Second round: what protects each system

Three tables. Each rule is Core's Compliance Requirement.

### Control Baseline

**The agency owns it.** One row is one set of rules for one level of protection.

**Name:** a title, such as "Moderate, 2026 version".

| Column | Type | Notes |
| --- | --- | --- |
| Compliance Framework, R | Lookup to Core's Compliance Framework | |
| Protection Level | Core's Simple Degree | |
| Baseline Version, R | Text | |
| Replaces Control Baseline | Lookup | Systems still on the old one show in a list |
| Description | Long text | |
| Effective Start Date, R; Effective End Date | Date | |

A many-to-many link lists its rules.

### System Control

**The same owner as its system.** One row is how one system meets one rule.

**Name:** parts. The rule's number and the system, such as "AC-2 Payroll".

| Column | Type | Notes |
| --- | --- | --- |
| IT System, R | Lookup | |
| Compliance Requirement, R | Lookup to Core's Compliance Requirement | A system has each one once |
| Control Baseline | Lookup | |
| Control Responsibility, R | New choice | This System, Another System, Both |
| Provided By IT System | Lookup | |
| Provided By Account, P | Lookup to Account | When a company does it |
| How It Is Met | Long text | Required once it's in place |
| Agency Setting | Text | The value the rule leaves open, such as "lock after 15 minutes" |
| Control State, R | New choice | Planned, Partly In Place, In Place, Not In Place, Doesn't Apply |
| Does Not Apply Reason | Long text | |
| Safeguards Instead | Long text | What's done when the rule can't be met |
| Responsible Person, P | Lookup to Contact | |
| Is Critical Control, R | Yes or no | |
| Test Every Months | Whole number | |
| Last Tested Date | Date | Worked out |
| Last Control Result | The choice below | Worked out |
| Next Test Due Date | Date | Worked out |
| Provider Has Failed, R | Yes or no | Worked out when the other system fails its test |
| Document | Lookup to Core's Document | |

**The security plan is a document made from these rows,** as the design says.

### System Information Type

**The same owner as its system.** One row is one kind of information in one system.

**Name:** parts. The kind of information and the system.

| Column | Type | Notes |
| --- | --- | --- |
| IT System, R | Lookup | |
| Information Kind, R | Text | Such as "Medical records" |
| Information Kind Code | Text | From the agency's or the government's list |
| Information Notes | Long text | |
| Is Private Data, R | Yes or no | |
| Special Rules | New choice, several allowed | Health, Federal Tax, Criminal Justice, Payment Cards, Student Records, Other |
| Confidentiality Level, Integrity Level, Availability Level, R | Core's Simple Degree | |
| Level Reason | Long text | |

## Third round: testing

### Security Assessment

**The person leading the test owns it.** One row is one round of testing. It's Compliance Assessment today.

**Name:** parts. The number and the system.

| Column | Type | Notes |
| --- | --- | --- |
| Assessment Number, R, M | Text, numbered automatically | |
| IT System, R, M | Lookup | |
| Security Assessment Type, R, M | Choice, moved with [changes](#what-goes-away) | |
| Control Baseline | Lookup | |
| Compliance Framework, M | Lookup to Core's Compliance Framework | |
| Assessment Scope, R, M | Long text | |
| Assessment Method, M | Long text | |
| Assessor Person, P, M | Lookup to Contact | One of these two is filled in |
| Assessor Account, P | Lookup to Account | |
| Assessor Is Independent, R | Yes or no | The system's owner never tests it |
| Due Date, R | Date | |
| Start Date, M | Date | |
| Completion Date, M | Date | |
| Security Assessment Status, R, M | New choice | Planned, Under Way, Report In Review, Final, Missed |
| Assessment Summary, M | Long text | Takes Recommendations' values too |
| Overall Result, M | Core's Overall Result | |
| Controls Tested Count, Controls Failed Count | Whole number | Worked out |
| Next Assessment Date, M | Date | |
| Document, M | Lookup to Core's Document | |

**A test that passes its due date becomes a weakness.** A flow sets it to Missed and adds a Security Weakness with the source Missed Test.

### Control Assessment Result

**The same owner as its assessment.** One row is one control tested once.

**Name:** parts. The rule's number and the assessment's.

| Column | Type | Notes |
| --- | --- | --- |
| Security Assessment, R | Lookup | |
| System Control, R | Lookup | |
| Control Text Tested, R | Long text | Copied, because the plan can change later |
| How It Was Tested, R | New choice, several allowed | Read The Records, Asked People, Tried It |
| Tested By Person, P | Lookup to Contact | |
| Tested Date | Date | |
| Control Result, R | New choice | Not Tested Yet, Met, Partly Met, Not Met |
| What Was Found | Long text | Required for the last two |
| Document | Lookup to Core's Document | The proof |

**Each "Not Met" makes its own weakness,** which points back here. A failed control that other systems rely on marks every one of them.

## What goes away

| Today | What happens to it |
| --- | --- |
| Security Classification, Compliance Framework, Primary Location and Contains Sensitive Data on IT System | The three levels, the baseline and the hosting location say it |
| Business Owner on IT System | One person answers for a system. Its value moves to System Owner Person when that's empty. |
| Is Approved and Is Restricted on IT Technology | Its status says both |
| License Cost on IT Technology | It belongs to [Software License](it-services-columns.md#software-license), which comes in step 17. Save the values until then. |
| Network Address Range on IT Hosting Location | Many people read this list, and it would help an attacker |
| Capacity, Utilization, Technical Contact and Security Classification on IT Hosting Location | Nothing uses them, and other tools measure the first two |
| Dependencies on IT System Component, a text | A link to the other components replaces it |
| The six counts of findings on IT Compliance Assessment | Worked out |
| Milestones, Proposed Solution, Priority, Responsible Organization Unit, costs, and the action and validation statuses on IT POAM Item | The corrective action holds the first five. One status replaces the last two. |
| Finding Type on IT POAM Item | The control and the source say it |
| Security Level and Accreditation Type on IT System Accreditation | The protection level, the reason and the decision say it |

**Security Assessment Type** keeps its list and changes two values. Annual Review becomes Yearly Part, and Risk Assessment is new.

## Links and columns these add

| Table | Gains |
| --- | --- |
| IT System, from System Authorization | Security Officer Person, Latest System Authorization, Authorization Expiration Date, Level Approved By, Level Approved Date |
| Security Weakness, in round 2 and 3 | System Control, Control Assessment Result |
| Risk Acceptance, in Core | IT System, What It Covers, Expected Fix Date, Extension Count |
| Signing Authority, in Core | Highest Risk Level |
| Review Request, in Core | Risk Acceptance, System Change, System Authorization |

That's 15 columns. **Signing Authority Type** also gains a value, Accepting Risk.

**Compliance Requirement gains a many-to-many link to itself,** for rules in two frameworks that ask for the same thing. Then one answer can show against both.

**Who decides what goes to whom:** the system's owner asks, the security officer and others answer through a Review Request, and one person decides. The app checks that person's Signing Authority against the risk level before it takes the approval.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Federal law](https://www.law.cornell.edu/uscode/text/44/3505):** a list of major systems and what each connects to, updated yearly | Yes |
| **[Federal circular](https://www.whitehouse.gov/wp-content/uploads/legacy_drupal_files/omb/circulars/A130/a130revised.pdf):** each system rated by what harm a loss would do | Yes |
| Shared protections approved the same way as a system | Yes. Provides Controls was added by this test. |
| A senior official accepts the risk before a system is used | Yes |
| A new official signs again, and can't extend the end date | Yes. Added by this test. |
| Ongoing approval, with no end date | Yes. Added by this test. |
| The official approves each connection | Yes. The approval was added by this test. |
| **[General Services Administration](https://www.gsa.gov/system/files/Managing-Enterprise-Cybersecurity-Risk-%5BCIO-IT-Security-06-30-Rev-27%5D.pdf):** one plan for each finding from a test | Yes, if the agency wants it |
| One letter that accepts several weaknesses | Yes, because each weakness points to its acceptance |
| A subsystem covered by its parent's letter | Yes, with Parent IT System |
| A plan to undo each change, and a check of its effect on security | Yes |
| The highest risks accepted by the top security officer, for 60 days at most | Yes, with Weakness Fix Rule and Signing Authority. Added by this test. |
| **[Virginia](https://www.vita.virginia.gov/media/vitavirginiagov/it-governance/psgs/pdf/SEC530_Information_Security_Standard.pdf):** an exception names the need, the scope, the safeguards, the risk left over, and a period of one year at most | Yes. What It Covers was added by this test. |
| The agency head accepts the risk, then the state's security officer decides | Yes. The first is a Review Request. |
| A refusal can be appealed | Yes, with Core's Decision Appeal |
| The agency head approves how sensitive each system is | Yes. Added by this test. |
| A risk assessment at least every three years, and a yearly check of it | Yes. The type was added by this test. |
| **[New York](https://its.ny.gov/system/files/documents/2026/07/nys-p13-001-information-security-exception-policy.pdf):** one extension, a date for the fix, a plan, and up to four signatures | Yes. Expected Fix Date was added by this test. |
| A list of every device the exception covers | Partly. It's text, or an attached file. |
| **[Washington State](https://sao.wa.gov/sites/default/files/audit_reports/PA_Controls_to_Manage_Outdated_Computer_Applications_ar-1033149.pdf):** 39 facts about each application | Most of them. How people sign in, the seller, and whether an update is possible have no column. |
| **[Connecticut](https://www.cga.ct.gov/2026/rpt/pdf/2026-R-0146.pdf):** whether AI helped make a decision, the date its effects were assessed, and its known risks | Yes. The risks were added by this test. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Federal Housing Finance Agency](https://www.oversight.gov/sites/default/files/documents/reports/2026-07/AUD-2026-004.pdf): yearly tests not done, and no plan to catch up | Yes. A missed test becomes a weakness. The agency disagreed with its auditors about that, so a flow can be turned off. |
| [Defense Nuclear Facilities Safety Board](https://www.oversight.gov/sites/default/files/documents/reports/2026-09/ROA_OIG-DNFSB-26-A-03_9.17.2026.pdf): nobody wrote down what protected late weaknesses | Yes. It's required, with the date someone last checked it. |
| [Federal Reserve Board](https://oig.federalreserve.gov/reports/board-information-security-program-oct2026.pdf): its list of systems lacked 10 of the 32 facts its own standard requires | Partly. Required columns help. A yearly check by the owner finds the rest. |
| Late weaknesses that weren't raised to the security officer | Yes. Added by this test. |
| [General Services Administration](https://www.gsaig.gov/sites/default/files/audit-reports/Independent%20Auditors'%20FISMA%20Audit%20Report%20-%20Fiscal%20Year%202026.pdf): delayed items with no reason and no new date | Yes, with Core's date changes |
| [Universal Service Administrative Company](https://www.usac.org/wp-content/uploads/about/documents/Procurement/RFP-IT-26-073-Enterprise-Cybersecurity-and-Monitoring-Services-Revision-1.pdf): what's open, overdue, accepted and aging | Yes |
| Approved departures from the standard settings, looked at yearly | Yes, as a Risk Acceptance with an end date |
| [West Virginia](https://www.state.wv.us/admin/purchase/Bids/FY2027/B_0231_OOT2700000002_05.pdf): one answer that counts toward several sets of rules | Yes, with the link between rules. Added by this test. |
| Questionnaires sent to each agency and scored | No. Staff Question could send one question at a time. |
| Proof collected automatically from other tools | No, as the design says |
| [University of California](https://media.governmentnavigator.com/media/bid/1764802313_12-03-2025_UC-wide_RFP_for_Governance,_Risk_and_Compliance_%28GRC%29_platform.pdf): reviews of vendors, shared between campuses | Partly. A vendor's system can be tested like any other. The vendor itself has no review. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| System Connection moves to the foundation, which then has nine tables | IT services needs it to see what a change or an outage reaches. System Authorization keeps eight of its nine. |
| Weakness Fix Rule, new | The design wanted the days held as data, and gave them no table. That takes System Authorization back to nine. |
| The levels of who can accept a risk go on Core's Signing Authority | It already says who can sign for what, and everyone can read it |
| The money a fix needs is on the corrective action | Core's columns gained it after the design was written |
| One row for each version that loses support on its own date | Otherwise someone types the same date for every system |
| Hosting Location loses its network addresses | The agency owns that list, so everyone who uses it reads every row |

## Library changes

The domain isn't in the library yet. Its outline gains four things:

| Process | Add |
| --- | --- |
| Describe the system | Whether it uses AI, with "not checked" as an answer |
| Keep watch | The date each technology loses its support |
| Decide | What happens when the official changes, and approval with no end date |
| Fix or accept | What protects the system while a fix is late |

## Decisions

Every decision is approved.

1. **Build the Technology foundation,** nine tables, with these columns. *Approved.*
2. **Move System Connection to the foundation.** *Approved.* This changes the approved design. The other choice is to let IT services do without it.
3. **Build System Authorization's first round,** four tables. *Approved.*
4. **Build its second round,** three tables. *Approved.*
5. **Build its third round,** two tables. *Approved.*
6. **Add Weakness Fix Rule,** owned by the agency. *Approved.* The other choice is to have people type each due date.
7. **Hold who can accept how much risk on Core's Signing Authority.** *Approved.* This changes approved Core columns.
8. **Turn a missed yearly test into a weakness,** with a flow the agency can turn off. *Approved.*
9. **Take network addresses off the list of hosting locations.** *Approved.*
10. **Add the 15 columns to other tables,** and the link between rules. *Approved.*
11. **Add the 23 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** The hardest part is marking every system that relies on a failed control, and then the systems that rely on those.
- **Business units.** The [design](system-authorization.md#decisions) left open whether one office serving many agencies should use them. These columns work either way.
- **What a title gives away.** A change's title is in its name, and "Patch the hole in payroll" says too much. People need to be told.
- **Loading the rules.** One federal set has hundreds of rules. Somebody has to import them, and check whether the text is free to copy.
- **A scanner's output.** Nobody has decided how it gets in, or how the rule about "late or serious" gets applied to it.
- **The way a control was tested.** The three ways are the usual federal ones, written from memory.
- **Texas's rules for who accepts a risk.** I relied on what the design says about them.
- **Forms, views, roles and flows.** Those come with the build.
