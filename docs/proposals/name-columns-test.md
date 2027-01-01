# A test of how names get filled in

[Backlog](../backlog.md) · [What each table's name shows](name-columns.md) · [The Legal Matters test](legal-matters-test.md) · [Design conventions](../design-conventions.md#what-a-name-shows) · [Dataverse notes](../dataverse-notes.md)

**Tested January 1, 2027.** The [decisions](#decisions) are waiting for review. Nothing was built in our modules.

The [approved plan for names](name-columns.md) depended on two things that nobody had tried. I tried them on made-up tables, in the environment from the [access test](access-test.md), with the same two test people. The [script](../../.scripts/dataverse/name_test.py) can run them again.

## In short

| What had to work | Does it? |
| --- | --- |
| A name column that numbers itself | Yes, on a table that already has rows |
| A name built from a parent's number | Yes, and from a choice or a date |
| A case that loses its caption when access is limited | Yes. Its parties need a flow as well. |
| A solution that carries all this | The file holds the numbering, the label and the rules. I didn't import it anywhere. |

The plan holds. It needs one more flow, and a few habits when we build the rules.

## What the test found

### Numbers

- **An existing name column can be switched over.** Rows made earlier keep the name they had.
- **An old number is kept** when someone brings one in, such as from another system.
- **Forty requests made at almost the same moment** all got different numbers.
- **The label can change after all.** Microsoft's page says it can't once a table is saved. Through the Web API it did, from "Name" to "Request Number".
- **Someone can still type over it,** as we expected. That's why 16 sensitive tables keep a locked number and a rule.

### Names made of parts

- **The name is there as soon as the row is saved,** such as "RQ-01000 line 3".
- **Two steps down works** when each row uses its parent's name, such as "RQ-01000 line 3, Fire".
- **A row keeps its old name when its parent's name changes.** Saving the row again fixes it. That's another reason to use numbers, which don't change.
- **A number over 999 gets a comma,** as in "line 1,042".
- **A missing part leaves a gap.** An item with no request was named " line 5", and a visit with no date "First visit, ".
- **Someone can type over these too,** until one of the parts changes.

### A limited case

- **The case shows its number at once,** and typing the caption back doesn't stick. The caption returns when the limit ends.
- **A party added later never shows the person's name.**
- **A party that was already there still does,** until something saves it. A rule can change only its own record, so the case's rule can't reach the parties.
- **Saving a party without changing anything is enough.** So a flow can do it.

### Time

A save took about 95 milliseconds without a rule, and about 133 with one. Nobody would notice that in a form. Loading 10,000 rows one at a time would take about six minutes longer.

## Decisions

Every decision is waiting for review.

1. **Add a flow that saves each party again** when a case's access changes. *Waiting for review.* A name can still show for the short time before the flow runs.
2. **Build a name only from columns that are required.** *Waiting for review.* If one is optional, the rule leaves it out when it's empty.
3. **Live with the comma.** *Waiting for review.* Few requests have a thousand lines, and changing the column to text would break sorting.
4. **Give built tables the right label too,** such as "Case Number", now that we know it can change. *Waiting for review.*

## What hasn't been checked

- **Whose date format a name uses.** Every name came out as "3/9/2027". I changed one test person's settings to see if theirs would differ, but the change had no effect on what Dataverse sent back. So I can't say.
- **The forms.** I worked through the Web API, and didn't look at a screen.
- **Installing the solution somewhere else.** That's still on the list of tests for later.
- **The flow for the parties.** I saved a party by script, and no flow was made.
- **A case type that's always confidential.** The test used a date to mean "limited". The real rule will read the case's access choice.

The seven made-up tables, their rules and a role named "Name Test - Staff" are still in the test environment. The records are gone.
