# Columns: the rest of Core

[Backlog](../backlog.md) · [Review of Core](core-review.md) · [Table review](table-review.md) · [Build order](patterns-and-build-order.md#a-build-order) · [The rule for people](people.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved all seven decisions the same day,** and asked for a general rule about [who owns a record](ownership.md), which is now approved too. Nothing here is built. It covers the 24 new Core tables that don't have columns yet, and the changes to eight that exist. [Step 1's columns](public-records-columns.md#step-1-core) are already approved.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The designs hold up as columns.** No two of the 24 tables turned out to be the same.
- **Tables that move here get smaller.** Time Entry goes from 33 columns to 17, and Funding Source from 14 to 10.
- **It comes to 290 columns and 27 new choices.** Three more choices move from the modules.
- **Checking against real rules added five columns** the designs had missed.
- **A few choices differ from what you approved,** and they're [listed together](#where-this-differs-from-the-designs).

**How to read it:** every table also has a Name. **R** means required. **P** means a person. **M** means the column exists today, in the module the table comes from. "New choice" means a list we'd add.

**Four phrases save space:**

- **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes.
- **Person and Account** means two lookups, with only one filled in.
- **Source Module** is the short text column [approved in the table review](table-review.md#how-a-shared-record-says-what-its-about). A form or flow fills it in.
- **Who reads it** uses the [three groups](core-review.md#who-sees-what): everyone, your own rows, or only the people who handle it.

## Money

### Funding Source

Step 3. Everyone reads it.

| Column | Type | Notes |
| --- | --- | --- |
| Funding Source Code, R, M | Text | |
| Funding Source Type, R, M | Choice, moved and changed | Appropriation, Operating Fund, Special Revenue, Capital Fund, Reserve Fund, Trust Fund, Grant, Fee Revenue, Other |
| Parent Funding Source | Lookup | An appropriation inside a fund |
| Provider Account, M | Lookup to Account | Who the money comes from. Sponsor Account today. |
| Organization Unit, M | Lookup | |
| Legal Authority | Lookup | The law behind it |
| Appropriation Reference, M | Text | The treasury's or legislature's own code |
| Effective Start Date, Effective End Date, M | Date | When it can pay for new things |
| Restrictions, M | Long text | |

**The amounts go away.** Allotments and postings hold them. The grant number goes to Award Received.

### Financial Classification

Step 5. Everyone reads it.

| Column | Type | Notes |
| --- | --- | --- |
| Classification Code, R, M | Text | |
| Classification Type, R, M | Choice, moved as it is | |
| Parent Classification, M | Lookup | |
| Description, M | Long text | |

### Funding Confirmation

Step 3. Your own rows. Has Source Module.

| Column | Type | Notes |
| --- | --- | --- |
| Funding Source, R | Lookup | A request paid from two funds gets two rows |
| Program | Lookup | |
| Financial Classification | Lookup | Added in step 5, when that table exists |
| Fiscal Period, R | Lookup | This year |
| This Year Amount, R | Money | |
| Next Year Amount | Money | |
| Requested By, P | Lookup to User | |
| Needed By Date | Date | |
| Funding Result, R | New choice | Pending, Confirmed, Confirmed From A Date, Declined |
| Available From Date | Date | |
| Confirmed By, P | Lookup to User | |
| Confirmed Date | Date | |
| Decline Reason | Long text | |

### Disbursement

Step 5. Only the people who handle it. Has Source Module.

| Column | Type | Notes |
| --- | --- | --- |
| Paid To Person and Account, P | Lookups | |
| On Behalf Of Person, P | Lookup to Contact | Such as a crime victim whose hospital gets paid |
| Amount, R | Money | |
| Payment Reason, R | Text | |
| Payee Reference Number | Text | The invoice or claim number. The same number twice from one payee is a warning. |
| Funding Source, R | Lookup | |
| Financial Classification | Lookup | |
| Due Date | Date | |
| The approval | Four columns | |
| Disbursement Status, R | New choice | Waiting, Ready, Sent To Finance, Paid, Returned, Canceled |
| Sent Date, Paid Date | Date | |
| Finance Reference Number | Text | |
| Return Reason | Long text | |
| Replaces Disbursement | Lookup | The returned payment this one replaces |

### Signing Authority

Step 5. **Everyone reads it,** because anyone may need to check who can sign.

| Column | Type | Notes |
| --- | --- | --- |
| Holder, R, P | Lookup to User | The app checks it when they approve something |
| Signing Authority Type, R | New choice | Contracts, Grants, Agreements, Settlements, Payments, Other |
| Has Limit, R | Yes or no | So an empty amount never means "no limit" |
| Amount Limit | Money | For each action |
| Limitations | Long text | Anything else they can't sign |
| Organization Unit | Lookup | The office it covers |
| Granted By, P | Lookup to User | |
| Legal Authority | Lookup | |
| Document | Lookup to Core's Document | The signed appointment |
| Effective Start Date, R; Effective End Date | Date | |

*Added December 31, 2026,* with [System Authorization](system-authorization-columns.md#links-and-columns-these-add): Highest Risk Level, and the type Accepting Risk.

## Asking, deciding and reporting

### Review Request

Step 5. Your own rows. Has Source Module.

| Column | Type | Notes |
| --- | --- | --- |
| Review Type, R | New choice | Legal, Policy, Budget, Privacy, Security, Technical, Communications, Other |
| Reviewing Organization Unit, R | Lookup | |
| Requested By, R, P | Lookup to User | |
| Requested Date, R | Date | |
| Due Date | Date | |
| Review Question | Long text | What they should look at |
| Document | Lookup to Core's Document | |
| Document Version | Text | Copied and locked, so it's clear which draft they saw |
| Review Answer | New choice | Agree, Agree With Comments, Disagree. Blank while it waits. |
| Answer Comments | Long text | Required with the last two |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |
| Answer Expiration Date | Date | |
| First Due Date | Date | Worked out. The date first agreed. |
| Settled By, P | Lookup to User | Who decided when an office disagreed |
| Settlement Notes | Long text | What they decided, and why |

*Added December 31, 2026,* with [Policy and Directives](policy-and-directives-columns.md#links-and-columns-these-add): Must Answer, and the answer No Answer, Taken As Agreed.

*Added January 1, 2027,* by [Communications](partners-and-communications-columns.md#links-and-columns-these-add): links to Press Question and Communication Item. [Event Management](event-management-columns.md#links-and-columns-these-add) adds a link to Event Sponsor.

### Public Body

Step 6. Everyone reads it.

| Column | Type | Notes |
| --- | --- | --- |
| Public Body Role, R | New choice | Decides, Advises, Both |
| Public Body Status, R | New choice | Planned, Active, Not Meeting, Ended |
| Purpose | Long text | |
| Legal Authority | Lookup | |
| Parent Public Body | Lookup | |
| Supporting Organization Unit | Lookup | |
| Effective Start Date, Effective End Date | Date | |
| Website URL | Link | |

### Required Report

Built with the first round that needs it. Your own rows, and a coordinator's role reads all. Has Source Module.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Authority | Lookup | The law that asks for it |
| Citation Section | Text | |
| Organization Unit, R | Lookup | The office that writes it |
| Report Number | Text | |
| Period Start Date, Period End Date | Date | |
| Report Frequency | Core's Schedule Frequency | A flow uses it to make the next one |
| Recipient Account | Lookup to Account | The main one |
| Other Recipients | Long text | Such as each committee |
| Due Date, R | Date | |
| The approval | Four columns | |
| Sent Date | Date | |
| Late Reason | Long text | |
| Published Date, Report URL | Date, link | |
| Document | Lookup to Core's Document | |
| Previous Report | Lookup | The one for the period before |

*Added January 1, 2027,* by [Event Management](event-management-columns.md#links-and-columns-these-add): a link to Event. Positions adds one to [Staffing Plan](workforce-planning-columns.md#changes-to-other-tables), here and on Funding Confirmation.

## Fixing problems and living with risks

### Corrective Action

Step 4. Your own rows. Has Source Module. **The owner is the person who has to fix it.**

| Column | Type | Notes |
| --- | --- | --- |
| Problem Description, R | Long text | |
| Problem Cause | Long text | |
| Corrective Action Source, R | New choice | Audit, Internal Review, Control Test, Security Assessment, Exercise Or Emergency, Quality Review, Safety Review, Repeated Complaints, Claim Or Lawsuit, Other. *Claim Or Lawsuit added December 31, 2026,* with [Legal Matters](correspondence-and-legal-columns.md#links-these-modules-add). |
| Organization Unit, R, M | Lookup | The office responsible |
| Action Plan, M | Long text | |
| Priority, M | Core's Priority | |
| Estimated Cost | Money | |
| Funding Source | Lookup | |
| Acceptance Status | Core's Item Acceptance Status | Whether the office agreed to do it |
| Turned Down Reason | Long text | |
| First Due Date, R | Date | Copied once, then locked |
| Due Date, R, M | Date | |
| Action Status, R, M | Core's Action Status | |
| Completion Date, M | Date | When the office said it was done |
| Completion Notes, Supporting Document | Long text, lookup to Core's Document | The proof |
| Completed By, P, M | Lookup to User | Who did the work. *Added December 30, 2026,* with the [rule for who owns a record](ownership.md). |
| Checked By, P, M | Lookup to User | Never the person in Completed By |
| Checked Date, M | Date | |
| Check Result | Core's Pass Fail Status | |
| Check Notes, M | Long text | |
| Next Check Date | Date | |
| Is Public | Yes or no | |

*Added December 31, 2026:* each check has its own row in [Corrective Action Check](internal-controls-columns.md#corrective-action-check), which gets built in the same step. The check columns above show the latest one. Two more columns are approved with it: Control Deficiency and Times Reopened.

### Corrective Action Date Change

| Column | Type | Notes |
| --- | --- | --- |
| Corrective Action, R | Lookup | |
| Old Due Date, R | Date | A flow copies it |
| New Due Date, R | Date | |
| Change Reason, R | Long text | |
| The approval | Four columns | The due date moves once it's approved |

### Risk Acceptance

Step 12. Your own rows. Has Source Module.

| Column | Type | Notes |
| --- | --- | --- |
| Risk Acceptance Type, R | New choice | Security Weakness, Control Weakness, Safety Hazard, Policy Exception, Other |
| Accepted Condition, R | Long text | What isn't being fixed or followed |
| Acceptance Reason, R | Long text | |
| Safeguards | Long text | What protects the agency meanwhile |
| Remaining Risk Level, R | Core's Degree | |
| Risk Item | Lookup | |
| Legal Authority | Lookup | The rule that isn't being followed |
| Citation Section | Text | |
| Organization Unit, R | Lookup | |
| Requested By, P | Lookup to User | |
| The approval | Four columns | |
| Start Date | Date | |
| Expiration Date, R | Date | |
| Ended Date | Date | When it stopped early |
| Extends Risk Acceptance | Lookup | |

*Added December 31, 2026,* with [System Authorization](system-authorization-columns.md#links-and-columns-these-add): What It Covers, Expected Fix Date and Extension Count.

### Quality Review

Step 8. Your own rows. Has Source Module.

| Column | Type | Notes |
| --- | --- | --- |
| Sampled Date, R | Date | |
| Fiscal Period | Lookup | |
| Program | Lookup | |
| Organization Unit | Lookup | |
| Work Done By, P | Lookup to User | So a flow can stop people from reviewing their own work |
| Reviewer, P | Lookup to User | |
| Reviewed Date | Date | |
| Review Score | Decimal | |
| Quality Result | Core's Pass Fail Status | |

### Quality Review Error

| Column | Type | Notes |
| --- | --- | --- |
| Quality Review, R | Lookup | |
| Quality Error Type, R | New choice | Wrong Decision, Wrong Amount, Missing Evidence, Wrong Or Missing Notice, Late, Wrong Procedure, Wrong Data, Other |
| Error Description, R | Long text | |
| Affects Person, R | Yes or no | If yes, someone has to correct it |
| Corrected By, P | Lookup to User | |
| Correction Due Date, Corrected Date | Date | |

### Recusal

Step 4. Only the people who handle it. It never says why.

| Column | Type | Notes |
| --- | --- | --- |
| Recused Person, R, P | Lookup to Contact | Some officials never sign in |
| Conflicting Person and Account, P | Lookups | |
| Recused Organization Unit | Lookup to Organization Unit | It keeps out a whole team. Then Recused Person isn't required. |
| Conflicting Subject | Text | When it's a topic. At least one of the three is filled in. |
| Start Date, R | Date | |
| End Date | Date | |

**A flow can check the first two, and not the subject.** Text can't be matched safely, so the flow should answer "ask the ethics office" when a person has one.

## Hours and events

### Time Code

Step 4. Everyone reads it.

| Column | Type | Notes |
| --- | --- | --- |
| Time Code, R, M | Text | |
| Time Code Category, R, M | Choice, moved and changed | Case Work, Program, Project, Grant, Contract, Emergency, Administrative, Training, Travel, Other |
| Is Indirect | Yes or no | Overhead, for grant rules |
| Parent Time Code, M | Lookup | |
| Organization Unit, M | Lookup | |
| Funding Source, M | Lookup | Text today |
| Program | Lookup | |
| Organization Initiative, M | Lookup | |
| Emergency | Lookup | |
| Default Approver, P, M | Lookup to User | |
| Effective Start Date, Effective End Date, M | Date | |

### Time Entry

Step 4. Your own rows. Has Source Module.

| Column | Type | Notes |
| --- | --- | --- |
| Person, R, P, M | Lookup to Contact | Whose hours they are |
| Entry Date, R, M | Date | |
| Hours, R, M | Decimal | |
| Hour Kind, R | New choice | Regular, Overtime, Time Off Earned, Leave, Holiday, On Call |
| Time Code, M | Lookup | Required, except for leave and holidays |
| Start Date Time, End Date Time | Date and time | |
| Work Description, M | Long text | |
| Organization Unit, M | Lookup | |
| The approval, M | Four columns | Nobody approves their own hours |
| Corrects Time Entry | Lookup | An approved entry is locked, so a correction is a new row |
| Hourly Rate, Hours Cost, M | Money, hidden columns | |

### Emergency

Step 4. Everyone reads it.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Type, R | New choice | Flood, Hurricane Or Tropical Storm, Severe Storm Or Tornado, Winter Storm, Fire, Earthquake, Drought Or Heat, Disease Outbreak, Hazardous Material, Utility Failure, Cyberattack, Violence Or Threat, Planned Event, Other |
| Emergency Status, R | New choice | Watching, Active, Recovering, Closed |
| Start Date, R; End Date | Date | |
| Affected Area | Text | |
| Description | Long text | |
| Federal Disaster Number | Text | The one the agency's costs go under |
| Parent Emergency | Lookup | |

### Safety Incident

Step 9. Your own rows.

| Column | Type | Notes |
| --- | --- | --- |
| Incident Date Time, R | Date and time | |
| Reported Date Time, R | Date and time | When the agency learned of it. Some deadlines start here. |
| Reported By Person, P | Lookup to Contact | |
| Organization Unit | Lookup | |
| Location | Lookup | |
| Place Description | Text | When it's somewhere else |
| What Happened, R | Long text | No names or medical details |
| Safety Incident Types, R | New choice, several allowed | Injury Or Illness, Close Call, Violence Or Threat, Vehicle, Property Damage, Equipment |
| Possible Severity | Core's Severity Level | How bad it could have been |
| Safety Incident Status, R | New choice | Reported, Under Review, Closed |

*Added December 31, 2026,* with [Workplace Safety](workplace-safety-columns.md#links-and-columns-these-add): Incident Number, which is also its name.

*Added January 1, 2027,* by [Recreation](recreation-columns.md#links-and-columns-these-add): a link to Recreation Class.

### Agency Loss

*Added January 1, 2027,* with [Risk and Insurance](risk-and-insurance-columns.md#core-agency-loss), which has the rules.

Step 9. Only the people who handle it. Has Source Module. **Whoever handles the claim owns it.** Its name is its number.

| Column | Type | Notes |
| --- | --- | --- |
| Loss Number, R | Text, numbered automatically | |
| Agency Loss Kind, R | New choice | Injury To The Public, Damage To Others' Property, Employee Injury, Damage To Our Vehicle, Damage To Our Property, Missing Or Stolen Property, Employment, Contract, Civil Rights, Other |
| Loss Date, R | Date | When it happened, or started |
| Reported Date, R | Date | When the agency first heard. An insurer's deadline can start here. |
| Organization Unit, R | Lookup | Whose budget it touches |
| Safety Incident | Lookup to Core's Safety Incident | Empty for a contract or a firing |
| Handler Account | Lookup to Account | The outside firm, if one handles it |
| Handler Claim Number | Text | Their number |
| Source Module | Text | Worked out |
| Source Record Number | Text | The claim's number there, and never a name |
| Amount Asked | Money | What the other side wants |
| Paid Amount | Money | So far |
| Reserve Amount | Money, hidden | What's set aside for the rest |
| Expected Total | Money, hidden | Worked out. Paid plus set aside. |
| Deductible Amount | Money | What we pay before the insurer does |
| Insurer Account | Lookup to Account | |
| Insurer Claim Number | Text | |
| Insurer Paid Amount | Money | |
| Recovered Amount | Money | From whoever caused it |
| Cost To Us | Money | Worked out. Paid, less what the insurer paid and what came back. |
| Amounts As Of Date | Date | Required with any amount |
| Duplicate Of Loss | Lookup to Agency Loss | Totals leave this row out |
| Agency Loss Status, R | New choice | Open, Closed, Reopened, Duplicate |
| Closed By, P | Lookup to User | |
| Closed Date | Date | |

**Who fills in the amounts:**

| Amounts | Filled in by |
| --- | --- |
| Asked, paid and set aside | The module that handles the claim. Otherwise, the risk office. |
| Deductible, insurer, its number and what it paid | Risk and Insurance, when it's installed. Otherwise, the module that handles the claim. |
| Recovered | The same |

**Hidden** means column security, so only the risk office and the lawyers see it.

## Places, bonds and things on loan

### Subject Site

Step 6. Your own rows.

| Column | Type | Notes |
| --- | --- | --- |
| Address Line 1, Address Line 2, City, Postal Code | Text | |
| State Or Province, Country | Lookups | |
| County | Text | Parcel numbers can repeat from one county to another |
| Parcel Number | Text | Links it to the agency's own maps |
| Latitude, Longitude | Decimal | |
| Site Use | New choice | Residential, Commercial, Industrial, Agricultural, Public Or Institutional, Vacant, Mixed |
| Description | Long text | |
| Parent Subject Site | Lookup | The larger parcel it came from |

### Site Party

| Column | Type | Notes |
| --- | --- | --- |
| Subject Site, R | Lookup | |
| Party Person and Account, P | Lookups | |
| Site Party Role, R | New choice | Owner, Operator, Tenant, Manager, Contractor, Other |
| Start Date, End Date | Date | |

### Place Booking

Step 6. Everyone reads it. Has Source Module. Its 18 columns are on [their own page](place-booking-columns.md). *Added and approved January 1, 2027.*

### Financial Assurance

Step 6. Your own rows. Has Source Module.

| Column | Type | Notes |
| --- | --- | --- |
| Assurance Type, R | New choice | Bond, Insurance Policy, Letter Of Credit, Deposit, Other |
| Assurance Number | Text | |
| Issuer Account | Lookup to Account | The insurer or bank |
| Covered Person and Account, P | Lookups | |
| Covered Obligation | Text | What it guarantees |
| Assurance Amount, R | Money | |
| Cost To Cover | Money | What it has to pay for, beside what it pays |
| Amount Still Held | Money | Some gets released as work is finished |
| Start Date, Expiration Date | Date | |
| Assurance Status, R | New choice | Active, Cancellation Notice, Expired, Claimed, Released |
| Cancellation Date | Date | |
| Holder Told Date | Date | When the holder heard it was ending |
| Insurance Coverage Kind | New choice | General Liability, Auto, Property, Flood, Earthquake, Workers' Compensation, Professional, Employment, Police, Cyber, Crime, Liquor, Equipment, Other *Added January 1, 2027.* |
| Names The Agency | Yes or no | The policy also covers the agency *Added January 1, 2027.* |
| Checked By, P | Lookup to User | *Added January 1, 2027.* |
| Checked Date | Date | *Added January 1, 2027.* |
| Released Date | Date | |
| Document | Lookup to Core's Document | |

*Added January 1, 2027,* by [Recreation](recreation-columns.md#links-and-columns-these-add): a link to Space Rental.

### Item Held

Step 7. Your own rows. Has Source Module. Only flows write it.

| Column | Type | Notes |
| --- | --- | --- |
| Holder Person, R, P | Lookup to Contact | |
| Held Item Type, R | New choice | Equipment, Vehicle, Badge, Key, System Account, Payment Or Fuel Card, Other |
| Source Record Number | Text | Its number in the module it came from |
| Return To Organization Unit, R | Lookup | |
| Received Date, R | Date | |
| Return By Date | Date | |
| Returned Date | Date | Or turned off |
| Held Item Status, R | New choice | Held, Returned, Missing, Excused |
| Excuse Reason | Long text | |

*Added December 31, 2026,* with [IT services](it-services-columns.md#links-and-columns-these-add): Holder Job Changed Date. For an account, Return By Date is the last day worked.

## Goals and projects

### Strategic Goal

Step 7. Everyone reads it.

| Column | Type | Notes |
| --- | --- | --- |
| Goal Number | Text | Such as "2.1" |
| Strategic Goal Type, R | New choice | Goal, Objective, Priority Goal |
| Full Statement | Long text | |
| Parent Strategic Goal | Lookup | |
| Goal Leader, P | Lookup to User | They get asked for updates |
| Organization Unit | Lookup | |
| Start Date, End Date | Date | |
| Strategic Goal Status, R | New choice | Draft, Active, Met, Not Met, Dropped |
| Continues From Goal | Lookup | |
| Is Public | Yes or no | |

*Added December 31, 2026,* with [Strategic Planning](strategic-planning-columns.md#links-and-columns-these-add): How We'll Get There.

### Initiative Estimate

Step 10. Your own rows. **It's locked once saved.**

| Column | Type | Notes |
| --- | --- | --- |
| Organization Initiative, R | Lookup | |
| Initiative Estimate Type, R | New choice | First, Approved Change, Forecast |
| Estimate Date, R | Date | |
| Total Cost, R | Money | |
| Yearly Operating Cost | Money | |
| Finish Date, R | Date | |
| Change Reason | Long text | Required after the first one |
| The approval | Four columns | Blank for a forecast |

## Changes to tables already in Core

**Document gains a File column,** for a draft that needs a review. Each new file raises the version, and a final one locks. *Approved December 31, 2026,* after the [Legal Matters test](legal-matters-test.md#matching-a-review-to-a-draft).

| Table | Gains | Loses |
| --- | --- | --- |
| Agreement | Who Pays (new choice: We Do, They Do, Nobody), Next Review Date, Our Signature Date, Their Signature Date, Legal Authority, Public URL, Source Module, End Reason, How It Ends, What Happens To Property, Filed With, Filed Date, Why This Agency, How Costs Are Set, Next Cost Check Date, Treasury Agreement Number, Closed Out Date. Types: Interagency Agreement, Order, Amendment, Mutual Aid, Data Sharing. Status: Expired But Still In Effect. *Renamed December 31, 2026,* from Expired But Occupied, so it [covers union contracts too](performance-separations-retirement-labor-columns.md#columns-on-other-tables). | Nothing |
| Formal Decision | Public Body, Requested By, Needed By Date, Staff Recommendation, Result Summary, Conditions, Source Module | Decision Body, the text |
| Compliance Requirement | Nothing | Compliance Status |
| Credential Assignment | Education Hours Earned | Nothing |
| Program | A link to many Strategic Goals. Funding Source as a lookup. | Strategic Goals and Funding Source, the texts, and Annual Budget |
| Organization Initiative | A link to many Strategic Goals. First Cost, Latest Cost, Cost Growth Percent, First Finish Date, Latest Finish Date and Days Later Than First, all worked out from its [estimates](#initiative-estimate) and built with them, in step 10. | Nothing |
| Document | Final Date, when the final copy locks. Is Privileged, so it can't go out by mistake. | Nothing |
| Action Item | Is Public. *Added December 31, 2026,* with [Strategic Planning](strategic-planning-columns.md#links-and-columns-these-add). | Nothing |
| Risk Item | Risk Response (new choice: Accept, Reduce, Share, Avoid), Next Review Date, Strategic Goal, and Risk Marks (new choice, several allowed: Fraud, Improper Payments, Information Security, Change) | Analysis, and Identified By User |
| Privacy Consent | Recipient Person and Account, Information Covered, Requesting Program | Nothing |

**Three additions to [Decision Appeal](public-records-columns.md#decision-appeal),** which is already approved. It needs Source Module, like the others. Its Appeal Forum needs one more value, Senior Reviewer, because Public Benefits now uses it for a second look by the same agency. *Added January 1, 2027:* Conference Date Time, for an appeal that starts with a conference.

**Four shared choices,** *added January 1, 2027:* Yes No Not Sure, Yes No Not Checked, Weakness Status (Open, Being Fixed, Fixed, Accepted, Not A Problem) and Clock Start, each built in the step that first uses it.

## Tested against real rules

| What it asks for | This design |
| --- | --- |
| **[Plans to fix security weaknesses](https://georgewbush-whitehouse.archives.gov/omb/memoranda/m02-01.html),** from the White House budget office, 2001: the weakness, the office, the money needed and where it comes from, a first date that never changes, steps with dates, changes, the source, and "completed" only after a test | Corrective Action has it all but one. It keeps changes to the main date, and not to each step's date. **The money columns came from here.** |
| **[Pay charged to federal grants](https://www.law.cornell.edu/cfr/text/2/200.430):** records of all the work someone is paid for, split between grants and between direct and indirect work, and corrected when they're wrong | Meets it. **Is Indirect and Corrects Time Entry came from here.** The rule also lets agencies record percentages, and we'd only take hours. |
| **[The public list of reports to Congress](https://www.congress.gov/117/plaws/publ263/PLAW-117publ263.htm):** the law, each committee, the date due, the date sent, and a number that stays the same from year to year | Meets most of it. Committees are text, and there are no subject tags. **Report Number came from here.** |
| **[A federal contracting officer's appointment](https://www.acquisition.gov/far/1.603-3):** in writing, with any limits stated, and on file until it ends | Meets it |
| **[FEMA's list of disasters](https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries?$filter=state%20eq%20%27FL%27%20and%20declarationTitle%20eq%20%27HURRICANE%20MILTON%27):** Hurricane Milton in Florida has four federal numbers | Emergency holds one. The rest go in Emergency Management's Emergency Declaration. |

## Where this differs from the designs

| Design | What I'd do instead | Why |
| --- | --- | --- |
| Agreement gets a Responsible Person | Use the record's owner | Everyone will only see their own agreements, so the person responsible has to own them |
| Corrective Action names the person responsible, and Risk Item gains an owner | Use the record's owner for both | The same reason |
| Safety Incident has one kind | Allow several | A van crash can hurt someone and damage property |
| The disaster's federal number is on Emergency | Keep the main one there, and the rest in Emergency Management | One storm can have several |

## Decisions

Every decision is approved.

1. **Add the 24 tables with these columns.** Each one is still built only when its step comes. *Approved.*
2. **Make the changes to the eight existing tables.** *Approved.*
3. **Add Source Module and Senior Reviewer to Decision Appeal.** *Approved.*
4. **Use the owner for whoever is responsible,** for agreements, corrective actions and risks. *Approved,* and made general by the [rule for who owns a record](ownership.md).
5. **Let everyone read Signing Authority.** Required Report and Initiative Estimate show people their own rows. *Approved.*
6. **Lock an approved time entry,** and correct it with a new row. *Approved.*
7. **Put the 27 new choices in Core,** with the three that move there. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse,** including the locks, the hidden columns and the choices that allow several values.
- **How the finance system knows who to pay.** A disbursement holds a contact or account, and never a bank number. An agency's own system may need its payee number too.
- **Agencies' own lists.** The values for kinds of emergency, site use and error are my reading of the designs. An agency will want to change some.
- **The library.** Eight of these records are now shared there, under the same names: Corrective Action, Required Report, Time Entry, Quality Review Error, Funding Confirmation, Review Request, Disbursement and Signing Authority. That change is published. The rest wait until two of the library's domains hold them.
- **The domain modules' own columns.** Writing those may show something missing here.
