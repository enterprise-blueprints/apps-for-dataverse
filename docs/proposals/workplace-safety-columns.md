# Columns: Workplace Safety

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Workplace safety design](workplace-safety.md) · [Core's columns](core-columns.md) · [Internal Controls columns](internal-controls-columns.md) · [Staff without a license](staff-without-a-license.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 16 in the build order: all three rounds of Workplace Safety. That's 11 tables and 224 columns, with 31 new choices. What happened, when and where are in Core's [Safety Incident](core-columns.md#safety-incident), which is already approved.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design mostly holds.** Its ten tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **One table moves to the first round.** The federal log counts days from what a doctor allowed, one stretch at a time. Work Restriction holds exactly that.
- **One table is new: Workplace Violence Report.** California and New York both require facts about violence that the design had nowhere to put.
- **Some cases have no incident.** Hearing loss or a worn-out shoulder builds up over years, so an injury case can stand alone.
- **The name of whoever reports a danger is hidden from everyone but the safety office.** Nobody has to ask for that.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

No module covers this today, apart from safety inspections in Operational Excellence. They start fresh here, because its one table covers other kinds of inspection too. A user or team owns every table. Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns. **Names here are mostly numbers,** because a lookup shows a record's name even to someone who can't open it.

**The deadlines are settings,** such as 24 hours for an imminent danger. Each agency has one set of them, so they don't need a table.

## First round: injuries and dangers

Four tables. It needs Core's Safety Incident and Corrective Action.

### Injury Case

**The safety office's team owns it.** Only that office can open it. One row is one person hurt or made ill.

**Name:** a number, which is also the case number on the log.

| Column | Type | Notes |
| --- | --- | --- |
| Case Number, R | Text, numbered automatically | |
| Safety Incident | Lookup to Core's Safety Incident | Empty when it built up over time |
| Injured Person, R, P | Lookup to Contact | |
| Injured Person Kind, R | New choice | Employee, Temporary Or Contract Worker, Volunteer, Other |
| Job Title | Text | Copied, and locked |
| Organization Unit, R | Lookup | |
| Workplace, R | Lookup to Core's Location | Each workplace has its own log |
| Supervisor Person, P | Lookup to Contact | |
| Injury Date, R | Date | Or when the illness began |
| Shift Start Date Time | Date and time | |
| Learned Date Time, R | Date and time | When the agency heard about it. The deadlines start here. |
| What They Were Doing | Long text | Just before it happened |
| How It Happened, R | Long text | |
| Employee Statement | Long text | In their own words, and how to stop it happening again |
| Injury Description, R | Long text | What was hurt, and how |
| Injury Nature, R | New choice | Sprain Or Strain, Cut, Bruise, Broken Bone, Burn, Head Injury, Bite Or Sting, Illness, Other |
| Body Part, R | New choice | Head, Eye, Neck, Back, Shoulder, Arm, Hand, Leg, Foot, Several, Other |
| Harmed By | Text | The object or substance |
| Treatment Level, R | New choice | None, First Aid Only, More Than First Aid |
| Treated At, Treated By, P | Text | The place, and the doctor or nurse |
| Went To Emergency Room | Yes or no | |
| Stayed In Hospital | Yes or no | As an inpatient |
| Lost Consciousness | Yes or no | |
| Lost Limb Or Eye | Yes or no | |
| Has Serious Diagnosis | Yes or no | Such as cancer or a broken bone |
| Death Date | Date | |
| Is Work Related | Yes or no | |
| Is New Case | Yes or no | Or an old one coming back |
| Goes On The Log | Yes or no | The answers suggest it, and a person decides |
| Log Decision Reason | Long text | Required with the decision |
| Log Decided By, P | Lookup to User | |
| Log Decision Date | Date | |
| Log Due Date | Date | Worked out. Seven days under the federal rule. |
| Log Case Kind | New choice | Injury, Skin Disorder, Breathing Condition, Poisoning, Hearing Loss, Other Illness |
| Log Outcome | New choice | Worked out: Death, Days Away, Limited Or Different Work, Other |
| Days Away, Days Limited | Whole number | Worked out from the work restrictions |
| Is Private Case, R | Yes or no | Worked out from the reason |
| Private Case Reason | New choice | Intimate Injury, Sexual Assault, Mental Illness, HIV Hepatitis Or Tuberculosis, Needle Or Sharp Object, Person Asked |
| Log Description | Text | What the log says, in words that don't give the person away |
| Must Call Safety Agency | Yes or no | The answers suggest it, and a person decides |
| Call By Date Time | Date and time | Worked out. Eight or 24 hours under the federal rule. |
| Safety Agency Account, P | Lookup to Account | |
| Called Date Time | Date and time | |
| Called By, P | Lookup to User | |
| Call Reference | Text | |
| Injury Case Status, R | New choice | New, Waiting For Log Decision, Open, Closed |

**The log itself is a view of these rows,** for one workplace and one year. It shows "privacy case" in place of a private name.

**A case stays open to changes for five years.** The federal rule says to update the log when something new comes to light.

### Work Restriction

**The safety office's team owns it, and shares it with the supervisor.** One row is one stretch of time in which someone can't do their usual work. It never says why.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Restriction Number, R | Text, numbered automatically | |
| Injury Case, R | Lookup | The supervisor sees its number, and can't open it |
| Restricted Person, R, P | Lookup to Contact | |
| Supervisor Person, P | Lookup to Contact | |
| Work Restriction Kind, R | New choice | Off Work, Limited Work, Different Job |
| What They Can't Do | Long text | Such as "lift over 10 pounds". Required for limited work. |
| Start Date, R | Date | |
| Expected End Date | Date | |
| End Date | Date | When the doctor said it ended, even if they came back later |
| Is Permanent, R | Yes or no | |
| Doctor Note Date | Date | The note itself stays in the claims system |
| Next Check Date | Date | |
| Days Counted | Whole number | Worked out. Every calendar day after the day it happened. |

**A case's days stop at 180,** as the federal rule allows.

### Hazard

**The person who has to get it dealt with owns it. The safety office's team does until someone is named.** All staff can read it. One row is one unsafe condition.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Hazard Number, R | Text, numbered automatically | |
| Hazard Summary, R | Text | The safety office checks it for names |
| Hazard Description | Long text | |
| Location | Lookup to Core's Location | |
| Place Description | Text | |
| Organization Unit | Lookup | |
| Hazard Source, R | New choice | Staff Report, Safety Inspection, Incident Review, Outside Inspector, Other |
| Reporter Person, P | Lookup to Contact | Hidden from everyone but the safety office. Empty when they gave no name. |
| Reporter Contact Details, P | Text | Hidden in the same way |
| Reported Date Time, R | Date and time | |
| Danger Level, R | New choice | Imminent, Serious, Other |
| Look By Date Time | Date and time | Worked out from the level |
| First Looked At Date Time | Date and time | |
| Looked At By, P | Lookup to User | |
| Hazard Finding | New choice | Confirmed, Not A Hazard, Already Fixed, Someone Else's To Fix |
| What Was Found | Long text | |
| Protection Meanwhile | Long text | Required while a confirmed hazard isn't fixed |
| Notice Posted Date | Date | When people there were warned |
| Why It Takes Longer | Long text | Required when the fix is due in more than 30 days |
| Work Order Number | Text | The number in Facilities Maintenance |
| Safety Incident | Lookup | When it came from one |
| Tell Reporter By Date | Date | Worked out |
| Told Reporter Date | Date | |
| Message To Reporter | Long text | Required to close it, unless they gave no name |
| Fixed Date | Date | Worked out, once the fix has passed its check |
| Hazard Status, R | New choice | Reported, Being Looked At, Being Fixed, Fixed, Risk Accepted, No Hazard |

**The name can still leak in one way.** Created By shows who typed a record. So staff report through the form, where a flow's account creates it.

### Yearly Injury Summary

**The safety office's team owns it.** One row is one workplace for one year. **It locks when it's certified.**

**Name:** parts. The workplace and the year.

| Column | Type | Notes |
| --- | --- | --- |
| Workplace, R | Lookup to Core's Location | |
| Summary Year, R | Whole number | A calendar year |
| Average Employees, R | Whole number | |
| Hours Worked, R | Whole number | |
| Death Count, Days Away Case Count | Whole number | Worked out, and so are the next four rows |
| Limited Work Case Count, Other Case Count | Whole number | |
| Total Days Away, Total Days Limited | Whole number | |
| Injury Count, Skin Disorder Count, Breathing Condition Count | Whole number | |
| Poisoning Count, Hearing Loss Count, Other Illness Count | Whole number | |
| Case Rate, Days Away Rate | Decimal | Worked out, for every 100 full-time workers |
| Certified By Person, P | Lookup to Contact | A senior official |
| Certified By Title | Text | |
| Certified Date | Date | |
| Posted Date, Taken Down Date | Date | February 1 and April 30 under the federal rule |
| Sent To Agency Date | Date | |
| Required Report | Lookup to Core's Required Report | |
| Document | Lookup to Core's Document | |
| Injury Summary Status, R | New choice | Draft, Certified, Posted, Finished |

A workplace with no injuries still gets one, with zeros.

## Second round: inspections, reasons and violence

Five tables.

### Safety Inspection

**The inspector owns it.** One row is one visit. A flow makes the next one, so a missed one shows as late.

**Name:** parts. The workplace and the planned date.

| Column | Type | Notes |
| --- | --- | --- |
| Workplace, R | Lookup to Core's Location | |
| Organization Unit | Lookup | |
| Safety Inspection Kind, R | New choice | Regular, Higher Risk, Follow-Up, After An Incident, Report Of Danger |
| Compliance Framework | Lookup | The list of things to check |
| Hazard | Lookup | For a follow-up, or a report of danger |
| Planned Date, R | Date | |
| Visit Date | Date | |
| Inspector Person, R, P | Lookup to Contact | |
| Staff Representative Person, P | Lookup to Contact | Who came along for the staff |
| Was Announced, R | Yes or no | |
| Areas Covered | Long text | |
| Items Checked, Problems Found | Whole number | Worked out |
| Inspection Notes | Long text | |
| Next Inspection Due Date | Date | |
| Cancel Reason | Long text | |
| Safety Inspection Status, R | New choice | Planned, Late, Under Way, Finished, Canceled |

### Safety Inspection Result

**The inspection's owner has it.** One row is one thing checked.

**Name:** parts. The item checked and the visit date.

| Column | Type | Notes |
| --- | --- | --- |
| Safety Inspection, R | Lookup | |
| Compliance Requirement | Lookup | |
| Item Checked, R | Text | Copied, and locked |
| Item Result | Core's Pass Fail Status | Empty until it's checked, or when it doesn't apply |
| Item Notes | Long text | |
| Fixed On The Spot | Yes or no | |
| Photo | Lookup to Core's Document | |
| Sort Order | Whole number | |

**A problem that wasn't fixed on the spot becomes a hazard.**

### Incident Review

**The person leading it owns it.** One row is one look at why something happened. It holds no names and no medical details.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Review Number, R | Text, numbered automatically | |
| Safety Incident, R | Lookup to Core's Safety Incident | |
| Incident Review Depth, R | New choice | Short, Full |
| Is Required, R | Yes or no | Worked out from how bad it was, or could have been |
| Lead Person, R, P | Lookup to Contact | Not the supervisor, for a full review |
| Due Date, R | Date | |
| Scene Visited Date | Date | |
| What Was Looked At | Long text | Required to finish. The place, photos, equipment and talks with people. |
| Order Of Events | Long text | |
| What Made It Easy | Long text | Required to finish. What made it easy to go wrong. |
| Review Conclusion | Long text | Required to finish |
| Lesson To Share | Long text | In words that are safe for everyone to read |
| Committee Date | Date | When the safety committee looked at it |
| Finished Date | Date | |
| Document | Lookup to Core's Document | |
| Incident Review Status, R | New choice | Assigned, Under Way, Finished |

**A many-to-many link to Contact** holds the rest of the team.

### Incident Cause

**The review's owner has it.** One row is one reason.

**Name:** parts. The review's number and the kind of cause.

| Column | Type | Notes |
| --- | --- | --- |
| Incident Review, R | Lookup | |
| Incident Cause Kind, R | New choice | Equipment, Workplace Layout, Procedure, Training, Staffing Or Workload, Supervision, Protective Gear, Weather Or Surroundings, What Someone Did |
| Cause Description, R | Long text | |
| Cause Evidence, R | Long text | |
| Is Root Cause, R | Yes or no | |
| Hazard | Lookup | The unsafe condition behind it |
| No Fix Reason | Long text | Required when nothing will be done about it |

**A review can't finish** with What Someone Did as its only cause.

### Workplace Violence Report

**The safety office's team owns it.** Only that office can open it. One row goes with one violent incident or threat, whether or not anyone was hurt.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Violence Report Number, R | Text, numbered automatically | |
| Safety Incident, R | Lookup to Core's Safety Incident | |
| Violence Kinds, R | New choice, several allowed | Physical Attack, Weapon Or Object, Threat, Sexual Assault Or Threat, Animal, Other |
| Violence Source Type, R | New choice | No Business There, Customer Or Client, Coworker, Personal Relationship |
| Who Did It, R | New choice | Customer Or Client, Their Family Or Friend, Stranger, Coworker, Supervisor, Partner Or Spouse, Relative, Other |
| Violence Place, R | New choice | Inside, Parking Or Outdoors, Somewhere Else |
| Violence Circumstances | New choice, several allowed | Usual Work, Poor Light, Rushed, Low Staffing, Working Alone, Couldn't Get Help, Out In The Community, Unfamiliar Place |
| People Involved, P | Long text | Names and job titles. They never go in the log. |
| Witness Names, P | Long text | |
| Security Or Police Called, R | Yes or no | |
| Their Response | Long text | |
| Protection Afterward, R | Long text | What keeps people safe from it happening again |
| Log Description, R | Long text | What happened, with nothing that points to anyone |
| Report Written By Person, P | Lookup to Contact | |
| Report Written Date | Date | |
| Violence Report Status, R | New choice | Draft, Finished |

## Third round: claims and coming back

Two tables.

### Injury Claim

**The claims coordinator owns it.** Only they and the people they share it with can open it. One row is one claim, and someone else pays it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Claim Number, R | Text, numbered automatically | Ours |
| Injury Case, R | Lookup | |
| Form Due Date | Date | Worked out. One working day in California. |
| Form Given Date | Date | |
| Filed Date | Date | When the employee gave it back |
| Send By Date | Date | Worked out. Ten working days for a federal agency. |
| Sent Date | Date | |
| Administrator Account, P | Lookup to Account | The insurer, the administrator or the federal program |
| Administrator Claim Number | Text | |
| Injury Claim Kind | New choice | Medical Only, Lost Time, Death, For The Record |
| We Dispute It, R | Yes or no | |
| Dispute Reason | Long text | |
| Injury Claim Decision, R | New choice | Waiting, Accepted, Accepted In Part, Denied |
| Injury Claim Decision Date | Date | Required with a decision |
| Injury Claim Decision Reason | Long text | |
| Earlier Injury Claim Decision | The same choice | Worked out, when a decision changes |
| Is Under Appeal | Yes or no | |
| Pay Continues Start Date, Pay Continues End Date | Date | Up to 45 days for a federal agency |
| Medical Cost, Wage Cost, Other Cost | Money | |
| Reserve Amount | Money, hidden | What the outside firm sets aside for the rest *Added January 1, 2027.* |
| Costs As Of Date | Date | Required with any cost |
| Agency Loss | Lookup to Core's Agency Loss, hidden | A flow sends it one total, and never which cost was which *Added January 1, 2027.* |
| Job Rights End Date | Date | When their right to the old job runs out |
| Closed Date | Date | |
| Injury Claim Status, R | New choice | Form Given, Filed, Open, Closed, Not Filed |

**It can't close while the decision is Waiting.** An employee who never files ends at Not Filed.

### Modified Duty Offer

**The claims coordinator owns it, and shares it with the supervisor.** One row is one try at finding work that fits the limits.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Offer Number, R | Text, numbered automatically | |
| Injury Case, R | Lookup | |
| Work Restriction, R | Lookup | The limits it has to fit |
| Offered Person, R, P | Lookup to Contact | |
| Work Was Found, R | Yes or no | |
| No Work Reason | Long text | Required when it wasn't |
| Offered Work | Long text | |
| Hours Per Week | Decimal | |
| Organization Unit | Lookup | Where the work is |
| Supervisor Person, P | Lookup to Contact | |
| Union Agreement Checked | Yes or no | Whether the contract's steps were followed |
| Offer Date | Date | |
| Answer By Date | Date | |
| Modified Duty Answer | New choice | Accepted, Turned Down, No Answer |
| Turned Down Reason | Long text | |
| Start Date, End Date | Date | |
| Next Check Date | Date | |
| Duty End Reason | New choice | Back To Usual Work, Limits Changed, Work Ran Out, Left The Agency, Other |
| Modified Duty Status, R | New choice | Looking, Offered, Working, Ended |

## Links and columns these add

| Table | Gains |
| --- | --- |
| Safety Incident, in Core | Incident Number, numbered automatically. It becomes the name. |
| Corrective Action, in Core | Hazard, and Incident Cause from round 2 |
| Risk Acceptance, in Core | Hazard. It's never allowed for an imminent one. |
| Hazard, in round 2 | Safety Inspection Result |

That's 5 columns. **Incident Number changes an approved Core table.** Fleet and Legal Matters point to Safety Incident too, and a number is the only name that's safe in all three places.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[The federal injury report](https://www.nj.gov/health/workplacehealthandsafety/documents/peosh/njosh301.pdf),** in New Jersey's copy: 18 facts about the person, the treatment and what happened | Partly. Home address, birth date and hire date aren't here. They come from HR's records when the form is printed. |
| **[Which cases count](https://www.law.cornell.edu/cfr/text/29/1904.7):** time away, limited work, more than first aid, passing out, or a serious diagnosis | Yes. The last two were added by this test. |
| Calendar days, not work days, starting the day after, up to 180 | Yes. This test moved Work Restriction to the first round. |
| A doctor's advice decides the days, even if the person does something else | Yes |
| **[Private cases](https://www.law.cornell.edu/cfr/text/29/1904.29):** six kinds, with no name on the log | Yes. Log Description was added by this test. |
| **[Calls about the worst cases](https://www.law.cornell.edu/cfr/text/29/1904.39):** eight or 24 hours | Yes. The rule has exceptions, such as some road crashes, so a person decides. |
| **[The yearly summary](https://www.law.cornell.edu/cfr/text/29/1904.32):** average staff, hours, a senior official's signature and the posting dates | Yes |
| **[Federal reports of danger](https://www.law.cornell.edu/cfr/text/29/1960.28):** a log with the time, place, level and action | Yes |
| A written answer within 15 days when there won't be an inspection | Yes, with Tell Reporter By Date. Added by this test. |
| **[Fixes that take over 30 days](https://www.law.cornell.edu/cfr/text/29/1960.30):** the reason, the dates, and what protects people | Yes. Why It Takes Longer was added by this test. |
| **[Federal accident reviews](https://www.law.cornell.edu/cfr/text/29/1960.29):** every one, in line with how serious it was | Yes, with Incident Review Depth. Added by this test. |
| **[California's violence log](https://california.public.law/codes/labor_code_section_6401.9):** the type, who did it, the circumstances, the place and what was done | Yes, with the new table |
| **[New York's violence report](https://forms.labor.ny.gov/WP/CR800.6.pdf),** for public employers: names, job titles and witnesses | Yes, with the new table |
| The victim's name taken off before the report is shared | Yes, with Log Description |
| A yearly look for patterns in violent incidents | Partly. A view shows them, and nothing records that someone looked. |
| **[Federal claims](https://www.law.cornell.edu/cfr/text/20/10.110):** sent within 10 working days | Yes |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [San Diego](https://www.sandiego.gov/sites/default/files/22-008_workplace_safety_workers_comp.pdf): no rule for finding root causes or following up | Yes |
| Warning signs of false claims that nobody tracked | No, on purpose. A suspicion about a person belongs in Investigations. |
| [Riverside](https://www.riversideca.gov/sites/default/files/Internal_Audit/2025/WC%20Final%20Report.pdf): claims that don't come from any reported incident | Yes. Safety Incident is optional because of this test. |
| Facts that can be split by kind of injury and office | Yes. Injury Nature and Body Part were added by this test. |
| The employee's own statement | Yes. Added by this test. |
| [BART](https://oig.bart.gov/files/f293bb677/Workers%27+Compensation+Audit+Report+2_Program+Oversight+and+Internal+Controls+Final.pdf): 131 closed claims that were neither accepted nor denied | Yes. A claim can't close that way. |
| 55 claims marked both accepted and denied | Yes. There's one answer. Earlier Injury Claim Decision was added, because some really do change. |
| Union contract steps for modified work that weren't followed | Partly. It asks the question, and can't check the answer. |
| [Community Transit, Washington, 2024](https://www.bidnetdirect.com/washington/solicitations/closed-bids/statewide/Safety-Management-Information-System/443358611929) (summary): staff can report accidents, close calls and unsafe conditions | Yes, once the form is tested |
| Following each report to the end | Yes |
| Safety awards, such as a million miles of driving | No |
| [Houston, 2023](https://www.bidnetdirect.com/public/supplier/solicitations/statewide/42930136961/abstract) (summary): inspections, hazards, incidents and tasks | Yes |
| Safety meetings, job safety studies and chemical safety sheets | No. They'd be a later round. |
| A phone app that works with no signal | No. It hasn't been looked at. |
| [San Mateo County](https://media.governmentnavigator.com/media/bid/1727385945_2024-09-26_2024-RFP-00264.pdf): days lost and days on modified duty, counted for each claim | Yes, on the injury case |
| The state's first report of injury, printed from the system | No. Each state has its own form. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Work Restriction moves from round 3 to round 1 | The log needs the days, and the days come from each restriction |
| A new table, Workplace Violence Report | Two states require facts that fit nowhere else, and many violent incidents hurt nobody |
| An injury case doesn't need an incident | Some injuries build up, with no one moment to record |
| All staff can read hazards | The design said everyone at that workplace. Dataverse doesn't know who works where, and the name is hidden. |
| The reporter's name is always hidden | Dataverse can hide a column from a group of people, and not for one row at a time |
| Names are numbers, and Safety Incident gets one | A lookup shows a name to people who can't open the record |

## Library changes

The domain isn't in the library yet. Its outline gains five things:

| Process | Add |
| --- | --- |
| Report a danger | A name that's always hidden, and a date to answer by |
| Respond to an injury | Illnesses that build up, with no incident |
| Keep the log | Six kinds of private case, and how days are counted |
| Find out why | The facts two states want about violence |
| Follow the claim | One decision at a time, and the one before it |

## Decisions

Every decision is approved.

1. **Build the first round,** four tables, with these columns. *Approved.*
2. **Build the second round,** five tables. *Approved.*
3. **Build the third round,** two tables. *Approved.*
4. **Move Work Restriction to the first round.** *Approved.* This changes the approved design.
5. **Add Workplace Violence Report,** in the second round. *Approved.* This changes the approved design. An agency in California or New York would want it in the first round.
6. **Let an injury case stand without an incident.** *Approved.*
7. **Let all staff read hazards,** with the reporter's name always hidden. *Approved.* The safety office has to keep names out of the summary.
8. **Keep the deadlines as settings,** and not as a table. *Approved.*
9. **Give Safety Incident a number, and use it as the name.** *Approved.* This changes approved Core columns.
10. **Add the other columns to Corrective Action, Risk Acceptance and Hazard.** *Approved.*
11. **Add the 31 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.** Hiding a column worked in the [Legal Matters test](legal-matters-test.md). Hiding a person lookup, with the form creating the record, hasn't been tried.
- **The report form.** The [test](staff-without-a-license.md#a-test-for-you-to-approve-later) for staff without a license hasn't run, and everyone needs this form.
- **State rules.** I read California's and New York's rules on violence. Reporting times and forms for injuries can differ, and I haven't read any state's rules on those.
- **Full requests for safety software.** Community Transit's and Houston's notices are short summaries on a bid site.
- **The special cases on the log.** Needle injuries, hearing loss and tuberculosis each have a rule of their own, which I didn't read.
- **How long to keep a case.** The federal log stays five years. A claim can last far longer.
- **Forms, views, roles and flows.** Those come with the build.
