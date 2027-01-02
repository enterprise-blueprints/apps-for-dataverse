# Columns: Emergency Management and Disaster Recovery

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Emergency management design](emergency-management.md) · [Disaster recovery design](money-in-and-out.md#disaster-recovery) · [Core's columns](core-columns.md) · [Financial columns](financial-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 11 in the build order: all three rounds of Emergency Management, and both rounds of Disaster Recovery. That's 27 tables and 444 columns, with 37 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** All its tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **Testing it against real rules adds three tables:** each area told to evacuate, each extension of a declaration, and whether each essential function is working.
- **The evacuation table fills a real hole.** The design says to show areas with an evacuation order and no alert. Nothing in it held the order, or whether the alert arrived.
- **Activation moves from round 3 to round 2.** Continuity plans get activated too, and every check-in needs to say which time it was for.
- **Nobody can change a log entry,** because no role gets the right to. A mistake gets a second entry.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means it's in Operational Excellence or Core's After Action Report today, sometimes under another name, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

A user or team owns every table here. A part has the same owner as its parent unless it says otherwise. Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

## Emergency Management: first round

Plans, exercises and reviews. It needs only Core.

### Emergency Plan

**The emergency manager's team owns it.** Plans can show weak points, so not everyone can open one.

**Name:** a title, such as "County emergency plan".

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Plan Type, R | New choice | Emergency Operations, Annex, Continuity, Hazard Mitigation, Hazard Study, Evacuation, Procedure, Other |
| Organization Unit, R | Lookup | |
| Parent Plan | Lookup to Emergency Plan | For an annex |
| Hazard Study | Lookup to Emergency Plan | The study it's based on |
| Emergency Types | Core's choice, several allowed | The hazards it covers |
| Plan Version, R | Text | |
| Plan Summary | Long text | |
| Legal Authority | Lookup | |
| Adopted By Person, P | Lookup to Contact | The head who signed it |
| Adopted Date | Date | |
| Formal Decision | Lookup to Core's Formal Decision | When a council or board adopts it |
| Outside Reviewer Account, P | Lookup to Account | Such as the state |
| Outside Approval Date | Date | |
| Outside Approval End Date | Date | |
| Last Reviewed Date | Date | |
| Reviewed By Names, P | Text | Everyone who took part |
| Next Review Date, R | Date | |
| Next Adoption Date | Date | |
| Last Tested Date | Date | Worked out from exercises and activations |
| Next Test Date | Date | |
| Replaces Plan | Lookup to Emergency Plan | |
| Emergency Plan Status, R | New choice | Draft, In Review, In Effect, Replaced |
| Public URL | Link | The version the public can read |
| Document | Lookup to Core's Document | |

### Emergency Plan Duty

**The office that has the duty owns it.** It can always see its own, even when it can't open the plan.

**Name:** a title. The duty, in a few words.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Plan, R | Lookup | |
| Description, R | Long text | |
| Duty Phase, R | New choice | Before, During, After, Always |
| Duty Role, R | New choice | Leads, Helps |
| Organization Unit | Lookup | One of these two is filled in |
| Responsible Account, P | Lookup to Account | Another agency |
| Backup Organization Unit | Lookup | |
| Backup Account, P | Lookup to Account | |
| Confirm By Date | Date | Once a year, and when the plan changes |
| Duty Answer, R | New choice | Waiting, Confirmed, Not Ours |
| Answer Notes | Long text | Why it isn't theirs |
| Confirmed By Person, P | Lookup to Contact | |
| Confirmed Date | Date | |

### Emergency Exercise

**The person running it owns it.** It's Operational Event today.

**Name:** parts. The number and a title. Every exercise starts with the word "Exercise", so nobody takes it for a real event.

| Column | Type | Notes |
| --- | --- | --- |
| Exercise Number, R, M | Text, numbered automatically | |
| Exercise Title, R, M | Text | Today's names move here |
| Exercise Type, R, M | Choice, with [changes](#choices) | |
| Exercise Purpose, M | Long text | |
| Exercise Scope, M | Long text | |
| Scenario, M | Long text, a hidden column | Knowing it would spoil the exercise |
| Emergency Type | Core's choice | |
| Organization Unit, R, M | Lookup | |
| Coordinator Person, P, M | Lookup to Contact | |
| Controller Person, P, M | Lookup to Contact | |
| Location, M | Lookup to Core's Location | |
| Moves To Another Site, R | Yes or no | Continuity rules ask for one of these a year |
| Scheduled Start Date Time, R; Scheduled End Date Time, M | Date and time | |
| Actual Start Date Time, Actual End Date Time, M | Date and time | |
| Actual Cost, M | Money | |
| People Count, M | Whole number | Worked out |
| Overall Result, M | Core's choice | |
| Exercise Stage, R, M | Choice, as it is | |
| Document, M | Lookup to Core's Document | |

A many-to-many link lists the plans it tests.

### Exercise Objective

It merges Operational Event Objective and Operational Event Outcome.

**Name:** a title. What's tested, in a few words.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Exercise, R, M | Lookup | |
| Objective Number, M | Whole number | |
| Objective Description, R, M | Long text | |
| Capability Tested | Text | Such as "Mass care" |
| Emergency Plan Duty | Lookup | The duty it tests |
| Priority, M | Core's choice | |
| Success Criteria, M | Long text | |
| Performance Target, M | Text | |
| Actual Performance, M | Text | |
| Objective Result, M | Core's choice | Met, Partially Met, Not Met or Exceeded |
| Evaluator Person, P, M | Lookup to Contact | |
| Evaluation Date, M | Date | |
| Strengths Seen, M | Long text | |
| Problems Seen, M | Long text | |
| Problem Cause, M | Long text | |

### Exercise Participant

**Name:** parts. The exercise's number and the role. The person's name stays out.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Exercise, R, M | Lookup | |
| Participant Person, P, M | Lookup to Contact | At least one of these three is filled in |
| Organization Unit, M | Lookup | |
| Participant Account, P | Lookup to Account | Another agency |
| People Count | Whole number | When an agency sends several |
| Exercise Participant Role, R, M | Choice, as it is | |
| Attendance Status, M | Core's choice | |
| Check In Date Time, M | Date and time | |
| Feedback, M | Long text | |
| Performance Notes, M | Long text | |

### After-Action Review

**The person leading the review owns it.** It's Core's After Action Report today. A flow opens one when an exercise ends or an activation closes.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Review Number, R, M | Text, numbered automatically | |
| Emergency | Lookup to Core's Emergency | One of these two is filled in |
| Emergency Exercise, M | Lookup | |
| Organization Unit, R, M | Lookup | |
| Event Date, M | Date | |
| Review Due Date, R | Date | |
| Lead Person, P, M | Lookup to Contact | Report Author today |
| Executive Summary, M | Long text | |
| What Went Well, M | Long text | |
| Areas For Improvement, M | Long text | |
| How Warnings Reached People | Long text | |
| Technology Problems | Long text | What got in the way of warnings |
| Overall Result, M | Core's choice | |
| The approval | Four columns | |
| Final Date, M | Date | |
| Fixes Set Up By Date | Date | Worked out, such as 45 days after it's final |
| Told State Date | Date | |
| After-Action Review Status, R | New choice | Open, Being Written, In Review, Final |
| Is Public | Yes or no | |
| Public URL | Link | |
| Document, M | Lookup to Core's Document | |

**Each fix is Core's Corrective Action.** So today's Recommendations column goes, and its text turns into corrective actions by hand.

## Emergency Management: second round

Keeping the agency's own work going.

### Emergency Activation

**The person in charge of it owns it.** One row is one time the operations center opened, or a continuity plan went into effect.

**Name:** parts. The number and its kind, starting with "Exercise" when it is one.

| Column | Type | Notes |
| --- | --- | --- |
| Activation Number, R | Text, numbered automatically | |
| Activation Kind, R | New choice | Operations Center, Continuity Plan |
| Emergency | Lookup to Core's Emergency | One of these two is filled in |
| Emergency Exercise | Lookup | |
| Is Exercise, R | Yes or no | Worked out. Every list and total uses it. |
| Emergency Plan | Lookup | The plan it follows |
| Activation Level, R | New choice | Watching, Partly Open, Fully Open |
| Activation Reason, R | Long text | |
| Location, R | Lookup to Core's Location | |
| Ordered By, P | Lookup to User | |
| Director Person, P | Lookup to Contact | |
| Opened Date Time, R | Date and time | |
| Ready By Date Time | Date and time | Such as 12 hours later |
| Ready Date Time | Date and time | When it could do its work |
| Closed Date Time | Date and time | |

### Essential Function

**The office that does the work owns it.**

**Name:** a title, such as "Pay employees".

| Column | Type | Notes |
| --- | --- | --- |
| Organization Unit, R | Lookup | |
| Description, R | Long text | |
| Function Rank, R | New choice | Most Essential, Essential, Supports Another |
| Legal Authority | Lookup | |
| Back Within Hours, R | Whole number | |
| Longest Outage Hours | Whole number | After this, real harm starts |
| Fewest Staff Needed | Whole number | |
| Lead Person, P | Lookup to Contact | |
| Other Location | Lookup to Core's Location | Where it can move |
| Can Be Done From Home, R | Yes or no | |
| Takeover Organization Unit | Lookup | Who does it if this office can't at all |
| Takeover Account, P | Lookup to Account | |
| How To Keep It Going, R | Long text | |
| Next Review Date, R | Date | |
| The approval | Four columns | |
| Document | Lookup to Core's Document | |

### Function Need

**Name:** a title, such as "Payroll system".

| Column | Type | Notes |
| --- | --- | --- |
| Essential Function, R | Lookup | |
| Function Need Kind, R | New choice | System, Record, Supplier, Skill, Equipment, Building Or Utility, Another Function |
| Needed Function | Lookup to Essential Function | |
| Supplier Account, P | Lookup to Account | |
| Need Description | Long text | |
| Needed Within Hours | Whole number | |
| What To Do Without It, R | Long text | |
| Where The Copy Is | Text | For a record. Never a password or a code. |
| Ready At Other Site | Yes or no | |
| Last Checked Date | Date | |

### Succession Entry

**The office whose role it is owns it.** One row is one person in line for one role.

**Name:** parts. The role and the order.

| Column | Type | Notes |
| --- | --- | --- |
| Role Title, R | Text | |
| Organization Unit, R | Lookup | |
| Successor Order, R | Whole number | |
| Successor Title, R | Text | Most orders name a job, not a person |
| Successor Person, P | Lookup to Contact | Who has that job now |
| Location | Lookup to Core's Location | So they aren't all in one building |
| Powers That Pass, R | Long text | |
| Limits | Long text | |
| Takes Effect When, R | Long text | |
| Signing Authority | Lookup to Core's Signing Authority | |
| Legal Authority | Lookup | |
| The approval | Four columns | |
| Effective Start Date, R; Effective End Date | Date | |
| Document | Lookup to Core's Document | |

### Staff Check-In

**The continuity team owns it, and only they and the person can see it.** A flow makes a row for each person when a plan is activated.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Check-In Number, R | Text, numbered automatically | |
| Emergency Activation, R | Lookup | |
| Staff Person, R, P | Lookup to Contact | |
| Organization Unit | Lookup | |
| Is On Continuity Team, R | Yes or no | They get less time to answer |
| Due Date Time, R | Date and time | |
| Reached Date Time | Date and time | |
| Reached By, P | Lookup to User | |
| Method Of Contact | Core's choice | |
| Check-In Result, R | New choice | Not Reached, Safe, Needs Help |
| Able To Work | New choice | Yes, From Another Place, No |
| Available From Date | Date | |
| Notes | Long text | No medical details, and no address |
| Delete After Date, R | Date | |

### Function Status

New. One row is how one function was doing at one time. **The office that does the work owns it.**

**Name:** parts. The function and the time.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Activation, R | Lookup | |
| Essential Function, R | Lookup | |
| Reported Date Time, R | Date and time | |
| Reported By, P | Lookup to User | |
| Function Condition, R | New choice | Working, Partly Working, Stopped |
| Working From Location | Lookup to Core's Location | |
| Problem Description | Long text | |
| Expected Back Date Time | Date and time | |

## Emergency Management: third round

Running a response. **Test this round under load before anyone relies on it,** as the design says.

### Emergency Declaration

**The emergency manager's team owns it.** Each level of government's declaration is its own row, so a storm with four federal numbers has four.

**Name:** a title, such as "County declaration, October flood".

| Column | Type | Notes |
| --- | --- | --- |
| Emergency, R | Lookup to Core's Emergency | |
| Declaration Level, R | New choice | Local, State, Federal Emergency, Federal Major Disaster |
| Declaration Number | Text | |
| Federal Disaster Number | Text | |
| Declaring Account, P | Lookup to Account | |
| Signed By Person, P | Lookup to Contact | |
| Area Covered, R | Long text | |
| Declaration Reason, R | Long text | |
| Legal Authority | Lookup | |
| Powers Used | Long text | |
| Rules Set Aside | Long text | Such as purchasing rules |
| Ask By Date | Date | Such as 30 days after the event |
| Asked Date | Date | |
| Start Date Time | Date and time | |
| End Date Time | Date and time | The latest one. Extensions move it. |
| Longest End Date | Date | When the law caps it |
| Denied Date | Date | |
| Appeal By Date | Date | |
| Appeal Sent Date | Date | |
| Appeal Result | Long text | |
| Emergency Declaration Status, R | New choice | Draft, Asked For, In Effect, Ended, Denied |
| Ended Date | Date | |
| Formal Decision | Lookup to Core's Formal Decision | |
| Document | Lookup to Core's Document | |

### Declaration Extension

New. It's locked once it's approved.

**Name:** parts. The declaration and the new end date.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Declaration, R | Lookup | |
| Old End Date Time, R | Date and time | Copied |
| New End Date Time, R | Date and time | |
| Extension Reason, R | Long text | |
| Formal Decision | Lookup to Core's Formal Decision | When a council or board has to vote |
| The approval | Four columns | |
| Document | Lookup to Core's Document | |

### Activation Assignment

**The person in the position owns it.**

**Name:** parts. The position and when the shift starts.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Activation, R | Lookup | |
| Activation Position, R | New choice | Director, Operations, Planning, Logistics, Finance, Public Information, Safety, Liaison, Other |
| Position Detail | Text | |
| Assigned Person, R, P | Lookup to Contact | |
| Home Agency Account, P | Lookup to Account | |
| Reports To Assignment | Lookup to Activation Assignment | |
| Credential Assignment | Lookup to Core's Credential Assignment | What qualifies them |
| Shift Start Date Time, R; Shift End Date Time | Date and time | |
| Checked In Date Time, Checked Out Date Time | Date and time | |
| Handover Notes | Long text | |

### Operational Period

**The planning section owns it.** It's locked once it's approved.

**Name:** parts. The activation's number and the period's.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Activation, R | Lookup | |
| Period Number, R | Whole number | |
| Start Date Time, R; End Date Time, R | Date and time | |
| Period Objectives, R | Long text | |
| Expected Conditions | Long text | Such as the weather |
| Safety Message | Long text | |
| The approval | Four columns | |
| Document | Lookup to Core's Document | The signed action plan |

### Situation Report

**The planning section owns it.** It's locked once it's sent.

**Name:** parts. The activation's number and the report's.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Activation, R | Lookup | |
| Report Number, R | Whole number | |
| Operational Period | Lookup | |
| As Of Date Time, R | Date and time | |
| Situation Summary, R | Long text | |
| People Killed, People Hurt, People Missing | Whole number | Confirmed ones only |
| People In Shelters | Whole number | |
| Biggest Needs | Long text | |
| Next Steps | Long text | |
| Approved By, P | Lookup to User | |
| Sent Date Time | Date and time | |
| Sent To | Long text | |
| Document | Lookup to Core's Document | |

### Emergency Log Entry

**Whoever writes it owns it, and nobody can change it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Entry Number, R | Text, numbered automatically | |
| Emergency Activation, R | Lookup | |
| Happened Date Time, R | Date and time | |
| Recorded Date Time | Date and time | Dataverse fills it in |
| Recorded By, P | Lookup to User | Dataverse fills it in |
| Activation Position | Choice | The one they were working in |
| Log Entry Kind, R | New choice | Event, Decision, Message, Action, Correction |
| What Happened, R | Long text | |
| Decided By Person, P | Lookup to Contact | For a decision |
| Corrects Entry | Lookup to Emergency Log Entry | |
| Emergency Resource Request | Lookup | |

### Emergency Resource Request

**The logistics section owns it.** Whoever asked can follow it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, R | Text, numbered automatically | |
| Emergency Activation, R | Lookup | |
| Requested By Person, R, P | Lookup to Contact | |
| Organization Unit | Lookup | |
| Requesting Account, P | Lookup to Account | |
| What Is Needed, R | Long text | |
| Request Purpose, R | Long text | |
| Resource Kind, R | New choice | People, Team, Equipment, Vehicle, Supplies, Building, Service |
| Quantity, R | Decimal | |
| Quantity Unit Name | Text | |
| Deliver To, R | Text | |
| Contact There, Contact There Phone, P | Text | |
| Needed By Date Time, R | Date and time | |
| Needed Until Date | Date | |
| Priority, R | Core's choice | |
| Substitute Allowed | Text | |
| The approval | Four columns | |
| Resource Source | New choice | Our Own, Mutual Aid, The State, Another State, Vendor, Donated |
| Outside Request Number | Text | The state system's |
| Resource Request Status, R | New choice | New, Approved, Looking, Partly Filled, Filled, Turned Down, Canceled |

### Emergency Resource Assignment

One thing sent to fill a request. **The logistics section owns it.**

**Name:** parts. The request's number and the source.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Resource Request, R | Lookup | |
| Source Account, P | Lookup to Account | Empty when it's the agency's own |
| Resource Description, R | Text | |
| Quantity, R | Decimal | |
| Agreement | Lookup to Core's Agreement | |
| Confirm In Writing By Date | Date | 30 days after a request by word of mouth |
| Confirmed In Writing Date | Date | |
| Estimated Cost | Money | |
| Rate | Money | |
| Rate Unit | New choice | Hour, Day, Mile, Each |
| Sent Date Time, Arrived Date Time, Released Date Time | Date and time | |
| Hours Used | Decimal | |
| Hours On Standby | Decimal | |
| Standby Hours Allowed | Decimal | What the agreement allows |
| Standby Reviewed By, P | Lookup to User | Who decided to keep paying |
| Standby Reviewed Date | Date | |
| Actual Cost | Money | |
| Proof Is Complete, R | Yes or no | Hours, rates and invoice all on file |
| Resource Assignment Status, R | New choice | Ordered, On The Way, Working, On Standby, Released, Canceled |
| Document | Lookup to Core's Document | |

### Evacuation Order

New. One row is one area told to leave or stay in. **The operations section owns it.**

**Name:** parts. The area and the level.

| Column | Type | Notes |
| --- | --- | --- |
| Emergency Activation, R | Lookup | |
| Area Name, R | Text | The zone's own code, when there is one |
| Evacuation Level, R | New choice | Get Ready, Leave Now, Stay Inside |
| Asked For Date Time | Date and time | When someone in the field asked |
| Asked For By Person, P | Lookup to Contact | |
| Decision Date Time, R | Date and time | |
| Decided By, P | Lookup to User | |
| People In Area | Whole number | An estimate |
| Public Alert | Lookup | The first one sent to this area |
| Alert Reached Area, R | New choice in Core, Yes No Not Checked | Yes, No, Not Checked |
| Alert Reached Date Time | Date and time | From the alert system's own record |
| Replaces Order | Lookup to Evacuation Order | |
| Lifted Date Time | Date and time | |

**A list shows every order with no alert, or one nobody has checked.** In the Palisades fire, one alert meant for a large area [never reached three zones in it](https://www.auditor.ca.gov/reports/2025-114/).

### Public Alert

**The public information section owns it.** It records an alert, and doesn't send one.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Alert Number, R | Text, numbered automatically | |
| Emergency Activation, R | Lookup | |
| Alert Message, R | Long text | |
| Alert Channels, R | New choice, several allowed | Phone Alert, Broadcast, Sign-Up List, Siren, Social Media, Website, Door To Door |
| Alert Area, R | Text | |
| Asked For Date Time | Date and time | |
| Approved By, P | Lookup to User | |
| Approved Date Time | Date and time | |
| Sent Date Time | Date and time | |
| Sent By, P | Lookup to User | |
| Alert Ends Date Time | Date and time | |
| Outside Alert Number | Text | The alert system's |
| Alert Send Result, R | New choice | Waiting, Sent, Partly Sent, Failed |
| Alert Problem | Long text | |
| Corrects Alert | Lookup to Public Alert | |

A many-to-many link to Core's Language lists the languages it went out in.

## Disaster Recovery: first round

Getting paid back for rebuilding. It needs Core and the [Financial foundation](financial-columns.md#the-financial-foundation), and not Emergency Management. The two share Core's Emergency.

### Damage Item

**The office whose thing was damaged owns it.**

**Name:** a title, such as "Mill Road bridge".

| Column | Type | Notes |
| --- | --- | --- |
| Emergency, R | Lookup to Core's Emergency | |
| Organization Unit, R | Lookup | |
| Location | Lookup to Core's Location | |
| Place Description, R | Text | |
| Latitude, Longitude | Decimal | |
| Asset Number | Text | Typed, because the asset belongs to another foundation |
| Damage Description, R | Long text | |
| Recovery Work Category, R | New choice | Debris, Emergency Protection, Roads And Bridges, Water Control, Buildings And Equipment, Utilities, Parks And Other |
| Found Date, R | Date | |
| Report By Date | Date | Such as 60 days after the first meeting |
| Reported Date | Date | |
| First Estimate | Money | |
| Estimated By Person, P | Lookup to Contact | |
| Insurance Cover, R | New choice in Core, Yes No Not Sure | Yes, No, Not Sure |
| Agency Loss | Lookup to Core's Agency Loss | *Added January 1, 2027.* |
| Recovery Project | Lookup | Several items can share one |
| Damage Item Status, R | New choice | New, Reported, On A Project, Not Covered, Fixed |
| Document | Lookup to Core's Document | Photos from before and after |

### Recovery Project

**The recovery manager owns it.** One row is one worksheet.

**Name:** a title, such as "Replace Mill Road bridge".

| Column | Type | Notes |
| --- | --- | --- |
| Emergency, R | Lookup to Core's Emergency | |
| Organization Initiative, R | Lookup to Core's Organization Initiative | Its estimates are Core's Initiative Estimate |
| Award Received | Lookup, in the Financial foundation | |
| Funder Project Number | Text | |
| Organization Unit, R | Lookup | |
| Recovery Work Category, R | Choice | |
| Is Permanent Work, R | Yes or no | It sets the time allowed |
| Scope Of Work, R | Long text | |
| Project Size, R | New choice | Small, Large |
| Approved Amount | Money | |
| Paid Share Percent | Decimal | What the funder covers |
| Approved Date | Date | |
| First Finish By Date | Date | Copied once, then locked |
| Finish By Date | Date | Only an approved change moves it |
| Work Finished Date | Date | |
| Total Cost | Money | Worked out from the costs |
| Total Without Proof | Money | Worked out |
| Total Insurance | Money | Worked out |
| Progress Notes | Long text | |
| Next Progress Report Date | Date | |
| Recovery Project Status, R | New choice | Draft, Sent, Approved, Work Under Way, Work Finished, Closed, Refused |
| Closed Date | Date | Not while an insurance payment is open |

### Recovery Cost

**The person who keeps the project's costs owns it.** Only the recovery team can open one, because a labor row shows pay.

**Name:** parts. Its kind and date.

| Column | Type | Notes |
| --- | --- | --- |
| Recovery Project, R | Lookup | |
| Recovery Cost Kind, R | New choice | Our Labor, Our Equipment, Supplies, Contractor, Mutual Aid, Donated |
| Cost Description, R | Long text | What was done, and where |
| Cost Date, R | Date | |
| Time Entry | Lookup to Core's Time Entry | For our own labor |
| Invoice | Lookup, in the Financial foundation | For a contractor |
| Agreement | Lookup to Core's Agreement | For mutual aid |
| Vendor Account, P | Lookup to Account | |
| Equipment Description | Text | |
| Quantity | Decimal | Hours, miles or units |
| Rate | Money, a hidden column | |
| Rate Source | New choice | Payroll, Our Own Rates, State Rates, FEMA Rates, Contract |
| Benefits Amount | Money, a hidden column | Some staff earn none |
| Amount, R | Money | |
| Is Allowed, R | New choice | Not Checked, Yes, No, In Part |
| Allowed Amount | Money | |
| Not Allowed Reason | Long text | |
| Document | Lookup to Core's Document | The proof |
| Proof Checked By, P | Lookup to User | |
| Proof Checked Date | Date | Without it, the cost can't join a claim |
| Reimbursement Claim | Lookup, in the Financial foundation | |

### Insurance Recovery

**The risk manager or the recovery team owns it.**

**Name:** parts. The insurer and the claim's number.

| Column | Type | Notes |
| --- | --- | --- |
| Recovery Project, R | Lookup | A payment that covers two projects gets two rows |
| Damage Item | Lookup | |
| Insurer Account, R, P | Lookup to Account | |
| Policy Number | Text | |
| Insurer Claim Number | Text | |
| Claim Filed Date | Date | |
| Expected Amount | Money | |
| Expected Amount Basis | Long text | How someone worked it out |
| Deductible | Money | |
| Received Amount | Money | |
| Received Date | Date | |
| Applied Amount | Money | How much comes off this project |
| Insurance Recovery Status, R | New choice | Not Filed, Filed, Expected, Received, Refused |
| Document | Lookup to Core's Document | |

## Disaster Recovery: second round

### Recovery Project Change

**The recovery manager owns it.** One row asks for one thing: a new scope, more money, more time, or a second look at a refusal.

**Name:** parts. The project and the kind of change.

| Column | Type | Notes |
| --- | --- | --- |
| Recovery Project, R | Lookup | |
| Recovery Change Kind, R | New choice | Scope, Cost, Time, Appeal |
| Change Reason, R | Long text | |
| Old Finish By Date | Date | Copied |
| New Finish By Date | Date | |
| Old Amount | Money | Copied |
| New Amount | Money | |
| New Scope | Long text | |
| Appeals Change | Lookup to Recovery Project Change | The refusal it questions |
| The approval | Four columns | Ours, before it's sent |
| Send By Date | Date | |
| Sent Date | Date | |
| Recovery Change Answer, R | New choice | Waiting, Approved, Approved In Part, Refused |
| Answered Date | Date | |
| Answer Notes | Long text | |
| Initiative Estimate | Lookup to Core's Initiative Estimate | What an approved one adds |
| Document | Lookup to Core's Document | |

## Choices

**37 new choices.** One that exists changes: Operational Event Type becomes Exercise Type. Exercise, Operational Test and Simulation go from it, because the kinds the guides use already cover them. Its Training Event goes too, since Learning has those.

**Operational Outcome Type goes,** with the table it served.

## What goes away

| Today | What happens to it |
| --- | --- |
| Strengths Identified, Areas For Improvement and Lessons Learned on Operational Event | They move to the after-action review, so they're written once |
| Performance Rating, Budget, Objectives Met and Total Objectives on Operational Event | The overall result covers the first. Reports work out the rest. |
| Metric Value, Target Value and Variance on Operational Event Outcome | They move to the objective's target and actual performance, as text |
| Recommendations, on three tables | Each becomes a corrective action |
| General Category and Related Initiative on After Action Report | Nothing in this module uses them |

## Links these modules add

| Table | Gains |
| --- | --- |
| Corrective Action, in Core | After-Action Review |
| Time Entry, Contract, Purchase Request and Invoice | Nothing. They reach the emergency through the lookups already approved. |

**The two modules can't see each other.** Mutual aid tracked in Emergency Management gets typed again as a recovery cost. Each has the same emergency and agreement, so a report can compare them. Sharing the resource assignment would need a foundation, for one table.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Washington's plans](https://app.leg.wa.gov/WAC/default.aspx?cite=118-30-060):** based on a hazard study, and signed by the current head | Yes. The link to the study was added by this test. |
| Updated every five years, and tested every five years by an exercise or a real activation | Yes |
| [After-action reviews](https://app.leg.wa.gov/RCW/default.aspx?cite=38.52.070) that look at how warnings reached people, and tell the state about technology problems | Yes. Three columns were added by this test. |
| Warnings in the languages people speak | Partly. It records which ones went out. Nothing says which ones an area needs. |
| **[Energy Department continuity](https://www.energy.gov/documents/doe-o-150-1-ccontinuity-programs2026-07-23pdf):** a yearly review, with its date and the reviewers' names | Yes. The names were added by this test. |
| A yearly exercise that moves people to another site | Yes. Added by this test. |
| Working from the other site within 12 hours, and a report on each function | Yes, with Function Status. Added by this test. |
| The continuity team accounted for in 12 hours, and others in five days | Yes |
| Fixes set up within 45 days of the final report | Yes. The date was added by this test. |
| Handing functions to another office entirely | Yes. Added by this test. |
| **[Florida](https://www.flsenate.gov/Laws/Statutes/2025/252.38):** seven days at a time | Yes, with Declaration Extension. Added by this test. |
| Emergency orders extended by a vote, for 42 days at most | Yes. The cap and the vote were added by this test. |
| **Asking for a federal declaration:** [30 days](https://www.law.cornell.edu/cfr/text/44/206.36), and [30 more](https://www.law.cornell.edu/cfr/text/44/206.46) to appeal | Yes |
| **[Help from another state](https://mil.wa.gov/asset/6920a34ed8674/EMAC-Operations-Manual-2023.pdf):** what's needed, how much, for how long, where, when, and a contact there | Yes. The contact was added by this test. |
| A change to the agreement when costs go over the estimate | Partly. The agreement can be amended in Core. Nothing warns when a cost passes its estimate unless a flow does. |
| **[Federal repayment](https://www.govinfo.gov/content/pkg/CFR-2025-title44-vol1/xml/CFR-2025-title44-vol1-sec206-204.xml):** every earlier extension, listed on a request for more time | Yes, as a report of the changes |
| A report on each open project every quarter | Yes. The date was added by this test. |

**And against what auditors and buyers asked for:**

| What they asked for | This design |
| --- | --- |
| [California](https://www.auditor.ca.gov/reports/2025-114/): zones that never got an alert | Yes, with Evacuation Order. Added by this test. |
| How long it took from asking for a warning to sending it | Yes. The time someone asked was added by this test. |
| How close the fire was when the alert went out | No. That needs a map. |
| Fixes the public can follow | Yes, with Corrective Action |
| Offices that don't know their duties | Yes |
| [Illinois](http://www.auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Performance-Audits/2026_Releases/26-IEMA-OHS-Contracts-Staffing-Perf-Full.pdf): limits on standby hours | Yes. The limit was added by this test. |
| Every timesheet behind an invoice, and none used twice | Partly. Someone confirms the proof is complete. Nothing reads the timesheets. |
| [Somerville](https://s3.amazonaws.com/somervillema-live/s3fs-public/2026-05/RFP%2026-78%20Emergency%20Management%20Online%20Platform.pdf): a log, forms, status boards, qualifications and an exercise planner | Yes. A status board is a live list. |
| Live maps, and alerts by text, voice and email | No, as the design says |
| Five incidents at once | Not tried |
| [Hill County](https://newtools.cira.state.tx.us/upload/page/7607/docs/2025/HC%20RFP%20Disaster%20Mgmt%20Svcs.pdf): a list of damage with photos, and insurance taken off each project | Yes |
| Appeals to FEMA | Yes. Added by this test. The design had no record for one. |
| [Polk County](https://www.oversight.gov/sites/default/files/oig-reports/OIG-20-50-Jul20.pdf): proof for spoiled food, the right pay rate, and no benefits for staff who earn none | Yes. The rate's source and the benefits were added by this test. |
| Proof of an insurance estimate | Yes. Added by this test. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Evacuation Order, new | The approved rule to show areas without an alert had nothing to work from |
| Declaration Extension, new | It follows the rule that [each move of a deadline keeps a record](facilities-maintenance-and-fleet.md#what-it-does-to-the-patterns-and-the-build-order) |
| Function Status, new | The design says how soon a function has to be back, and had no place to say whether it was |
| Activation moves to round 2 | Check-ins and function reports need to point to it |
| Exercise, Activation, Plan Duty, Activity Log Entry, and the two resource tables start with "Emergency" | Other modules could use the plain names |
| Project Change becomes Recovery Project Change, and covers appeals | Two other modules have projects, and a refused change needs a next step |
| Recovery costs point to a Reimbursement Claim | It's in the Financial foundation, and was designed later |

## Library changes

The domain isn't in the library yet. Its outline gains four things:

| Process | Add |
| --- | --- |
| Coordinate a response | Each area's evacuation order, and proof that the alert got there |
| Declare and activate | Each extension, with who agreed |
| Keep essential work going | A report on each function while a plan is in effect |
| Improve | How well warnings reached people |

## Decisions

Every decision is approved.

1. **Build Emergency Management's first round,** six tables, with these columns. *Approved.*
2. **Build its second round,** six tables, with Activation moved here. *Approved.*
3. **Build its third round,** ten tables. *Approved.* It still needs its own test before anyone relies on it.
4. **Add Evacuation Order, Declaration Extension and Function Status.** *Approved.* They're counted in the rounds above.
5. **Build Disaster Recovery's five tables with these columns.** *Approved.*
6. **Use Recovery Project Change for appeals to the funder.** *Approved.* Core's Decision Appeal is for people questioning the agency's own decision.
7. **Let the two modules stay apart,** and type mutual aid costs twice. *Approved.* The other choice is a small foundation for one shared table.
8. **Keep a log entry from being changed by giving no role that right.** *Approved.* A system administrator still could, so turn on Dataverse's change history for that table.
9. **Put "Emergency" in front of six names.** *Approved.*
10. **Add the 37 new choices,** and change the one that exists. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** Speed, offline use and five incidents at once matter most.
- **The federal continuity and exercise guidance itself.** FEMA's site wouldn't let me read it, so this rests on the Energy Department's order and a Montana form that follows the federal one.
- **The seven kinds of recovery work and the positions in an operations center.** They're the usual federal lists, written from memory. Check them before building.
- **Pay on a recovery cost.** Its rate is hidden, but the amount divided by the hours shows it. Only the recovery team should open those rows.
- **How long to keep staff check-ins.** I found no rule, so the date is required and its length is a setting.
- **Whether federal disaster law has changed.** The design noted several bills in 2026.
- **Hazard mitigation grants.** Hill County wants help with those too, and they'd go in Grants Received.
- **Forms, views, roles and flows.** Those come with the build.
