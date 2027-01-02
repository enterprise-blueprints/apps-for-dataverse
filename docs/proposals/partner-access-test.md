# A test of who can see a partner's emails and meetings

[Backlog](../backlog.md) · [Partner Relationships' columns](partners-and-communications-columns.md) · [The access test](access-test.md) · [The names test](name-columns-test.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md) · [Dataverse notes](../dataverse-notes.md)

**Tested January 1, 2027.** Nothing was built in our modules. The maintainer approved all three [decisions](#decisions) the same day.

[Partner Relationships](partners-and-communications-columns.md) promises two things at once. Everyone who uses the app can see that an office works with a partner. Only that office can read its emails, calls, meetings and notes. Nobody had tried both together. I tried them on a made-up table, with two people in two offices, in the environment from the [access test](access-test.md). The [script](../../.scripts/dataverse/partner_test.py) can run it again.

## In short

| Someone who works in | Can open the relationship | Can change it | Can read its emails, calls, meetings, tasks and notes |
| --- | --- | --- | --- |
| The same office | Yes | Not tried | Yes |
| Another office | Yes | No | No, and a list of them is empty |
| Another office, after they become its owner | Yes | Not tried | Yes, including the old ones |

**The promise holds,** with one role that reads relationships everywhere and the rest only in its own office.

## What the test found

### Notes need their own permission

**With only the basic role, people read just the notes they own.** Ana's note was closed to another office, and also to the person beside them. When I gave the role office-wide reading for notes, colleagues could read them and the other office still couldn't.

### A new owner gets everything

**Handing a relationship to another office hands over its emails and notes too.** The new owner opened all five things the last owner wrote. The last owner could no longer open any of them, or find them in a list.

- **Within an office, that's right.** The next person needs the history, and the last one can still read it because they share the office.
- **Between offices, it breaks the promise.** An office that takes over should start its own relationship, which the design already allows.

**Sharing should do the same.** Dataverse is set to pass a share on to emails, calls, meetings, tasks and notes. I read that setting and didn't try it.

### Another office can't add to it

**A person in another office couldn't attach a task to the relationship.** Dataverse refused. They can look, and that's all.

## What this changes

- **The Notes box can go on the form,** once the role has office-wide reading for notes. The [columns page](partners-and-communications-columns.md#what-hasnt-been-checked) said to leave it off until someone tried it.
- **The rest of the design stays as it is.**

## Decisions

Every decision is approved.

1. **Give the app's role office-wide reading for notes,** and put the Notes box on the form. *Approved.* Without the permission, a colleague sees an empty timeline and nothing says why.
2. **Never hand a relationship to another office.** Close it, and let the new office start one. *Approved,* with a line of help on the form.
3. **Never share a relationship with one person.** *Approved.* Everyone can already see it, so sharing would only open the emails.

## What hasn't been checked

- **Microsoft's other roles.** Someone who also holds a role with wider reading, such as a sales role, sees more. Roles add up.
- **Emails that arrive through Outlook.** I made these by script. Tracked emails are owned by whoever tracked them, and may follow other settings.
- **Files attached to a note or an email.** I didn't try any.
- **Search.** Dataverse's search should follow the same permissions, and I didn't check it.
- **Any screen.** An administrator acted as the two people, which [gives the same answers](access-test.md) as signing in.

The made-up table and its role are still in the test environment. The records are gone.
