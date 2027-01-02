# Proposal: a general rule for people

[Backlog](../backlog.md) · [Design conventions](../design-conventions.md#people) · [Core review](core-review.md) · [Staff without a license](staff-without-a-license.md) · [Portals](portals.md) · [Columns for step 1 and Public Records](public-records-columns.md)

**Written December 30, 2026.** **The maintainer approved its recommendations the same day,** after raising two more needs: keeping facts as they were at the time, and forms that ask for a name without needing a contact. Nothing here is built. The rule is now in the [design conventions](../design-conventions.md#people).

## In short

- **Keep Contact as the record of a person.** It's the only one that works whether or not they sign in.
- **Use a User when the app has to do something with the account:** give access, assign work, or record who clicked.
- **Use a table of our own for the part a person plays,** when that part has its own dates, status or facts. It points to the contact, and never repeats the name or phone number.
- **Link each user to their contact,** so the app knows they're the same person.
- **Let each record keep its own copy of the facts it relied on.** That covers what someone typed on a form, and what was true on the day of a decision. The contact is a separate link, and often an optional one.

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

## What the record keeps for itself

The three questions say who a record points to. This says what it holds on its own. **A lookup always shows the person as they are now.** If they marry, move or get promoted, every old record changes with them.

### What someone typed on a form

**Store it on the form's own record,** in columns such as First Name, Last Name and Email. The contact lookup is optional, and staff fill it in when they match the person.

**Make or match a contact only when one of these is true:**

1. The agency will deal with them again, or on another matter.
2. They sign in to a portal.
3. They have rights or duties in the case, such as a party, a license holder or someone who owes money.
4. Staff need to see everything about one person in one place.

**Why this is better than a contact every time:**

- **It keeps what they said,** in their words, even if the contact is corrected later.
- **A web form can't change someone's record.** Staff see what was typed beside what's on file, and choose whether to update it.
- **It makes fewer duplicates,** because nobody has to create a contact just to save a form.
- **It keeps private people off the shared list.** Someone who reports abuse never becomes a contact unless there's a reason.

**What it costs:** more columns, and the same person can appear on ten forms with nothing joining them until someone matches them.

**Use the same names every time:** First Name, Middle Name, Last Name, Name Suffix, Organization Name, Email, Phone, Address Line 1, Address Line 2, City, State Or Province, Postal Code and Country. Put the role in front when a form has more than one person, such as Requester First Name. Ask only for what the form needs.

**When a form lists several people,** the table for their part holds these columns, one row each. I wouldn't make one shared table of typed names. It would become a second contact list.

### What was true at the time

| What you need to know later | What to use |
| --- | --- |
| What a decision, signature or notice relied on | **A copy on the record,** made at that moment and then locked |
| Who held a job, seat or site, and when | **A dated row** in the table for the part |
| Exactly what the person was sent | **The document itself,** kept with the record |
| Who changed a column, and when | [Dataverse's audit history](https://learn.microsoft.com/en-us/power-platform/admin/manage-dataverse-auditing). An agency can set it to expire, so don't rely on it for facts a case needs. |

**Rules for a copy:**

- **Copy at an event, not when the record is created.** Good moments are when it's submitted, signed, sent or decided.
- **Copy only what mattered,** such as the job title on a personnel action or the address a notice went to.
- **Copy the words, not a lookup.** Renaming an office changes every old record that looks it up.
- **Let a flow write it, and nobody edit it.** Dataverse can [fill in a new row from its parent](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/map-entity-fields), but people can change those values before saving, and it doesn't work for rows a workflow makes.
- **Keep the lookup too.** The copy says who they were then, and the lookup says who they are.
- **Be careful with old names.** Someone may have changed theirs for safety or for private reasons. Show the current name on screen, and the old one only on the record as it was issued.

**A form does both jobs.** If someone signs in, the form can start with what's on file. They correct it and submit, and those answers become the copy for that day.

### Where each one fits

| Record | Typed on the form | Contact | Copy at the time |
| --- | --- | --- | --- |
| Public records request | Name, email, address | When staff match it | The address each message went to |
| Public comment | Name, if they give one | No | The comment is the copy |
| Abuse report | The reporter's details, hidden | No, unless they take part in the case | |
| Benefit application | Everyone in the household | The applicant | The income and address the decision used |
| Permit application | The applicant and contractor | Yes, they have duties | Names as printed on the permit |
| Personnel action | | Yes, the employee | Title, grade, office and pay, before and after |
| Board member | | Yes | Dated rows |

**Some modules do this already.** Hiring's candidates, Shift Scheduling's workers and Contact Center's interactions hold typed names beside a contact lookup. A personnel action keeps the salary and step from before. But its old position, office and pay grade are lookups, so they can change under it. That's worth fixing when Personnel's columns come for review.

## When a table of our own is right

**All three have to be true:**

1. It describes a part, a period or a relationship, not the person.
2. It has facts of its own, or one person can have several.
3. It points to the contact and doesn't copy it.

Case Party, Position Assignment, Investigation Party and the planned Board Member all pass. A Complainant table with a name and a phone number doesn't.

**Employment may need one.** An employee number or a hire date doesn't belong on Contact, where everyone can read it. When Personnel's columns come for review, check whether Position Assignment is enough or an Employment record is needed. *Added January 1, 2027:* a [new design](data-from-other-systems.md#employment-record-the-missing-link) adds the record, and it's approved. Its [columns](data-load-columns.md#employment-record) wait for the maintainer.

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
- Leave the details on the form's record, as above, so fewer private people become contacts at all.
- Let the broad role read staff and businesses, and give members of the public to the office that works with them.

**The cost is duplicates.** An office that can't see a contact will add the person again. So this needs a real test, along with the [access groups](core-review.md#who-sees-what). *Tested December 30, 2026:* the [split works](access-test.md#offices), but the duplicates aren't solved.

## Decisions

The maintainer agreed to all nine as recommended on December 30, 2026.

1. **Keep Contact as the record of a person,** and never copy it. *Approved.*
2. **Use the three questions** to choose between a user, a table and a contact. *Approved.*
3. **Use two lookups only when both cases really happen,** with one filled in. *Approved.*
4. **Put the link on User,** confirmed by an administrator. *Approved.*
5. **Fix the existing lookups** as each module is worked on. *Approved.*
6. **Test closing off contacts** before any module holds a client's or a victim's record. *Approved.*
7. **Keep what someone typed on the form's own record,** and make the contact optional unless one of the four reasons applies. *Approved.*
8. **Copy the facts a decision relied on** at the moment it's made, as locked text. *Approved.*
9. **Use one set of column names** for typed details. *Approved.*

## What hasn't been checked

- **The link in practice.** Nobody has tried a "my records" view, or a check for a recusal, that goes from a user to their contact.
- **Locking a copy.** A read-only column on a form isn't enough, because a flow or an import can still change it. Column security may do it, and needs a try.
- **Matching.** Dataverse can [spot and merge duplicate contacts](https://learn.microsoft.com/en-us/power-apps/user/merge-duplicate-records), but nobody has tried matching a typed name to one.
- **The 116 lookups.** I counted them by name and didn't read each one.
