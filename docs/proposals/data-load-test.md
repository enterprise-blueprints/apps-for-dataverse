# Test: Loading personnel and payroll data

[Backlog](../backlog.md) · [Data from other systems](data-from-other-systems.md) · [Access test](access-test.md) · [Dataverse notes](../dataverse-notes.md)

**Run January 1, 2027, and it worked, with one change to make.** A script and a dataflow both loaded balances. One question is [left](#whats-left). The maintainer [approved this test](data-from-other-systems.md#decisions) the same day, and then the three [decisions](#decisions) it led to.

I used five made-up tables in the test environment. A [script](../../.scripts/dataverse/load_test.py) saved each row by its key. Then a dataflow did the same.

## In short

- **Matching on an employee number works,** and a number nobody has is refused.
- **A dataflow can't use a key with a date in it.** Leave Balance was going to have one.
- **Loading the same file twice adds nothing.** But every row gets marked as changed, even when nothing did.
- **Someone who comes back can't have a second record** if they keep their number. The design said they would, and it's fixed.
- **A dataflow can't set who owns a row.** Microsoft's page [leaves the owner out](https://learn.microsoft.com/en-us/power-query/dataflows/get-best-of-standard-dataflows). The design's guess that a flow has to do it was right.

## What we found

The script came first. All 20 checks came out as expected.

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

## The dataflow

I gave it seven made-up lines: five good ones, one for a number nobody has, and one for a leave code that doesn't exist. I typed them into the query, so it needed no connection. I started each run by hand.

| Question | Answer |
| --- | --- |
| Can it fill the two lookups through their keys? | Yes, in all five good rows |
| Does it keep the leading zero in `0500004`? | Yes |
| What does it do with a number or a code nobody has? | It leaves out that row and saves the rest |
| Who owns the rows? | The account that made the dataflow |
| Does loading the same file again add anything? | No. It marked all five rows as changed, as the script did. |
| Can people see what went wrong? | Only partly. See below. |
| Can it write only the differences? | [Not tried](#whats-left) |

**A key with a date in it doesn't work.** The mapping page wants text or a number for every part of a key. It stopped me when the day was a date. When the day was text, the page let it through, and then the run failed because the column holds a date. Nothing was saved. The design gives Leave Balance a key like that, so it [changes](#decisions).

I added a pay period code to the made-up table and used that in the key. Then it worked.

**One bad row makes the whole run say "Failed".** The other five were saved. So the word doesn't say whether the load worked, and the counts do: 5 added and 2 refused.

**The reason for a refused row is hard to read.** It says `Sequence contains no elements`, and never that the number is unknown. It also shows values under the wrong column names. I could only tell which row it was from the balance's name.

**It guesses which columns match, and it guesses wrong.** It put the employee number in the name, and marked that as mapped. Columns with the same name matched correctly. So our file layouts should use our column names, and someone should check every line.

**After the first publish, the key is locked.** "Reset load settings" frees it, and then all the columns have to be matched again.

## What's left

**Can a dataflow write only the differences?** That query has to read our own tables, so it needs a connection to Dataverse. Only the maintainer can approve one. The dataflow is started and waits at that step. [How to finish it](../handoff-extra-apps.md#picking-up-the-compare-first-test) has the steps.

## Decisions

Every decision is approved.

1. **Keep one Employment Record for each employee number.** *Approved.* Someone who returns with the same number reopens their record with a new hire date. Their earlier time stays in their position assignments and personnel actions. They get a second record only with a new number.
2. **Load only the rows that changed.** *Approved.* The load compares the file with what's here first, for balances too. It takes more work to set up, and then a changed date means something and flows stay quiet.
3. **Give Leave Balance a Pay Period, and use it in the key in place of the date.** *Approved.* The key becomes the Employment Record, the leave type and the pay period. Balance Date stays as a column. It's one new required lookup, and the load would match it by the period's own code. The test used a code typed on the balance, so I haven't tried the lookup.

## What hasn't been checked

- **Large files.** This one had seven lines.
- **A real file.** These columns are my guess at what payroll sends.
- **A load on a schedule.**

The tables, a few records and the dataflow are still in the test environment. The dataflow runs only when someone starts it.
