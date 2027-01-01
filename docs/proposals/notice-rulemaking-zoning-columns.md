# Columns: Notice and Comment, Rulemaking, and Planning and Zoning

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [The approved design](places-and-public-comment.md) · [Regulatory columns](regulatory-columns.md) · [Policy and Directives columns](policy-and-directives-columns.md) · [Boards design](boards-and-commissions.md) · [Core's columns](core-columns.md) · [Modeling people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** The maintainer approved its [decisions](#decisions) on January 1, 2027. Nothing here is built. It covers one shared feature and two modules, all in step 6 of the build order. That's 16 tables and 309 columns, with 26 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** Its 14 tables are here, with two more.
- **Notice Rule is new.** It holds how each kind of notice has to go out, and how many days before. Without it, staff would have to remember the days.
- **Rule Section is new.** One rulemaking usually changes several sections, and each can start on its own date.
- **A hearing isn't ready until every required notice is proven.** In Virginia, a court threw out three rezonings because the newspaper ads for the hearing broke the rules.
- **Someone who comments doesn't become a contact.** Their name stays on the comment, as they gave it.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **The approval** means [the usual four columns](property-columns.md#in-short).

No module covers any of this today, so nothing moves. Each table starts with who owns it and [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

**What each needs:** Notice and Comment needs only Core. Rulemaking needs Notice and Comment. Planning and Zoning needs that and the Regulatory foundation.

## Notice and Comment: a shared feature

### Notice Rule

**New. The agency owns it.** One row is one way a kind of notice has to go out, and when.

**Name:** a title, such as "Zoning hearing: newspaper, second ad".

| Column | Type | Notes |
| --- | --- | --- |
| Public Notice Kind, R | New choice | Early Notice, Application Received, Open For Comment, Public Hearing, Public Meeting, Decision, Other |
| Applies When | Text | Such as "25 parcels or fewer" |
| Public Notice Method, R | New choice | Newspaper, State Or Federal Register, Mail, Email, Sign At The Site, Web Page, Posted In A Building, By Hand, Other |
| Who Has To Get It | Text | Such as the owners next door |
| Distance Feet | Whole number | When it goes to everyone nearby |
| Notice Counted From, R | New choice | The Hearing, The Day Comments Open, The Day Comments Close, The Day It's Complete |
| Most Days Before | Whole number | It can't run any earlier |
| Fewest Days Before | Whole number | It can't run any later |
| Fewest Hours Before | Whole number | For laws that count hours. *Added January 1, 2027,* with [Boards and Commissions](boards-and-commissions-columns.md#links-and-columns-these-add). |
| Most Days After | Whole number | For a notice that follows an event |
| Day Count Type, R | Core's Day Count Type | |
| Order Number | Whole number | 1 and 2, when it has to run twice |
| Fewest Days Apart | Whole number | |
| Proof Needed, R | Text | Such as the newspaper's sworn statement |
| Legal Authority | Lookup | |
| Citation Section | Text | |
| Effective Start Date, R; Effective End Date | Date | A new law is a new row |

**Picking the rules makes the list.** When someone saves a notice, a flow suggests the rules for that kind. They confirm which ones apply, and the flow makes a delivery for each.

### Public Notice

**The person running the case owns it.** Once it's out, all staff can read it.

**Name:** a title, such as "Hearing on 12 Main Street".

| Column | Type | Notes |
| --- | --- | --- |
| Notice Number, R | Text, numbered automatically | |
| Public Notice Kind, R | The choice above | |
| Organization Unit, R | Lookup | |
| Public Body | Lookup to Core's Public Body | |
| What's Proposed, R | Long text | In plain words |
| Short Summary | Text | Federal rules need one of 100 words or fewer |
| Legal Authority | Lookup | |
| Subject Site | Lookup to Core's Subject Site | |
| Documents URL | Link | |
| Documents Place | Text | Such as the clerk's office |
| Documents Ready Date | Date | Before the first delivery runs |
| Comments Open Date | Date | |
| Comments Close Date Time | Date and time | |
| First Close Date | Date | Locked when it goes out, so an extension shows |
| Extended Reason | Long text | |
| How To Comment | Long text | |
| Contact Name, Contact Phone, Contact Email, P | Text | What the notice prints |
| Hearing Date Time | Date and time | |
| Hearing Place | Text | |
| Hearing Link | Link | |
| Getting Help | Long text | Interpreters, captions and access |
| Hearing Led By, P | Lookup to User | |
| Hearing Status, R | New choice | No Hearing, Planned, Ready, Held, Continued, Canceled |
| Hearing Continued To Date Time | Date and time | |
| Hearing Cancel Reason | Long text | |
| Hearing Recording | Lookup to Core's Document | |
| Hearing Summary | Long text | What the person who led it reports |
| Hearing Requests Needed | Whole number | How many people it takes to force one |
| Hearing Requests | Whole number | Worked out from the comments |
| Deliveries Left To Prove | Whole number | Worked out. Empty until someone confirms the list. |
| The approval | Four columns | Before it goes out |
| Replaces Public Notice | Lookup to Public Notice | When the proposal changes enough to start over |
| Public Notice Status, R | New choice | Draft, Approved, Out, Closed, Withdrawn |

A many-to-many link to Core's Language lists the languages it went out in.

**The hearing can't be marked Ready** while a required delivery is unproven, or before someone confirms the list. That's a server rule. It can't stop a board from meeting, so the page also shows the count in red. Boards and Commissions can read the same status before it puts the item on an agenda.

### Notice Delivery

**Whoever has to get it out owns it.**

**Name:** parts. The way it goes out, and the date it's due.

| Column | Type | Notes |
| --- | --- | --- |
| Public Notice, R | Lookup | |
| Notice Rule | Lookup | Empty for one that nobody requires |
| Is Required, R | Yes or no | |
| Public Notice Method, R | The choice above | |
| Earliest Date, Latest Date | Date | Worked out from the rule |
| Sent To Account, P | Lookup to Account | Such as the newspaper |
| Asked For Date | Date | |
| Confirm By Date Time | Date and time | When they need our answer |
| Confirmed Date Time | Date and time | |
| Confirmed By, P | Lookup to User | |
| Order Reference Number | Text | |
| Delivered Date | Date | The day it ran, was mailed or went up |
| Latest Date Time, Delivered Date Time | Date and time | Only when the rule counts hours. *Added January 1, 2027,* with [Boards and Commissions](boards-and-commissions-columns.md#links-and-columns-these-add). |
| Taken Down Date | Date | For a sign |
| How Many People | Whole number | |
| Mailing List | Lookup to Core's Document | From the mapping system |
| Cost | Money | |
| Proof | Lookup to Core's Document | The newspaper's page, or a sworn statement |
| Proof Checked By, P | Lookup to User | |
| Proof Checked Date | Date | |
| Delivery Problem | Long text | |
| Replaces Notice Delivery | Lookup to Notice Delivery | The one that failed |
| Notice Delivery Status, R | New choice | Planned, Asked For, Confirmed, Delivered, Proven, Missed, Not Needed |

**Confirm By Date Time is there because of one missed call.** In [Prince William County, Virginia](https://www.vacourts.gov/opinions/opncavwp/1592254.pdf), a newspaper gave the clerk until 3:00 the next day to confirm an ad. Nobody did, and that ad didn't run. Here, a time that's close turns red and goes to a second person.

**A failed ad can sometimes be saved.** [Virginia](https://law.lis.virginia.gov/vacode/title15.2/chapter22/section15.2-2204/) accepts the newspaper's next edition, if the agency asked correctly and on time. So the record keeps when the agency asked and when it confirmed.

### Public Comment

**The office's team owns it.** One row is one comment, written or spoken.

**Name:** a number. It never shows who wrote it.

| Column | Type | Notes |
| --- | --- | --- |
| Comment Number, R | Text, numbered automatically | |
| Public Notice, R | Lookup | |
| Received Date Time, R | Date and time | |
| Received Method, R | Core's Method Of Contact | |
| Commenter Name, P | Text | Blank when they don't give one |
| Speaking For, P | Text | A group or a business |
| Commenter Email, Commenter Address, P | Text, hidden columns | Only the office's team sees them |
| Comment Text | Long text | |
| Document | Lookup to Core's Document | |
| Comment Position | New choice | For, Against, Neither, Didn't Say |
| Spoke At The Hearing, R | Yes or no | |
| Speaking Order | Whole number | |
| Arrived In Time | Yes or no | Worked out |
| Late But Accepted Reason | Long text | |
| Asks For A Hearing, R | Yes or no | |
| Hearing Request Counts | Yes or no | Some laws need a name, an address and the part they object to |
| Wants To Hear The Result, R | Yes or no | |
| Same As | Lookup to Public Comment | For copies of one letter |
| Number Of Copies | Whole number | When copies arrive in bulk |
| Hide From The Public, R | Yes or no | |
| Hide Reason | Long text | Such as a child's name or a threat |
| Public Version | Long text | With the private parts taken out |
| Public Comment Status, R | New choice | New, Read, Sorted, Not About This |

A many-to-many link to Comment Topic says which points it makes.

**Nobody can change the words,** once the comment is saved. Hiding part of it makes a public version and keeps the first.

### Comment Topic

**Whoever writes the answer owns it.**

**Name:** a title, such as "Truck traffic at night".

| Column | Type | Notes |
| --- | --- | --- |
| Public Notice, R | Lookup | |
| What People Said, R | Long text | |
| Number Of Comments | Whole number | Worked out, with the copies |
| Agency Answer | Long text | |
| Changed The Proposal | New choice | Yes, In Part, No |
| What Changed | Long text | |
| Answered By, P | Lookup to User | |
| The approval | Four columns | |
| Comment Topic Status, R | New choice | Open, Drafted, Approved |

## Rulemaking: first round

It goes in the new `regulatory/` folder.

### Rule Project

**The person writing the rule owns it.** All staff can read it. One row is one rulemaking, opened the day a law calls for it.

**Name:** a title, such as "Dam inspections".

| Column | Type | Notes |
| --- | --- | --- |
| Rule Project Number, R | Text, numbered automatically | |
| Organization Unit, R | Lookup | |
| Rule Action, R | New choice | New Rule, Change, Repeal |
| Rule Track, R | New choice | With A Hearing, Without A Hearing, Faster, Emergency, Exempt |
| Law Behind It, R | Lookup to Core's Legal Authority | |
| Citation Section | Text | |
| Is Required, R | Yes or no | The law says "shall" |
| Law Passed Date | Date | |
| Adopt By Date | Date | The law's own deadline |
| Federal Law Or Court Order | Text | When one forces it |
| Why It's Needed, R | Long text | |
| Who It Affects | Long text | |
| Other Agencies | Long text | |
| Rule Petition | Lookup | When someone asked for it |
| Existing Rule Review | Lookup | When a review called for it |
| Emergency Reason | Long text | Required on that track |
| Permanent Rule Project | Lookup to Rule Project | The one that follows an emergency rule |
| Proposed Date | Date | Worked out from the notice |
| Latest Adoption Date | Date | Worked out. In Washington, 180 days after it's published. |
| Answers To Comments | Lookup to Core's Document | Made from the topics |
| Formal Decision | Lookup to Core's Formal Decision | |
| Adopted By, P | Lookup to User | |
| Adopted Date | Date | |
| Filed Date | Date | |
| Filing Number | Text | |
| Effective Date | Date | |
| Early Start Reason | Long text | |
| Comply By Date | Date | |
| Expiration Date | Date | For an emergency rule. In Washington, 120 days at most. |
| Plan To Carry It Out | Lookup to Core's Document | |
| Late Reason | Long text | Required once Adopt By Date passes |
| Withdrawn Reason | Long text | |
| Is Public, R | Yes or no | |
| Rule Project Stage, R | New choice | Not Started, Early Notice, Drafting, Proposed, Deciding, Adopted, In Force, Withdrawn, Ran Out Of Time |

**Three dates drive the list:** the law's deadline, the last day to adopt, and the day an emergency rule ends. Where the law ends a late proposal by itself, as in Washington, a flow moves it to Ran Out Of Time.

### Rule Section

**New.** The same person owns it as the project. One row is one numbered section that the project touches.

**Name:** parts. The section's number and what happens to it.

| Column | Type | Notes |
| --- | --- | --- |
| Rule Project, R | Lookup | |
| Section Number, R | Text | |
| Section Title | Text | |
| Rule Action, R | The choice above | |
| Existing Rule | Lookup to Core's Legal Authority | Empty for a new one |
| Effective Date, Expiration Date | Date | Copied from the project, and anyone can change them |
| Comply By Date | Date | |
| Adopted Rule | Lookup to Core's Legal Authority | Made when it's in force |

### Rule Text

The same person owns it as the project. One row is one version of the wording.

**Name:** parts. The project's number, the version and its kind.

| Column | Type | Notes |
| --- | --- | --- |
| Rule Project, R | Lookup | |
| Version Number, R | Whole number | |
| Rule Text Kind, R | New choice | Draft, Proposed, Changed After Comments, Adopted |
| Version Date, R | Date | |
| Document, R | Lookup to Core's Document | |
| What Changed | Long text | Required after the first |
| Why It Changed | Long text | |
| Very Different | New choice in Core, Yes No Not Sure | Yes, No, Not Sure |
| Why Or Why Not | Long text | Would people have known it affects them? |
| Public Notice | Lookup | The notice that showed this version |
| Is Locked | Yes or no | Worked out. Yes, once the notice is out. |

**An adopted version that's very different needs a new notice first.** A lawyer usually decides, with Core's Review Request.

## Rulemaking: second round

### Rule Petition

**The office that has to answer owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Petition Number, R | Text, numbered automatically | |
| Petitioner Name, R, P | Text | As they gave it |
| Petitioner Group, P | Text | |
| Petitioner Email, Petitioner Address, P | Text | |
| Received Date, R | Date | |
| Rule Action, R | The choice above | |
| Existing Rule | Lookup to Core's Legal Authority | |
| What They Want, R | Long text | |
| Their Reasons | Long text | |
| Document | Lookup to Core's Document | |
| Answer Due Date, R | Date | 60 days in Washington and Arizona |
| Rule Petition Answer, R | New choice | Waiting, We'll Start A Rule, No, Handled Another Way, Withdrawn |
| Answer Reasons | Long text | Required for a no |
| The approval | Four columns | |
| Answer Sent Date | Date | |

### Rule Impact Study

The project's owner owns it.

**Name:** parts. The project's number and the kind of study.

| Column | Type | Notes |
| --- | --- | --- |
| Rule Project, R | Lookup | |
| Rule Study Kind, R | New choice | Costs And Benefits, Small Business, Agency Budget, Other |
| Is Required, R | Yes or no | |
| Why It Isn't Needed | Long text | The notice has to say |
| Who Pays | Long text | The kinds of business or people |
| How Many | Whole number | |
| What They Have To Do | Long text | |
| Yearly Cost To Them | Money | |
| Cost Measured By | New choice | Each Employee, Each Hour Of Work, Each $100 Of Sales |
| Small Business Cost, Large Business Cost | Money | By that measure |
| Yearly Cost To The Agency | Money | |
| Yearly Benefit | Money | |
| Benefits In Words | Long text | |
| Jobs Gained Or Lost | Whole number | |
| Other Choices Considered | Long text | |
| Why This Costs Least | Long text | |
| Steps To Lower The Cost | Long text | |
| Sources | Long text | |
| Is Final, R | Yes or no | The first one goes out with the proposal |
| Finished Date | Date | |
| Document | Lookup to Core's Document | |

### Existing Rule Review

**The office that enforces the rule owns it.**

**Name:** parts. The rule's citation and the due date.

| Column | Type | Notes |
| --- | --- | --- |
| Existing Rule, R | Lookup to Core's Legal Authority | |
| Organization Unit, R | Lookup | |
| Due Date, R | Date | Every five years in Arizona |
| Reminder Sent Date | Date | |
| First Due Date | Date | The date first set, copied and locked |
| More Time Reason | Long text | |
| Still Allowed By Law | Yes or no | |
| Does What It Should | Yes or no | |
| Is Clear | Yes or no | |
| Fits Other Rules | Yes or no | |
| Benefits Outweigh Costs | Yes or no | |
| Stricter Than Federal Law | Yes or no | |
| Review Notes, R | Long text | |
| Complaints About It | Long text | In writing, since the last review |
| Rule Review Result, R | New choice | Waiting, Keep, Change, Repeal |
| The approval | Four columns | |
| Sent Date | Date | To the council that checks reviews |
| Returned Date | Date | |
| Return Reason | Long text | |
| Change By Date | Date | |
| Expires If Not Reviewed, R | Yes or no | |
| Next Review Date | Date | It makes the next row |
| Finished Date | Date | |

## Planning and Zoning: first round

It uses the Regulatory foundation's application, approval and conditions.

### Zone

**The agency owns it.** Changing a zone's limits means a new row with its own dates.

**Name:** a title, such as "R-2 Low Density Homes".

| Column | Type | Notes |
| --- | --- | --- |
| Zone Code, R | Text | |
| Zone Kind, R | New choice | Base Zone, Extra Rules On Top, Plan For One Place |
| Description | Long text | |
| Always Allowed | Long text | |
| Allowed With Approval | Long text | |
| Not Allowed | Long text | |
| Smallest Lot | Decimal | In square feet |
| Most Homes Per Acre | Decimal | |
| Tallest Building | Decimal | In feet |
| Most Of The Lot Covered | Decimal | A percent |
| Front Setback, Side Setback, Rear Setback | Decimal | In feet |
| Legal Authority | Lookup | |
| Citation Section | Text | |
| Effective Start Date, R; Effective End Date | Date | |

### Site Zoning

**The zoning office owns it.** One site can have several rows at once: a base zone, and others on top.

**Name:** parts. The zone's code and the start date.

| Column | Type | Notes |
| --- | --- | --- |
| Subject Site, R | Lookup | |
| Zone, R | Lookup | |
| Covers Part Of It | Text | |
| Start Date, R; End Date | Date | |
| Regulatory Application | Lookup | The case that changed it |
| Formal Decision | Lookup to Core's Formal Decision | |
| Ordinance Number | Text | |
| Ended Because | New choice | Rezoned, Thrown Out By A Court, Map Was Wrong, Parcel Split Or Joined |
| Court Case Number | Text | |
| Came Back From | Lookup to Site Zoning | When an earlier zone returns |
| Map Updated Date | Date | The agency's mapping system |

### Staff Report

**The planner on the case owns it.** One row is one version.

**Name:** parts. The application's number and the version.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Application, R | Lookup | |
| Version Number, R | Whole number | |
| Public Notice | Lookup | The hearing it's for |
| Due Date | Date | |
| Summary, R | Long text | |
| What The Plan Says | Long text | The community's long-range plan |
| What People Said | Long text | From the comment topics |
| Staff Advice, R | New choice | Approve, Approve With Conditions, Deny, Wait, No Advice |
| Advice Reasons, R | Long text | |
| The approval | Four columns | |
| Published Date | Date | It locks the version |
| Change Since Last Version | Long text | |
| Document | Lookup to Core's Document | |

### Approval Finding

The planner owns it until the vote. Then it's locked.

**Name:** parts. The order and a short form of the test.

| Column | Type | Notes |
| --- | --- | --- |
| Regulatory Application, R | Lookup | |
| Authorization Requirement | Lookup | Where the test comes from |
| Sort Order, R | Whole number | |
| Short Test, R | Text | Such as "Hardship isn't their own doing" |
| Test Wording, R | Long text | The law's words, copied and locked |
| Citation Section | Text | |
| Staff Finding | New choice | Meets It, Doesn't Meet It, Meets It With Conditions, Doesn't Apply |
| Staff Reason | Long text | |
| Final Finding | The same choice | What the board or council found |
| Final Reason | Long text | Required when it differs from staff's |
| Formal Decision | Lookup to Core's Formal Decision | |

**The tests are data.** One more value on the foundation's Requirement Kind, **Test To Meet,** lets a kind of approval list its own. A flow copies them in when the case opens.

## Planning and Zoning: second round

### Older Use

**The zoning office owns it.** One row is one use, building, lot or sign that was legal before the rules changed.

**Name:** a title, such as "Corner store in R-2".

| Column | Type | Notes |
| --- | --- | --- |
| Subject Site, R | Lookup | |
| Older Use Kind, R | New choice | Use, Building, Lot, Sign |
| Description, R | Long text | |
| Legal Since Date | Date | |
| Rules Changed Date, R | Date | |
| Proof It Was Legal | Lookup to Core's Document | |
| What Would End It, R | Long text | |
| Months Unused Allowed | Whole number | Virginia lets a place end it after two years unused |
| Last Known In Use Date | Date | |
| May End Date | Date | Worked out |
| Last Checked Date | Date | |
| Older Use Status, R | New choice | Legal, In Question, Ended |
| Ended Date | Date | |
| End Reason | Long text | |
| Decided By, P | Lookup to User | |

## Links and columns these add

| Table | Gains | From |
| --- | --- | --- |
| Public Notice | Rule Project | Rulemaking |
| Public Notice | Regulatory Application | The Regulatory foundation |
| Review Request, in Core | Rule Project, Rule Text | Rulemaking |
| Decision Appeal, in Core | Rule Petition | Rulemaking |
| Regulatory Application | Current Zone, Zone Asked For, What They Want Different, Talked Before Applying Date, Who Started It | Planning and Zoning |
| Time Entry, in Core | Rule Project | Rulemaking |

That's 11 columns. **Who Started It** is one of the new choices: The Owner, Someone With The Owner's Agreement, The Board Or Council, Staff. Boards and Commissions adds its agenda item to Public Notice and Public Comment when its own columns are written.

**With this, the Regulatory foundation needs Notice and Comment.** The approved build order already puts the feature in step 6, before Permits' second round. Building it before the foundation is simpler, because the lookup is there from the start.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Washington's early notice](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.310)** at least 30 days before a proposal | Yes, as its own kind of notice |
| **[20 days' notice of a hearing](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.320),** with 12 facts | Mostly. Who proposed the rule is text in the summary. |
| **[Answers to comments by subject](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.325),** and what changed from the proposal | Yes |
| Sent to everyone who commented | Yes, to those with an email or address |
| **[Petitions answered in 60 days](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.330),** with reasons | Yes. An appeal to the governor uses Core's Decision Appeal. |
| **[Withdrawn after 180 days](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.335)** | Yes |
| **[A new notice](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.340)** when the rule changes a lot | Yes. Added by this test. |
| **[Emergency rules](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.350):** 120 days, and no repeats unless a permanent rule is on the way | Yes. The link to the permanent one was added by this test. |
| **[The official file](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.370)** | Yes, as a report |
| **[Small business costs](https://app.leg.wa.gov/RCW/default.aspx?cite=19.85.040)** by employee, hour or sales | Yes. Added by this test. |
| **[Costs and benefits](https://app.leg.wa.gov/RCW/default.aspx?cite=34.05.328)** of a major rule | Mostly. The findings are in words, and not one by one. |
| **[Federal notices](https://www.law.cornell.edu/uscode/text/5/553)** with a summary of 100 words or fewer | Yes. Added by this test. |
| **[Arizona's five-year reviews](https://www.azleg.gov/ars/41/01056.htm),** with 11 things to cover | Mostly. Six are yes-or-no columns, and the rest are notes. |
| **[Minnesota](https://www.revisor.mn.gov/statutes/cite/14.25):** 25 people can force a hearing, if each gives an address and the part they object to | Yes. Added by this test. |
| **[Virginia's zoning notices](https://law.lis.virginia.gov/vacode/title15.2/chapter22/section15.2-2204/):** two newspaper ads, the first within 28 days and the second at least five days before | Yes, as two rules |
| Mail to the owner and the neighbors, with a sworn statement | Yes |
| **[Washington's permit notices](https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.110):** within 14 days of a complete application, with 14 to 30 days to comment | Yes. Counting days after an event was added by this test. |
| **[Virginia's tests for a variance](https://law.lis.virginia.gov/vacode/title15.2/chapter22/section15.2-2309/)** | Yes, as data |
| **[Older uses](https://law.lis.virginia.gov/vacode/title15.2/chapter22/section15.2-2307/)** that end when they stop for more than two years | Yes |
| **[A rezoning decided within 12 months](https://law.lis.virginia.gov/vacode/title15.2/chapter22/section15.2-2286/),** in Virginia's counties | Yes, with the foundation's deadlines |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [The Virginia court](https://www.vacourts.gov/opinions/opncavwp/1592254.pdf): an ad nobody confirmed | Yes. The time to confirm by was added by this test. |
| The proposed ordinances weren't ready to read when the ads said | Yes. Documents Ready Date was added by this test. |
| [Vermont](https://vermontbiz.com/node/227368): required rules never written | Yes |
| [Arizona](https://azauditor.gov/sites/default/files/2024-09/24-107_Report_1.pdf): reminders that were never sent, or left rules out | Yes |
| [Nashville](https://filetransfer.nashville.gov/Portals/0/SiteContent/InternalAudit/docs/FY2019/20190612_Development_Conditions_Audit_Report.pdf): conditions that inspectors couldn't see, and nobody named to pay | Yes, in the foundation |
| [Norfolk](https://www.norfolk.gov/DocumentCenter/View/98848/Conditional-Use-Permit-Audit): expired permits that nobody tracked | Yes, in the foundation |
| Applications that were started and never finished | Partly. The foundation has Draft, and only once someone opens one. |
| [Minnesota, 2017](https://revisor.mn.gov/static/office/meetings/1-3-2018/Appendix%20B-Functional%20and%20Nonfunctional%20Requirements.ffca06db3989.pdf): each section marked new, changed or repealed, with its own dates | Yes, with the new table |
| The committee in the legislature, and its contacts, told by itself | No |
| A standard list of events for each kind of rulemaking | Partly. The stages and dates are fixed. Process Automation's [task list](patterns-and-build-order.md#checklists) could hold the rest. |
| A public page for each rulemaking | No. That's for [the portal](portals.md). |
| [Malibu](https://www.malibucity.org/DocumentCenter/View/30673): several zones on one parcel | Yes |
| Everyone within a distance of a parcel | No. The mapping system makes the list. |
| [Loudoun County](https://www.loudoun.gov/DocumentCenter/View/131284): promises that stay with the land | Yes, in the foundation |

## Where this differs from the design

| Change | Why |
| --- | --- |
| A new table, Notice Rule | The required days have to live somewhere |
| A new table, Rule Section | Minnesota asks for each section's action and dates |
| Notice and Comment comes before the Regulatory foundation | The notice can point to its application from the start |
| Another value on Requirement Kind | The tests for an approval need a home |

## Library changes

None of these is in the library yet. Their outlines gain five things:

| Domain | Add |
| --- | --- |
| Shared pattern | Required notices, each with its dates and its proof |
| Rulemaking | The last day to adopt, and the day an emergency rule ends |
| Rulemaking | Each section, with its own dates |
| Planning and zoning | The tests a case has to meet, found by staff and then by the board |
| Planning and zoning | An earlier zone that comes back after a court case |

## Decisions

Every decision is approved.

1. **Build Notice and Comment** as a shared feature, with these columns. *Approved.*
2. **Add Notice Rule.** *Approved.* This changes the approved design, and takes the feature from four tables to five.
3. **Refuse to mark a hearing Ready** until every required delivery is proven. *Approved.*
4. **Keep commenters out of contacts,** and hide their email and address. *Approved.* In some states that information is public, so this could be a setting.
5. **Lock a comment's words,** and make a separate public version. *Approved.*
6. **Build Rulemaking's first round,** three tables. *Approved.*
7. **Add Rule Section.** *Approved.* This changes the approved design.
8. **Build its second round,** three tables. *Approved.*
9. **Build Planning and Zoning,** four tables and then one. *Approved.*
10. **Build Notice and Comment before the Regulatory foundation.** *Approved.*
11. **Add the 11 columns to other tables,** and Test To Meet to Requirement Kind. *Approved.*
12. **Add the 26 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.** Eight tables here have names made from other columns.
- **The count of unproven deliveries.** A flow works it out, so it can lag by a minute or so. The server rule could read an old number.
- **Counting days.** "No more than 28 days before" can include the hearing day or not, depending on the state. A lawyer should check each rule.
- **Thousands of comments.** A federal rule can draw them by the million, and I didn't test how this handles even 10,000.
- **Comments with private details in an attachment.** Nobody can hide part of a file here. Someone has to make a clean copy.
- **What counts as very different.** That's a legal judgment, and the app only records it.
- **Maps.** A zone's shape stays in the mapping system. Two systems can disagree, and Map Updated Date only shows that someone looked.
- **Environmental review.** Zoning cases often need one. The approved design checked that it fits, and nobody has designed it.
- **A federal agency's rulemaking.** I read the basic law, and not the White House review or the paperwork rules.
- **Forms, views, roles and flows.** Those come with the build.
