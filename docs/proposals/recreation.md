# Design: Recreation programs and reservations

[Backlog](../backlog.md) · [What agencies are buying](what-agencies-are-buying.md#booking-places) · [Event permits](regulatory.md#a-variation-event-permits) · [Portals](portals.md) · [Fees and Debts columns](fees-and-debts-columns.md) · [Everyday apps](everyday-apps.md) · [Build order](patterns-and-build-order.md) · [List of domains](../domain-list.md)

**Written January 1, 2027.** **The maintainer approved every [decision](#decisions) the same day.** Nothing here is built. [Place Booking's columns](place-booking-columns.md) are approved. The [module's columns](recreation-columns.md) are written and waiting for decisions.

**Recreation programs and reservations** is the work of a parks or recreation office: swimming lessons, summer camps and sports for the public, and renting out picnic shelters, fields and halls.

## In short

- **One module of 17 tables, in three rounds:** classes, then renting places, then passes and help with fees.
- **One new record in Core: Place Booking.** It holds one place for one stretch of time. A class, a rental, an event permit and a repair can all want the same field, so they have to see each other.
- **It replaces Permit Event Time,** the table just added to Permits, before anyone builds it.
- **Don't build it until the [portal](portals.md) works.** Every request I read wants people to see what's free online, and all but one want them to sign up and pay there too.
- **The rules that matter most are about fairness:** who's next on the waiting list, who got a discount, and who got the field.

## What the rules say

| Topic | The rule |
| --- | --- |
| Disability | A public program has to [change how it does things](https://www.law.cornell.edu/cfr/text/28/35.130) so a person with a disability can take part, unless that would change what the program is. It can't charge them more for it. A safety rule has to rest on real risks, not guesses. |
| Summer camps | In 2019 a Rhode Island university's camp wouldn't give a child with diabetes an emergency medicine unless a relative stayed all day. Its [2020 settlement](https://archive.ada.gov/rhode_island_sa.html) requires it to look at each request by itself and answer in writing within seven days. |
| Girls and boys in youth sports | [California](https://california.public.law/codes/government_code_section_53080) bans cities, counties and districts from treating them differently in youth sports, and in who gets fields. A court looks at game times, places, equipment and permits, among other things. |
| The same, in Washington | [Its law](https://app.leg.wa.gov/RCW/default.aspx?cite=49.60.500) covers adults too, and any group that leases or has a permit for the fields |
| Head injuries | Washington's [school sports law](https://app.leg.wa.gov/RCW/default.aspx?cite=28A.600.190) has a parent sign an information sheet every year. Private groups that use school fields have to [show they follow it, and prove they have insurance](https://app.leg.wa.gov/RCW/default.aspx?cite=4.24.660), before the school is protected from lawsuits. |

## What goes wrong

**The waiting list isn't followed.** [Tampa's auditor](https://www.tampa.gov/sites/default/files/document/2024/24-02_parks_recreation_special_facilities.pdf) checked 25 children in gymnastics and dance in 2024. Four had skipped the list. Some others were enrolled and still on it. More than 2,000 people were waiting, and there were no written rules.

**Staff don't pay.** [San Diego](https://www.sandiego.gov/sites/default/files/17-004_hotline_investigation_prd_fee_collection_abuse.pdf) found in 2016 that six employees had signed up nine children and grandchildren for free. It had gone on for decades, and the staff ran the activities themselves. The loss was only $1,312 in six months, but managers had no idea.

**Discounts and refunds have no reason on file.** In [Richmond, Virginia](https://rva.gov/sites/default/files/2023-06/2023-14%20DRPCF%20Revenue%20Collections%20audit%20report%206.5.23.pdf), auditors looked at 65 refunds from 2022. Eleven gave back a fee that wasn't refundable, and 23 had nothing to show they were asked for in time. Two had never been paid, though the system said they had.

**People pay the wrong price.** [Fort Worth](https://www.fortworthtexas.gov/files/assets/public/internal-audit/documents/fy2020/2020-7-10-facility-rentals-pard.pdf) charged some renters last year's price, and some businesses the nonprofit one. Staff could type over a price, and the software kept no good record of it. Signed agreements were sometimes missing.

**Insurance comes late.** In Tampa, 15 of 21 rentals didn't have their vendors' proof of insurance 60 days ahead, as the agreement requires.

## What agencies ask for

| Who | How big |
| --- | --- |
| [Cosumnes district, California, 2015](https://www.cosumnescsd.gov/DocumentCenter/View/2869/Recreation-Management-Facility-Software-RFPFinal) | 500 activities, 40,000 sign-ups, over 90 fields and $5 million a year |
| [Albany, Oregon, 2022](https://albanyoregon.gov/images/stories/finance/bids/558-Recreation_Management_Software_RFP/2_Recreation_Management_Software_RFP_30722_final.pdf) | 400 courses, 200 rentals, 30 places and $620,000 a year |
| [Indianapolis, 2024](https://parks.indy.gov/wp-content/uploads/2024/11/REQUEST-FOR-INFORMATION-Recreation-Management-Software-2024.pdf) | 2,400 programs, 6,000 rentals and 300 staff |
| [Jurupa district, California, 2026](https://www.jcsd.us/wp-content/uploads/2026/01/JCSD-RFP-Recreation-Management-Software.pdf) | 15 parks and two centers |
| [Tulsa, 2026](https://www.cityoftulsa.org/media/31624/rfp-27-909-recreation-management-software-system.pdf) | A list of 13 parts to replace its current system |

Cosumnes gives the most detail. It's also eleven years old, so I used the newer ones to check that the needs haven't changed.

| What they want | This design |
| --- | --- |
| Classes, camps, rosters, waiting lists and attendance | Yes |
| Families with several children, and costs split between two parents | Yes for the family. A split bill is two fees. |
| A calendar of what's free, for rooms, fields, courts, pools and picnic sites | Yes |
| A gym rented whole, by the half or by the quarter | Yes. Each part is a place inside a bigger one. |
| Extras, such as a tent or a bounce house | Yes, as charges and a note |
| Passes, and counting visits | Yes, in round 3. Card readers and photo cards are not. |
| Yearly help for families who can't pay | Yes, in round 3 |
| Monthly payments, taken automatically from a card | No. The payment company can do that, and tell us. |
| Selling snacks, and gift cards | No |
| Sports leagues: teams, games and standings | No. They reserve fields here. Cosumnes used separate software for its adult leagues. |
| The seller's own card processing | No. Jurupa requires it, so this couldn't win there. |
| Signing up and paying online | That's the [portal](portals.md) |

**Finished products do all of this.** An agency that only wants recreation software, and wants it soon, should buy one. This design is for an agency that already runs its permits, fees and facilities here.

## Core: one record for who has a place, and when

**Place Booking** is one place, held for one stretch of time:

- the place, which is Core's Location
- when it starts and ends
- what's happening: setting up, in use, taking down or closed
- how many people
- whether it's asked for, held or canceled
- which module made it, and its number there

| Who needs it | For |
| --- | --- |
| Recreation | Each meeting of a class, and each rental |
| [Permits](regulatory.md#a-variation-event-permits) | An event in a park, with setting up and taking down |
| [Event Management](everyday-apps.md#events) | A session in a room |
| [Facilities Maintenance](facilities-maintenance-and-fleet.md) | A field closed for new grass, or a hall being painted |

**It passes [both tests](patterns-and-build-order.md#how-i-decided).** Four domains need the same few fields, and the gain is that they can't miss each other. A festival permit and a child's birthday party can want the same lawn.

**This changes an earlier decision.** On December 30 we [kept reservations in each module](remaining-domains.md), because a vehicle, a picnic shelter and a meeting room don't compete. That's still true of vehicles, and they stay in Fleet. But it missed that many domains want the same places.

**It replaces [Permit Event Time](regulatory.md#a-variation-event-permits),** which has the same fields. A permit's road closures go on the application.

**Booking part of a place books the whole for that time,** and the other way around. Core's Location already has a parent, so a flow checks up and down.

**What it won't do:** book staff meeting rooms. Microsoft 365 already does.

## The module, in three rounds

It goes in `public-services/`, and depends on Core and Fees and Debts.

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Recreation Household | One family or person who signs up: who's in charge, where they live, and the proof if residents pay less |
| 1 | Recreation Household Member | One person in it, and for a child, who may pick them up |
| 1 | Recreation Program | One thing the office offers again and again, such as beginner swimming: the ages, what comes first, and its prices |
| 1 | Recreation Class | One run of a program: dates, place, the most and fewest people, and when residents and others can sign up |
| 1 | Class Instructor | One person teaching one class, whether they're cleared to start, and their share of the money if they're a contractor |
| 1 | Class Enrollment | One person in one class, or waiting for it |
| 1 | Participant Health Form | One year of what staff need in an emergency: allergies, medicines and who to call |
| 1 | Recreation Support Request | One request for a change because of a disability, when an answer is due, and the answer |
| 1 | Recreation Signed Form | One form a parent signed, which version, and when it runs out |
| 2 | Rental Space | One place people can rent: its hours, how many people, how far ahead, its prices, and who goes first |
| 2 | Space Rental | One rental: who, what for, which price and why, the signed agreement and the deposit |
| 2 | Field Season Request | One group's request for fields for a season: teams, players, how many live here, and how many are girls and boys |
| 2 | Class Attendance | One person on one day, and for a child, who dropped them off and picked them up |
| 3 | Recreation Pass Type | One kind of pass: its price, how long it lasts and how many visits |
| 3 | Recreation Pass | One person's pass |
| 3 | Recreation Pass Visit | One visit |
| 3 | Recreation Aid Award | One family's help for a year: why they qualify, how much, and what's left |

**Waiting and enrolled are one record.** So nobody can be enrolled and still on the list, as in Tampa. The time they joined never changes.

**Reused, not rebuilt:**

- **Money** is in Fees and Debts: prices, bills, payments, refunds and one-time [waivers](fees-and-debts-columns.md#waiver-request).
- **A vendor's insurance** is Core's Financial Assurance, and [Insurance Check](risk-and-insurance-columns.md#insurance-check) when that module is installed.
- **An injury at camp** is Core's [Safety Incident](workplace-safety.md#core-one-record-for-what-happened).
- **People** are Contacts. Children are too, which needs care: see [who sees what](#who-sees-what).

**What the household is not.** Public Benefits has its own [household members](public-services-columns.md#household-member), for deciding who qualifies. We [decided not to share one](remaining-domains.md#decisions), and this doesn't change that.

## Rules to build in

1. **Offer places in the order people joined.** Anyone can be skipped, but only with a reason, and a report lists every skip.
2. **Give an offer an end date.** Then it goes to the next person.
3. **Number the places,** so Dataverse refuses to give one to two people. *Changed January 1, 2027,* after [the test](place-booking-test.md).
4. **Work out the price.** Staff pick the kind of customer, and the price comes from the list in force that day. Changing it takes a waiver, with a reason and a second person.
5. **Flag a sign-up by staff for their own family.** Someone else has to approve any discount.
6. **Work out a refund** from the price list's own rule and the day it was asked for. Going past the rule needs approval.
7. **Don't let a class start** with an instructor who isn't cleared, or a child whose form is missing.
8. **Answer each support request by itself, in writing.** Never charge for it, and never turn someone away by the name of their condition.
9. **Warn before canceling a small class,** and offer everyone another one.
10. **Publish how fields are shared out,** then show the result by group, and by girls and boys: hours, evenings and quality of field.
11. **Hold the agreement, the deposit and the insurance to dates,** with reminders. A rental without them isn't confirmed.

## Who sees what

| Record | Who |
| --- | --- |
| Programs, classes, spaces and prices | Everyone |
| A booking's place and time | Staff of every module that books places. The public sees only "booked". |
| A family, its members and enrollments | The recreation office |
| Health forms and support requests | The staff running that class, and only while it runs |
| Who may not pick up a child | The same. It can come from a court order. |
| Proof of income for help with fees | One or two people. Keep the answer, and not the tax return. |

**Children's records need the most care.** An online account for a child raises more questions, so only adults get one. Names of children never show in a record's title.

**Delete health forms soon after the season.** How long depends on the state.

## What it does to the patterns and the build order

- **Core gains Place Booking,** built with Permits in step 6, since that's its first user.
- **Permits drops Permit Event Time.**
- **Event Management's** sessions point to a booking when they're in the agency's own place. Its changes aren't built yet.
- **Facilities Maintenance** makes a Closed booking when work shuts a place. It's one flow, and can come later.
- **Fees and Debts** needs nothing new that I can see. A price for residents and one for others are two rows in its price list.
- **The module is step 22.** It needs the portal, Fees and Debts, and an agency that wants it.

## What the library should cover

People: the recreation coordinator, the front desk, the instructor, the field scheduler, the parent or participant, the renter and the sports group.

| Process | Steps |
| --- | --- |
| Plan a season | Choose programs, set prices, find instructors, reserve places, publish |
| Sign people up | Open for residents, then everyone. Take payment, keep the waiting list, offer places. |
| Run a class | Check forms, take attendance, handle an injury, cancel or change |
| Make room for a disability | Hear the request, look at it by itself, answer, arrange, check |
| Rent a place | Check the date, set the price, sign, take a deposit, check insurance, inspect, give the deposit back |
| Share out the fields | Publish the rules, take requests, divide, settle complaints, report |
| Help with fees | Apply, check, award, use it up, report |

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Add Place Booking to Core,** in step 6. *Approved.* It changes the December decision to keep reservations apart.
2. **Use it in place of Permit Event Time.** *Approved.*
3. **Build one module** of 17 tables in three rounds, in `public-services/`. *Approved.*
4. **Wait for the portal** before building it. *Approved.* Staff could take sign-ups by phone without one, but I don't think an agency would switch for that.
5. **Leave out leagues, snack sales, gift cards, card readers and automatic card payments.** *Approved.* It means this won't fit an agency that needs them.
6. **Make it step 22.** *Approved.*

## What hasn't been checked

- **A rush.** Hundreds of people may sign up in the same minute when summer camps open. *Changed January 1, 2027:* [a small test](place-booking-test.md) with 20 people and five places worked. A real rush still needs one.
- **Washington's laws word for word.** I read summaries of those three pages.
- **Laws on licensing camps and child care.** Many states have them, and I read none. Before and after school care may need more than this.
- **Rules on children's data online.** A lawyer should look before the portal takes any.
- **How common paid bots and resold bookings are** for courts and campsites. I searched and found nothing useful.
- **Golf, boat slips and campsites.** Tampa's boat slips have their own waiting list and meters. They might fit Rental Space, and I didn't test that.
- **Walnut Creek's request.** Its site refused the download. Lathrop's and Lee County's I didn't open.
- **Most of it in Dataverse.** Only [clashes, the last places and the clocks](place-booking-test.md) were tried.
