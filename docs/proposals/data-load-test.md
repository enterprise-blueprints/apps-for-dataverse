# Test: Loading personnel and payroll data

[Backlog](../backlog.md) · [Data from other systems](data-from-other-systems.md) · [Access test](access-test.md) · [Dataverse notes](../dataverse-notes.md)

**Run January 1, 2027. The first half is done, and the dataflow hasn't run.** The maintainer [approved this test](data-from-other-systems.md#decisions) the same day. Two new [decisions](#decisions) wait for the maintainer.

I used five made-up tables in the test environment. A [script](../../.scripts/dataverse/load_test.py) saved each row by its key. A dataflow should do the same, and that's the half still to come.

## In short

- **Matching on an employee number works,** and a number nobody has is refused.
- **Loading the same file twice adds nothing.** But every row gets marked as changed, even when nothing did.
- **Someone who comes back can't have a second record** if they keep their number. The design said they would, so it needs a fix.
- **A dataflow can't set who owns a row.** Microsoft's page [leaves the owner out](https://learn.microsoft.com/en-us/power-query/dataflows/get-best-of-standard-dataflows). The design's guess that a flow has to do it was right.

## What we found

All 20 checks came out as expected.

| Question | Answer |
| --- | --- |
| Can two records have the same number? | No. Dataverse refuses the second. |
| Can two records have no number? | Yes |
| Is `0042` the same as `42`? | No. A file that drops leading zeros won't match. |
| Is `tx-7` the same as `TX-7`, or as `TX-7` with a space after it? | Yes, both |
| Can a hidden column be in a key? | No. A column that's in a key can't be hidden later, either. |
| What happens to a balance for a number nobody has? | It's refused, and nothing is saved |
| Is someone found when their record is inactive? | Yes, so a last balance can still arrive after they leave |
| What does the load's own account need? | To create, read, change and link balances. To read people and leave types, and link to them. |
| Who owns what it makes? | The account |

**Five characters can't be looked up:** `/`, `&`, `\`, `?` and `+`. A number with one of them saves, and then a script can't find it by its key. Microsoft [lists ten](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/define-alternate-keys-entity), and the other five worked when I tried them.

**Every row looks changed.** I loaded the same six balances twice. There were still six, and all six had a new changed date. So a flow that watches balances would run for every person after every load, and the date wouldn't say when a balance last moved.

## What's left

These need a real dataflow, and only the maintainer can sign in to make one:

- Can it fill the two lookups through their keys?
- What does it do with a number or a code nobody has? The made-up file has one of each.
- Does it keep the leading zero in `0500004`?
- Can it write only the differences?
- Which account owns the rows?
- What does its history say about a row that failed?

`load_test.py query` prints the two queries to paste in, and `load_test.py look` shows what came out.

## Decisions

These wait for the maintainer.

1. **Keep one Employment Record for each employee number.** I recommend it. Someone who returns with the same number reopens their record with a new hire date. Their earlier time stays in their position assignments and personnel actions. They get a second record only with a new number.
2. **Load only the rows that changed.** I recommend it. The load compares the file with what's here first, for balances too. It takes more work to set up, and then a changed date means something and flows stay quiet.

## What hasn't been checked

- **Large files.** This one had seven lines.
- **A real file.** These columns are my guess at what payroll sends.
- **A load on a schedule.**

The tables and a few records are still in the test environment, for the second half.
