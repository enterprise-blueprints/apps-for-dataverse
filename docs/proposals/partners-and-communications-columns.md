# Columns: Partner Relationships and Communications

[Backlog](../backlog.md) · [Everyday apps](everyday-apps.md#partners) · [What agencies are buying](what-agencies-are-buying.md) · [Request Tracker columns](request-tracker-columns.md) · [Core's columns](core-columns.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** The maintainer approved both [apps](everyday-apps.md#decisions) the same day, **and then every [decision](#decisions) on this page.** Nothing here is built. Who can see what [works in Dataverse](partner-access-test.md). They're two small modules in `administrative/`, with five tables each. Together that's 131 columns and 11 new choices.

## In short

- **Everyone who uses Partner Relationships can see that a relationship exists,** what it's for and who looks after it. Promises, meetings and emails stay with the office.
- **Notes don't go on the relationship.** They go in emails, calls, meetings and the Notes box, which have their own access.
- **A press answer locks when it's sent,** so the record matches what the reporter got.
- **Nothing rates a person.** There's no box for a partner's influence or a reporter's views.
- **Either app works without the other.**

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

## Partner Relationships, first round

Three tables. They need only Core.

### Partner Relationship

**The person who looks after it owns it.** Everyone who uses the app can read every row, which is an [approved exception](everyday-apps.md#decisions).

**Name:** parts. The organization and our office, such as "Harbor Food Bank, Housing".

| Column | Type | Notes |
| --- | --- | --- |
| Partner Account, R, P | Lookup to Account | |
| Organization Unit, R | Lookup | Our office |
| Partner Kind, R | New choice | Government, Tribal Nation, Nonprofit, Community Group, Faith Group, Business, School Or University, Labor Union, Other |
| Partnership Purpose, R | Long text | What you work on together. Everyone in the app reads this. |
| Geographic Scope | Core's choice | How wide an area they cover |
| Main Region | Lookup to Core's Location | Empty when they cover everywhere |
| Organization Initiative | Lookup to Core's table | |
| Start Date | Date | |
| Last Confirmed Date | Date | When someone last said it's still active |
| Next Review Date, R | Date | Starts at one year |
| Partner Relationship Status, R | New choice | Starting, Active, Quiet, Ended |
| End Date | Date | |
| End Reason | Text | Required when it ends. Nothing about a person. |

**An office and an organization have one row between them.** A unique key stops a second one. Two offices that work with the same organization have one each, so they can find each other.

**When someone leaves,** a view lists what they own, and a manager hands it to someone in the same office.

*Added January 1, 2027,* after [the test](partner-access-test.md#decisions):

- **The Notes box goes on the form.** The app's role reads notes across the office.
- **Never hand a relationship to another office,** because its emails and notes go along. Close it, and let the new office start one. A line of help on the form says so.
- **Never share one with a single person.** They can already see it, and sharing would open the emails.

### Partner Role

**The person who added it owns it, and everyone who uses the app reads it.** That's an [approved exception](#decisions).

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Partner Account, R, P | Lookup to Account | |
| Partner Person, R, P | Lookup to Contact | |
| Role Title, R | Text | Their title there, such as "Grants director" |
| Partner Role Kind, R | New choice | Leader, Main Contact, Programs, Grants Or Money, Communications, Board Member, Other |
| Start Date | Date | |
| End Date | Date | |
| Last Confirmed Date | Date | |

**It belongs to the organization, not to one office's relationship.** So two offices don't each keep a list of the same people.

### Partner Commitment

**Whoever has to do it owns it, or whoever is watching for it when it's theirs to do.** Only the office reads it.

**Name:** a title, such as "Share the shelter count each month".

| Column | Type | Notes |
| --- | --- | --- |
| Partner Relationship, R | Lookup | |
| Commitment Side, R | New choice | Ours, Theirs |
| Commitment Details | Long text | |
| Promised By Person, P | Lookup to Contact | Who said it, when it's theirs |
| Promised Date, R | Date | |
| Due Date | Date | |
| First Due Date | Date | Copied, and locked |
| Agreement | Lookup to Core's Agreement | When it's in something both sides signed |
| Commitment Status, R | Core's choice | |
| Finished Date | Date | |
| Result Notes | Long text | |

## Partner Relationships, second round

Two tables. Build them when an agency asks what it's missing.

### Partner Topic

**The agency owns it.**

**Name:** a title, such as "Broadband".

| Column | Type | Notes |
| --- | --- | --- |
| Topic Description | Long text | |
| Organization Unit | Lookup | The office that leads on it |

### Partner Coverage

**It has the same owner as its relationship,** and the same readers.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Partner Relationship, R | Lookup | |
| Partner Topic | Lookup | At least one of these two is filled in |
| Location | Lookup to Core's Location | |
| Coverage Notes | Text | |

## Communications, first round

Two tables. They need Core, and its Review Request from step 4 when another office has to clear something.

### Press Question

**The press officer handling it owns it.** Only the communications office reads it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Press Question Number, R | Text, numbered automatically | |
| Outlet Name, R | Text | As they gave it |
| Outlet Account, P | Lookup to Account | |
| Reporter Person, P | Lookup to Contact | |
| Reporter First Name, P; Reporter Last Name, P | Text | As typed on the form |
| Reporter Email, P | Text | |
| Reporter Phone, P | Text | |
| Received Date Time, R | Date and time | |
| Method Of Contact, R | Core's choice | |
| Question Subject, R | Text | A few words, such as "Bridge closure" |
| Question Text, R | Long text | |
| Press Deadline Date Time, R | Date and time | Lists sort by this |
| Organization Unit | Lookup | The office that knows the answer |
| Answer Found By, P | Lookup to User | |
| Interview Person, P | Lookup to Contact | Who spoke to them |
| Interview Date Time | Date and time | |
| Press Answer Kind | New choice | Written Answer, Interview, Public Document, Sent To Another Office, No Comment, Question Withdrawn |
| Answer Text | Long text | Exactly what went out. It locks when it's sent. |
| The approval | Four columns | Who cleared the answer |
| Answer Sent Date Time | Date and time | |
| Answered By Deadline | Yes or no | Worked out |
| Story URL | Link | |
| Correction Asked Date | Date | When the story got a fact wrong |
| Correction Notes | Long text | The fact, and what the outlet did. Nothing about the reporter. |
| Follows Press Question | Lookup to Press Question | The earlier one, when they come back with more |
| Press Question Status, R | New choice | New, Finding The Answer, Waiting For Clearance, Ready To Send, Closed |

**A question that's really a records request** goes to the records office as Sent To Another Office. A reporter's request has the same legal clock as anyone's.

### Communication Item

**The person making it owns it. The office's team does until someone takes it.**

**Name:** a title, such as "Summer pool hours flyer".

| Column | Type | Notes |
| --- | --- | --- |
| Communication Item Kind, R | New choice | News Release, Social Media Post, Web Page, Video, Photo, Flyer Or Poster, Newsletter, Speech Or Talking Points, Other |
| Item Details, R | Long text | What it should say or show |
| Audience, R | Text | Who it's for |
| Requested By Person, P | Lookup to Contact | |
| Requester Email, P | Text | As typed on the form |
| Organization Unit, R | Lookup | The office that asked |
| Requested Date, R | Date | |
| Needed By Date | Date | What they asked for |
| Request Approved By, P | Lookup to User | The manager who agreed to ask |
| Request Approved Date | Date | |
| Has Funding, R | Yes or no | |
| Budget Amount | Money | |
| Accepted Date | Date | Nobody promises a date before this |
| Due Date | Date | Required to accept it |
| First Due Date | Date | Copied, and locked |
| Due Date Reason | Long text | Required when the date moves |
| Is Urgent, R | Yes or no | |
| Urgent Reason | Text | Required with a yes, such as public safety |
| Languages Needed | Text | |
| Accessibility Checked Date | Date | Required to publish |
| Accessibility Checked By, P | Lookup to User | |
| Document | Lookup to Core's Document | The text, or the file |
| The approval | Four columns | Required to publish |
| Not Before Date Time | Date and time | Hold it until then |
| Published Date Time | Date and time | |
| Public URL | Link | |
| Replaces Communication Item | Lookup to Communication Item | When this one corrects it |
| Decline Reason | Long text | Required when it's declined |
| Communication Item Status, R | New choice | Asked For, Accepted, Being Made, Waiting For Clearance, Cleared, Published, Declined, Canceled |

**An urgent item can skip its place in line.** It can't skip clearance.

## Communications, second round

Three tables.

### Communication Plan

**The person leading it owns it.**

**Name:** a title, such as "New bus routes".

| Column | Type | Notes |
| --- | --- | --- |
| Plan Goal, R | Long text | What people should know or do |
| Plan Audience, R | Long text | |
| Main Message, R | Long text | |
| Organization Unit, R | Lookup | |
| Organization Initiative | Lookup to Core's table | |
| Start Date, R | Date | |
| End Date | Date | |
| The approval | Four columns | |
| Document | Lookup to Core's Document | |
| Result Notes | Long text | |
| Communication Plan Status, R | New choice | Draft, Active, Finished, Canceled |

### Communication Channel

**The agency owns it.**

**Name:** a title, such as "Parks department Facebook page".

| Column | Type | Notes |
| --- | --- | --- |
| Communication Channel Kind, R | New choice | Website, Social Media, Email List, Text Messages, Print, Radio Or Television, Signs, Other |
| Channel URL | Link | |
| Organization Unit, R | Lookup | The office that runs it |
| Responsible User, R, P | Lookup to User | |
| Backup User, P | Lookup to User | So one person leaving doesn't lock everyone out |
| How Posts Are Kept, R | Text | Where old posts are saved, since they can be public records |
| Last Access Check Date | Date | When someone last checked who can post |
| Closed Date | Date | |

**Never put a password here.**

### Communication Posting

**It has the same owner as its item.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Communication Item, R | Lookup | |
| Communication Channel, R | Lookup | |
| Planned Date Time | Date and time | |
| Posting Text | Long text | When it differs from the item's |
| Posted Date Time | Date and time | |
| Posted By, P | Lookup to User | |
| Post URL | Link | |
| Taken Down Date | Date | |
| Take Down Reason | Text | Required with a date |
| Communication Posting Status, R | New choice | Planned, Posted, Taken Down, Canceled |

## Links and columns these add

| Table | Gains |
| --- | --- |
| [Review Request](core-columns.md#review-request), in Core | Press Question and Communication Item, added by Communications |
| Communication Item | Communication Plan, in its second round |
| Dataverse's emails, calls and meetings | They can point to a Partner Relationship |

## Tested against real cases

| What they need | This design |
| --- | --- |
| **[Washington's Department of Commerce, 2018](https://www.commerce.wa.gov/wp-content/uploads/2018/12/COM-12220-12-19-2018.docx):** which contacts it has at each organization | Yes |
| What each program is doing with them | Yes, by office. The meetings themselves stay with that office. |
| Whether a program followed up | Yes, with promises and dates |
| Which parts of the state get missed | By main region at first. Round 2 does it properly. |
| **[A New York agency, 2026](https://rfpplanet.com/sys-6351/stakeholder-relationship-management-soluti):** role, region and link to initiatives | Yes |
| Each partner's influence | No, [on purpose](everyday-apps.md#partners) |
| **[The Bureau of Ocean Energy Management, 2026](https://sam.gov/workspace/contract/opp/946e867e3195415db1bcf9dfe091ae8e/view):** a tool to manage relationships | I can't say. The notice names the product and little else. |
| **[Moreno Valley](https://moval.org/departments/media/flipbooks/2025-CommunicationsPlan/files/basic-html/page17.html):** a manager approves the request first, and safety goes ahead | Yes. Request Approved By was added by this test. |
| **[Las Cruces](https://lascruces.gov/video-production-request-form/):** work with no funding waits | Yes. Has Funding was added by this test. |
| **[The National Institute of Standards and Technology, 2025](https://sam.gov/workspace/contract/opp/746f893f2eff48a09b0e423376a0b313/view):** an up-to-date list of news contacts, and news tracking | No. Companies sell those lists. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| A role belongs to the organization, not the relationship | Two offices would each keep the same list |
| A relationship has a status, and no separate "how active" | One column says both |
| A press question can record a correction | The office needs to show it asked |
| A channel says how its posts are kept | Posts can be public records, and a closed account takes them with it |

## Decisions

Every decision is approved.

1. **Use the five tables for Partner Relationships.** *Approved.*
2. **Let everyone who uses that app read partner roles.** *Approved.* It's what Washington asked for, and staff can already open every contact. It goes a little past the [first exception](everyday-apps.md#decisions), which covered only the relationship and who looks after it.
3. **Keep promises inside the office.** *Approved.* They can show a disagreement, or something not announced yet.
4. **Use the five tables for Communications.** *Approved.*
5. **Require an accessibility check before publishing.** *Approved.* It's one date and one name, and an urgent item needs it too.
6. **Add the 11 new choices.** *Approved.*

## What hasn't been checked

- **Most of it in Dataverse.** Only [who can see a relationship and its emails, meetings and notes](partner-access-test.md) was tried. It works, with one more permission for the Notes box.
- **Whether a press office would use this.** I found no agency asking for software to track press questions. Many buy news tracking and contact lists.
- **Accessibility rules for what a public agency publishes.** I didn't read them for this page. A lawyer or specialist should say what the check has to cover.
- **How long to keep press questions and old posts.** State schedules differ.
- **Advisory committee law,** which is [still on the list](everyday-apps.md#what-hasnt-been-checked) for partners.
- **Forms, views, roles and flows.** Those come with the build.
