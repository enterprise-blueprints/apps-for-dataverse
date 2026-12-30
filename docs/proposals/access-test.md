# A test of who can see what

[Backlog](../backlog.md) · [Who owns a record](ownership.md) · [Build order](patterns-and-build-order.md#who-sees-shared-records) · [Oversight](oversight.md#who-sees-the-shared-records) · [The rule for people](people.md#a-bigger-question-who-can-read-contacts) · [Testing roles today](../building.md#testing-roles)

**Written December 30, 2026,** and approved by the maintainer the same day. All 19 tests have run. The [results](#results) come first, and the maintainer approved [six decisions from them](#decisions-from-the-results). The plan is below them.

## Results

All 19 tests ran on December 30, 2026. The [script](../../.scripts/dataverse/access_test.py) can run them again.

### A new owner can't open what's already in the case

**This is the finding that matters most.** With the settings we use today, someone who takes over a case opens only the parts added after they took over. The parts made earlier stay closed to them, and so do the parts under those.

| When Ana's case goes to Ben | Ben opens Ana's parts | Ben opens a colleague's | Ana still opens hers |
| --- | --- | --- | --- |
| Our settings today | No | No | Yes |
| Passing on the last owner's parts, as we approved | Yes | **No** | No |
| Passing on every part | Yes | Yes, but he now owns them all | No |
| **Passing on the last owner's parts, and adding Ben to the case's team** | Yes | Yes, and the colleague keeps them | No |

The same thing happens when someone picks a case up from a team's queue. Adding the new owner to the case's team fixes it, before or after the handover. Taking the last owner off the team closes everything they don't own.

Parts that are closed move to the new owner too. That's fine, because [the owner is never the proof of who did something](ownership.md#when-a-fact-needs-its-own-column).

### What a requester sees

Sharing a case back showed the requester every staff note under it, including notes added later. That was only true for a requester whose role can read staff notes at all. Two things keep them apart:

- **The requester's role has no rights on the staff's tables.** Then sharing the case shows the case and nothing else.
- **The request and the case are two records.** This also works for someone who does both jobs.

### An appeal shared by several modules

| Way | Result |
| --- | --- |
| Share it with the case's automatic team | Dataverse refuses: "You can't share or unshare a record with a system-generated access team." |
| Give it an automatic team of its own | It works, but every change has to be made on both teams |
| **Create one team for each case** | One change opened or closed the case, its parts and its appeal. The team is still there after its last member leaves. |
| Let an office's team own it | It works, and everyone in the office sees every appeal |

**A second parent that passes down sharing is a trap.** Dataverse refuses it when we set it directly. It accepted the same thing in a solution import, and then wouldn't save any record that named both parents. So two modules could each work alone and break when they're installed together. Our rule against it stands.

### Offices

- **A supervisor sees only their own office,** and a record shared across offices stays shared when it gets a new owner.
- **A record moves to its new owner's office,** and the last office's supervisor loses it. An agency can turn that off, and then both the new owner and the old office see it.
- **Contacts can be split.** Everyone opened the staff contact, and only one office opened the member of the public. Our test did this with ownership across offices turned on.

### Everything else passed

- A test person gets the same answers signed in and through the administrator, so the second one needs no secret.
- An approver gets in by sharing, loses access when it ends, and never becomes the owner.
- A list that the agency owns and one that a team owns give people the same access, so the 51 built lists can stay.
- A team needs a role before it can own a record.
- Staff can't see a record that a script makes unless it names them as the owner.
- Sharing with the last owner is off in a new environment.

### What we didn't do

- **Look at the screens.** The made-up tables have no app to open, so we haven't seen how a team we create would show on a case's form.
- **Import a managed solution.** The import test used an unmanaged one.
- **Try it in our own modules.** The made-up tables have the same settings, but nobody has handed over a real investigation or complaint.

## Decisions from the results

1. **A flow adds each new owner to the case's team** and takes the last one off. We keep passing on the last owner's parts too. *Approved.*
2. **Create a team for each case that has records in another module,** such as an appeal. Other cases keep the automatic team, which has its list of people on the form. *Approved.*
3. **Share a request back only when it's safe:** the request is its own record, or the requester's role has no rights on the staff's tables. *Approved.*
4. **Let a record move to its new owner's office,** which is what Dataverse does unless it's changed. Follow-up across offices uses sharing. *Approved.*
5. **Leave contacts open to everyone for now,** and tell agencies how to split them. Two offices could still add the same person twice, and we haven't solved that. *Approved.*
6. **Fix the modules we've built** when building starts again. None of their flows adds a new owner to a case's team. *Approved.*

## The plan in short

- **It tests the approved designs before we build on them.** Changing who owns a table, or how a case shares its records, is hard once tables exist.
- **It uses 19 small tests on made-up tables,** in an environment of their own.
- **Six tests matter most.** They cover handing over a case, what a requester sees, and an appeal shared by several modules.
- **Reading for this plan already found two problems** in what we approved. They're next.

## Two problems found already

### 1. A case's automatic team can't open an appeal

We planned to [share each Decision Appeal with the case's team](patterns-and-build-order.md#who-sees-shared-records). Those are teams Dataverse makes by itself, one for each case. Microsoft says such a team works for [one record only, and can't be shared with others](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-access-teams-owner-teams-collaborate-share-information). It does reach the records under its case, but an appeal in Core isn't under any one module's case.

There are three other ways, and tests 8 to 10 compare them:

| Way | How it works | Watch for |
| --- | --- | --- |
| The appeal gets its own automatic team | The flow that adds someone to the case adds them to the appeal too | Two lists of people that can drift apart |
| **We create one team for each case** | It can be shared with any number of records, so the case and its appeal use the same one | The list of people on the form is built for automatic teams |
| An office's team owns the appeal | Everyone in that office sees all its appeals | Nothing separates one case from another |

**I expected the second to win,** because one change to the team would change everything it can open.

### 2. Sharing a request with its requester could share the whole case

The new ownership rule says that when staff take over a request, the app shares it back with the person who asked. But a case also passes sharing down to the records under it. So the requester might see staff notes, drafts and evidence.

This affects any table that's both the request and the case, wherever staff are the ones asking. Members of the public aren't affected, because a portal has access rules of its own. Test 5 compares two fixes: keep the request and the case as two records, or don't pass sharing down from that table.

## Where it runs

| Need | Plan |
| --- | --- |
| **Environment** | A new sandbox named "APP BASE - ACCESS TEST", with nothing of ours installed. The tests add offices and change a setting for the whole environment, which I don't want in the four we build in. It takes at least 1 GB of storage. |
| **Tables** | Six made-up ones: a case, a part, a part of a part, a second kind of case, a shared appeal and an agency-owned list. |
| **People** | Two test people, plus the administrator playing a colleague. We have one test person today. |
| **Offices** | Two, below the main one, and a team that owns records in each |
| **Roles** | Staff, supervisor, requester and list manager, at the same levels as [our conventions](../design-conventions.md#security-roles) |

**The second test person needs no password.** It would be another app registration, with no license and no secret. The administrator's script would [act as that person](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/webapi/impersonate-another-user-web-api). Dataverse then allows only what both of them may do, and an administrator may do everything. The first test checks this against the person we have.

## The tests

**Bold numbers matter most.** Each test checks what someone can open and also what they can't.

### Handing over a case

| # | Try | It passes if | If it fails |
| --- | --- | --- | --- |
| 1 | Ask the same questions as our test person, signed in and through the administrator | Every answer matches | Give the second person a secret of its own |
| **2** | Give a case to someone new, with the settings we use today. Its parts were made by the last owner, by a colleague and after the change. | The new owner opens all of them | The setting in test 3 is needed on every case |
| **3** | The same, with the setting that also passes on the last owner's parts | Those parts move, and the colleague still owns theirs | Pass on every part, or use a flow |
| 4 | A team's case is picked up by a person, then the person hands it on | The parts the team owned move too, and the last person can't open anything | A flow moves them |

### The person who asked

| # | Try | It passes if | If it fails |
| --- | --- | --- | --- |
| **5** | Reassign a request and share it back to read only. Do it with sharing passed down, without it, and with the request as its own record. | At least one way shows the request and none of the staff's records | Send status by email only |
| 6 | Share a case with an approver, then stop | They can open it, then can't. The owner never changes. | Approvers get in by role |

### An appeal shared by several modules

| # | Try | It passes if | If it fails |
| --- | --- | --- | --- |
| 7 | Let two kinds of case both pass sharing to the appeal, then import the second one as a separate solution | Dataverse refuses both, as Microsoft says | Passing it down becomes an option again |
| **8** | Share the appeal with the case's automatic team, then try giving the appeal its own | The first is refused. The second works, and people who leave lose access. | Use test 9 or 10 |
| **9** | Create a team for each case, and share the case and its appeal with it | One change to the team changes both, and people on another case see neither | Use test 8 or 10 |
| **10** | Let an office's team own the appeal | That office sees it, and the other doesn't | Use test 8 or 9 |

### Offices

| # | Try | It passes if | If it fails |
| --- | --- | --- | --- |
| 11 | A supervisor lists the cases in two offices | They see only their own office's | Rework the supervisor roles |
| 12 | Someone follows up on a corrective action that another office owns | They can open it by sharing, and still can after its owner changes | A role that reads every corrective action |
| 13 | Give a record to someone in the other office, before and after turning on [ownership across offices](https://learn.microsoft.com/en-us/power-platform/admin/wp-security-cds) | We can say who sees it in each case | Nothing fails. It's for choosing. |
| 14 | Put staff contacts in the main office and members of the public in one below it | Everyone reads staff, and only one office reads the public | Contacts stay open to all, and private details stay off them |

### Lists, teams and flows

| # | Try | It passes if | If it fails |
| --- | --- | --- | --- |
| 15 | Read and change a list owned by the agency, and one owned by a team | People get the same access to both | Rebuild the 51 lists after all |
| 16 | Give a record to a team with no role, then to one with a role | Only the second works | |
| 17 | Create a record from a script, with and without naming its owner | Staff see the first and not the second | |
| 18 | Close a case's parts, then hand the case over | We know if closed parts move | Reopen the question for records that must not change |
| 19 | Look at the setting that shares a record with its last owner | It's off in a new environment | Our setup steps turn it off |

**Tests 13 and 14 run last,** because they change a setting for the whole environment.

## How I'd run it

1. **Set up** the environment, people, offices, tables and roles with the scripts we already have.
2. **Run the tests in groups.** Each check is repeated for up to 90 seconds, because Dataverse can use old permissions for a while. A "no" only counts after three in a row, as in our role checks today.
3. **Look at three screens by hand:** the case's list of people, the Share window and a requester's view.
4. **Write down what we learn** in the [Dataverse notes](../dataverse-notes.md), including anything that surprised us.
5. **Update the designs,** then ask you to choose where more than one way works.
6. **Keep the environment and the second test person** for later questions, as the maintainer asked while the tests ran.

## What the results decide

| Result | It settles |
| --- | --- |
| Tests 2 to 4 | How every case table is set up, starting with Public Records in step 1 |
| Test 5 | Which requests need a separate case record |
| Tests 7 to 10 | How Core's Decision Appeal opens to each module, and most of [Oversight's open question](oversight.md#who-sees-the-shared-records) |
| Tests 11 to 13 | What we tell an agency with several offices |
| Test 14 | Whether contacts can be split, from the [rule for people](people.md#a-bigger-question-who-can-read-contacts) |

## Decisions

Every decision is approved.

1. **Run it in a new sandbox.** *Approved,* and the maintainer chose to keep it afterward.
2. **Add a second test person** with no license and no secret. *Approved.*
3. **Drop the plan to share an appeal with the case's automatic team.** Choose between the other three after tests 8 to 10. *Approved.*
4. **Hold the rule about sharing a request back** until test 5 shows a safe way. *Approved.*
5. **Run all 19,** and stop after the first ten if they change the designs. *Approved.*

## What it won't show

- **Speed.** Sharing thousands of records can slow Dataverse down, and a few made-up ones won't show it.
- **Flows.** Scripts stand in for them, so we won't learn how long someone waits for access.
- **Portals.** Their access rules are separate, and the [portal test](portals.md#a-test-for-you-to-approve-later) covers them.
