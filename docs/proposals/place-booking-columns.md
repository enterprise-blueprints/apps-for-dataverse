# Columns: Place Booking

[Backlog](../backlog.md) · [Recreation design](recreation.md#core-one-record-for-who-has-a-place-and-when) · [The test](place-booking-test.md) · [Event permits](regulatory.md#a-variation-event-permits) · [Core's columns](core-columns.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written January 1, 2027.** **The maintainer approved every [decision](#decisions) the same day.** Nothing here is built. The check for clashes [works in Dataverse](place-booking-test.md). It's one table in Core for step 6, with 18 columns and two new choices.

## In short

- **One row is one place for one stretch of time.** A class that meets ten times has ten.
- **It warns about a clash, and a person decides.** Two picnics can share a big lawn. Two weddings can't share a hall.
- **Every member of staff can read it, so it never says who booked.** It gives the office, and a title that's safe to publish.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

## Place Booking

Step 6. Everyone reads it. Has Source Module. **The person who made the booking owns it, or their office's team.** When a module makes it, a flow does this.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Booking Number, R | Text, numbered automatically | |
| Location | Lookup to Core's Location | One of these two is filled in |
| Place Description | Text | For a street, or anywhere that isn't in the list |
| Start Date Time, R; End Date Time, R | Date and time | |
| Place Booking Kind, R | New choice | Setting Up, In Use, Taking Down, Closed |
| Public Title | Text | What a public calendar shows. Empty shows "Booked". Never a person's name. |
| Expected People | Whole number | |
| Organization Unit, R | Lookup | The office to call about it |
| Can Share Place, R | Yes or no | Someone else can use it at the same time |
| Has Clash | Yes or no | Worked out |
| Clash Allowed By, P | Lookup to User | |
| Clash Allowed Reason | Long text | Required with a name |
| Place Booking Status, R | New choice | Asked For, Held, Canceled |
| Canceled Date | Date | |
| Cancel Reason | Text | Such as weather. Nothing about a person. |
| Source Module | Text | Empty when someone typed it in |
| Source Record Number | Text | The permit's, class's or rental's number |

## How it works

1. **A flow looks for a clash** each time a booking is made or moved. It checks the same place, the bigger place it's in, and the smaller places inside it.
2. **Two bookings clash** when their times overlap, neither is canceled, and either one can't share.
3. **A clash stays on a list** until someone moves a booking, cancels it, or allows it with a reason.
4. **Closed always wins.** Nobody can allow a booking over a closed place without the office that closed it.
5. **A booking for an event someone else runs** stands alone, with no source. Tampa wants those on the same calendar.
6. **Repeats are separate rows,** made by a flow from the class or the rental. So one day can move without the rest.
7. **Staff clear out old rows** on a schedule, because nobody needs last year's calendar for long.

**It can't stop two people who book at the same second.** The flow runs after the save, so it finds the clash a moment later. That's fine for staff, who can fix it. The order matters: in [the test](place-booking-test.md#two-people-at-the-same-moment), checking before the save missed nearly every one. When the public books online, [Recreation](recreation-columns.md#rental-space) needs a stronger check.

## Links modules add

| Module | Adds to Place Booking |
| --- | --- |
| Permits, in its second round | Regulatory Application |
| [Recreation](recreation-columns.md#links-and-columns-these-add), in rounds 1 and 2 | Recreation Class, Space Rental |
| [Event Management](event-management-columns.md#links-and-columns-these-add) | Event, Event Session |
| Facilities Maintenance | Work Order, in the Property foundation |

**None of these is hidden,** because each one's name is a number or a public title.

## Tested against real cases

| What they need | This design |
| --- | --- |
| **[Tampa](https://media.governmentnavigator.com/media/bid/1766104220_12_18_2025-_26-P-00042.pdf):** a calendar that tells setting up, the event and taking down apart | Yes |
| Several spaces for one event | Yes, with a row for each |
| Events the office doesn't manage | Yes |
| **[Cosumnes](https://www.cosumnescsd.gov/DocumentCenter/View/2869/Recreation-Management-Facility-Software-RFPFinal):** a room split in two for classes, then rented whole | Yes, when each half is its own location |
| Two rooms that can't both be booked, such as a kitchen and a ballroom | Yes, if the rental books both. Nothing adds the second one by itself until Rental Space is built. |
| **[Albany](https://albanyoregon.gov/images/stories/finance/bids/558-Recreation_Management_Software_RFP/2_Recreation_Management_Software_RFP_30722_final.pdf):** let the public see what's free, without booking | Yes, once there's a portal |

## Decisions

Every decision is approved.

1. **Use these columns.** *Approved.*
2. **Let every member of staff read every booking.** *Approved,* because nobody can avoid a clash they can't see. The cost is that a secret use of a place, such as a police exercise, has to be titled "Closed".
3. **Warn about a clash instead of blocking it.** *Approved.*
4. **Add the two new choices.** *Approved.*

## What hasn't been checked

- **The flow itself.** A script [tried the check](place-booking-test.md), with 5,000 bookings and with two people at once. It found every clash.
- **Daylight saving time, in a flow.** The test showed that each day has to be worked out from the local time.
- **Whether parks are in Core's Location.** Permits uses Core's Subject Site for the land an application covers. An event in a city park would have both, and someone has to match them.
