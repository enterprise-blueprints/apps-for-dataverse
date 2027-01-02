# A test of finding clashes and handing out the last place

[Backlog](../backlog.md) · [Place Booking's columns](place-booking-columns.md) · [Recreation's columns](recreation-columns.md) · [The names test](name-columns-test.md) · [Design conventions](../design-conventions.md) · [Dataverse notes](../dataverse-notes.md)

**Tested January 1, 2027.** Nothing was built in our modules. The first [decision](#decisions) is approved, and the second waits for the maintainer. **The [flow](#doing-it-with-a-flow) itself hasn't run yet,** because it needs someone to sign in.

[Place Booking](place-booking-columns.md) warns when two bookings want the same place, and [Recreation](recreation.md) has to hand out the last place in a class to one person. Nobody had tried either one. I tried both on three made-up tables, in the environment from the [access test](access-test.md). The [script](../../.scripts/dataverse/place_test.py) can run them again.

## In short

| What had to work | Does it? |
| --- | --- |
| One search that checks a place, the bigger place it's in, and the smaller places inside it | Yes |
| The same search with 5,000 bookings | Yes, in about a tenth of a second |
| Noticing when two people book at the same moment | Yes, if the check runs after the save. Checking first missed almost every one. |
| Letting only one of two people have a place | Yes, with one extra step |
| Giving 5 places to 20 people at once | Yes. Exactly five got one. |
| A class at 6 that stays at 6 when the clocks change | Only if each day is worked out from the local time |

The plan holds. Staff bookings can stay as designed, and online sign-ups have a safe way to work.

**One new problem came up later that day.** Nobody shares a place, but the places don't always go to whoever signed up first. [One kind of flow](#doing-it-with-a-flow) fixes that.

## What the test found

### Finding a clash

**All 13 cases came out right.** The search found a booking of the whole field when someone asked for half, and a booking two levels down when someone asked for the whole park. One half didn't clash with the other. Back-to-back times, canceled bookings and two that can share were left alone.

**It relies on a setting for a table that points to itself,** called a hierarchy. Core's Location already has it on its parent place, so nothing has to change there.

### How long it takes

I added 5,000 bookings in 40 rooms on four floors, and ran each search 25 times.

| Search | The middle one | The slowest |
| --- | --- | --- |
| One room | 84 ms | 144 ms |
| The whole center | 105 ms | 233 ms |

### Two people at the same moment

Two people started together, 20 times in each run. I ran the first two ways five times and the third way three times.

| Way | What happened |
| --- | --- |
| Look first, then save | Both people got the place in 99 of 100 tries. Neither one saw the other. |
| Save first, then look | At least one of them found the clash every time, and nearly always both did |
| Look, then save and mark the place in one step | Exactly one got it, 60 times of 60. The other looked again and heard it was taken. |

**The third way uses a mark on the place.** Each booking changes it, and the save fails if anyone else changed it since the person looked. Two tries were the most anyone needed.

**My first run of it came out wrong once in 20.** The script was misreading Dataverse's answers. I fixed how it reads them, and only count the runs since.

### The last places in a class

**Twenty people asked for five places at once.** Five got one and 15 heard it was full. The slowest answer took about two seconds.

**Dataverse does the refusing.** Each place has a number, and a unique key on the class and the number stops two people from holding the same one. A flow can't get this wrong by running twice.

- A place that's given up can go to someone else.
- Any number of people can wait, because a blank number doesn't count as a repeat.

### When the clocks change

**Adding seven days to the saved time moved a 6 p.m. class to 7** after March 9, 2031. Dataverse saves times in UTC, the world clock that never shifts. So the flow that makes a class's bookings has to start from the local time for each day.

### Doing it with a flow

*Added later that day.* In Recreation, a family's sign-up is saved first, and a flow gives it a number. I wrote that flow two ways. Dataverse accepted both, turned off. **Neither has run,** because a flow needs a Dataverse connection, and only a person can sign in to make one.

So [a script](../../.scripts/dataverse/spot_flow_test.py) made the same calls in the same order:

| How the flow works | People at once | What happened |
| --- | --- | --- |
| On many people at once | 20, three times | Each of the 5 places went to one person. Everyone had an answer within a second. |
| On many people at once | 60, four times | Each of the 15 places went to one person. **In two of the four tries, places went out of order:** 2 in one and 5 in the other went to people who signed up later than someone who missed out. |
| One at a time, always whoever has waited longest | 20 once, and 60 twice | Each place went to one person, in order. The last of 60 heard after 18 and 25 seconds. |

**The times come from a script, and a flow will be slower.** They only compare the two ways. The count of people out of order may be low, because saved times only go to the second.

**Order matters here.** [Tampa's auditors](https://www.tampa.gov/sites/default/files/document/2024/24-02_parks_recreation_special_facilities.pdf) found children who skipped the list.

## What this changes

- **Place Booking stays as it is.** Its flow already looks after the save, which is the right order.
- **[Class Enrollment](recreation-columns.md#class-enrollment) gets a Spot Number,** and a unique key on the class and the number.
- **[Rental Space](recreation-columns.md#rental-space) gets a Booking Mark,** for when the public books online.

## Decisions

1. **Use the numbered places and the mark** in Recreation, as its columns now say. *Approved.* Without them, two families can be told they have the same place.
2. **Have the flow answer one person at a time,** always whoever has waited longest. I recommend it. It's slower in a rush, and it's the only way of the two that kept the order. It depends on how long the real flow takes.

## What hasn't been checked

- **A flow that really runs.** Scripts did all the saving and looking. With a connection in the test environment, `spot_flow_test.py start one` and `spot_flow_test.py rush 20` would answer it.
- **The mark, in a flow.** A cloud flow may not be able to save and check the mark in one step, and then it needs a small piece of code.
- **The mark with a place inside a bigger one.** Both people wanted the same hall. Someone booking half a field has to mark the whole field too, and I didn't try that.
- **A real rush.** Sixty people isn't the morning summer camps open. Dataverse also limits how many calls one account can make.
- **Someone who can't see every booking.** I ran it as an administrator.
- **Any screen.** There was no form, calendar or portal.

The three made-up tables are still in the test environment, with one flow that's turned off. The records are gone.
