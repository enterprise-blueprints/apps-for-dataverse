# Columns: step 1 and Public Records

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Public Records design](public-services.md#public-records-requests) · [Core review](core-review.md) · [The rule for people](people.md) · [Design conventions](../design-conventions.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day.** Step 1 was built in Core on January 1, 2027. The rest isn't built. It covers the new Core columns in step 1, and the nine tables in Public Records' first round. Fees and Debts, also in step 2, comes next.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **A request keeps what the requester typed.** *Changed December 30, 2026:* their name and address are on the request, and matching them to a contact is optional. It follows the [rule for people](people.md#what-the-record-keeps-for-itself).
- **Step 1 needs two tables and one lookup.** Public Records needs nine tables.
- **The rule for people is settled here first.** Everyone outside the agency is a contact, and everyone who acts in the app is a user. If the [rule](people.md) changes, only the columns marked **P** do.
- **Tested against Washington's law and Tulsa's requirements.** It covers all six facts Washington wants in a request log, and 11 of its 15 yearly measures.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account. "New choice" means a list we'd add.

## Step 1: Core

### User: one new column

| Column | Type | Notes |
| --- | --- | --- |
| Person, P | Lookup to Contact | The contact for this account. Only administrators change it. |

### Holiday

The agency owns it, and everyone reads it.

| Column | Type | Notes |
| --- | --- | --- |
| Holiday Date, R | Date | The day it's observed |
| Holiday Calendar, R | New choice in Core | Federal, State, Local |

**A second new choice, Day Count Type,** holds Calendar Days and Working Days. Every deadline rule uses it.

### Decision Appeal

A user or team owns it. It starts from Misconduct's Discipline Appeal. Columns marked **M** are there today.

| Column | Type | Notes |
| --- | --- | --- |
| Appellant Person, P | Lookup to Contact | One of these two is filled in |
| Appellant Account | Lookup to Account | |
| Representative Person, P | Lookup to Contact | A lawyer, a union representative or a relative |
| Appeal Forum, R, M | New choice in Core | Agency Head, Agency Appeals Office, Hearing Office, Board Or Commission, Court, Other, and Misconduct's six |
| Forum Account | Lookup to Account | Which court or board |
| Forum Reference Number, M | Text | |
| Notice Date | Date | When the person was told about the decision |
| File By Date | Date | The last day to appeal |
| Filed Date, M | Date | |
| Late Reason | Long text | |
| Decision Due Date | Date | |
| While Pending | New choice | Decision Stands, Decision Waits, Benefits Continue |
| Appeal Result, R, M | New choice in Core | Misconduct's six, plus Partly Reversed, Sent Back and Withdrawn |
| Decision Date, M | Date | Decided Date today |
| Remedy | Long text | What the agency has to do |
| Remedy Done Date | Date | |

*Changed December 30, 2026:* it also gets [Source Module, and Senior Reviewer as a forum](core-columns.md#changes-to-tables-already-in-core).

**Two of Misconduct's columns stay behind.** Its link to the disciplinary action, and Result Reason, become columns that Misconduct adds. The reasons for a decision [don't belong in Core](public-services.md#decision-appeal).

## Public Records: first round

**Every name starts with the module's subject,** as our conventions ask. So Request Track becomes Records Request Track, and Release becomes Records Release. That keeps them apart from Request Tracker's tables and from Records Management's Public Release.

### Public Records Request

| Column | Type | Notes |
| --- | --- | --- |
| Received Date Time, R | Date and time | |
| Received Method | Core's Method Of Contact | |
| Requester First Name, Requester Last Name, P | Text | As typed. Blank when someone asks without a name. |
| Requester Organization Name | Text | As typed |
| Requester Email, Requester Phone, P | Text | As typed |
| Requester Address Line 1, Requester Address Line 2, Requester City, Requester Postal Code, P | Text | As typed, when they want paper |
| Requester State Or Province | Lookup to State or Province | |
| Requester Person, P | Lookup to Contact | Optional. Staff fill it in when they match the person, and a portal account fills it in by itself. |
| Requester Account | Lookup to Account | Optional. Can go with a person, such as a reporter and a newspaper. |
| Requester Type | New choice | Individual, News Media, Law Firm, Business, Insurer, Nonprofit, Government, Researcher, Incarcerated Person, Employee, Anonymous, Other |
| Fee Category | New choice | Commercial, Educational Or Scientific, News Media, All Other |
| Request Text, R | Long text, 10,000 characters | Exactly as sent |
| Public Description | Text | A short version with nothing private |
| Records Start Date, Records End Date | Date | The period the records cover |
| About Requester | Yes or no | People asking for their own records |
| Format Wanted | New choice | Electronic, Paper, Inspect In Person |
| Preferred Contact Method | Core's Method Of Contact | |
| Organization Unit | Lookup to Organization Unit | The office that answers |
| Records Request Track, R | Lookup to Records Request Track | |
| Due Date | Date | A flow works it out from the track, the holidays and the pauses |
| Estimated Finish Date | Date | A person's judgment |
| Records Request Status, R | New choice | The [eight approved](public-services.md#one-status-in-two-wordings) |
| Close Reason | New choice, Records Request Close Reason | Released In Full, Released In Part, Denied, No Records, Another Agency's Records, Withdrawn, Abandoned, Not Paid, Duplicate |
| Closed Date | Date | |
| Reopened Date, Reopen Reason | Date, long text | |
| Expedite Status | New choice | Not Asked, Pending, Granted, Denied |
| Expedite Reason | Long text | What the requester wrote |
| Expedite Certified | Yes or no | They said the reason is true, as federal law asks |
| Expedite Decision Date, Expedite Decided By, P | Date, lookup to User | |
| Related Request | Lookup to Public Records Request | |
| Estimated Staff Hours | Decimal | Until Core's Time Entry is built in step 4 |

**The specialist is the owner.** That's a user, and it gives them access. No second lookup is needed.

### Records Request Track

The agency owns it.

| Column | Type | Notes |
| --- | --- | --- |
| Response Days, R | Whole number | |
| Day Count Type, R | Core's new choice | |
| Holiday Calendar | Core's new choice | |
| Clock Start, R | New choice in Core, Clock Start | Day Received, Next Day, Next Working Day |
| Extension Days | Whole number | The most the law allows |
| Is Expedited | Yes or no | |
| Legal Authority | Lookup to Legal Authority | |
| Effective Start Date, Effective End Date | Date | When the rule is in force |

### Records Request Pause

| Column | Type | Notes |
| --- | --- | --- |
| Public Records Request, R | Lookup | |
| Records Request Message | Lookup | The question that started it |
| Pause Reason, R | New choice, Records Request Pause Reason | Waiting For Details, Waiting For Payment |
| Start Date, R | Date | |
| End Date | Date | Blank while it's paused |

### Records Request Message

| Column | Type | Notes |
| --- | --- | --- |
| Public Records Request, R | Lookup | |
| Message Type, R | New choice | Acknowledgment, Question, Cost Estimate, New Date, Records Ready, Answer, From Requester |
| Message Text, R | Rich text | Exactly as sent |
| Sent Date Time | Date and time | |
| Sent Method | Core's Method Of Contact | |
| Sent To, P | Text | The email or mailing address used. A flow copies it, and it's locked. |
| Reply Due Date | Date | |
| Reply Text, Reply Date Time | Long text, date and time | |
| New Finish Date, New Date Reason | Date, long text | |

### Responsive Record

| Column | Type | Notes |
| --- | --- | --- |
| Public Records Request, R | Lookup | |
| Records Search | Lookup to Records Management's Records Search | Which office found it |
| Document | Lookup to Core's Document | The original |
| Released Document | Lookup to Core's Document | The copy with parts blacked out |
| Originating Account | Lookup to Account | Another agency that wrote it |
| Page Count | Whole number | |
| Record Decision, R | New choice | Not Reviewed, Release, Release In Part, Withhold, Not Responsive, Duplicate, Sent To Another Agency |
| Reviewed By, P | Lookup to User | |
| Reviewed Date | Date | |
| Records Release | Lookup to Records Release | The part it went out in |

### Records Withholding

| Column | Type | Notes |
| --- | --- | --- |
| Responsive Record, R | Lookup | |
| Records Exemption, R | Lookup | |
| Place In Record | Text | Such as "page 4, second paragraph" |
| Pages Withheld | Whole number | |
| Public Reason, R | Long text | What the requester reads |
| Harm Details | Long text, hidden column | For staff and lawyers only |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |

### Records Exemption

The agency owns it.

| Column | Type | Notes |
| --- | --- | --- |
| Citation, R | Text | The exact paragraph |
| Legal Authority | Lookup to Legal Authority | The law it comes from |
| Public Explanation | Long text | In plain words, for letters |
| Harm Required | Yes or no | Whether staff have to say what harm a release would do |
| Effective Start Date, Effective End Date | Date | |

### Records Consultation

| Column | Type | Notes |
| --- | --- | --- |
| Public Records Request, R | Lookup | |
| Responsive Record | Lookup | Blank when it covers several |
| Consultation Type, R | New choice | Another Agency's View, Sent To Another Agency, Notice To A Business Or Person |
| Consulted Person, P | Lookup to Contact | At least one of these two |
| Consulted Account | Lookup to Account | |
| Sent To, P | Text | The address used, copied and locked |
| Sent Date, Reply Due Date, Reply Date | Date | |
| Consultation Reply | New choice | No Objection, Objects In Part, Objects, No Reply |
| Objection Details | Long text | |
| Decision Status | Core's Item Decision Status | What the agency decided about the objection |
| Decision Reason | Long text | |
| Reasons Sent Date, Release After Date | Date | Time for a business to go to court first |

### Records Release

| Column | Type | Notes |
| --- | --- | --- |
| Public Records Request, R | Lookup | |
| Part Number, R | Whole number | |
| Is Final Part | Yes or no | |
| Release Result, R | New choice | Released, Released In Part, Denied, No Records |
| Release Method | New choice | Download, Email, Mail, Pickup, Viewed In Person |
| Sent Date | Date | |
| Pages Released | Whole number | |
| Paper Scanned | Yes or no | Washington counts these |
| Appeal By Date | Date | |
| Available Until Date, Collected Date | Date | |
| Document | Lookup to Core's Document | The letter |

**Shared tables get a lookup to the request:** Records Search, Retention Record, Public Release and Decision Appeal. The fee follows with Fees and Debts.

## Tested against real requirements

**Washington's law** has [six facts for a request log and 15 yearly measures](https://app.leg.wa.gov/RCW/default.aspx?cite=40.14.026):

| What it asks for | This design |
| --- | --- |
| The log: who asked, when, the exact words, what was produced, what was withheld and why, and the final date | All six |
| Answered in five days, estimates given, average and median days, questions asked, denials and reasons, abandoned requests | Yes |
| Kind of requester, electronic or paper, records scanned | Yes |
| Staff time on each request | Yes, as an estimate for now |
| Money recovered from requesters | Yes, with Fees and Debts |
| Cost of answering requests | Partly. It has hours, and no pay rates. |
| Lawsuits and their cost, and the cost of storing records | No. The first two belong to Legal Matters. |

**[Tulsa, Oklahoma's 2023 request for proposals](https://www.cityoftulsa.org/media/23210/rfp-24-913-plus-addendum-2.pdf)** has over 100 numbered lines:

| What it asks for | This design |
| --- | --- |
| Requests by mail or in person, kinds of requester, inspecting or copying, linked requests, templates, private staff notes | Yes |
| Staff see the whole request, and not always the documents | Yes, through roles on the documents |
| One payment for several requests, part payments, a fee schedule | Yes, with Fees and Debts |
| No records released until the fee is paid | A rule to build in |
| Status for each item, when one request has ten | Partly. Each office's search has a status, and each item doesn't. |
| Asking without a name | Yes |
| An account to follow a request, and paying online | Later, with a [portal](portals.md) and a payment service |
| Finding and blacking out private details in files, sound and video | No. That takes a specialized tool. |

**The request with ten items is the one to think about.** Our own [rule](../design-conventions.md#shared-patterns) says to use items when each can get its own answer. I'd wait, because one records search for each item gives the same view. If a second agency asks, add the table.

## Decisions

*Changed December 30, 2026:* the Records Request Track gains [three more columns](fees-and-debts-columns.md#what-to-build-first), for fees and deposits.

The maintainer agreed to all seven as recommended on December 30, 2026.

1. **Add the step 1 columns** as listed. *Approved.*
2. **Add the nine Public Records tables** with these columns and names. *Approved.*
3. **Add the new choices.** The ones other domains need go in Core, and the rest stay in the module. *Approved.*
4. **Keep Result Reason in Misconduct,** not in Core. *Approved.*
5. **Keep the requester's typed details on the request,** let the name be blank, and make the contact optional. *Approved.*
6. **Leave out a table for each item asked for,** until a second agency wants it. *Approved.*
7. **Type an estimate of staff hours** until Time Entry is built. *Approved.*

## What hasn't been checked

- **The library** now has the estimated hours, the kind of requester and the details as typed. The change is published, as of December 30, 2026.
- **Tulsa is one city, in 2023.** Bellevue, Washington has a [newer request](https://app.govly.com/public/opportunities/17527529) open until February 2027, and I could only read a summary.
- **Forms, views and roles.** Those come with the build.
- **How large a request gets.** Some have thousands of records. A row for each may be too many, and a row for each batch may do.
