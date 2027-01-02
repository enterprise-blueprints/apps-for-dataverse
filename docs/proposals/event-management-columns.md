# Columns: Event Management

[Backlog](../backlog.md) · [Everyday apps](everyday-apps.md#events) · [Place Booking's columns](place-booking-columns.md) · [Fees and Debts columns](fees-and-debts-columns.md) · [Core's columns](core-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** The maintainer approved the [changes](everyday-apps.md#the-changes) the same day. **The columns on this page are waiting for the [decisions](#decisions) below.** Nothing here is built. It reworks today's Event Management, and needs Fees and Debts and Core's Review Request first. That's nine tables and 153 columns, with one new choice.

## In short

- **An event shows what it cost,** planned and actual, and warns the organizer before a limit.
- **Fees and sponsors' money come off the total,** and staff time and security don't count. That's how the federal rule works.
- **Two people can't get the last place.** It uses the same numbered spots as [Recreation](recreation-columns.md#class-enrollment).
- **Food and access needs are hidden,** and a flow deletes them soon after the event.
- **Each person, session and sponsor has one status.** Today, several have two that can disagree.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means the column exists today, sometimes under another name, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **Hidden** means column security, and only the event's organizers can see it.

## The event

Three tables. Event Cost is new.

### Event Type

**The agency owns it,** and everyone reads it.

**Name:** a title, such as "Conference with travel" or "Town hall".

| Column | Type | Notes |
| --- | --- | --- |
| Type Description, M | Long text | |
| Default Duration Hours, M | Decimal | |
| Requires Approval, R, M | Yes or no | |
| Warn At Amount | Money | The organizer hears about it at this cost |
| Approval Above Amount | Money | It needs an approval above this, whatever Requires Approval says |
| Report Above Amount | Money | It goes in the yearly public report |
| Notice Above Amount | Money | Someone has to be told, such as the inspector general |
| Notice Within Days | Whole number | Counted from the last day of the event |
| Delete Needs After Days, R | Whole number | When food and access needs go |

**The limits are data,** because they differ by agency and can change. A town hall leaves them empty.

### Event

**The organizer owns it, or the office's team.**

**Name:** a title, such as "2027 Housing Fair".

| Column | Type | Notes |
| --- | --- | --- |
| Event Number, R, M | Text, numbered automatically | Event Code today |
| Event Type, R, M | Lookup | |
| Event Purpose, R | Long text | How it helps the agency do its job |
| Event Description, M | Long text | What the public reads |
| Event Results | Long text | What it did for the agency. The yearly report needs it. |
| Organization Unit, R, M | Lookup | The office that runs it |
| Host Account, P, M | Lookup to Account | Another organization running it with us |
| Start Date Time, R, M; End Date Time, R, M | Date and time | |
| Time Zone, M | Whole number, shown as a time zone | Text today |
| Event Format, R, M | Core's Participation Mode | Replaces Is Virtual and Is Hybrid |
| Location, M | Lookup to Core's Location | |
| Place Description | Text | When the place isn't in the list |
| Virtual Meeting URL, M | Link | |
| Website URL, M | Link | |
| Is Public, R, M | Yes or no | It's on the public calendar |
| Requires Registration, R, M | Yes or no | |
| Registration Open Date, M | Date | |
| Registration Close Date, M | Date | |
| Maximum People, M | Whole number | Empty means no limit |
| Expected People, M | Whole number | |
| Actual People, M | Whole number | Counted at the door when there's no sign-up. Nobody's name is needed. |
| Price Item | Lookup to Fee Schedule Item | What it costs to come. Replaces Registration Fee. |
| People Agency Paid For | Whole number | Travel or anything else. The yearly report needs it. |
| Planned Cost | Money | Worked out from the costs that count |
| Actual Cost | Money | Worked out from the costs that count |
| Money Taken In | Money | Fees and sponsors' money the agency received |
| Net Cost | Money | Worked out: the actual cost, less the money taken in |
| The approval, M | Four columns | Never the organizer. Decision Status today. |
| Approval Document | Lookup to Core's Document | When a rule asks for it in writing |
| Event Status, R, M | Choice, changed | Draft, Waiting For Approval, Planning, Registration Open, Registration Closed, In Progress, Completed, Canceled |
| Canceled Date | Date | |
| Cancel Reason | Text | Nothing about a person |

**An event that hasn't been approved is the request,** so Event Request goes.

**The report and the notice are Core's [Required Report](core-columns.md#required-report).** A flow makes one when the net cost passes a limit, with its due date.

### Event Cost

*New.* **It has the same owner as the event.**

**Name:** a title, such as "Ballroom for two days".

| Column | Type | Notes |
| --- | --- | --- |
| Event, R | Lookup | |
| Event Cost Kind, R | New choice | Place, Food, Travel, Speakers, Equipment, Materials, Planning Help, Security, Staff Time, Other |
| Planned Amount | Money | At least one of these two is filled in |
| Actual Amount | Money | |
| Counts Toward Limits, R | Yes or no | Starts as no for Security and Staff Time, and yes for the rest |
| Cost Date | Date | |
| Vendor Account, P | Lookup to Account | |
| Funding Source | Lookup to Core's Funding Source | |
| Reference Number | Text | The order or voucher in the finance system |
| Supporting Document | Lookup to Core's Document | |

**One row holds both amounts,** so the difference shows without matching two rows. An office that wants only a total adds one row for each kind.

**Travel is one row with a total.** The trips stay in [Time and Travel](time-and-travel-columns.md), which this module can't depend on.

## The people

Two tables.

### Event Participant

**It has the same owner as the event.**

**Name:** a number. Lists show who it is.

| Column | Type | Notes |
| --- | --- | --- |
| Participant Number, R | Text, numbered automatically | |
| Event, R, M | Lookup | |
| Participant Person, P, M | Lookup to Contact | |
| First Name, P | Text | As typed |
| Last Name, P | Text | |
| Email, P | Text | |
| Organization Name, P | Text | |
| Participant Account, P, M | Lookup to Account | |
| Event Participant Type, R, M | Choice | |
| Guest Of Participant | Lookup to Event Participant | A guest gets a row, and so a spot |
| Invited Date, M | Date | |
| Replied Date, M | Date | Confirmation Date today |
| Registered Date Time, M | Date and time | Worked out. It sets who's next. |
| Registration Method, M | Core's Method of Contact | |
| Spot Number | Whole number | Worked out. Blank while waiting, or when there's no limit. |
| Event Participation Status, R, M | Choice, changed | Invited, Registered, Waiting, Declined, Canceled, Attended, No Show |
| Agency Paid | Yes or no | Adds to People Agency Paid For |
| Access Needs, M | Long text | Hidden. What to set up, never why. |
| Food Needs, M | Text | Hidden |
| Emergency Contact Name, P, M | Text | Hidden |
| Emergency Contact Phone, P, M | Text | Hidden |
| Needs Deleted Date | Date | Worked out |
| Checked In Date Time, M | Date and time | |
| Checked Out Date Time, M | Date and time | |
| Badge Printed, M | Yes or no | |
| Certificate Issued, M | Yes or no | |

**Two unique keys protect it.** The event and the spot number, so two people can't share a place. The event and the person, so nobody signs up twice once staff have matched them to a contact.

**The four hidden columns go together.** A flow empties them when the type's days are up, and writes the date.

**A guest list is a view of this table:** who's invited, who replied, and who's bringing someone. Seating charts [stay out](what-agencies-are-buying.md#decisions).

### Event Sponsor

**The organizer owns it, or the office's team.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Sponsorship Number, R | Text, numbered automatically | |
| Event, R, M | Lookup | |
| Sponsor Account, R, P, M | Lookup to Account | |
| Sponsor Contact Person, P, M | Lookup to Contact | |
| Event Sponsorship Type, R, M | Choice | |
| Event Sponsorship Level, M | Choice | |
| Has Business With Us, R | Yes or no | It wants a contract, a permit, a license or a grant |
| Business With Us Notes | Long text | Required with a yes |
| Promised Amount, M | Money | |
| In Kind Value, M | Money | |
| Total Value, M | Money | Worked out |
| Promised Date, M | Date | |
| Received Amount | Money | |
| Received Date, M | Date | |
| What They Get, M | Long text | Two boxes today |
| Agreement, M | Lookup to Core's Agreement | |
| Logo URL, M | Link | |
| Website URL, M | Link | |
| Event Sponsor Status, R, M | Choice, changed | Possible, With The Ethics Office, Agreed, Received, Turned Down, Withdrawn |

**It can't be Agreed until the ethics office answers** its [Review Request](core-columns.md#review-request). The answer stays there, so nobody copies it.

## The program

Four tables, and all exist today.

### Event Track

**It has the same owner as the event.**

**Name:** a title, such as "Housing policy".

| Column | Type | Notes |
| --- | --- | --- |
| Event, R, M | Lookup | |
| Track Description, M | Long text | |
| Track Lead Person, P, M | Lookup to Contact | |
| Color Code, M | Text | |
| Sort Order | Whole number | |

### Event Session

**It has the same owner as the event.**

**Name:** a title, such as "Opening talk".

| Column | Type | Notes |
| --- | --- | --- |
| Event, R, M | Lookup | |
| Event Track, M | Lookup | |
| Session Code, M | Text | What the program prints, such as "B2" |
| Event Session Type, R, M | Choice | |
| Session Description, M | Long text | |
| Session Lead Person, P, M | Lookup to Contact | |
| Start Date Time, R, M; End Date Time, R, M | Date and time | |
| Session Format, M | Core's Participation Mode | Is Virtual today |
| Location, M | Lookup to Core's Location | The room, when it's in the list |
| Place Description, M | Text | Room today |
| Virtual Meeting URL, M | Link | |
| Requires Sign Up, R, M | Yes or no | |
| Maximum People, M | Whole number | |
| Actual People, M | Whole number | |
| Materials URL, M | Link | |
| Recording URL, M | Link | |
| Event Session Status, R, M | Choice, changed | Draft, Scheduled, In Progress, Completed, Canceled |

### Event Session Participant

**It has the same owner as the event.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Session Participant Number, R | Text, numbered automatically | |
| Event Session, R, M | Lookup | |
| Event Participant, R, M | Lookup | |
| Event Session Role, R, M | Choice | |
| Speaking Order, M | Whole number | |
| Registered Date Time | Date and time | Worked out |
| Spot Number | Whole number | Worked out |
| Event Participation Status, R, M | The same choice | |
| Checked In Date Time, M | Date and time | |

**It has the same two keys,** on the session instead of the event.

### Event Entry

An offer to speak, or to run a booth. **The person deciding on it owns it.**

**Name:** a title, such as "Five years of open data".

| Column | Type | Notes |
| --- | --- | --- |
| Entry Number, R, M | Text, numbered automatically | |
| Event, R, M | Lookup | |
| Event Track, M | Lookup | |
| Event Entry Type, R, M | Choice | |
| Entry Description, R, M | Long text | Two boxes today |
| Submitted By Person, P, M | Lookup to Contact | |
| Submitter First Name, P | Text | As typed |
| Submitter Last Name, P | Text | |
| Submitter Email, P | Text | |
| Submitted By Account, P, M | Lookup to Account | |
| Submitted Date Time, R, M | Date and time | |
| Equipment Needs, M | Long text | |
| Space Needs, M | Long text | |
| Supporting Document, M | Lookup to Core's Document | |
| Presentation URL, M | Link | |
| Decision Status, R, M | Core's Item Decision Status | |
| Decided By, P, M | Lookup to User | |
| Decision Date, M | Date | |
| Decision Reason, M | Long text | |
| Event Session, M | Lookup | Where it ended up |
| Booth Number, M | Text | |

## How it works

1. **A flow adds up the costs** each time one changes, and warns the organizer at the type's warning amount.
2. **Registration can't open** until an event that needs an approval has one.
3. **Spots are given out by a flow,** in the order people signed up. [The test](place-booking-test.md#doing-it-with-a-flow) says which kind of flow keeps that order.
4. **When someone cancels,** their number clears and goes to the next person waiting.
5. **Money for coming is a Fee,** on the participant. Nothing here says whether it's paid.
6. **A room of our own gets a [Place Booking](place-booking-columns.md)** for each session, or one for the whole event, with more for setting up and taking down.

## What goes away

| Today | Where it goes |
| --- | --- |
| Event Request | Nothing. An event in Draft is the request. |
| Event: Is Virtual, Is Hybrid | Event Format |
| Event: Registration Fee | Price Item |
| Event: Visibility, Tags | Nothing. Visibility never limited who could open it. |
| Event Participant: Payment Status, Registration Fee Paid | Fee, in Fees and Debts |
| Event Participant: Attended, Stage | Event Participation Status |
| Event Session: Duration, Expected Attendees, Parent Event Session | The start and end times. The track groups sessions. |
| Event Session Participant: Attended, Person, Stage | The status, and the event participant |
| Event Sponsor: Commitment Status, Stage, Recognition Requirements | Event Sponsor Status, and What They Get |
| Event Track: Track Code, Parent Event Track | Nothing |
| Event Entry: Title, Stage, Submission Type, Reviewer, Review Date, Description | The name, the decision, and Entry Description |
| The choices Event Stage, Event Request Stage, Event Entry Stage and Event Participation Stage | Nothing uses them any more |

## Links and columns these add

| Table | Gains |
| --- | --- |
| [Place Booking](place-booking-columns.md), in Core | Event Session, which is approved, and **Event** |
| [Review Request](core-columns.md#review-request), in Core | Event Sponsor |
| [Required Report](core-columns.md#required-report), in Core | Event |
| [Fee](fees-and-debts-columns.md#fee), in Fees and Debts | Event Participant, and Event Entry for a booth |

Event Management adds all six, so the layers below don't depend on it.

**Place Booking needs the event too.** A small event has no sessions, and setting up belongs to the whole event.

## Tested against real cases

| What they need | This design |
| --- | --- |
| **[The federal memo on conferences](https://trumpwhitehouse.archives.gov/sites/whitehouse.gov/files/omb/memoranda/2012/m-12-12_0.pdf):** each one over $100,000, with its cost, place, date, how it helped and how many people the agency paid for | Yes. Event Results was added by this test. |
| Costs less any fees and other money the agency took in | Yes. Money Taken In and Net Cost were added by this test. |
| Staff time and the security of officials left out | Yes. Counts Toward Limits was added by this test. |
| Approval of any conference over $100,000, and a written reason over $500,000 | Yes, for one amount. An agency with two has to rely on the warning for the other. |
| Conferences someone else runs, when our costs pass the limit | Yes. It's an event with a Host Account. |
| **[The Army's protocol office](https://sam.gov/workspace/contract/opp/0fe75fb19b934c179ef584b15dbd7576/view):** invitations, guest lists and programs | Yes, for the lists. Something else has to design and send the invitation. |
| Seating charts | No. We left them out. |
| **[New York City's preparedness talks](https://a856-cityrecord.nyc.gov/RequestDetail/20250709027):** controls against overbooking | Yes, with the numbered spots |
| **Montana:** one system for every agency | Partly. Each office sees its own events, and a public calendar can show them all. I haven't read its request in full. |

## Where this differs from the approved changes

| Change | Why |
| --- | --- |
| A cost has a planned and an actual amount on one row | The approved wording said one or the other |
| Numbered spots on two tables | Overbooking is the one control a buyer asked for |
| Place Booking points to the event as well as the session | Small events have no sessions |
| The limits are on Event Type | They need a home, and this avoids another table |

## Decisions

These wait for the maintainer.

1. **Use these columns.** I recommend it.
2. **Add Event Cost with both amounts on one row.** I recommend it.
3. **Put the limits on Event Type.** I recommend it. The cost is that an agency with ten types fills them in ten times.
4. **Give out numbered spots** for events and for sessions with a limit. I recommend it.
5. **Hide food needs, access needs and emergency contacts, and delete all four after the event.** I recommend it, and 14 days as the starting number.
6. **Link Place Booking to the event too.** I recommend it.
7. **Change four choices, add one and remove four.** I recommend it. The new one is Event Cost Kind.

## What hasn't been checked

- **Whether the conference rules still apply.** I read the 2012 memo for this page. A [2016 change](https://www.slideshare.net/slideshow/m1708/69821040) eased it, and I didn't look for anything newer.
- **Whether an agency may take a sponsor's money.** Some need a law that allows it. A lawyer should say, and the agreement can cite it.
- **Whether two approval amounts are common.** One agency with both could need a second column.
- **The flow that gives out spots.** See [what that test left out](place-booking-test.md#what-hasnt-been-checked).
- **The sample data.** Today's records need new values for the changed choices.
- **Forms, views, roles and flows.** Those come with the build.
