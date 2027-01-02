# Columns: Request Tracker

[Backlog](../backlog.md) · [Everyday apps](everyday-apps.md#requests) · [IT Services columns](it-services-columns.md) · [Staff without a license](staff-without-a-license.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** **Waiting for the maintainer's [decisions](#decisions).** Nothing here is built. It reworks today's Request Tracker in two rounds, and can come between any two steps of the build order. That's four tables and 71 columns, with four new choices.

## In short

- **Today's two tables shrink.** Request goes from 57 columns to 41, and Request Type from 22 to 16.
- **The list shows who has each request.** That's its owner, so the app no longer needs Assigned By, Received By, Completed By and Closed By.
- **Dates replace typed hours.** How long a request took is worked out.
- **The person who asked says whether it's done.**
- **Nothing in it marks a request secret.** A secret request belongs in another app.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means the column exists today, sometimes under another name, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

## First round: one request

Two tables, and both exist today. It needs only Core.

### Request Type

**The agency owns it.** One row is one thing an office does for others.

**Name:** a title, such as "Poster or flyer".

| Column | Type | Notes |
| --- | --- | --- |
| Request Type Category, R, M | Choice, changed | Information, Data Or Report, Design Or Printing, Review Or Advice, Help With Work, Idea, Other |
| Type Description, R, M | Long text | What people get, with an example |
| Organization Unit, R, M | Lookup | The office that does it |
| Handling Team, R | Lookup to Team | New requests go here |
| Default Assigned User, P, M | Lookup to User | When one person does them all. A contact today. |
| Default Priority, M | Core's Priority | |
| Requires Approval, R, M | Yes or no | |
| Approver User, P, M | Lookup to User | A contact today |
| Answer Within Days, M | Whole number | Hours today |
| Finish Within Days, R, M | Whole number | Hours today |
| Day Count Type, R | Core's choice | Calendar days or working days |
| Allows Outside Requests, R, M | Yes or no | From people who don't work here |
| Form URL | Link | Where people ask |
| Instructions For Requester, M | Long text | |
| Instructions For Staff, M | Long text | |

### Request

**The person doing the work owns it. The handling team does until someone takes it.**

**Name:** a number. The title is its own column, because people write private things there.

| Column | Type | Notes |
| --- | --- | --- |
| Request Number, R, M | Text, numbered automatically | |
| Request Type, R, M | Lookup | |
| Request Title, R, M | Text | Today's name |
| Request Details, M | Long text | Two boxes today |
| Requested By Person, P, M | Lookup to Contact | |
| Requester First Name, Requester Last Name, P | Text | As typed on the form |
| Requester Email, P, M | Text | |
| Requester Phone, P, M | Text | |
| Requester Organization Unit, M | Lookup | |
| Requester Account, P, M | Lookup to Account | For someone outside |
| Received Date Time, R, M | Date and time | Three dates today |
| Method Of Contact, M | Core's choice | |
| Priority, R, M | Core's Priority | |
| Needed By Date | Date | What they asked for |
| Due Date, R, M | Date | Worked out from the type. Staff can move it. |
| First Due Date, R | Date | Copied, and locked |
| Due Date Reason | Long text | Required when the date moves |
| The approval, M | Four columns | Never the person who asked |
| First Answered Date Time, M | Date and time | |
| Started Date | Date | When someone took it from the team |
| Sent Outside | Yes or no | Another company did some of the work |
| Outside Account | Lookup to Account | Required with a yes |
| Outside Reason | Long text | Required with a yes |
| Outside Cost | Money | |
| Sent On To | Text | The office that has it now |
| Sent On Reference | Text | Its number there |
| Request Outcome, M | New choice, Office Request Outcome | Done, Partly Done, Couldn't Do It, Not Ours, No Longer Needed |
| Result Notes, M | Long text | What they got. Four boxes today. |
| Result Document, M | Lookup to Core's Document | |
| Finished Date, M | Date | |
| Days Taken, M | Whole number | Worked out, from received to finished |
| Requester Answer, R | New choice, Office Request Answer | Not Asked, Waiting, Done, Not Done, No Answer |
| Requester Comment, M | Long text | |
| Satisfaction Rating, M | Whole number | One to five |
| Times Reopened | Whole number | Worked out |
| Request Status, R, M | New choice, Office Request Status | New, Waiting For Approval, Being Worked On, Waiting On Requester, Finished, Sent On, Closed, Canceled |
| Closed Date, M | Date | |

**Messages and notes use Dataverse's own timeline,** and files people send go there too.

**"Not Done" opens it again.** "No Answer" closes it after a week, and reports count those separately, as in [IT Services](it-services-columns.md#it-request).

**Waiting on the requester still counts as time.** Dataverse's history shows how long. I'd add a record for each pause only if an office is judged on its speed.

**A type that needs approval** holds the request at Waiting For Approval, and it goes to the team after a yes.

## Second round: each type's own questions

Two tables.

### Request Question

**The agency owns it.**

**Name:** a title, such as "Finished size".

| Column | Type | Notes |
| --- | --- | --- |
| Request Type, R | Lookup | |
| Question Text, R | Text | |
| Question Help | Text | |
| Request Answer Kind, R | New choice | Words, Number, Date, Yes Or No, One From A List |
| Answer Choices | Long text | One on each line |
| Is Required, R | Yes or no | |
| Sort Order, R | Whole number | |
| Effective Start Date, R; Effective End Date | Date | A changed question is a new row |

### Request Answer

**The request's owner owns it.** A flow makes the rows when the request arrives.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Request, R | Lookup | |
| Request Question, R | Lookup | |
| Question Text, R | Text | Copied, and locked |
| Answer Text | Long text | |
| Answer Number | Decimal | |
| Answer Date | Date | |

**A request can't start with a required answer missing.**

**The form is the weak point.** Each type needs its own form, built by hand, and a flow that matches its boxes to these questions. Questions added here don't show up on the form by themselves. An office with many types should wait for the [staff website](portals.md).

## What goes away

| Today | Where it goes |
| --- | --- |
| Request: Assigned By, Assignment Date, Assigned Organization Unit, Received By, Completed By, Closed By | The owner, the type's office and Dataverse's history |
| Request: Request Date, Submission Date Time, Received Date | Received Date Time |
| Request: Target Response Date, Target Completion Date | Due Date |
| Request: Resolution Date, Completion Date | Finished Date |
| Request: Response, Resolution, Closure Notes, Notes | Result Notes, or the timeline |
| Request: Reviewer, Review Date, Review Notes | Core's Review Request |
| Request: Effort Hours, Response Time, Time to Complete | Days Taken, and Core's Time Entry for an office that tracks hours |
| Request: Is Confidential, Security Classification, Visibility | Nothing. They never limited who could open it. |
| Request: Requires Approval, Is External, Contact Preference, Tags, Attachments Description, Related Document, Related Discussion Item | Nothing |
| Request Type: Color, Icon, Type Code, Parent Request Type, Purpose, Examples, Workflow Notes, Default Reviewer, Requires Contact Information | The description, or nothing |

**Several of today's 14 categories belong to other apps now,** such as Technical Support and Leadership Tasking. The [boundary](it-services.md#decisions) is already approved.

**The sample data and the app's icons, forms and views change with it.** The solution moves from `operations/` to `administrative/`, as [approved](everyday-apps.md#what-counts-as-an-everyday-app).

## Links and columns these add

| Table | Gains |
| --- | --- |
| [Review Request](core-columns.md#review-request), in Core | Request, added by this module |
| [Time Entry](core-columns.md), in Core | Request, added by this module |

## Tested against real cases

| What the office needs | This design |
| --- | --- |
| **[Las Vegas's print shop](https://files.lasvegasnevada.gov/city-audits/Audit-of-Office-of-Communications-Print-Shop-and-Mail-Room-Operations-(CO003-1617-06).pdf):** where a job stands, and which ones wait | Yes, by status and owner |
| Each deadline, and whether it was met | Yes, against the first date and the current one |
| How many days a job took | Yes |
| Which jobs went to an outside printer, and why | Yes. Outside Cost was added by this test. |
| One form, typed once | Yes, once the form's flow works |
| **[Las Cruces's video requests](https://lascruces.gov/video-production-request-form/):** a budget and a start date | In round 2 |
| **An idea from staff** | Yes, as a type. Its questions come in round 2. |
| **A request meant for IT, or HR** | Yes. It's sent on, with the other office's number. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| People who act are users, and the one who asked is a contact | Our [rule for people](people.md), and the design said so |
| Requests go to a team first | Nobody should have to assign each one by hand |
| Waiting On Requester is a status, not a pause record | The app should stay small |

## Decisions

These wait for the maintainer.

1. **Rework Request and Request Type** with these columns. I recommend it.
2. **Remove what's listed under [What goes away](#what-goes-away).** I recommend it.
3. **Build the second round,** two tables. I recommend approving it now, and building it after one office has used the first round.
4. **Cut the categories from 14 to seven,** and add the four new choices. I recommend it.
5. **Keep no mark for a secret request.** I recommend it. The other choice is a team and a role for each office, so offices can't see each other's requests. Worth it if an agency asks.

## What hasn't been checked

- **Nothing was tried in Dataverse.**
- **Moving the solution to another folder.** The name agencies see doesn't change, but the scripts and links in the docs do.
- **Asking without a license.** That has its own [test](staff-without-a-license.md), and it still needs a go-ahead.
- **Whether a print shop would use this** instead of its own software. I read one audit and no request for an app like this.
- **The sample requests.** They need new categories and dates.
- **Forms, views, roles and flows.** Those come with the build.
