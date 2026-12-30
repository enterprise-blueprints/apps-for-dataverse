# Proposal: a general rule for people

[Backlog](../backlog.md) · [Design conventions](../design-conventions.md#people-are-contacts) · [Core review](core-review.md) · [Staff without a license](staff-without-a-license.md) · [Portals](portals.md) · [Columns for step 1 and Public Records](public-records-columns.md)

**Written December 30, 2026, for the maintainer to review.** Nothing here is approved or built. The maintainer asked for a closer look at when to use a contact, a user or a table of our own.

## In short

- **Keep Contact as the record of a person.** It's the only one that works whether or not they sign in.
- **Use a User when the app has to do something with the account:** give access, assign work, or record who clicked.
- **Use a table of our own for the part a person plays,** when that part has its own dates, status or facts. It points to the contact, and never repeats the name or phone number.
- **Link each user to their contact,** so the app knows they're the same person.

## Three different things

The trouble comes from asking one record to be all three:

| Thing | Record | The question it answers |
| --- | --- | --- |
| A person | Contact | Who is this? |
| An account | User | Who can open this, and who did it? |
| A part someone plays | A table in a module, a foundation or Core | What are they here, and from when to when? |

One person can have no account, or one. They can play many parts: an employee, a board member, and someone asking for records.

## How to choose

Ask these in order, for each lookup:

1. **Does the app act on the account?** It gives access, assigns work, checks who signed in, or records who clicked. **Use a User.**
2. **Does the part have facts of its own, or can several people play it?** **Use a table for the part,** with a lookup to the contact. Add a User lookup when the part gives access.
3. **Anything else? Use a Contact.**

**If the column has to work for someone with no account, a User alone won't do.** When both cases really happen, use two lookups with only one filled in: Investigator for the user, and Investigator Person for the contact. EEO, Misconduct and Core's Conflict Declaration already do this.

| Example | What to use | Why |
| --- | --- | --- |
| Someone asking for records | Contact | They have no account |
| The specialist working on the request | User, as the owner | They need access |
| Who approved a release | User | The app has to check who signed in |
| A supervisor who approves by email, with no license | Contact, in the second lookup | There's no account to name |
| The employee a personnel action is about | Contact | It's about them, and many employees never sign in |
| A board member | Board Member table, to a contact | Terms, seats and dates |
| Someone on an audit team | Team member table, to a user | Their role and hours, and they need access |
| A landlord or a doctor's office | Account, or a pair | It may be a business |
| Someone who signs in to a portal | Contact | [Portal accounts](portals.md) belong to contacts |

## Why not one record for everyone?

| Option | For | Against |
| --- | --- | --- |
| Users for all staff | Access and "my work" lists just work | Not every employee has an account. Users come from the agency's Microsoft directory, so sample data can't include them. |
| Contacts for everything | One list, and it works for anyone | It can't give access or prove who signed in |
| One lookup that takes either | One column | [The maker portal can't create one yet](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/webapi/multitable-lookup), and every report has to handle both |
| A Staff table between the two | One lookup for all staff | A second copy of each person to keep up. The link below does the same job. |
| **The three questions** | Each column uses what fits | Someone has to ask them each time |

**Microsoft made a similar split.** Its scheduling product has one table for anyone who can be booked. It points to [a user when they need the system, and a contact when they don't](https://learn.microsoft.com/en-us/dynamics365/field-service/set-up-bookable-resources).

## When a table of our own is right

**All three have to be true:**

1. It describes a part, a period or a relationship, not the person.
2. It has facts of its own, or one person can have several.
3. It points to the contact and doesn't copy it.

Case Party, Position Assignment, Investigation Party and the planned Board Member all pass. A Complainant table with a name and a phone number doesn't.

**Employment may need one.** An employee number or a hire date doesn't belong on Contact, where everyone can read it. When Personnel's columns come for review, check whether Position Assignment is enough or an Employment record is needed.

## The link

**User gets one new lookup, to the person's contact.** It goes on User because everyone can edit contacts today, and nobody should be able to change whose account is whose.

- An administrator confirms each match. A flow can suggest one from the work email.
- A user who's a program, not a person, has none.
- The app can then check a recusal, show my training, and stop people from approving their own hours.
- **When someone leaves, turn the account off and don't delete it.** Microsoft says that once a user is permanently deleted, [the audit history shows "Not available"](https://learn.microsoft.com/en-us/power-platform/admin/delete-users) in their place.

## What's built today

| | Count |
| --- | --- |
| Lookups to a contact | 352 |
| Lookups to a user | 67 |
| Contact lookups named for something staff do, such as Approved By | 116 |

**Approved By shows the problem.** It points to a contact in 22 tables and to a user in 12.

**Don't change them all at once.** Some of the 116 are right, because the person may never sign in. Check each module's when it's next worked on.

## A bigger question: who can read contacts?

**Everyone who uses any module can read and change every contact.** That's fine for a staff directory. It isn't for someone reporting abuse, whose name and address would show even though their case doesn't.

A separate table for each kind of person wouldn't fix it, because the same person would then be in several. These would help:

- Keep only what anyone may see on Contact. Everything else goes on the part.
- Let the broad role read staff and businesses, and give members of the public to the office that works with them.

**The cost is duplicates.** An office that can't see a contact will add the person again. So this needs a real test, along with the [access groups](core-review.md#who-sees-what).

## Decisions

1. **Keep Contact as the record of a person,** and never copy it. *Recommended.*
2. **Use the three questions** to choose between a user, a table and a contact. *Recommended.*
3. **Use two lookups only when both cases really happen,** with one filled in. *Recommended.*
4. **Put the link on User,** confirmed by an administrator. *Recommended.*
5. **Fix the existing lookups** as each module is worked on. *Recommended.*
6. **Test closing off contacts** before any module holds a client's or a victim's record. *Recommended.*

## What hasn't been checked

- **The link in practice.** Nobody has tried a "my records" view, or a check for a recusal, that goes from a user to their contact.
- **The 116 lookups.** I counted them by name and didn't read each one.
