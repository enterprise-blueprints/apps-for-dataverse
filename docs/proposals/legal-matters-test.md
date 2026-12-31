# A test of the risky parts of Legal Matters

[Backlog](../backlog.md) · [The design](correspondence-and-legal-matters.md) · [The columns](correspondence-and-legal-columns.md) · [Core's columns](core-columns.md) · [The access test](access-test.md) · [Dataverse notes](../dataverse-notes.md)

**Tested December 31, 2026.** The [decisions](#decisions) are waiting for review. Nothing was built in our modules.

The Legal Matters design depends on four things that nobody had tried. I tried them on made-up tables, in the environment from the [access test](access-test.md), with the same two test people. The [script](../../.scripts/dataverse/legal_test.py) can run them again. The first run found several problems. I fixed what I could, and then all 53 checks passed.

## In short

| What had to work | Does it? |
| --- | --- |
| Check for conflicts without showing a private matter | Yes. It misses misspelled names. |
| Hide a matter's name in a lookup | Yes, once a rule keeps the number as the name |
| Stop a payment until the release is signed | Yes, with three rules on the server |
| Tell whether a review covers the latest draft | Only if the version changes when the file does |

**One finding reaches past Legal Matters.** A formula column can show people things they aren't allowed to open.

## What the tests found

### The conflict check

- **An attorney can't find someone else's matter.** Listing, searching, counting and joining tables all came back empty, with no error.
- **A search with full access finds the name.** Capital letters and accents don't matter. "Jose Delgado" finds "José Delgado".
- **Word order matters, unless each word is searched alone.** "Delgado, José" finds nothing as one phrase. Searching for both words finds it.
- **A misspelled name isn't found.** "Delgardo" doesn't find "Delgado".
- **The result has to sit apart from the matter.** If the check's link to the matter passes on access, the attorney can read what matched. With a plain link, only the chief lawyer's team can.

### A matter's name

- **A lookup shows the number and nothing else,** as designed. A hidden lookup shows nothing at all.
- **But an attorney can type over the number.** Someone else then sees what they typed, such as a person's name. Dataverse can't lock a table's name column.
- **A rule fixes it.** The number gets a locked column of its own, and the rule copies it back to the name after every save.
- **A task about a matter shows the matter's name too,** and Dataverse can't hide that. With the rule, it shows only the number.

### Formula columns

**A formula column showed the matter's title to someone who couldn't open the matter.** Another one showed whether a hidden date was filled in. Microsoft says these columns are [worked out by a system account](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/define-calculated-fields), so the reader's own access doesn't count.

None of the approved columns pages asks for one. This matters when somebody builds the totals that are marked "worked out".

### Stopping a payment

A cloud flow runs after the save, so it can't stop one. A real-time workflow can. It's an older kind of rule that runs inside the save.

- **It stopped everyone,** including an administrator, and it showed our message.
- **It read a settlement that the person paying couldn't open,** because the rule runs as its owner.
- **Three ways around it needed closing.** Someone could mark a payment ready and then point it at another settlement, empty the release date later, or unlink the settlement first. The three rules stop all of them.
- **Payments with no settlement go through,** such as a grant's. My first version stopped those too, which would have broken every other module that pays people.
- **A payment that a court ordered goes through** without a release.

**Another way also works:** a hidden column that only a flow's account can fill in. It's slower, because someone waits for the flow.

### Matching a review to a draft

- **Comparing versions works.** A view can list each review whose version isn't the draft's current one. A formula column can show it too, but it breaks decision 4 when the reader can't open the draft.
- **Replacing the file changes nothing by itself.** The version stays the same, so the review still looks current. That's the real risk.
- **A rule can notice a new file,** when the file is in a file column. The same kind of rule locked a final draft, so nobody could replace the file or change its version.
- **Files in SharePoint are different.** These rules never see them. Core's Document has only a link today.

### Notes

Someone who joins a matter can read every note on its timeline, including those written before. So nobody has private notes there, as [the columns page says](correspondence-and-legal-columns.md#what-stays-different-after-the-test).

## Decisions

1. **Use real-time rules on the server when a wrong save can't be undone,** such as a payment. Flows do everything else. *Waiting for review.*
2. **Give Legal Matters three payment rules:** no payment is ready before the release is signed or a court orders it, a release date can't be emptied, and a payment stays with its settlement. *Waiting for review.*
3. **Lock Matter Number, and copy it to the name** with a rule. *Waiting for review.*
4. **Never use a formula column to read a restricted record or a hidden column,** in any module. A flow fills in the value, and we choose who sees it. *Waiting for review.*
5. **Search each word of a name in the conflict check,** along with other names and past jobs. Its link to the matter doesn't pass on access. The person who opens the matter confirms the spelling of each name. *Waiting for review.*
6. **Add a File column to Core's Document,** for drafts that need a review. Each new file raises the version, and a final one locks. *Waiting for review.*

## What to know about real-time rules

- **Microsoft tells people to move to Power Automate,** but its [comparison](https://learn.microsoft.com/en-us/power-automate/replace-workflows-with-flows) shows that flows can't run inside a save. I didn't find an end date for real-time rules. Check the [list of changes](https://learn.microsoft.com/en-us/power-platform/important-changes-coming) before building.
- **The other choice is a plug-in,** which is code. It would need a developer to look after it, and the project has none today.
- **A rule needs an owner who can read the settlement.** If that account is turned off, the rule may stop working. I didn't test that.

## What wasn't tested

- **The flow that runs the conflict check.** The administrator's search stood in for it.
- **Raising the version when a file changes.** I tested that a rule notices a new file, and that a rule can copy one column to another. I didn't test adding one to a number.
- **A rule that reads a status.** The test's payment has a ready date. Core's Disbursement has a status in place of it.
- **Moving a rule to another environment** in a solution.
- **The screens.** The made-up tables have no app.
- **Whether the release is real.** The rule checks for a date, and a person can type any date. Someone still has to look at the signed paper.
- **Searches that allow for misspelling.** Dataverse has one, and it's turned off in this environment.
