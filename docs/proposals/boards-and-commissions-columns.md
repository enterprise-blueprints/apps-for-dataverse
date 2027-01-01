# Columns: Boards and Commissions

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [The approved design](boards-and-commissions.md) · [Notice and Comment columns](notice-rulemaking-zoning-columns.md#notice-and-comment-a-shared-feature) · [Core's columns](core-columns.md) · [Modeling people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** The maintainer approved its [decisions](#decisions) the same day. Nothing here is built. This module replaces Member Organizations, in step 6 of the build order. It has 14 tables and 272 columns, with 31 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** Its 14 remaining tables are all here. Public Speaker and Required Report had already moved to shared tables.
- **Eight tables get new names.** Our naming rule asks for the module's subject first, so Agenda Item becomes Board Agenda Item.
- **The clerk counts nothing by hand.** The quorum and the result come from a row for each member on each vote.
- **A board member's name shows in lookups.** That's an approved exception to our rule.
- **A closed session's record never says what it was about** to someone outside that role.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means it's in Member Organizations today, sometimes under another name, and its values move. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **The approval** means [the usual four columns](property-columns.md#in-short).

Each table starts with who owns it and [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

**What it needs:** Core, Records Management, Process Automation, and Notice and Comment. Public Body is already in [Core's columns](core-columns.md), and so are Formal Decision's new ones.

## First round: boards, seats and members

### Board Meeting Rules

**The agency owns it.** One row is the rules for one kind of board. A new law is a new row, with its own dates.

**Name:** a title, such as "City advisory boards, from 2027".

| Column | Type | Notes |
| --- | --- | --- |
| Description, M | Long text | |
| Quorum Kind, R | New choice | More Than Half Of All Seats, More Than Half Of Filled Seats, Two Thirds Of All Seats, A Set Number |
| Quorum Number | Whole number | For a set number |
| Remote Members Count, R | Yes or no | Toward the quorum |
| Usual Votes Needed, R | New choice | Most Of Those Voting, Most Of Those Present, Most Of All Seats, Two Thirds Of Those Voting, Two Thirds Of All Seats, Everyone Present |
| May Abstain, R | New choice | Yes, Only With A Conflict |
| Needs A Second, R | Yes or no | |
| Everyone's Vote Is Recorded, R | Yes or no | By name |
| Draft Minutes Due Days | Whole number | Until the public can see them |
| Minutes Approved Due Days | Whole number | |
| Minutes Certified Due Days | Whole number | |
| Minutes Posted Due Days | Whole number | After they're approved |
| Vote Posted Due Days | Whole number | |
| Day Count Type, R | Core's Day Count Type | |
| Holiday Calendar | Core's Holiday Calendar | |
| Stays Online Months | Whole number | |
| Closed Session Record, R | New choice | Recording, Certified Agenda, Either One, Minutes Only, Recording And Minutes |
| Closed Record Kept Months | Whole number | |
| Closed Record Review Months | Whole number | How often to ask if it can be released |
| Lawyer Certifies Closing, R | Yes or no | |
| Training Due Days | Whole number | After taking office |
| Training Repeats Months | Whole number | |
| Disclosure Due Days | Whole number | After taking office |
| Notice Wording | Long text | What every notice has to say |
| Legal Authority | Lookup | |
| Effective Start Date, R; Effective End Date | Date | |

A many-to-many link to Notice Rule lists how its meetings have to be announced.

### Board Seat

**The board's clerk owns it.** One row is one seat, for as long as the seat exists.

**Name:** parts. The board and the seat, such as "Planning Commission, Seat 3".

| Column | Type | Notes |
| --- | --- | --- |
| Public Body, R, M | Lookup to Core's Public Body | |
| Seat Number, R | Text | |
| Seat Kind, R | New choice | Member, Alternate, Held By A Job, Student, Advisor |
| Can Vote, R, M | Yes or no | |
| Job That Holds It | Text | Such as "Director of Health" |
| Qualifications | Long text | What the law asks for |
| Lives In | Text | A district or ward |
| Must Live There, R | Yes or no | |
| Chosen By, R | New choice | Mayor Or Governor, Agency Head, Board Or Council, Legislature, Voters, Its Job, An Outside Group |
| Choosing Public Body | Lookup to Core's Public Body | When a board chooses |
| Choosing Group | Text | Such as a bar association |
| Confirming Public Body | Lookup to Core's Public Body | Empty when nobody confirms |
| Term Months | Whole number | |
| Usual Term End | Text | Such as "June 30 of odd years" |
| Most Terms | Whole number | |
| May Stay Past Term, R | Yes or no | Until someone replaces them |
| Board Member | Lookup | Worked out. Who's in it now. |
| Empty Since Date | Date | Worked out |
| Applications Open Date, Applications Close Date | Date | |
| Legal Authority | Lookup | |
| Citation Section | Text | |
| Board Seat Status, R | New choice | Filled, Past Term, Empty, Ended |

### Board Member

**The board's clerk owns it.** All staff can read it. One row is one person's time in one seat.

**Name:** parts. The person's name and the seat, such as "Jordan Lee, Planning Commission, Seat 3".

| Column | Type | Notes |
| --- | --- | --- |
| Board Seat, R | Lookup | |
| Person, R, P, M | Lookup to Contact | |
| Name On The Roster, R, P | Text | As they want it printed |
| Public Email, P, M | Text | A board address, and not a private one |
| Board Application Choice, M | Lookup | Where they applied |
| Appointed Date, M | Date | |
| Appointment Decision | Lookup to Core's Formal Decision | |
| Confirmed Date | Date | |
| Confirmation Decision | Lookup to Core's Formal Decision | |
| Elected Date, M | Date | |
| Sworn In Date | Date | |
| Term Start Date, R, M | Date | |
| Term End Date, M | Date | |
| Finishes Someone's Term, R | Yes or no | It may not count toward the limit |
| Terms Served | Whole number | Worked out |
| Left Date, M | Date | |
| Left Reason | New choice | Term Ended, Resigned, Removed, Moved Away, Lost The Job That Holds It, Died, Seat Ended |
| Left Notes, M | Long text | |
| Meetings Held, Meetings Missed | Whole number | Worked out, for the last 12 months |
| Board Member Status, R, M | New choice | Chosen, Confirmed, Serving, Past Term, Left |

**This name is an exception.** Our rule keeps people's names out of a record's name. Here the clerk picks who made a motion from a list, and "Seat 3" wouldn't help. Who serves on a public board is public, so the name isn't private.

### Board Officer

The board's clerk owns it.

**Name:** parts. The board, the office and the start date.

| Column | Type | Notes |
| --- | --- | --- |
| Board Member, R, M | Lookup | |
| Public Body, R, M | Lookup to Core's Public Body | Copied from the seat |
| Board Office, R, M | New choice | Chair, Vice Chair, Secretary, Treasurer, Other |
| How They Got It | New choice | Elected By The Board, Appointed, By Turn |
| Board Motion | Lookup | The vote that chose them |
| Start Date, R, M; End Date, M | Date | |

### Board Application

**The office that handles appointments owns it.** Only that office can read it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Application Number, R, M | Text, numbered automatically | |
| Received Date, R, M | Date | |
| First Name, R, P; Middle Name, P; Last Name, R, P; Name Suffix, P | Text | As they typed it |
| Email, Phone, P | Text | |
| Address Line 1, Address Line 2, City, Postal Code, P | Text | |
| State Or Province, P | Lookup to Core's State or Province | |
| District | Text | Staff check it |
| District Checked Date | Date | |
| Person, P, M | Lookup to Contact | Empty until staff match them |
| Current Job | Text | |
| Background, M | Long text | |
| Why They Want To Serve, M | Long text | |
| Possible Conflicts | Long text | |
| Serves On Now | Long text | Other boards |
| Resume | Lookup to Core's Document | |
| Agrees It May Be Public, R | Yes or no | The form says when the law makes it public |
| Good Until Date | Date | |
| Board Application Status, R, M | New choice | Received, Under Review, On File, Closed, Withdrawn |

### Board Application Choice

The same office owns it. One row is one board they'd serve on.

**Name:** parts. The application's number and the board.

| Column | Type | Notes |
| --- | --- | --- |
| Board Application, R | Lookup | |
| Public Body, R, M | Lookup to Core's Public Body | |
| Board Seat | Lookup | When they want a certain seat |
| Choice Order, R | Whole number | |
| Meets The Qualifications | New choice in Core, Yes No Not Checked | Yes, No, Not Checked |
| Qualification Notes | Long text | |
| Reviewed By, P, M | Lookup to User | |
| Reviewed Date, M | Date | |
| Review Notes, M | Long text | |
| Interview Date Time, M | Date and time | |
| Interview Notes, M | Long text | |
| Choice Result, R, M | New choice | Waiting, Recommended, Chosen, Not Chosen, Withdrawn |
| Result Reason, M | Long text | |
| Told Date | Date | |

### Board Member Requirement

The board's clerk owns it.

**Name:** parts. The kind and the due date.

| Column | Type | Notes |
| --- | --- | --- |
| Board Member, R | Lookup | |
| Board Requirement Kind, R | New choice | Oath, Open Meetings Training, Ethics Training, Other Training, Disclosure, Background Check, Reading, Other |
| Description | Text | |
| Due Date | Date | Worked out from the rules, when they have the days |
| Done Date | Date | |
| Good Until Date | Date | It makes the next row |
| Reminder Sent Date | Date | |
| Proof | Lookup to Core's Document | Never the disclosure itself |
| Excuse Reason | Long text | |
| Requirement Result, R | New choice | Waiting, Done, Late, Excused |

## Second round: meetings and votes

### Board Meeting

**The board's clerk owns it.** All staff can read it.

**Name:** parts. The board and the date.

| Column | Type | Notes |
| --- | --- | --- |
| Public Body, R | Lookup to Core's Public Body | |
| Board Meeting Rules, R | Lookup | The ones in force that day |
| Board Meeting Kind, R | New choice | Regular, Special, Emergency, Workshop |
| Planned Start Date Time, R | Date and time | |
| Meeting Place | Text | |
| Location | Lookup to Core's Location | |
| Join Link | Link | |
| How To Listen | Long text | Phone numbers and codes for the public |
| Called By | Text | For a special meeting |
| Emergency Reason | Long text | Required for an emergency |
| Items Due Date Time | Date and time | For staff |
| Latest Agenda Post Date Time | Date and time | Worked out from the notice rules |
| Agenda Posted Date Time | Date and time | Worked out from Public Release |
| Posted In Time | Yes or no | Worked out. Nobody can change it. |
| Agenda Approved By, P | Lookup to User | |
| Agenda Approved Date | Date | |
| Federal Officer, P | Lookup to User | An advisory committee can't meet without one |
| Led By, P | Lookup to Board Member | |
| Started Date Time, Ended Date Time | Date and time | |
| Seats That Count | Whole number | Copied at the start |
| Quorum Needed | Whole number | Worked out |
| Had A Quorum | Yes or no | Worked out at the start |
| Staff And Guests | Long text | Who else was there |
| Continued To | Lookup to Board Meeting | |
| Cancel Reason | Long text | |
| Recording Link | Link | |
| Minutes Document | Lookup to Core's Document | |
| Draft Minutes Due Date | Date | Worked out |
| Draft Minutes Posted Date | Date | Worked out from Public Release |
| Minutes Approved Due Date | Date | Worked out |
| Minutes Approved Motion | Lookup to Board Motion | It's from a later meeting |
| Minutes Approved Date | Date | |
| Minutes Certified By, P | Text | The chair |
| Minutes Certified Date | Date | |
| Minutes Posted Date | Date | Worked out from Public Release |
| Board Meeting Status, R | New choice | Planned, Agenda Posted, In Session, Ended, Minutes Done, Canceled, No Quorum |

### Board Agenda Item

**The person bringing it owns it until the agenda is posted.** Then the clerk does.

**Name:** parts. The item's number and its title.

| Column | Type | Notes |
| --- | --- | --- |
| Board Meeting, R | Lookup | |
| Item Number, R | Text | Such as "5.b" |
| Sort Order, R | Whole number | |
| Agenda Section, R | New choice | Opening, Public Comment, Consent, Public Hearing, Old Business, New Business, Reports, Closed Session, Closing |
| Item Title, R, M | Text | What the public reads |
| Description, M | Long text | |
| Formal Decision | Lookup to Core's Formal Decision | The matter. It can be on many agendas. |
| Brought By Organization Unit | Lookup | |
| Brought By, P, M | Lookup to User | |
| Staff Recommendation | Long text | Copied from the matter |
| Suggested Motion | Long text | The minutes start from it |
| Budget Effect, M | Money | |
| Staff Report | Lookup to Core's Document | |
| Raises A Tax Or Fee, R | Yes or no | Some states keep it off consent |
| Taken Off Consent, R | Yes or no | |
| Late Item Reason | Long text | When it's added after posting |
| The approval | Four columns | |
| Board Closed Session | Lookup | |
| Reason To Close | Text | The law's own words, for this item |
| Closing Authority | Lookup to Core's Legal Authority | |
| Closing Citation | Text | |
| Started Date Time | Date and time | To find it in the recording |
| Discussion Summary | Long text | |
| Deciding Motion | Lookup to Board Motion | One motion can decide the whole consent list |
| Board Item Result | New choice | Passed, Failed, Put Off, Sent To A Committee, Talked About, Taken Off, Not Reached |
| Sent To Public Body | Lookup to Core's Public Body | |

**The result goes back to the matter.** When a motion decides an item, a flow writes the result and the date to the Formal Decision. The module that asked reads it there.

### Board Attendance

The board's clerk owns it. A flow makes one row for each member when the agenda is posted.

**Name:** parts. The member's seat and the meeting's date.

| Column | Type | Notes |
| --- | --- | --- |
| Board Meeting, R | Lookup | |
| Board Member, R | Lookup | |
| How They Attended, R | New choice | Not Marked, In The Room, Remote, Excused, Absent |
| Arrived Date Time, Left Date Time | Date and time | |
| Attendance Notes | Text | Such as leaving twice |
| Stands In For | Lookup to Board Member | For an alternate |

### Board Motion

The board's clerk owns it. One row is one motion and its result.

**Name:** parts. The meeting's date and the motion's number.

| Column | Type | Notes |
| --- | --- | --- |
| Board Meeting, R | Lookup | |
| Board Agenda Item | Lookup | |
| Motion Number, R, M | Whole number | |
| Motion Words, R, M | Long text | |
| Board Motion Kind, R, M | New choice | Act On The Item, Change The Motion, Put It Off, Send To A Committee, Close The Session, Approve Minutes, Choose An Officer, Look At It Again, Other |
| Changes Motion | Lookup to Board Motion | |
| Moved By, P, M | Lookup to Board Member | |
| Seconded By, P, M | Lookup to Board Member | |
| Voting Way, R, M | New choice | Roll Call, Voices, Hands, On Screen, Everyone Agreed |
| Votes Needed, R, M | The choice Usual Votes Needed | Copied from the rules, and the clerk can change it |
| Votes Needed Number | Whole number | Worked out |
| Yes Votes, No Votes, Abstained, Stepped Aside, Absent, M | Whole number | Worked out from the votes |
| Had A Quorum, M | Yes or no | Worked out at this vote |
| Motion Result, M | New choice | Passed, Failed, Tied, Withdrawn, No Second, No Quorum |
| Result Words | Text | Worked out, such as "passed 5 to 1, one stepped aside" |
| Vote Date Time, M | Date and time | |
| Confirmed By, P, M | Lookup to User | |
| Confirmed Date Time, M | Date and time | It locks the motion and its votes |

### Board Vote

The board's clerk owns it. One row is one member on one motion, even when they were absent.

**Name:** parts. The motion's number and the member's seat.

| Column | Type | Notes |
| --- | --- | --- |
| Board Motion, R, M | Lookup | |
| Board Member, R, M | Lookup | |
| Member's Vote, R, M | New choice | Not Marked, Yes, No, Abstained, Stepped Aside, Absent |
| Reason, M | Long text | For abstaining |
| Conflict Declaration | Lookup to Core's Conflict Declaration | For stepping aside |

**The clerk can mark everyone "Yes" at once,** and then change the exceptions. Only members marked present are filled in.

### Board Closed Session

**A small team for closed sessions owns it.** The clerk isn't on it unless the board says so.

**Name:** parts. The meeting's date and "Closed session 1". It never says why.

| Column | Type | Notes |
| --- | --- | --- |
| Board Meeting, R | Lookup | |
| Session Number, R | Whole number | |
| Closing Motion | Lookup to Board Motion | |
| Started Date Time | Date and time | |
| Announced End Date Time | Date and time | |
| Extended To Date Time | Date and time | |
| Ended Date Time | Date and time | |
| Who Was There, P | Long text | |
| Lawyer Certified Date | Date | |
| Certification | Lookup to Core's Document | |
| Closed Session Record | The choice above | What was made |
| Recording Or Record | Lookup to Core's Document | |
| Minutes Document | Lookup to Core's Document | |
| Keep Until Date | Date | Worked out |
| Destroy Motion | Lookup to Board Motion | In Illinois, the board has to agree |
| Last Reviewed Date | Date | |
| Next Review Date | Date | Worked out |
| Still Private | New choice | All Of It, Part Of It, None Of It |
| Released Date | Date | |

## Third round

### Board Measure

**The clerk owns it.** One row is one ordinance, resolution or order.

**Name:** parts. Its kind, number and title, such as "Ordinance 2027-14, Short-term rentals".

| Column | Type | Notes |
| --- | --- | --- |
| Public Body, R, M | Lookup to Core's Public Body | |
| Board Measure Kind, R, M | New choice | Ordinance, Resolution, Order |
| Introduced Number | Text | Given when it's brought in |
| Measure Number, M | Text | Given when it passes. No two can match. |
| Measure Title, R, M | Text | |
| Formal Decision, M | Lookup to Core's Formal Decision | |
| Proposed By, P, M | Lookup to Board Member | |
| Introduced Date | Date | |
| First Reading Date, Second Reading Date | Date | |
| Board Motion, M | Lookup | The vote that passed it |
| Adopted Date, M | Date | |
| Sent To Sign Date | Date | |
| Signer Answer | New choice | Signed, Vetoed, Left Unsigned, Not Needed |
| Signer Answer Date | Date | |
| Override Motion | Lookup to Board Motion | |
| Clerk Signed By, P | Lookup to User | |
| Clerk Signed Date | Date | |
| Document, M | Lookup to Core's Document | |
| Effective Date, M; Expiration Date, M | Date | |
| Changes Measure | Lookup to Board Measure | |
| How It Changes | New choice | Changes It, Replaces It, Repeals It |
| Where It's Codified | Text | |
| Legal Authority, M | Lookup to Core's Legal Authority | Made when it's in force |
| Board Measure Status, R, M | New choice | Draft, Introduced, Passed, In Force, Failed, Vetoed, Repealed |

## What goes away

| Today | What happens |
| --- | --- |
| Organization | It moves to Core as Public Body, without its typed counts and officers |
| Organization Type | Board Meeting Rules |
| Organization Term, and Member Fee | They go, as approved |
| Member Type and Role | The seat, and Board Office |
| Vote | Board Motion, as approved |
| A sponsor and an endorsement on an application | They go. They suit a club. |
| An emergency contact on a member | It goes. The contact can have it. |
| Secret ballots and proxies | No column offers them |
| "Whereas" and "Resolved" clauses | The document has them |
| The 22 choices it has now | New ones replace them. The list for a term's status is Core's, so it stays. |
| Process Automation's two empty meeting tables, and Core's Discussion Item | They go, as approved |

## Links and columns these add

| Table | Gains |
| --- | --- |
| Public Body, in Core | Board Meeting Rules, Clerk, Board Lawyer, Quorum Number, Meetings Needed Each Year, Usual Schedule, Renew By Date, Seats, Empty Seats, Last Meeting Date |
| Formal Decision, in Core | Waiting At Public Body, Next Meeting Date |
| Conflict Declaration, in Core | Board Agenda Item |
| Public Release, in Records Management | Board Meeting, Board Measure, Board Paper Kind |
| Public Notice | Board Meeting, Board Agenda Item |
| Public Comment | Board Agenda Item |
| Notice Rule | Fewest Hours Before |
| Notice Delivery | Latest Date Time, Delivered Date Time |

That's 22 columns. **Board Paper Kind** is a new choice: Agenda, Packet, Draft Minutes, Minutes, Recording, Vote, Membership List. Seats, Empty Seats, Last Meeting Date and Next Meeting Date are worked out.

**The last three columns change a page you approved today.** Washington counts in hours, and our notice rules only count days. Notice and Comment would hold them itself.

**Waiting At Public Body makes the pending list.** When a board sends a matter to a committee, a flow changes it. Each committee can then see what it hasn't dealt with.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Arizona's minutes](https://www.azleg.gov/ars/38/00431-01.htm)** name who made each motion, how each member voted, and who spoke | Yes |
| Open to the public in three working days, and posted two working days after approval | Yes, as data |
| No tax or fee increase on the consent list | Yes. Added by this test. |
| Members read the open meetings materials before taking office | Yes. Reading is a kind of requirement. |
| **[Illinois](https://illinoisattorneygeneral.gov/Page-Attachments/FOIAOMA-Training-Registration/5ILCS120s206.pdf)** approves minutes within 30 days or at the second regular meeting after, whichever is later | Partly. The due date is 30 days, and the clerk checks the other. |
| Records whether each member was there in person or remote | Yes |
| Reviews closed minutes every six months, and says the result in public | Mostly. It keeps the last review, and not each one. |
| Keeps a closed recording 18 months, and destroys it only if the board agrees | Yes. The motion was added by this test. |
| **[Washington](https://app.leg.wa.gov/RCW/default.aspx?cite=42.30&full=true)** posts a regular agenda 24 hours ahead | Yes. Hours were added by this test. |
| Announces when a closed session will end, and any extension | Yes. Added by this test. |
| Training within 90 days, and every four years | Yes |
| **[Texas](https://www.texasattorneygeneral.gov/openmeetings_hb.pdf)** keeps a certified agenda or a recording of a closed session for two years | Yes |
| **[Florida](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0286/0286.html)** makes a member vote unless there's a conflict | Yes. The app warns when someone abstains without one. |
| A notice says that an appeal needs a record of the meeting | Yes. Notice Wording was added by this test. |
| **[A federal board](https://www.law.cornell.edu/uscode/text/5/552b)** posts each member's vote to close within a day, and its lawyer certifies why | Yes |
| **[An advisory committee](https://www.law.cornell.edu/uscode/text/5/1009)** meets only with a federal officer there, who approves the agenda | Yes. Added by this test. |
| [Certified minutes](https://www.law.cornell.edu/cfr/text/41/102-3.165) in 90 days, with everyone who was there | Yes |
| [A charter](https://www.law.cornell.edu/uscode/text/5/1013) renewed every two years, and no meetings without it | Partly. Renew By Date warns. Nothing blocks the meeting. |
| [A yearly report](https://www.law.cornell.edu/cfr/text/41/102-3.175) on closed meetings | Yes, with Core's Required Report |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Illinois](https://auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Performance-Audits/2024_Releases/24-Boards-Commissions-Mgmt-Audit-Vol-I-Digest.pdf): empty seats, and how long they've been empty | Yes |
| Members past their term | Yes |
| Boards that didn't meet as often as they had to | Yes |
| Every board's law is different, so staff study each one | Yes. Each seat keeps its own. |
| What members were paid | No. That's payroll's. |
| [Louisiana](https://lla.la.gov/publicreports.nsf/0/7fe2e9ccf28218c386258d1600677fa4/$file/summary00008cf2.pdf): active boards with no notices or minutes | Yes |
| [Arizona's chiropractic board](https://www.azauditor.gov/sites/default/files/2024-12/24-115_Report_0.pdf): closed without saying which reason went with which item | Yes. The reason is on the item. |
| A recording changed before it was posted | Partly. A new edition has to say what's missing, but nobody can stop a changed file. |
| Conflict forms missing for three of five members | Yes |
| [Ogden](https://www.ogdencity.gov/DocumentCenter/View/36987/Boards-and-Commissions-Software-Platform-RFP_FINAL-02-11-2026): applications, seats, terms, limits and reminders | Yes |
| [Healdsburg](https://healdsburg.gov/DocumentCenter/View/18349/RFP-12-024_Agenda-Management-Software?bidId=): a different application form for each board | No. There's one form, and Possible Conflicts and Background are open questions. |
| Board members vote on screen | No, as approved |
| [Worcester](https://www.worcesterma.gov/sites/default/files/bids/7676-W2-RFP-Software-Agenda-Management-City-Clerk.pdf): members by race, gender, veteran status and disability | No, as approved. It needs a separate, voluntary survey. |
| One number that follows a matter | Yes, the Formal Decision's |
| [Rochester](https://cityofrochester.gov/sites/default/files/2024-11/Legislation%20and%20Agenda%20Management%20RFP.pdf): an introduced number, then an ordinance number | Yes. The first was added by this test. |
| Items added late | Yes. Added by this test. |
| Questions from a committee, answered before the meeting | Partly. Core's Review Request could hold them. |
| A link from an item to its place in the video | Partly. It has the time, and no link. |
| [Capitola](https://cityofcapitola.gov/DocumentCenter/View/3161/RFP---Agenda-Management-System-7-20-26?bidId=) and [Santa Fe County](https://www.santafecountynm.gov/documents/solicitations/2026-0391-CMO_RFP_Agenda_and_Meeting_Software.pdf): one packet from many files | No. Nobody has tried that here. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Every table starts with "Board" | Our naming rule |
| The reason to close is on the agenda item | Arizona's auditors couldn't tell which reason went with which item |
| One motion can decide many items | A consent list passes with one vote |
| Board Member shows a person's name | Clerks pick members from a list |
| Notice rules can count hours | Washington does |

## Library changes

Boards isn't in the library yet. Its outline gains four things:

| Part | Add |
| --- | --- |
| Seats | What each seat's own law asks for |
| Meetings | The consent list, and what can't be on it |
| Meetings | A reason for each closed item, and a review of when it can be released |
| Follow through | Where each matter is waiting |

## Decisions

Every decision is approved.

1. **Build the first round,** seven tables, with these columns. *Approved.*
2. **Build the second round,** six tables. *Approved.*
3. **Build Board Measure** in the third round. *Approved.*
4. **Start every table's name with "Board".** *Approved.*
5. **Show a board member's name** in the record's name. *Approved.* It's the second exception, after Authorized Driver.
6. **Keep applicants out of contacts** until staff match them, usually when they're chosen. *Approved.*
7. **Lock a motion and its votes** once the clerk confirms the result. *Approved.* A mistake needs a new motion or an administrator.
8. **Keep closed sessions to a small team of their own.** *Approved.*
9. **Add hours to Notice and Comment,** with three columns. *Approved.* This changes a page approved today.
10. **Add the other 19 columns to shared tables.** *Approved.*
11. **Add the 31 new choices,** and drop the 22 that Member Organizations has now. *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.** Twelve tables here have names made from other columns.
- **Speed at a live meeting.** A board of nine makes nine rows for each vote. The clerk needs to record that in seconds, and I didn't test it.
- **Locking the votes.** A server rule can lock the motion. Locking its vote rows means each one has to check its motion, and I didn't test that.
- **Limits on political party.** Some boards can't have too many members from one party. I didn't design for that, because it's private information.
- **California, and each state's rules for remote members.** The design page already lists both.
- **When a closed item's title gives too much away.** The posted agenda is public, so the clerk has to word it with care.
- **Agencies that already use Member Organizations.** I know of none, and the values that move haven't been tried.
- **Forms, views, roles and flows.** Those come with the build.
