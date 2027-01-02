# Columns: Public Contact, Contact Center, Public Benefits and Civil Rights

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Public services design](public-services.md) · [Fees and Debts columns](fees-and-debts-columns.md) · [Core's columns](core-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 8 in the build order: the Public Contact feature, three modules, and one more table for Fees and Debts. That's 32 tables and 547 columns, with 56 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** All 28 of its first-round tables are here, and so is Debt Person.
- **Testing it against real rules adds three tables.** Benefit Type and Civil Rights Rule hold the deadlines. Counted Member says who counts for each kind of help.
- **A deadline can be hours, not days.** Federal energy aid allows [18 hours](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap94-subchapII-sec8623.htm) when a life is at risk.
- **What someone types on a form stays on that form.** A contact is matched later, and only when there's a reason.
- **Mediation is the one part of a case that isn't shared with it.** It has its own owner, and the case sees only the result.
- **Contact Center's list of sources goes away.** It holds the same things as Core's Method Of Contact.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account, or details that identify one. **M** means it's in Contact Center today, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

A user or team owns every table here, except the ones marked as the agency's. A part has the same owner as its parent unless it says otherwise.

## Public Contact

This is a Shared feature, so any module can use it.

### Public Contact

**The person answering it owns it,** or a team while it waits. It comes from Contact Center's External Interaction.

| Column | Type | Notes |
| --- | --- | --- |
| Reference Number, R, M | Text, numbered automatically | It's also the name, so lists don't show who called |
| Contact Direction, R | Core's Referral Direction | Incoming, Outgoing |
| Interaction Type, R, M | Its choice, moved | Inquiry, Request, Complaint, Feedback, Report, Application / Submission, Referral, Other |
| Method Of Contact, R, M | Core's choice | |
| Contact Topic, M | Lookup to Contact Topic | Needed before it can close |
| Program | Lookup to Core's Program | |
| Organization Unit | Lookup to Organization Unit | |
| Received Date Time, R, M | Date and time | Never changes, even after a transfer |
| Caller Person, P, M | Lookup to Contact | Staff fill it in when they match the person |
| First Name, Last Name, P, M | Text | As given. Both stay blank for someone who won't say. |
| Organization Name, P | Text | |
| Email, Phone, P, M | Text | One of each, in place of the five there today |
| Address Line 1, Address Line 2, City, Postal Code, P, M | Text | |
| State Or Province, Country, P, M | Lookups | To Core's State or Province and Country |
| Calling For | New choice | Themself, Someone Else, An Organization |
| Calling For Name, P | Text | |
| Safe Contact Notes, P | Long text | Such as "never leave a message" |
| Language | Lookup to Core's Language | |
| Interpreter Used | Yes or no | |
| Accommodation Requested | Long text | |
| Privacy Notice Date Time | Date and time | When they were told how their details are used |
| Identity Level, R | New choice | Not Needed, Not Checked, Not Passed, Basic, Strong |
| Details, R, M | Long text | What they asked, in their words |
| Priority, M | Core's choice | |
| First Response Due Date Time, M | Date and time | |
| First Response Date Time | Date and time | |
| Resolution Due Date, M | Date | |
| Follow Up Date, M | Date | |
| Contact Status, R | New choice | New, Being Worked, Waiting For The Person, With A Program Office, Closed |
| Contact Result | New choice | Answered, Answered By A Program Office, Sent Elsewhere, Person Left, No Reply, Duplicate. Needed to close it. |
| Answer Given, M | Long text | Resolution Notes today |
| Closed Date Time | Date and time | |
| Earlier Contact | Lookup to Public Contact | The last one about the same thing |

**Four of today's columns don't move.** Source repeats Method Of Contact. Progress Notes becomes notes on the timeline. Custom Page State belongs to a page we'd rebuild. A Social Media URL can go in Details.

**It never holds a password, a one-time code or an identity number.** Staff would otherwise type them into Details, so the form says not to.

### Contact Topic

**The agency owns it.** It comes from External Interaction Topic.

| Column | Type | Notes |
| --- | --- | --- |
| Description, M | Long text | |
| Parent Topic, M | Lookup to Contact Topic | |
| Program | Lookup to Core's Program | |
| Organization Unit | Lookup to Organization Unit | The office that answers when an agent can't |
| Reply Days | Whole number | How long that office has |
| Day Count Type | Core's choice | |
| Identity Level Needed | Public Contact's choice | |

### Contact Handoff

**The program office's team owns it,** then whoever picks it up. The contact stays with the agent, so a flow shares it with that office to read.

| Column | Type | Notes |
| --- | --- | --- |
| Public Contact, R | Lookup to Public Contact | |
| Organization Unit, R | Lookup to Organization Unit | |
| Question Text, R | Long text | |
| Case Number | Text | When the case is in another system |
| Handed Off By, R, P | Lookup to User | |
| Handed Off Date Time, R | Date and time | |
| Reply Due Date, R | Date | The date the caller was told |
| First Reply Due Date | Date | Worked out. The date first promised. |
| New Date Reason | Long text | Needed when the date moves |
| Handoff Status, R | New choice | Sent, Being Worked, Sent Back, Answered |
| Sent Back Reason | Long text | Such as the wrong office |
| Answer Text | Long text | |
| Answered By, P | Lookup to User | |
| Answered Date Time | Date and time | |
| Person Told Date Time | Date and time | |

## Contact Center

It uses Public Contact and keeps what only a contact center does.

### Callback

**The team that will call owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Public Contact, R | Lookup to Public Contact | The one that asked for it |
| Contact Handoff | Lookup to Contact Handoff | When the program office makes the call |
| Callback Type, R | New choice | When Their Turn Comes, At A Set Time |
| Promised Start Date Time, Promised End Date Time, R | Date and time | |
| Callback Phone, R, P | Text | |
| Callback Reason, R | Long text | So the agent knows before dialing |
| Language | Lookup to Core's Language | |
| Attempt Count | Whole number | |
| First Attempt Date Time, Last Attempt Date Time | Date and time | |
| Message Left Date Time | Date and time | |
| Callback Status, R | New choice | Promised, Reached, Not Reached, Moved, Canceled |
| Resulting Contact | Lookup to Public Contact | The call itself |

### Service Complaint

**The supervisor looking into it owns it.** It's about the service. A complaint about a program's decision is a handoff or an appeal.

| Column | Type | Notes |
| --- | --- | --- |
| Public Contact, R | Lookup to Public Contact | Where they complained. It has their details. |
| Contact Complained About | Lookup to Public Contact | |
| Complaint Subject, R | New choice | Wait, Staff Conduct, Wrong Information, Broken Promise, Accessibility, Language, Website Or Phone System, Privacy, Other |
| Complaint Details, R | Long text | |
| Received Date, R | Date | |
| Acknowledged Date | Date | |
| Answer Due Date, R | Date | |
| Staff Person, P | Lookup to Contact | Who it's about. Only supervisors see it. |
| Complaint Finding | Core's Finding Result | |
| Complaint Cause | New choice | Unclear Letter, Wrong Article, Staff Error, System Problem, Not Enough Staff, Program Rule, Other |
| What We'll Do | Long text | |
| Answer | Long text | |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |
| Complaint Status, R | New choice, Service Complaint Status | Received, Being Looked Into, Answered, Closed |

**Nobody answers a complaint about their own work.** A flow compares Staff Person with the contact linked to the user who answers.

### Identity Check

**The agent who does it owns it.** It's kept even when it fails.

| Column | Type | Notes |
| --- | --- | --- |
| Public Contact, R | Lookup to Public Contact | |
| Checked Role, R | New choice | The Person, Someone Acting For Them |
| Check Method, R | New choice, Identity Check Method | One-Time Code, Website Sign-In, Call To The Number On File, Identification In Person, Other |
| Identity Level Reached, R | Public Contact's choice | A flow copies the highest to the contact |
| Permission Checked | Long text | What someone acting for the person may hear or do |
| Not Passed Reason | Long text | |
| Other Way Offered | Long text | Such as a visit |
| Checked By, P | Lookup to User | Blank when a system did it |
| Checked Date Time, R | Date and time | |
| Change Notice Date | Date | When a notice went to the old address about a change |

**A security question isn't a method.** Someone else can know a person's mother's maiden name, so the library [left it out](https://enterprise-blueprints.github.io/#contact) too.

### What Contact Center adds to Public Contact

The phone system sends these. An office without one never sees them.

| Table | New columns |
| --- | --- |
| Public Contact | Wait Seconds, Hold Seconds, Handle Seconds, After Contact Seconds, Transfer Count, Left Before Answer, Phone System Reference, Recording URL |

## Public Benefits

### Benefit Type

**The agency owns it.** It's one kind of help a program gives, such as heating help or crisis help. The approved design didn't have it.

| Column | Type | Notes |
| --- | --- | --- |
| Program, R | Lookup to Core's Program | |
| Description | Long text | |
| Decision Time, R | Whole number | |
| Decision Time Unit, R | New choice in Core, Time Unit | Hours, Days, Months, Years |
| Urgent Decision Time | Whole number | |
| Urgent Decision Time Unit | The same choice | |
| Day Count Type, R | Core's choice | |
| Clock Start, R | Core's choice | |
| Interview Needed | Yes or no | |
| Days To Send Proof | Whole number | |
| Days To Finish Late | Whole number | How long someone can still finish without filing again |
| Months Back Allowed | Whole number | How far back it can pay |
| Notice Days | Whole number | Before a benefit drops or stops |
| Days To Report Change | Whole number | |
| Renewal Months | Whole number | |
| Renewal Notice Days | Whole number | |
| Days To Appeal | Whole number | |
| Continues During Appeal | Yes or no | |
| Legal Authority | Lookup to Legal Authority | |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Benefit Filing

**The person working on it owns it,** or a team while it waits.

| Column | Type | Notes |
| --- | --- | --- |
| Filing Number, R | Text, numbered automatically | It's also the name |
| Filing Type, R | New choice | Plan To File, Application, Claim, Renewal, Reported Change |
| Applicant Person, P | Lookup to Contact | Matched by staff. Needed before a decision. |
| First Name, Middle Name, Last Name, Name Suffix, P | Text | As typed |
| Birth Date, P | Date | |
| Email, Phone, P | Text | |
| Address Line 1, Address Line 2, City, Postal Code, P | Text | Where to send mail |
| State Or Province, Country, P | Lookups | To Core's State or Province and Country |
| Home Address, P | Text | When it's different |
| No Fixed Address | Yes or no | |
| Safe Contact Notes, P | Long text | |
| Language | Lookup to Core's Language | |
| Accommodation Requested | Long text | |
| Received Date Time, R | Date and time | |
| Received Method, R | Core's Method Of Contact | |
| Organization Unit | Lookup to Organization Unit | |
| Counts From Date, R | Date | The date that sets deadlines and first payments |
| Counts From Reason | Long text | When it isn't the day it arrived |
| Plan Expires Date | Date | Only for a plan to file |
| Signed By Name, P | Text | |
| Signed As | New choice | Applicant, Household Member, Representative, Guardian |
| Signature Type | New choice | Ink, Electronic, Phone Recording, Gesture |
| Signed Date | Date | |
| Benefit Representative | Lookup to Benefit Representative | |
| Filed Form | Lookup to Core's Document | Exactly as it came in |
| All Proof Sent | Yes or no | The person says there's no more |
| Earlier Filing | Lookup to Benefit Filing | What it renews, changes or follows |
| Change Date | Date | Only for a reported change |
| Change Details | Long text | |
| Missing Information | Long text | |
| Found Complete Date | Date | |
| Withdrawn Date | Date | |
| Filing Status, R | New choice | Started, Received, Incomplete, In Review, Finished, Withdrawn, Expired |

**A name, an address and a signature are enough to start.** Federal food assistance [says so](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol4/xml/CFR-2025-title7-vol4-sec273-2.xml), so nothing else that the applicant gives is required.

**Social Security and immigration numbers stay out.** Core's Personal Information holds them, behind its own access.

### Benefit Issue

**The person deciding it owns it.** That can be someone else when one filing asks for two kinds of help.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Filing, R | Lookup to Benefit Filing | |
| Benefit Type, R | Lookup to Benefit Type | |
| Issue Details | Long text | The condition or the need, in their words |
| Period Asked Start Date, Period Asked End Date | Date | Such as one tax year |
| Amount Asked | Currency | |
| Subject Property, P | Text | The address or parcel, for tax relief or a repair |
| Payee Account, P | Lookup to Account | Such as a utility or a landlord |
| Payee Reference Number, P | Text | The customer's number with them |
| Urgent | Yes or no | |
| Urgent Reason | Long text | |
| Urgent Since Date Time | Date and time | The urgent clock starts here, even if staff find out late |
| Decision Due Date Time, R | Date and time | |
| Delay Cause | New choice | Household, Agency, Someone Else |
| Delay Reason | Long text | |
| Delay Notice Date | Date | |
| Finish By Date | Date | The last day to finish without filing again |
| Interview Waived Reason | Long text | |
| Sent Back Reason | Long text | When a review returns it to be fixed |
| Issue Status, R | New choice | Waiting For Proof, Waiting For Interview, Ready To Decide, Decided, Sent Back, Withdrawn |

**Who caused a delay changes what's paid.** In food assistance, benefits go back to the first month only when the agency was at fault.

### Household Member

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Filing, R | Lookup to Benefit Filing | |
| Member Person, P | Lookup to Contact | Only when there's a reason to match them |
| First Name, R, P | Text | |
| Middle Name, Last Name, Name Suffix, P | Text | |
| Birth Date, P | Date | |
| Relationship To Applicant, R | New choice | Self, Spouse, Partner, Child, Stepchild, Foster Child, Parent, Brother Or Sister, Other Relative, Boarder, Co-Owner, Not Related |
| Has A Disability, P | Yes or no | Asked only when a rule needs it |
| Moved In Date, Moved Out Date | Date | |

### Counted Member

One person, for one kind of help. **The approved design didn't have it.** It put this on Household Member, but one filing can ask for two kinds of help that count people differently.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Issue, R | Lookup to Benefit Issue | |
| Household Member, R | Lookup to Household Member | |
| Count Type, R | New choice | Counts, Only Their Income Counts, Doesn't Count |
| Count Reason | Long text | |

### Financial Item

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Filing, R | Lookup to Benefit Filing | |
| Household Member | Lookup to Household Member | Blank when it's everyone's |
| Item Kind, R | New choice | Income, Expense, Asset |
| Financial Item Type, R | New choice | Wages, Self-Employment, Social Security, Pension, Unemployment, Child Support, Interest Or Dividends, Rent, Mortgage, Utilities, Medical, Care For A Child Or Adult, Bank Account, Vehicle, Property, Investment, Other |
| Source Name, P | Text | The employer, bank or landlord |
| Stated Amount, R | Currency | |
| Payment Frequency | Core's Schedule Frequency | Blank for an asset |
| Is An Estimate | Yes or no | |
| Start Date, End Date | Date | |
| Verified Amount | Currency | |
| Monthly Amount | Currency | Worked out from the verified amount, or the stated one until then |

### Verification Item

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Filing, R | Lookup to Benefit Filing | |
| Benefit Issue | Lookup to Benefit Issue | Blank when it's for all of them |
| Household Member | Lookup to Household Member | |
| Financial Item | Lookup to Financial Item | |
| Fact To Prove, R | Text | |
| Fact Type, R | New choice | Identity, Residence, Household, Age, Income, Expense, Asset, Disability, Status, Emergency, Other |
| Proof Accepted | Long text | What would do, in words the person reads |
| Proof Method | New choice | Document, Data Match, Call To Someone Who Knows, Home Visit, Signed Statement, Agency Records |
| Asked Date | Date | |
| Due Date | Date | |
| Help Offered Date | Date | |
| Can Wait | Yes or no | An urgent benefit can start before this one is proved |
| Benefit Evidence | Lookup to Benefit Evidence | One paper can prove several facts |
| Person Called, P | Text | Who confirmed it, and their number |
| What The Source Says | Long text | |
| Verification Status | Core's choice | Blank while it waits |
| Person's Explanation | Long text | When a source disagrees with them |
| Verified By, P | Lookup to User | |
| Verified Date | Date | |

**A mismatch isn't a denial.** The person gets a chance to explain first, and the app keeps what they said.

### Benefit Evidence

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Filing, R | Lookup to Benefit Filing | |
| Document, R | Lookup to Core's Document | |
| Evidence Description | Long text | |
| Household Member | Lookup to Household Member | |
| Sent By Name, P | Text | |
| Received Date Time, R | Date and time | |
| Received Method | Core's Method Of Contact | |
| After The Decision | Yes or no | Worked out |
| Acceptance Status | Core's Item Acceptance Status | |
| Not Accepted Reason | Long text | Such as a page that can't be read |

### Benefit Interview

**The interviewer owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Filing, R | Lookup to Benefit Filing | |
| Scheduled Date Time, R | Date and time | |
| Participation Mode, R | Core's choice | |
| Location | Lookup to Core's Location | |
| Person Interviewed, P | Text | |
| Language | Lookup to Core's Language | |
| Interpreter Needed | Yes or no | |
| Attendance Status, R | Core's choice | |
| Missed Notice Date | Date | |
| Earlier Interview | Lookup to Benefit Interview | The one it replaces |
| Finished Date Time | Date and time | |
| Interview Summary | Long text | |

### Eligibility Rule

**The agency owns it.** One row is one test, for one household size when the limit depends on it.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Type, R | Lookup to Benefit Type | |
| Rule Type, R | New choice | Age, Income, Asset, Expense, Residence, Household, Disability, Status, Emergency, Already Gets Another Benefit, Other |
| Rule Text, R | Long text | In words the person reads |
| Limit Amount | Currency | |
| Limit Frequency | Core's Schedule Frequency | |
| Household Size | Whole number | |
| Location | Lookup to Core's Location | When a county has its own limit |
| Benefit Level | Text | What passing it gives, when there's more than one level |
| Must Meet | Yes or no | No when it only sets who goes first |
| Sort Order | Whole number | |
| Legal Authority | Lookup to Legal Authority | |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Eligibility Result

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Issue, R | Lookup to Benefit Issue | |
| Eligibility Rule, R | Lookup to Eligibility Rule | |
| Rule Text Used | Long text | Copied and locked |
| Limit Used, Amount Used | Currency | Copied and locked |
| Household Size Used | Whole number | Copied and locked |
| Suggested Result | New choice, Test Result | Worked out. Met, Not Met, Can't Tell, Not Needed. |
| Test Result | The same choice | What the person decided |
| Result Reason | Long text | Needed when it differs from the suggestion |
| Confirmed By, P | Lookup to User | |
| Confirmed Date Time | Date and time | |

### Benefit Decision

**It locks once the notice goes out.** A corrected one points back to it.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Issue, R | Lookup to Benefit Issue | |
| Decision Result, R | New choice | Approved, Partly Approved, Denied, Reduced, Stopped |
| Denial Reason | New choice | Not Eligible, Proof Missing, Interview Missed, Didn't Cooperate, Filed Late, Money Ran Out, Already Helped, Other |
| Decision Reason, R | Long text | In words the person reads |
| Findings For The Person | Long text | What the agency agreed with, even in a denial |
| Legal Authority | Lookup to Legal Authority | |
| Decided By, R, P | Lookup to User | |
| Decision Date, R | Date | |
| The approval | Four columns | Covers the award too. Never the person who decided. |
| Notice Document | Lookup to Core's Document | |
| Notice Sent Date | Date | |
| Notice Sent To, P | Text | The address used, copied and locked |
| Notice Method | Core's Method Of Contact | |
| Appeal By Date | Date | |
| Corrects Decision | Lookup to Benefit Decision | |

### Benefit Award

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Decision, R | Lookup to Benefit Decision | |
| Award Type, R | New choice | One Payment, Repeating Payment, Bill Paid For Them, Tax Relief, Goods Or Services |
| Benefit Level | Text | Copied from the rule |
| Amount, R | Currency | For each payment |
| Payment Frequency | Core's Schedule Frequency | |
| Start Date, R | Date | |
| Start Date Reason | Long text | |
| End Date | Date | |
| Back Pay Amount | Currency | |
| Deduction Amount | Currency | |
| Deduction Reason | Long text | The law or court order |
| How It Was Worked Out | Long text | |
| Payee Person, Payee Account, P | Lookups | One of these two is filled in |
| Payee Reference Number, P | Text | |
| Funding Source | Lookup to Core's Funding Source | |
| Renewal Due Date | Date | |
| Renewal Notice Date | Date | |
| Award Status, R | New choice | Waiting, Active, On Hold, Ended |
| Ended Date | Date | |
| End Reason | New choice | Finished, Stopped, Replaced, Not Renewed, Person Died, Person Asked |

**It never holds a bank account.** Payments go out through Core's Disbursement, which keeps the finance system's reference.

### Proposed Change

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Award, R | Lookup to Benefit Award | |
| Change Type, R | New choice | Reduce, Stop, Hold |
| Change Cause, R | New choice | Reported Change, Data Match, Renewal Not Returned, Review, Change In Law, Agency Mistake, Other |
| Benefit Filing | Lookup to Benefit Filing | The report or renewal behind it |
| Change Reason, R | Long text | In words the person reads |
| New Amount | Currency | |
| No Notice Reason | Long text | Only when the law lets the agency skip it |
| Notice Sent Date | Date | |
| Notice Sent To, P | Text | Copied and locked |
| Reply By Date | Date | |
| Reply Text | Long text | |
| Reply Date | Date | |
| Earliest Change Date | Date | Worked out from the notice |
| Change Takes Effect Date | Date | Can't come before the one above |
| Continues During Appeal | Yes or no | |
| Change Result | New choice | Made, Made Differently, Dropped |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Benefit Decision | Lookup to Benefit Decision | The decision that carries it out |

### Benefit Representative

**The benefits team owns it.** It lasts longer than one filing.

| Column | Type | Notes |
| --- | --- | --- |
| Represented Person, R, P | Lookup to Contact | |
| Benefit Filing | Lookup to Benefit Filing | Blank when it covers all of them |
| Representative Person, Representative Account, P | Lookups | One of these two is filled in |
| Representative Type, R | New choice | Family Or Friend, Lawyer, Advocate, Guardian, Power Of Attorney, Care Facility, Other |
| Can Apply, Can Get Notices, Can Receive Benefits, Can Appeal | Yes or no | |
| Accreditation Number | Text | |
| Identity Checked Date | Date | |
| Signed Date | Date | When the person named them |
| Permission Document | Lookup to Core's Document | |
| Start Date, R | Date | |
| End Date | Date | |
| End Reason | Long text | |

## Fees and Debts

### Debt Person

**It has the same owner as its debt.** The debt keeps one main debtor and one balance. This lists everyone who owes it, including that person.

| Column | Type | Notes |
| --- | --- | --- |
| Debt, R | Lookup to Debt | |
| Owing Person, Owing Account, P | Lookups | One of these two is filled in |
| Owing Reason, R | New choice | Got The Money, Adult In The Household, Representative, Cosigner, Ordered By A Court, Other |
| Most They Owe | Currency | Blank when they owe all of it |
| Added Date, R | Date | |
| Notice Sent Date | Date | |
| Notice Sent To, P | Text | Copied and locked |
| Removed Date | Date | |
| Removed Reason | Long text | Such as a bankruptcy |

**No new column is needed for who paid.** Payment Received already names the payer.

## Civil Rights

### Civil Rights Rule

**The agency owns it.** It's one law's deadlines for one kind of complaint. The approved design didn't have it, though it asked for deadlines to be data.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Authority, R | Lookup to Legal Authority | |
| Allegation Basis | Allegation's choice, below | Blank when it covers them all |
| Applies To | Long text | Such as housing, or organizations the agency funds |
| Legal Standard | Long text | |
| Time To File, R | Whole number | |
| Time To File Unit, R | Core's Time Unit | |
| File Clock Start, R | New choice | Day It Happened, Day They Learned Of It |
| Can Be Extended | Yes or no | |
| Outside Mediation First | Yes or no | True for age complaints about funded programs |
| Mediation Days | Whole number | |
| Finding Days | Whole number | |
| Right To Sue Notice Days | Whole number | |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Civil Rights Case

**The intake specialist owns it, then the investigator.** A team owns it while it waits.

| Column | Type | Notes |
| --- | --- | --- |
| Case Number, R | Text, numbered automatically | It's also the name. No list shows who complained. |
| Case Type, R | New choice | Complaint, Compliance Review, Started By The Agency |
| Organization Unit, R | Lookup to Organization Unit | |
| Program | Lookup to Core's Program | |
| Received Date, R | Date | |
| Received Method | Core's Method Of Contact | |
| Complaint Text | Long text | As written |
| Complaint Document | Lookup to Core's Document | |
| Coverage Type | New choice | Gets The Agency's Funds, Agency's Own Program, Public Body, Not Covered |
| Coverage Reason | Long text | |
| Other Complaint Elsewhere | Long text | The organization's own process, a court or another agency |
| Missing Information | Long text | |
| Information Due Date | Date | |
| Found Complete Date | Date | |
| Opened Date | Date | |
| Opening Letters Date | Date | To both sides |
| Case Plan | Long text | |
| Finding Due Date | Date | |
| Pause Reason | New choice, Civil Rights Pause Reason | Mediation, Negotiation, Court, Other |
| Pause Start Date, Pause End Date | Date | |
| Mediation Result | The mediation's choice | Worked out |
| Mediation Ended Date | Date | Worked out |
| Finding Letter Date | Date | The same day to both sides |
| Negotiation Start Date, Negotiation Due Date | Date | |
| Impasse Letter Date | Date | |
| Civil Rights Case Status, R | New choice | Evaluating, In Mediation, Investigating, Negotiating, Monitoring, Enforcement, Closed |
| Close Reason | New choice, Civil Rights Close Reason | Dismissed, Withdrawn, In Court Or At Another Agency, Can't Reach Them, Settled, No Violation Found, Agreement Carried Out, Enforcement Finished |
| Closed Date | Date | |
| Closing Letter Date | Date | |
| File Again By Date | Date | |

### Civil Rights Party

| Column | Type | Notes |
| --- | --- | --- |
| Civil Rights Case, R | Lookup to Civil Rights Case | |
| Civil Rights Party Role, R | New choice | Complainant, Person Harmed, Organization Complained About, Representative, Organization's Contact, Witness |
| Party Person, Party Account, P | Lookups | Blank until staff match them |
| First Name, Last Name, Organization Name, P | Text | As typed |
| Email, Phone, P | Text | |
| Address Line 1, Address Line 2, City, Postal Code, P | Text | |
| State Or Province, Country, P | Lookups | To Core's State or Province and Country |
| Safe Contact Notes, P | Long text | |
| Represents | Lookup to Civil Rights Party | |
| Can Share Identity | Yes or no | No until they agree |
| Consent Due Date | Date | |
| Consent Date | Date | |
| Language | Lookup to Core's Language | |
| Accommodation Requested | Long text | |
| Gets Letters | Yes or no | |
| Added Date | Date | |
| Removed Date | Date | |

**A row's name is its role and a number,** such as "Witness 2". A person's name would show in every lookup to it.

### Allegation

One row is one basis. Someone who says it was both race and sex has two, because the findings can differ.

| Column | Type | Notes |
| --- | --- | --- |
| Civil Rights Case, R | Lookup to Civil Rights Case | |
| Civil Rights Rule | Lookup to Civil Rights Rule | |
| Allegation Basis, R | New choice | Race, Color, National Origin, Sex, Age, Disability, Religion, Retaliation, Other |
| Allegation Subject | New choice | Getting A Service, How They Were Treated, Harassment, Physical Access, Digital Access, Language Access, Discipline, Housing, Jobs, Other |
| What Happened, R | Long text | |
| Party Harmed, Party Complained About, P | Lookups to Civil Rights Party | |
| Characteristic, P | Text | Such as an age. Asked only when the complaint turns on it. |
| Act Date, R | Date | |
| Last Act Date | Date | When it went on for a while |
| Learned Date | Date | |
| File By Date | Date | Worked out from the rule |
| Filed On Time | Yes or no | |
| Late Reason | Long text | |
| Late Filing Decision | Core's Item Decision Status | |
| Late Filing Decided By, P | Lookup to User | |
| Allegation Route | New choice | Investigate, Offer Mediation, Outside Mediation, Send To Another Agency, Dismiss |
| Dismissal Reason | New choice | No Authority, No Violation Described, Filed Late, No Consent, Not Enough Detail, In Court Or At Another Agency, Already Resolved |
| Sent To Account | Lookup to Account | |
| Sent Date | Date | |
| Legal Standard Used | Long text | Copied from the rule and locked |
| Facts Found | Long text | |
| Allegation Conclusion | New choice | Violation Found, Not Enough Evidence, Resolved Before A Finding |
| Conclusion Date | Date | |
| Remedy Needed | Long text | |

### Civil Rights Mediation

**The mediator's team owns it, never the investigator.** Sharing the case doesn't share this, so the link between them is one that passes nothing on.

| Column | Type | Notes |
| --- | --- | --- |
| Civil Rights Case, R | Lookup to Civil Rights Case | |
| Mediation Type, R | New choice | Our Office, Outside Service |
| Mediator Person, Mediator Account, P | Lookups | |
| Offered Date | Date | |
| Complainant Agreed Date, Organization Agreed Date | Date | |
| Sent To Service Date | Date | |
| Start Date | Date | |
| Mediation End By Date | Date | |
| Session Date Time | Date and time | The next one |
| Ended Date | Date | |
| Civil Rights Mediation Result | New choice | Not Agreed To, Settled, Not Settled, Ran Out Of Time |
| Settlement Document | Lookup to Core's Document | |
| Settlement Broken Date | Date | When someone reported it |
| Private Notes | Long text | |

**A flow copies two facts to the case:** the result and the date it ended.

### Data Request

| Column | Type | Notes |
| --- | --- | --- |
| Civil Rights Case, R | Lookup to Civil Rights Case | |
| Asked Party, R, P | Lookup to Civil Rights Party | |
| What We Asked For, R | Long text | |
| Sent Date | Date | |
| Due Date, R | Date | |
| First Due Date | Date | Worked out |
| Delay Reason | Long text | |
| Received Date | Date | |
| Missing Items | Long text | |
| Sent Back Date | Date | |
| Found Complete Date | Date | |
| Refusal Details | Long text | |
| Refusal Letter Date | Date | |
| Refusal End Date | Date | After it, the case can go to enforcement |
| Data Request Status, R | New choice | Draft, Sent, Received, Incomplete, Complete, Refused |

### Civil Rights Evidence

| Column | Type | Notes |
| --- | --- | --- |
| Civil Rights Case, R | Lookup to Civil Rights Case | |
| Evidence Kind, R | New choice, Civil Rights Evidence Kind | Interview, Site Visit, Document, Data, Statement |
| Evidence Description, R | Long text | |
| Source Party, P | Lookup to Civil Rights Party | |
| Source Name, P | Text | When the source isn't a party |
| Data Request | Lookup to Data Request | |
| Collected Date, R | Date | |
| Collected By, P | Lookup to User | |
| Collected Place | Text | |
| Document | Lookup to Core's Document | |
| What It Shows | Long text | |
| Evidence Weight | New choice | Supports The Allegation, Points The Other Way, Neither |

### Statement Of The Case

**It holds what applies to the whole case.** Each allegation keeps its own facts and conclusion. The legal review is Core's Review Request.

| Column | Type | Notes |
| --- | --- | --- |
| Civil Rights Case, R | Lookup to Civil Rights Case | |
| Statement Version, R | Whole number | |
| Authority To Decide, R | Long text | Why the office can decide this |
| Background Facts | Rich text | |
| Overall Conclusion | Long text | |
| Drafted By, R, P | Lookup to User | |
| Drafted Date | Date | |
| The approval | Four columns | Never the person who drafted it |
| Final Document | Lookup to Core's Document | |

### Agreement Term

The agreement itself is Core's Agreement.

| Column | Type | Notes |
| --- | --- | --- |
| Civil Rights Case, R | Lookup to Civil Rights Case | |
| Agreement, R | Lookup to Core's Agreement | |
| Term Number, R | Whole number | |
| What They'll Do, R | Long text | |
| Allegation | Lookup to Allegation | |
| Due Date, R | Date | |
| First Due Date | Date | Worked out |
| Needs Our Approval | Yes or no | Such as a new policy, before it's used |
| Proof Needed | Long text | |
| Agreement Term Status, R | New choice | Not Started, Under Way, Done, Broken, Removed |
| Verified By, P | Lookup to User | |
| Verified Date | Date | |
| How It Was Verified | Long text | |
| Change Asked Date | Date | |
| Change Asked | Long text | |
| Change Decision | Core's Item Decision Status | |
| Broken Notice Date | Date | |
| Fix By Date | Date | |

### Agreement Report

| Column | Type | Notes |
| --- | --- | --- |
| Civil Rights Case, R | Lookup to Civil Rights Case | |
| Agreement, R | Lookup to Core's Agreement | |
| Period Start Date, Period End Date | Date | |
| Due Date, R | Date | |
| Received Date | Date | |
| Report Document | Lookup to Core's Document | |
| Acknowledged Date | Date | |
| Report Result | Core's Item Acceptance Status | |
| What's Missing | Long text | |
| Reviewed By, P | Lookup to User | |
| Our Answer Date | Date | |

## Links these modules add

These are on top of the columns counted above.

| Table | Gains |
| --- | --- |
| Public Contact | Benefit Filing, from Public Benefits. Civil Rights Case, from Civil Rights. |
| Contact Handoff | The same two |
| Public Contact and Knowledge Management's articles | A many-to-many link, from Contact Center, for the articles used |
| Corrective Action, in Core | Service Complaint, from Contact Center |
| Quality Review, in Core | Public Contact, from Contact Center. Benefit Decision, from Public Benefits. |
| Decision Appeal, in Core | Benefit Decision and Proposed Change, from Public Benefits. Conference Date Time comes with them. *Changed January 1, 2027:* Core builds that date with the table. |
| Disbursement, in Core | Benefit Award, from Public Benefits |
| Debt, in Fees and Debts | Benefit Award, from Public Benefits |
| Agreement, in Core | Civil Rights Case, from Civil Rights |
| Review Request, in Core | Statement Of The Case, from Civil Rights |
| Civil Rights Evidence and Allegation | A many-to-many link, because one interview can cover several |
| Agreement Report and Agreement Term | A many-to-many link, because one report can cover several |

**A link to a civil rights case needs care.** It tells anyone who can open the contact, or the agreement, that a case exists. So those lookups are hidden from people outside the office.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **Food assistance:** a name, an address and a signature [are enough to file](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol4/xml/CFR-2025-title7-vol4-sec273-2.xml) | Yes |
| A signature can be a recording or a gesture | Yes. Added by this test. |
| 30 days to decide, or 7 in an emergency. If staff miss the emergency, its clock starts the day they find out. | Yes. The second part was added by this test. |
| At least 10 days to send proof, and help getting it | Yes |
| A missed interview gets a notice and another chance | Yes |
| Someone denied for a missing step can finish within 60 days of applying | Yes. Added by this test. |
| The start of benefits depends on who caused a delay | Yes. Added by this test. |
| At least 10 days' [notice before a cut](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol4/xml/CFR-2025-title7-vol4-sec273-13.xml), with listed exceptions | Yes |
| Spouses, and parents with children under 22, [count as one household](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol4/xml/CFR-2025-title7-vol4-sec273-1.xml) | Partly. A person applies the rule and records why. |
| Every adult in the household [owes an overpayment](https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol4/xml/CFR-2025-title7-vol4-sec273-18.xml), and so can a representative who caused it | Yes, with Debt Person |
| Matching data with other agencies, and work requirements | No. That needs a larger system. |
| **Energy aid:** help [within 48 hours, or 18](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap94-subchapII-sec8623.htm) when a life is at risk | Partly. The deadline can be in hours, which this test added. A second urgent level needs its own Benefit Type. |
| A household already on another program [can qualify through it](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap94-subchapII-sec8624.htm) | Yes. Added by this test. |
| **[Washington's property tax relief](https://app.leg.wa.gov/WAC/default.aspx?cite=458-16A&full=true):** three income levels that give different relief, set by county | Yes. Added by this test. |
| The income of a spouse and any co-owner who lives there counts | Yes, with Counted Member |
| A separate application for each past year, with refunds for up to three | Yes |
| A renewal at least every six years, with three weeks' notice | Yes |
| Tax owed for past years when a change wasn't reported | Yes, as a debt |
| **Civil rights:** [180 days to file](https://www.govinfo.gov/content/pkg/CFR-2025-title28-vol1/xml/CFR-2025-title28-vol1-sec42-107.xml), which an official can extend | Yes |
| The complainant's identity stays confidential unless the case needs it | Yes |
| Informal resolution first, and funds end only [after a hearing](https://www.govinfo.gov/content/pkg/CFR-2025-title28-vol1/xml/CFR-2025-title28-vol1-sec42-108.xml) | Partly. Negotiation is here. Enforcement is in the second round. |
| Washington's time limit is [six months, one year or two](https://app.leg.wa.gov/RCW/default.aspx?cite=49.60.230), depending on the complaint | Yes, with Civil Rights Rule |

**I also used the library's procurement tests.** For [Nebraska's call center](https://enterprise-blueprints.github.io/#contact), the design holds the wait, hold and handle times, the caller's reason, and the booked callback. For Alaska's human rights commission, it holds each side's representative and the witnesses. Hearings and enforcement stay in the second round.

## Where this differs from the designs

| Change | Why |
| --- | --- |
| Benefit Type, new | Each kind of help has its own deadlines, and the design had nowhere to keep them |
| Counted Member, new | One filing can count the same person in two ways |
| Civil Rights Rule, new | The design says deadlines and laws are data. This is where they go. |
| Representative becomes Benefit Representative | Labor Relations and others have representatives too |
| The approval of an award sits on its decision | One person checks both, so asking twice adds nothing |
| Mediation isn't a normal part of its case | A part has its parent's owner, and this one can't |
| External Interaction Source goes away | It repeats Core's Method Of Contact |

## Library changes

**These are written and published,** *December 31, 2026.* They cover this list and what was left of the [design's list](public-services.md#library-changes) for these three domains.

| Domain | Change |
| --- | --- |
| Benefit claims | Kinds of benefit with their own deadlines, which can be hours |
| Benefit claims | Who caused a delay, and the last day to finish without filing again |
| Benefit claims | Who counts in the household for each benefit |
| Benefit claims | Each eligibility test, the numbers used and who confirmed it |
| Civil rights | Each law's deadlines as a record, with the dates it applied |
| Contact center | How to reach someone safely |
| Fees and debts pattern | Several people owing one debt |

The library now shares one more record, Person in a case, between Civil rights, Inspections and Licensing. Its format is 0.58.0.

## What writing the library adds

**The maintainer approved these on December 31, 2026.** I compared the library's new records with the tables above, and the approved columns hold. Three are missing:

| Table | Column | Type | Why |
| --- | --- | --- | --- |
| Benefit Issue | Urgent Found Late Reason | Long text | Staff should catch an urgent need the day an application arrives. When they don't, the record says why. |
| Benefit Interview | Interpreter Name, P | Text | The table says an interpreter is needed, and not who it was |
| Civil Rights Party | Consent Asked Date | Date | The table has the due date and the answer's date, and not when the office asked |

**Two library records wait for the second round,** as the design says:

- **Disqualification** says who can't take part in a program, and until when. Until it's built, an Eligibility Rule with the type Status can ask whether anyone is barred. The result doesn't say who, or until when.
- **Article Flag** is an agent's note that an article is wrong or missing.

**Two more use Core.** A review requirement is a Compliance Requirement. A comment on a finding stays in the second round, with the reviews themselves.

## What testing benefits adds

**The maintainer approved this on December 31, 2026.** I [tested the library's benefits based on need](https://github.com/enterprise-blueprints/enterprise-blueprints.github.io/blob/main/docs/rfi-analysis-needs.md) against four procurements: Missouri, Alabama, Delaware and Indiana. They ask for 934 things. The library's changes are published.

The tables above already pay a bill to an Account, with the household's number there. That was ahead of the library. Three things are still missing: what the supplier says, a season's limits, and how an amount was reached.

### Seven more tables for the first round

#### Benefit Supplier

The agency owns it. It's a company that agreed to take payments for households. A supplier's own details stay on its Account.

| Column | Type | Notes |
| --- | --- | --- |
| Supplier Account, R, P | Lookup to Account | |
| Supplier Type, R | New choice | Gas, Electricity, Delivered Fuel, Water, Landlord, Repair Company, Other |
| Days To Answer | Whole number | |
| Needs Delivery Ticket | Yes or no | Such as propane, paid only once it's delivered |
| Agreement Document | Lookup to Core's Document | |
| Start Date, R | Date | |
| End Date | Date | |

#### Household Bill

Its owner is the filing's owner.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Filing, R | Lookup to Benefit Filing | |
| Bill Type, R | New choice | Heating, Electricity, Water, Rent, Property Tax, Repair, Other |
| Fuel Type | New choice, Household Fuel Type | Natural Gas, Electricity, Propane, Fuel Oil, Kerosene, Wood, Coal, Other |
| Main Source | Yes or no | The main way the home is heated |
| Benefit Supplier | Lookup to Benefit Supplier | |
| Payee Account, P | Lookup to Account | When it has no agreement |
| Payee Reference Number, P | Text | The account number |
| Name On The Bill, P | Text | |
| Name Differs Reason | Long text | Such as a landlord or a late spouse |
| Included In Rent | Yes or no | |
| Monthly Rent | Currency | When the amount depends on it |
| Service Status | New choice | On, Shut-Off Notice, Off, Almost Out Of Fuel |
| Service Stops Date Time | Date and time | |
| Credit Balance | Currency | |

#### Supplier Answer

Its owner is the award's owner.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Award, R | Lookup to Benefit Award | |
| Household Bill, R | Lookup to Household Bill | |
| Amount Offered, R | Currency | |
| Asked Date Time, R | Date and time | |
| Answer By Date, R | Date | Worked out from the supplier |
| Supplier Answer Status, R | New choice | Waiting, Accepted, Refused, No Answer |
| Refused Reason | Long text | |
| Answered By Name, P | Text | |
| Answered Date Time | Date and time | |
| Service Back Date Time | Date and time | |
| Amount Returned | Currency | |
| Returned Date | Date | |
| Return Reason | Long text | |
| Disbursement | Lookup to Core's Disbursement | |

#### Benefit Season

The agency owns it.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Type, R | Lookup to Benefit Type | |
| Start Date, R | Date | |
| End Date, R | Date | |
| Opens Early Date | Date | |
| Opens Early For | Long text | Such as homes with someone over 60 or under 6 |
| Funding Source | Lookup to Core's Funding Source | |
| Amount Available | Currency | |
| Most Per Household | Currency | |
| Payments Allowed | Whole number | Blank when there's no limit |
| Extra Amount Allowed | Currency | |
| Extra Allowed For | Text | Such as a new furnace |
| Opened Reason | Long text | Such as a jump in prices or a cold snap |
| Season Status, R | New choice | Planned, Open, Out Of Money, Closed |

#### Benefit Calculation

Its owner is the issue's owner. Once an award uses it, nobody can change it.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Issue, R | Lookup to Benefit Issue | |
| Calculation Type, R | New choice | Trial, Decision, Correction |
| Period Start Date, R | Date | |
| Period End Date | Date | |
| Household Size Used | Whole number | Copied and locked |
| Result Amount | Currency | Worked out from its lines |
| Earlier Calculation | Lookup to Benefit Calculation | The one it corrects |
| Difference | Currency | Worked out. It becomes back pay or a debt. |

#### Calculation Line

Its owner is the calculation's owner.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Calculation, R | Lookup to Benefit Calculation | |
| Sort Order, R | Whole number | |
| Line Type, R | New choice | Income Counted, Income Left Out, Deduction, Table Amount, Part Month, Added, Taken Back |
| Line Text, R | Text | In words the person reads |
| Amount, R | Currency | |
| Financial Item | Lookup to Financial Item | |
| Eligibility Rule | Lookup to Eligibility Rule | |
| Line Reason | Long text | Needed when income is left out |

#### Possible Duplicate

Its owner is the filing's owner. Someone who fled abuse may be on the other case, so only the filing's own staff and their supervisor can see it.

| Column | Type | Notes |
| --- | --- | --- |
| Benefit Filing, R | Lookup to Benefit Filing | |
| Household Member | Lookup to Household Member | |
| Other Filing, R | Lookup to Benefit Filing | |
| Match Type, R | New choice | Person, Address, Bill |
| Found Date, R | Date | |
| Duplicate Result | New choice | Same Person, Someone Else, Allowed By Law |
| Result Reason | Long text | |
| Checked By, P | Lookup to User | |
| The approval | Four columns | Only when both are paid, or a person moves from one case to the other |

### Columns on approved tables

| Table | Column | Type | Why |
| --- | --- | --- | --- |
| Benefit Type | Days To Reopen | Whole number | A benefit stopped over a missing paper starts again if it comes in time |
| Benefit Type | Report Months | Whole number | Some benefits ask for a short report halfway through |
| Benefit Filing | Entered Date Time | Date and time | Paper often comes in days before anyone types it |
| Benefit Filing | Address Is Protected | Yes or no | The state keeps this person's address secret |
| Benefit Filing | Delete Unsent Date | Date | For one started online and never sent |
| Household Member | Moved Out Reason | Text | Such as a death |
| Financial Item | Left Out | Yes or no | Income or property that doesn't count |
| Financial Item | Left Out Reason | Long text | |
| Benefit Issue | Household Bill | Lookup to Household Bill | It takes over from Payee Account and Payee Reference Number |
| Benefit Issue | Benefit Season | Lookup to Benefit Season | |
| Benefit Issue | Waiting List Date | Date | |
| Benefit Issue | Offered Date | Date | When more money arrived |
| Benefit Award | Benefit Calculation | Lookup to Benefit Calculation | It takes over from How It Was Worked Out |

**Three approved columns come out:** Payee Account and Payee Reference Number on Benefit Issue, and How It Was Worked Out on Benefit Award. The award keeps its own payee, copied from the bill.

**One choice gets a value.** Issue Status gains Waiting For Money.

### What waits for the second round

- **Suspected Violation** goes with Disqualification. A report leads to a finding, and the finding bars someone. Building one without the other leaves half a process.
- **Benefit Referral** sends a household to other help. A task can do this until someone needs to count them.
- **Mass Change** changes many awards at once. A small program can do that with a flow.
- **A check before applying, and a page where suppliers answer,** need a public website.

**Notes need no table.** Staff use Dataverse's own timeline, as in Regulatory.

## Decisions

1. **Add the 32 tables** with these columns. *Approved.*
2. **Add Benefit Type, Counted Member and Civil Rights Rule,** which the design didn't have. *Approved.*
3. **Rename Representative to Benefit Representative.** *Approved.*
4. **Add one choice to Core, Time Unit,** with Hours, Days, Months and Years. *Approved.*
5. **Retire External Interaction Source,** and leave three of today's columns behind with it. *Approved.*
6. **Keep mediation outside the case's sharing,** with only its result and end date copied to the case. *Approved.*
7. **Give each basis its own allegation.** *Approved.* The other way is one row with several bases, which is quicker to enter and can't show different findings.
8. **Add the three columns** that [writing the library](#what-writing-the-library-adds) turned up, and leave Disqualification and Article Flag in the second round. *Approved.*
9. **Add seven tables for paying bills, seasons and amounts,** with 76 columns and 10 choices. Add 13 columns to approved tables, take three out, and leave three tables in the second round. [Testing benefits](#what-testing-benefits-adds) turned these up. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** The mediation link matters most, because a mistake there breaks a promise to both sides. The access test sandbox can check it.
- **Civil Rights doesn’t serve a state human rights commission,** as [decided](public-services.md#decisions) on January 2, 2027. These columns don't cover the respondent's answer or a fact-finding conference.
- **Nobody has said how many programs pay suppliers.** A program that only pays people can leave Benefit Supplier, Household Bill and Supplier Answer empty.
- **Medicaid and unemployment weren't tested again.** The module is for smaller programs.
- **I read parts of each rule, not all of it.** The food assistance rules alone are very long.
- **Privacy rules for benefit data still weren't studied.** Tax, health and immigration data each have their own.
- **Nobody who works in a benefits office has seen this.** Counted Member adds a step for each person, and a program with one kind of help may find it's too much.
