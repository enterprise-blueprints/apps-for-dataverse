# Columns: Recreation programs and reservations

[Backlog](../backlog.md) · [Recreation design](recreation.md) · [Place Booking's columns](place-booking-columns.md) · [Place Booking's test](place-booking-test.md) · [Fees and Debts columns](fees-and-debts-columns.md) · [Portals](portals.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** The maintainer approved the [design](recreation.md#decisions) the same day, **and then every [decision](#decisions) on this page.** Nothing here is built. It's step 22, in `public-services/`, and it waits for the [portal](portals.md). That's 17 tables, 283 columns and 15 new choices, in three rounds.

## In short

- **Dataverse itself stops two people from getting the same place in a class.** Each place has a number, and [a test](place-booking-test.md) with 20 people and five places gave out exactly five.
- **Getting ahead of the list leaves a mark.** The sign-up that jumped says why, and who allowed it.
- **Staff pick a kind of customer, never a price.**
- **No child's name shows in a title.** Every record about a family is a number.
- **Health facts are in two tables** that the class's staff can open only while the class runs.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it. **Limited** means only the staff running that class, and one or two people in the office, can open the row.

## First round: classes

Nine tables. They need Core's Place Booking, and Fees and Debts.

### Recreation Household

**The recreation office's team owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Household Number, R | Text, numbered automatically | |
| Main Person, R, P | Lookup to Contact | The adult in charge of the account |
| Second Adult Person, P | Lookup to Contact | Can sign up and pay too |
| Street Address, P | Text | As typed |
| City, P | Text | |
| State, P | Text | |
| Postal Code, P | Text | |
| Household Email, P | Text | |
| Household Phone, P | Text | |
| Preferred Language | Lookup to Core's Language | |
| Recreation Residency, R | New choice | Resident, Not A Resident, Not Checked |
| Residency Proof Seen | Text | What it was, such as "water bill". Don't keep a copy. |
| Residency Checked By, P | Lookup to User | |
| Residency Checked Date | Date | |
| Residency Expiration Date | Date | |
| Is Staff Family, R | Yes or no | Someone in it works for the recreation office |
| Has Unpaid Balance | Yes or no | Worked out |

**Not Checked pays the price for people who live elsewhere** until someone checks.

### Recreation Household Member

**It has the same owner as the household.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Recreation Household, R | Lookup | |
| Member Person, R, P | Lookup to Contact | |
| Recreation Member Kind, R | New choice | Adult, Child |
| Birth Date, P | Date | Required for a child. Hidden. |
| People Who May Pick Up, P | Long text | Names and phone numbers. Hidden. |
| People Who May Not Pick Up, P | Long text | Hidden. It can come from a court order. |
| Joined Date, R | Date | |
| Left Date | Date | |

**Hidden means column security.** The staff running a class can see these three, and only for the people in that class.

**A child with two homes has a row in each.** Both point to the same contact, so the class still counts one child.

### Recreation Program

**The agency owns it,** and everyone reads it.

**Name:** a title, such as "Beginner swimming".

| Column | Type | Notes |
| --- | --- | --- |
| Program Description, R | Long text | What the public reads |
| Recreation Area, R | New choice | Swimming, Sports, Fitness, Arts, Camp, Older Adults, Outdoors, Other |
| Organization Unit, R | Lookup | |
| Minimum Age | Whole number | |
| Maximum Age | Whole number | |
| Needed First Program | Lookup to Recreation Program | What comes before it |
| People Per Instructor | Whole number | |
| Needs Health Form, R | Yes or no | |
| Needs Waiver, R | Yes or no | |
| Needs Head Injury Form, R | Yes or no | |

### Recreation Class

**The coordinator owns it.** Everyone reads it, because it's public once it's published.

**Name:** a title, such as "Beginner swimming, Tuesdays, June".

| Column | Type | Notes |
| --- | --- | --- |
| Class Number, R | Text, numbered automatically | |
| Recreation Program, R | Lookup | |
| Season Name, R | Text | Such as "Summer 2027" |
| Location, R | Lookup to Core's Location | |
| First Start Date Time, R | Date and time | |
| First End Date Time, R | Date and time | |
| Class Days, R | New choice, Class Day, several allowed | Monday to Sunday |
| Last Date, R | Date | |
| Skipped Dates Notes | Text | Such as a holiday |
| Most People, R | Whole number | |
| Fewest People, R | Whole number | |
| Resident Sign Up Date Time, R | Date and time | |
| Everyone Sign Up Date Time, R | Date and time | |
| Sign Up Close Date, R | Date | |
| Resident Price Item, R | Lookup to Fee Schedule Item | |
| Other Price Item, R | Lookup to Fee Schedule Item | |
| Refund Until Date, R | Date | |
| Offer Hours, R | Whole number | How long someone has to take a place |
| Go Or Cancel Date, R | Date | When to decide about a small class |
| People Enrolled | Whole number | Worked out |
| People Waiting | Whole number | Worked out |
| Canceled Date | Date | |
| Cancel Reason | Text | Required with a date |
| Offered Instead Class | Lookup to Recreation Class | Required when a class with people in it is canceled |
| Recreation Class Status, R | New choice | Draft, Published, Running, Finished, Canceled |

**A flow makes one [Place Booking](place-booking-columns.md) for each meeting.** It starts from the local time each day, so a class at 6 [stays at 6](place-booking-test.md#when-the-clocks-change) when the clocks change.

**Making Most People smaller than the number enrolled is refused.**

### Class Instructor

**It has the same owner as the class.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Recreation Class, R | Lookup | |
| Instructor Person, R, P | Lookup to Contact | |
| Instructor User, P | Lookup to User | When they use the app. It gives them access while the class runs. |
| Instructor Kind, R | New choice | Employee, Contractor, Volunteer |
| Is Lead, R | Yes or no | |
| Agreement | Lookup to Core's Agreement | For a contractor |
| Fee Share Percent | Decimal | For a contractor paid that way |
| Instructor Clearance, R | New choice | Not Started, Waiting, Cleared, Not Cleared |
| Clearance Checked By, P | Lookup to User | |
| Clearance Checked Date | Date | |
| Clearance Expiration Date | Date | |

**It holds the answer, never the reason.** What a background check found belongs with the office that ran it. Certificates, such as lifeguard training, are Core's Credential Assignment.

### Class Enrollment

**The recreation office's team owns it.** One row covers waiting and enrolled.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Enrollment Number, R | Text, numbered automatically | |
| Recreation Class, R | Lookup | |
| Recreation Household Member, R | Lookup | |
| Participant Person, R, P | Lookup to Contact | Copied |
| Signed Up By Person, P | Lookup to Contact | The adult |
| Entered By, P | Lookup to User | When staff typed it for them |
| Joined Date Time, R | Date and time | Worked out. It sets who's next. Only rejoining changes it. |
| Spot Number | Whole number | Worked out. Blank while waiting. |
| Offer Sent Date Time | Date and time | |
| Offer End Date Time | Date and time | |
| Went Ahead Of Others | Yes or no | Worked out |
| Ahead Reason | Long text | Required with a yes |
| Ahead Approved By, P | Lookup to User | Required with a yes. Never the person who entered it. |
| Needed First Checked By, P | Lookup to User | Who confirmed the earlier class |
| Price Item | Lookup to Fee Schedule Item | Worked out, and copied that day |
| Is Staff Family | Yes or no | Copied from the household |
| Forms Ready | Yes or no | Worked out |
| Dropped Date | Date | When they asked to leave |
| Drop Reason | Text | Nothing about health |
| Refund Due Amount | Money | Worked out from the date and the price list |
| Class Enrollment Status, R | New choice | Waiting, Offered, Enrolled, Finished, Dropped, Offer Ended, Removed |

**Two unique keys protect it.** The class and the spot number, so nobody shares a place. The class and the participant, so nobody signs up twice.

**An offer holds its spot.** When it runs out, the number clears and goes to the next person. Someone who wants back in after that reopens the same row, at the end of the list.

**A flow gives out the spots one person at a time,** always to whoever has waited longest. *Added January 1, 2027,* after [the test](place-booking-test.md#doing-it-with-a-flow).

**A refund past the rule,** or any discount for a staff family, is a [Waiver Request](fees-and-debts-columns.md#waiver-request) that someone else decides.

### Participant Health Form

**The recreation office's team owns it. Limited.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Recreation Household Member, R | Lookup | |
| Start Date, R | Date | |
| End Date, R | Date | One year at most |
| Allergies, P | Long text | |
| Medicines, P | Long text | |
| What Staff Should Know, P | Long text | |
| Carries Emergency Medicine, R | Yes or no | |
| Emergency Steps, P | Long text | What to do, in order |
| First Emergency Contact Name, R, P | Text | |
| First Emergency Contact Phone, R, P | Text | |
| Second Emergency Contact Name, P | Text | |
| Second Emergency Contact Phone, P | Text | |
| Filled In By Person, R, P | Lookup to Contact | |
| Filled In Date, R | Date | |
| Read By, P | Lookup to User | Who on staff read it before the class |
| Delete After Date, R | Date | Worked out |

### Recreation Support Request

**The person answering it owns it. Limited.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Support Request Number, R | Text, numbered automatically | |
| Participant Person, R, P | Lookup to Contact | |
| Recreation Class | Lookup | Empty when it's for every class |
| Asked By Person, P | Lookup to Contact | |
| Received Date, R | Date | |
| Change Asked For, R | Long text | In their words |
| Answer Due Date, R | Date | Worked out |
| First Due Date, R | Date | Copied, and locked |
| Talked With Family Date | Date | Required before a no |
| Decision Status, R | Core's Item Decision Status | |
| What We Will Do | Long text | Required with a yes. It can differ from what they asked. |
| Decision Date | Date | |
| Decision Reason | Long text | Required with a no: the facts about this person and this class |
| Decided By, P | Lookup to User | |
| Refusal Approved By, P | Lookup to User | Required with a no, and someone else |
| Answer Sent Date | Date | |
| Document | Lookup to Core's Document | The written answer |
| Staff Told Date | Date | |
| Check Back Date | Date | |
| Check Back Notes | Long text | Whether it's working |
| Recreation Support Status, R | New choice | New, Being Discussed, Answered, In Place, Closed, Withdrawn |

**There's no box for a cost to the family,** because they can't be charged for it.

### Recreation Signed Form

**The recreation office's team owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Recreation Household Member, R | Lookup | |
| Recreation Form Kind, R | New choice | Waiver, Photos, Head Injury, Medicine, Going Home Alone, Rules |
| Form Version, R | Text | |
| Form Document, R | Lookup to Core's Document | The exact words they signed |
| Permission Given, R | Yes or no | No is an answer too, such as for photos |
| Signed By Person, R, P | Lookup to Contact | |
| Signed Date, R | Date | |
| Expiration Date | Date | |
| Taken Back Date | Date | |

## Second round: renting places

Four tables.

### Rental Space

**The agency owns it,** and everyone reads it.

**Name:** a title, such as "Riverside picnic shelter 2".

| Column | Type | Notes |
| --- | --- | --- |
| Location, R | Lookup to Core's Location | |
| Space Description, R | Long text | |
| Organization Unit, R | Lookup | |
| Most People, R | Whole number | |
| Open Hours, R | Text | |
| Has Lights | Yes or no | For evening use |
| Field Quality | Core's Simple Degree | For fields only |
| Shortest Hours | Decimal | |
| Longest Hours | Decimal | |
| Most Days Ahead, R | Whole number | |
| Fewest Days Ahead, R | Whole number | |
| Setup Minutes | Whole number | Added before each rental |
| Cleanup Minutes | Whole number | Added after |
| Resident Price Item, R | Lookup to Fee Schedule Item | |
| Nonresident Price Item, R | Lookup to Fee Schedule Item | |
| Nonprofit Price Item | Lookup to Fee Schedule Item | |
| Business Price Item, R | Lookup to Fee Schedule Item | |
| Deposit Item | Lookup to Fee Schedule Item | |
| Also Books Space | Lookup to Rental Space | Such as the kitchen that goes with a ballroom |
| Needs Staff Approval, R | Yes or no | |
| Agreement Days Ahead, R | Whole number | When it has to be signed |
| Insurance Days Ahead | Whole number | When vendors' proof is due |
| Who Goes First | Long text | The rule, as published |
| Booking Mark | Whole number | Worked out. It [stops two people](place-booking-test.md#two-people-at-the-same-moment) from booking at once. |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Space Rental

**The staff member handling it owns it,** or the office's team.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Rental Number, R | Text, numbered automatically | |
| Rental Space, R | Lookup | |
| Renter Person, P | Lookup to Contact | |
| Renter Account, P | Lookup to Account | |
| Renter First Name, R, P | Text | As typed |
| Renter Last Name, R, P | Text | |
| Renter Email, P | Text | |
| Renter Phone, P | Text | |
| Requested Date Time, R | Date and time | |
| Rental Purpose, R | Text | |
| Start Date Time, R | Date and time | |
| End Date Time, R | Date and time | |
| Expected People, R | Whole number | |
| Recreation Customer Kind, R | New choice | Resident, Nonresident, Nonprofit, Business, This Agency |
| Customer Kind Proof Seen | Text | Required for the resident and nonprofit prices |
| Price Item | Lookup to Fee Schedule Item | Worked out, and copied |
| Open To Public, R | Yes or no | It may need an event permit too |
| Serves Alcohol, R | Yes or no | |
| Has Vendors, R | Yes or no | |
| Extras Notes | Long text | Such as a tent |
| The approval | Four columns | When the space needs it |
| Agreement Due Date | Date | Worked out |
| Agreement Signed Date | Date | |
| Agreement Document | Lookup to Core's Document | |
| Insurance Due Date | Date | Worked out |
| Insurance Checked Date | Date | |
| Insurance Checked By, P | Lookup to User | |
| Place Checked Date | Date | After the rental |
| Place Checked By, P | Lookup to User | |
| Damage Notes | Long text | |
| Deposit Kept Amount | Money | |
| Deposit Kept Reason | Long text | Required with an amount |
| Field Season Request | Lookup | When it came from one |
| Canceled Date | Date | |
| Cancel Reason | Text | |
| Space Rental Status, R | New choice | Asked For, Waiting For Papers, Confirmed, Finished, Denied, Canceled |

**It can't be confirmed** until the agreement is signed, the deposit is paid and any insurance is checked. The deposit is a Fee.

**A rental on ten Saturdays is one rental with ten bookings.** Its own dates cover the first and the last.

### Field Season Request

**The field scheduler owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Group Account, R, P | Lookup to Account | |
| Group Contact Person, R, P | Lookup to Contact | |
| Season Name, R | Text | |
| Sport Name, R | Text | |
| Received Date Time, R | Date and time | |
| Teams, R | Whole number | |
| Players, R | Whole number | |
| Players Who Live Here, R | Whole number | |
| Girl Players, R | Whole number | |
| Boy Players, R | Whole number | |
| Players Not Stated, R | Whole number | |
| Numbers Checked Date | Date | When staff compared them to a list of players |
| Numbers Checked By, P | Lookup to User | |
| Is Nonprofit, R | Yes or no | |
| Fields And Times Wanted, R | Long text | |
| Hours Asked For, R | Decimal | |
| Hours Given | Decimal | Worked out from the rentals |
| Evening Hours Given | Decimal | Worked out |
| Best Field Hours Given | Decimal | Worked out |
| Head Injury Statement Date | Date | When the group said it follows the law, where there is one |
| Decision Status, R | Core's Item Decision Status | |
| Decision Date | Date | |
| Decision Reason | Long text | |
| Objection Received Date | Date | |
| Objection Notes | Long text | |
| Objection Answered Date | Date | |
| Field Season Status, R | New choice | Received, Being Reviewed, Shared Out, Closed, Withdrawn |

**Keep the numbers, and not the list of players.** Staff look at the list and give it back.

### Class Attendance

**It has the same owner as the class. Limited.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Class Enrollment, R | Lookup | |
| Place Booking, R | Lookup to Core's Place Booking | Which meeting |
| Attendance Status, R | Core's choice | |
| Arrived Date Time | Date and time | |
| Dropped Off By Name, P | Text | |
| Left Date Time | Date and time | |
| Picked Up By Name, P | Text | Required when a child leaves |
| Identity Checked By, P | Lookup to User | |
| Attendance Notes | Text | Not for health or injuries |

## Third round: passes and help with fees

Four tables.

### Recreation Pass Type

**The agency owns it,** and everyone reads it.

**Name:** a title, such as "Family pool pass, yearly".

| Column | Type | Notes |
| --- | --- | --- |
| Pass Description, R | Long text | |
| Organization Unit, R | Lookup | |
| Resident Price Item, R | Lookup to Fee Schedule Item | |
| Other Price Item, R | Lookup to Fee Schedule Item | |
| Months Valid, R | Whole number | |
| Visits Included | Whole number | Empty means no limit |
| Covers Whole Household, R | Yes or no | |
| Minimum Age | Whole number | |
| Maximum Age | Whole number | |
| Effective Start Date, R | Date | |
| Effective End Date | Date | |

### Recreation Pass

**The recreation office's team owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Pass Number, R | Text, numbered automatically | |
| Recreation Pass Type, R | Lookup | |
| Recreation Household, R | Lookup | |
| Pass Person, P | Lookup to Contact | Required unless it covers the household |
| Price Item | Lookup to Fee Schedule Item | Worked out, and copied |
| Start Date, R | Date | |
| End Date, R | Date | Worked out |
| Visits Left | Whole number | Worked out |
| Hold Start Date | Date | |
| Hold End Date | Date | |
| Canceled Date | Date | |
| Recreation Pass Status, R | New choice | Active, On Hold, Ended, Canceled |

### Recreation Pass Visit

**The recreation office's team owns it.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Recreation Pass, R | Lookup | |
| Location, R | Lookup to Core's Location | |
| Visit Date Time, R | Date and time | |
| People In Group, R | Whole number | |
| Recorded By, P | Lookup to User | |

**It doesn't say which family member came.** Nobody needs a record of where a child was for this, and the pass limits the visits either way.

### Recreation Aid Award

**One or two people own these. Limited** to them. The front desk sees only that a price was lowered.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Recreation Household, R | Lookup | |
| Requested Date, R | Date | |
| Start Date, R | Date | |
| End Date, R | Date | |
| Recreation Aid Reason, R | New choice | Income, Already Gets Benefits, Foster Care, Other |
| Proof Seen | Text | What kind it was. Don't keep a copy. |
| Proof Checked By, P | Lookup to User | |
| Proof Checked Date | Date | |
| Decision Status, R | Core's Item Decision Status | |
| Decided By, P | Lookup to User | Never someone in the family |
| Decision Date | Date | |
| Decision Reason | Long text | |
| Percent Off | Decimal | One of these two is filled in |
| Award Amount | Money | |
| Amount Used | Money | Worked out |
| Amount Left | Money | Worked out |

## How the rules work

| [Rule in the design](recreation.md#rules-to-build-in) | What does it |
| --- | --- |
| The order people joined | Joined Date Time, and the three columns for going ahead |
| An end date on offers | Offer Hours, and a flow |
| The last place goes to one person | Spot Number and its unique key |
| A worked-out price | The price items. Staff can't type an amount. |
| Staff families | Is Staff Family, and a waiver someone else decides |
| Refunds by the rule | Refund Until Date, and the price list's own percentage |
| No start without clearance and forms | A rule on the class's status |
| A written answer about a disability | Answer Due Date, the decision and the document |
| A warning before canceling | Go Or Cancel Date, and Offered Instead Class |
| A fair share of fields | The hours on Field Season Request |
| Papers and deposits on time | The due dates on Space Rental |

## Links and columns these add

| Table | Gains |
| --- | --- |
| [Place Booking](place-booking-columns.md), in Core | Recreation Class, Space Rental |
| [Safety Incident](core-columns.md), in Core | Recreation Class |
| [Financial Assurance](core-columns.md#financial-assurance), in Core | Space Rental |
| [Fee](fees-and-debts-columns.md#fee), in Fees and Debts | Class Enrollment, Space Rental, Recreation Pass |
| [Waiver Request](fees-and-debts-columns.md#waiver-request), in Fees and Debts | Recreation Aid Award |

This module adds all eight, so Core and Fees and Debts don't depend on it. **The link from a waiver to an aid award is hidden,** because it shows that a family got help.

## Tested against real cases

| What happened, or what they need | This design |
| --- | --- |
| **[Tampa](https://www.tampa.gov/sites/default/files/document/2024/24-02_parks_recreation_special_facilities.pdf):** children who skipped the list | It's marked, with a reason and a second person |
| Children enrolled and still waiting | Can't happen. It's one row. |
| Insurance due 60 days ahead | Yes, by space |
| **[San Diego](https://www.sandiego.gov/sites/default/files/17-004_hotline_investigation_prd_fee_collection_abuse.pdf):** staff who signed up their family for free | Flagged, if the household is marked. Someone has to mark it. |
| **[Richmond](https://rva.gov/sites/default/files/2023-06/2023-14%20DRPCF%20Revenue%20Collections%20audit%20report%206.5.23.pdf):** refunds with no request date | Dropped Date is what sets the amount |
| Refunds that were never paid | Partly. Fees and Debts records the payment, and a view can list the ones without it. |
| **[Fort Worth](https://www.fortworthtexas.gov/files/assets/public/internal-audit/documents/fy2020/2020-7-10-facility-rentals-pard.pdf):** last year's price, or the wrong kind | The price comes from that day's list. Customer Kind Proof Seen was added by this test. |
| **[Cosumnes](https://www.cosumnescsd.gov/DocumentCenter/View/2869/Recreation-Management-Facility-Software-RFPFinal):** a kitchen that goes with a ballroom | Yes, for one extra space |
| Costs split between two parents | Two fees on one enrollment |
| **A Rhode Island camp:** an answer in writing within seven days | Yes. The number of days is a setting. |
| **California's fields law:** times, places and permits for girls and boys | Yes, by hours, evenings and quality |

## Where this differs from the design

| Change | Why |
| --- | --- |
| A spot number and a mark on each space | The [test](place-booking-test.md) |
| The person who got ahead has the reason, not each person skipped | One row to write, and one to review |
| A visit doesn't say which person came | It would track children for no reason |
| Players who didn't say are counted | Otherwise the numbers don't add up |

## Decisions

Every decision is approved.

1. **Use the nine tables for classes.** *Approved.*
2. **Use the four for renting places.** *Approved.*
3. **Use the four for passes and help with fees,** and build them last. *Approved.*
4. **Treat Not Checked as not a resident** when working out a price. *Approved.* The other way, nobody has a reason to check.
5. **Have a second person approve every no** to a request about a disability. *Approved.* It's slower, but a wrong no is the costliest mistake here.
6. **Leave out which family member used a pass.** *Approved.* An agency that wants to count children's visits would need it.
7. **Add the 15 new choices,** and the eight links on other tables. *Approved.*

## What hasn't been checked

- **Only the spot numbers and the clock were tried in Dataverse,** and by script. See [what that test left out](place-booking-test.md#what-hasnt-been-checked).
- **Two places inside each other, booked online at once.**
- **The limited rows.** Access has to start and stop with the class. We've tested [adding people to a case's team](access-test.md), and not taking them off on a date.
- **Camps that run like child care.** Many states license them, and I didn't read those laws.
- **Whether a waiver signed by a parent holds up.** That depends on the state.
- **How long to keep health forms.** Delete After Date needs a number from each agency.
- **More than one extra space** that goes with another. That would take a small table.
- **Golf, boat slips and campsites,** as in the [design](recreation.md#what-hasnt-been-checked).
- **Forms, views, roles and flows.** Those come with the build.
