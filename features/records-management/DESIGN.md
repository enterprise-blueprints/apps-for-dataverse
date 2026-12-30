# Records Management: design notes

[Design conventions](../../docs/design-conventions.md) · [Proposal](../../docs/proposals/records-management-and-ai-assistance.md) · [Domain alignment](../../docs/proposals/domain-alignment.md)

Notes for anyone implementing or extending this solution. Records Management keeps, holds, searches and publishes records for any module. It's a [Shared feature](../../docs/design-conventions.md#small-modules-in-layers), so it depends only on Core, and it follows the library's shared patterns for records retention, records searches and holds, and public release.

A domain module connects its cases by adding a lookup from these tables to its own, as the [handoff convention](../../docs/design-conventions.md#handoffs-between-domains) says.

| Module | Retention records and searches point to | Public releases point to | Default For |
| --- | --- | --- | --- |
| [Investigations](../../oversight/investigations/DESIGN.md#records) | Investigation | Investigation Report | Investigation |
| [Adjudication foundation](../../foundation/adjudication/DESIGN.md#records-and-public-copies), for Appeals and Court Case Management | Adjudication Case | Decision, Case Order | The case type's name, such as Small Claims |
| [EEO](../../workforce/eeo/DESIGN.md#hidden-links-to-cases) | EEO Complaint, Request For Resolution | None | EEO Complaint, EEO Request |
| [Misconduct](../../workforce/misconduct/DESIGN.md#hidden-links-to-cases) | Misconduct Report, Disciplinary Action | None | Misconduct Report, Disciplinary Action |

**A lookup shows a case's name to people who can't open the case.** EEO and Misconduct hide theirs with column security. Do the same in any other module whose case names are sensitive.

## Tables

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_RecordsSchedule` | Records Schedule | An approved schedule that says how long kinds of records are kept. Organization-owned reference data. |
| `appbase_RecordsScheduleItem` | Records Schedule Item | One kind of record on a schedule: its period, what starts the period and what happens at the end. Organization-owned reference data. |
| `appbase_RetentionRecord` | Retention Record | How long one file is kept, whether it's on hold, and what happened to it |
| `appbase_RecordsHold` | Records Hold | An order to keep records until someone releases it |
| `appbase_HeldRecord` | Held Record | One file under one hold |
| `appbase_RecordsSearch` | Records Search | One custodian's search for the records a request names |
| `appbase_PublicRelease` | Public Release | One edition of a public copy |

Two things here differ from the library, which has been offered both as changes:

- **A hold is a record of its own.** The library keeps one hold on each retention entry. Here one hold can cover many files and one file can be under several holds, with a held record for each pair.
- **A schedule item is a record,** so a flow can work out the disposal date from its period.

### Choices that show where a record is

| Table | Column | Values |
| --- | --- | --- |
| Retention Record | Retention Status | Open File, Retained, Disposal Approved, Disposed |
| Records Search | Records Search Status | Assigned, Searching, Returned, Cancelled |
| Public Release | Public Release Status | Draft, Awaiting Approval, Approved, Published, Replaced, Withdrawn |

A hold and a held record have no status. Each is open while its Released DateTime is blank.

## Keeping and disposing of a file

1. **A file gets a retention record when it closes,** or sooner when a hold names it while it's still open. Name it with the file's number, never a person's name, because records officers see every one in the business unit.
2. **Pick its schedule item and cutoff date.** The flow works out Dispose After Date, the first day the file may be disposed of. A person can change it.
3. **The Files Due For Disposal view lists it** once that day comes, unless it's on hold.
4. **A records officer sets it to Disposal Approved.** The flow records who and when, or sends the file back and says why.
5. **Someone disposes of the file,** then records what was done and sets it to Disposed.

**The app never deletes a file by itself.** The approval check runs a moment after someone saves, so an approval on a held file shows briefly before it's sent back. If you automate disposal, have that step check for open holds itself.

**A file can have more than one retention record.** A court destroys a small claims file after ten years but keeps its judgment, so the judgment gets its own retention record, with the document in Document.

**A schedule item's Default For** names the kind of file it covers. When a module's flow closes a file, it finds the item by that name, so an agency can use its own schedule without changing a flow. Give each name to one item only.

**Changing an item's period doesn't change the files already on it.** To recalculate a file, set its cutoff date or its schedule item again.

### How a closed case starts its retention

Each connected module has one flow for each kind of file, which watches the case's closing date.

- **When a case closes,** the flow makes its retention record, named with the case number, or updates the one a hold already made. It sets the status to Retained, the cutoff date to the closing date, and the schedule item to the one whose Default For matches.
- **It finds a record made early** by its link to the case, or by its name when the link is blank. So when you add a file for a hold, name it with exactly the case number, and give no two cases the same number.
- **It never moves a cutoff date earlier,** and it keeps a schedule item that someone picked. To shorten a period, change the cutoff date by hand.
- **When a closing date is cleared,** the file goes back to Open File, with no cutoff date.
- **It leaves two kinds alone:** a record that names a document, which is for part of a file, and one that's already disposed of. A case closed again after disposal gets a new record.
- **The account the flows run as owns the records it makes.** Records officers in its business unit see them. Assign one to a person who should see it too.

People who work cases need a Records Management role as well as their own module's to use the Records tab: Custodian to work searches and place holds, or Records Officer to run the whole program.

## Holds and searches

- **To take one file off a hold,** set the held record's Released DateTime. To end the hold, set the hold's; the flow releases the rest. Release a held record rather than deleting it: a flow can't tell which file a deleted one was on, so that file would stay on hold.
- **Clearing a hold's Released DateTime doesn't put its files back.** Add them again.
- **A new search gets a hold of its own** unless it already names one. When a request goes to several offices, pick the first search's hold on the others.
- **Make the custodian the search's owner,** as well as its Custodian. Ownership is what lets them open it, and the hold takes the search's owner.
- **Nothing yet stops someone from returning a search with no locations or terms.** The columns' descriptions ask for them. It needs a business rule, which is in the [backlog](../../docs/backlog.md#open-items).

A records search isn't Investigations' Records Request, which an Inspector General sends to get an agency's records.

## Public releases

A correction is a new edition with a higher Edition Number, whose Replaces Release names the earlier one. When it's published, the flow marks the earlier edition Replaced. Document is the exact copy approved, so a changed copy needs a new edition and a new approval.

## People

Requesters are contacts or accounts. The people who place and release holds, search, approve, and dispose of files are users, since those columns record what staff did in the app.

## Flows

All six are saved off and use Core's Dataverse connection reference. The maintainer picks a connection and turns them on after import. Each one runs one at a time, because it reads before it writes.

| Flow | What it does |
| --- | --- |
| Records - Set a File's Disposal Date | Sets Dispose After Date from the cutoff date and the item's period. Clears it when there's no cutoff date or item, or when the item keeps records permanently. |
| Records - Keep a File's Hold Current | Sets the file's On Hold from its open holds |
| Records - Release a Hold's Files | Releases every file still under a hold when the hold is released |
| Records - Check a Disposal Approval | Records who approved a disposal and when, or sends the file back and says why. It also sends back an approved file when a hold is placed on it. |
| Records - Place the Hold for a Search | Places a hold for a new search that has none, and links it |
| Records - Replace the Earlier Edition | Marks the edition a published release replaces as Replaced |

The proposal had five. Keeping holds current takes two, because a flow has one trigger.

The approval check compares with today's date in UTC, so on a US evening it can allow an approval a few hours early.

## Security roles

| Role | Access |
| --- | --- |
| Records Management - Records Officer | Keeps schedules and their items for the organization. Works every retention record, hold and search in the business unit, and approves disposal. |
| Records Management - Custodian | Works the searches they own, and places holds and names the files under them. Adds a retention record for a file that has none, but can't change one. Reads schedules. |
| Records Management - Release Approver | Everything on public releases across the business unit. Reads the business unit's documents, to check the exact copy and name it on a release, but can't change them. |

- **A custodian sees only the retention records they own.** A records officer adds the other files to a hold.
- **A release approver can read every Core document in the business unit,** not only those named for release, because a role can't tell them apart. An agency that keeps sensitive documents there can cut the role's Document access to User depth and share each copy instead.
- **A records officer can only link documents they own or have been given** to a retention record. The column is optional, so the role doesn't open the unit's documents.
- **No role lets someone draft a release without also being able to publish it.** An agency that wants the two kept apart can copy the approver's role with User depth, and rely on its approval procedure.
- In most library domains, a program lead approves disposal, such as the EEO Director. Give that person the Records Officer role, or a copy with less access.

## Sample data

General Records Schedule 2.3, with the two items the library cites for EEO, is real. The agency and court schedules are made up, as are the files, requests and releases. Lookups to users, such as Approved By and Custodian, are blank, because sample data can't carry them between environments.
