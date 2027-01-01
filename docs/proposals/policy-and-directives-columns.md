# Columns: Policy and Directives

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Policy and directives design](policy-and-directives.md) · [Core's columns](core-columns.md) · [Strategic Planning columns](strategic-planning-columns.md) · [Staff without a license](staff-without-a-license.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 15 in the build order: both rounds of Policy and Directives. That's 7 tables and 121 columns, with 11 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** All seven tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **Two requests for policy systems turned up.** The design had found none. I tested the columns against both, and they back the second round.
- **Core doesn't know who works in which office.** So the list of people who have to read a policy comes from a Microsoft Entra group, which IT already keeps.
- **Some offices have to answer, and others can stay silent.** One setting for each type of directive can't say that, so there are two lists of offices.
- **The first version needs an entry in Core's history too.** Otherwise its text is lost when the second one replaces it.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

No module covers this today, so nothing moves. A user or team owns every table here except Directive Type, which the agency owns. Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns.

## First round: writing, issuing and reviewing

Four tables. It needs only Core.

### Directive Type

**The agency owns it.** One row is one kind of directive, with the agency's rules for it.

**Name:** a title, such as "Policy" or "Administrative regulation".

| Column | Type | Notes |
| --- | --- | --- |
| Description | Long text | When to use this kind |
| Legal Authority Type, R | Core's choice | What it counts as in Core's list: Policy, Directive or Guideline |
| Signer Title, R | Text | Whose signature it needs |
| Needs A Higher Directive, R | Yes or no | Such as a procedure that has to rest on a policy |
| Months Between Reviews, R | Whole number | |
| Reminder Months, R | Whole number | How long before the date reminders start |
| When A Review Is Missed, R | New choice | Stays In Force, Expires After A Warning |
| Warning Days | Whole number | Required when it can expire |
| Most Extensions | Whole number | |
| Extension Months | Whole number | |
| Answer Days, R | Whole number | How long an office has to look at a draft |
| Comment Days | Whole number | How long staff have |
| Longest Temporary Months | Whole number | |
| Must Be Public, R | Yes or no | |
| Needs Confirmation, R | Yes or no | Whether people have to say they've read it |

**Two many-to-many links to Organization Unit:** Offices That Must Answer, and Offices Asked. Silence counts as agreement only for the second.

### Directive

**The person who keeps it current owns it.** One row is one policy for as long as it lasts, through all its versions.

**Name:** parts. Its number and its title, such as "10.4.1 Writing directives".

| Column | Type | Notes |
| --- | --- | --- |
| Directive Title, R | Text | |
| Directive Number | Text | Required to issue it. No two can match. |
| Directive Type, R | Lookup | |
| Purpose, R | Long text | |
| Applies To, R | Long text | |
| Organization Unit, R | Lookup | The office that owns it |
| Responsible Person, R, P | Lookup to Contact | The official who answers for it |
| Parent Directive | Lookup to Directive | The one it rests on |
| Who Can Read It, R | New choice | All Staff, Only The Groups Assigned |
| Is Public, R | Yes or no | |
| Public URL | Link | |
| Search Words | Text | |
| Current Directive Version | Lookup | Worked out |
| Legal Authority | Lookup | Worked out. Its entry in Core's list. |
| First Issued Date | Date | Worked out |
| Last Reviewed Date | Date | Worked out |
| Next Review Date | Date | Required once it's in force |
| Expiration Date | Date | Worked out, when its type can expire |
| Ended Date | Date | |
| End Reason | Long text | Required when it ends |
| Replaced By Directive | Lookup | |
| Directive Status, R | New choice | Being Written, In Force, Expired, Canceled, Replaced |

### Directive Version

**The person drafting it owns it. Then the signer does, and then the policy office's team.** One row is one version. **It locks when it's signed.**

**Name:** parts. The directive's number and the version number.

| Column | Type | Notes |
| --- | --- | --- |
| Directive, R | Lookup | |
| Version Number, R | Whole number | Worked out |
| Reason For Change, R | Long text | What prompted it |
| What Changed | Long text | Required after the first. People read this before the policy. |
| Meaning Changed, R | Yes or no | No for a small edit |
| Is Temporary, R | Yes or no | |
| Temporary Until Date | Date | Required when it's temporary, and within the type's limit |
| Drafted By, P | Lookup to User | |
| Document | Lookup to Core's Document | Required before anyone reviews it |
| Marked Up Document | Lookup to Core's Document | Shows each change from the last version |
| Public Document | Lookup to Core's Document | A copy that's safe to publish |
| Comments Open Date, Comments Close Date | Date | |
| Union Notice Needed, R | Yes or no | |
| Union Notice Sent Date | Date | Required before signing, when it's needed |
| Skipped Steps Reason | Long text | Required when it's signed without the usual review |
| Signed By Person, P | Lookup to Contact | |
| Signer Title | Text | Copied when it's signed |
| Signed Date | Date | |
| Formal Decision | Lookup | When a board adopts it |
| Start Date | Date | Required to sign it. It can be later than the signature. |
| End Date | Date | Worked out |
| Legal Amendment | Lookup | Worked out. Its entry in Core's history. |
| Directive Version Status, R | New choice | Draft, In Review, Waiting For Signature, Signed, In Force, Ended, Withdrawn |

**When it takes effect, a flow does four things:**

1. It ends the version before it on the day before.
2. It writes or updates the Legal Authority.
3. It adds a Legal Amendment, for the first version as well as later ones.
4. It asks people to confirm, if the type needs that and the meaning changed.

**A limited directive gets only its number and title in Core.** Everyone on staff can read Core's list of rules, so the document and its summary stay here.

### Directive Review

**The directive's owner has it.** One row is one look at a directive.

**Name:** parts. The directive's number and the first due date.

| Column | Type | Notes |
| --- | --- | --- |
| Directive, R | Lookup | |
| Directive Review Cause, R | New choice | On Schedule, Law Changed, Audit, Incident, Someone Asked |
| First Due Date, R | Date | Locked |
| Due Date, R | Date | Moves only with an extension |
| Extension Count | Whole number | Worked out. The type sets the most. |
| Extension Reason | Long text | |
| Extension Approved By, P | Lookup to User | |
| Reviewed By Person, P | Lookup to Contact | |
| Matches The Law | Yes or no | Required to finish |
| Matches What We Do | Yes or no | Required to finish |
| Names And Offices Are Right | Yes or no | Required to finish |
| Open Exceptions | Whole number | Worked out. How many offices have leave not to follow it. |
| Review Notes | Long text | |
| Directive Review Answer | New choice | Keep, Small Edit, Rewrite, Cancel. Required to finish. |
| Finished Date | Date | |
| Directive Version | Lookup | The one it led to |
| Directive Review Status, R | New choice | Not Due, Due, Late, Finished |

## Second round: comments and confirmations

Three tables.

### Directive Comment

**The draft's author owns it.** One row is one comment.

**Name:** parts. The directive's number, the version and the comment number.

| Column | Type | Notes |
| --- | --- | --- |
| Directive Version, R | Lookup | |
| Comment Number, R | Whole number | Worked out |
| Comment From, R | New choice | Employee, Union, Office, Public, Other |
| Comment Person, P | Lookup to Contact | |
| Comment Account, P | Lookup to Account | Such as the union |
| Keep Name Private, R | Yes or no | |
| Received Date, R | Date | |
| Directive Section | Text | |
| Comment Text, R | Long text | |
| Directive Comment Answer | New choice | Changed The Draft, Changed Part, No Change, Answered A Question |
| Answer Text | Long text | |
| Same Answer As | Lookup to Directive Comment | One answer can cover ten |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |

**A version can't go for signature** while a comment has no answer.

**A private name isn't hidden here.** The author and the policy office can still see who wrote it. Someone who wants to stay unnamed can leave the name out.

### Reading Assignment

**The policy office's team owns it.** One row sends one version to one group.

**Name:** parts. The directive's number, the version and the group.

| Column | Type | Notes |
| --- | --- | --- |
| Directive Version, R | Lookup | |
| Group Name, R | Text | Such as "All patrol officers" |
| Entra Group ID | Text | The group in Microsoft Entra. Empty when people are picked by hand. |
| Organization Unit | Lookup | When the group is one office |
| Add New Members, R | Yes or no | So a new employee gets it |
| Days To Confirm, R | Whole number | |
| Send Date, R | Date | |
| What To Know First | Long text | Copied from What Changed |
| Statement To Confirm, R | Long text | It locks when it's sent |
| People Asked, People Confirmed, People Late | Whole number | Worked out |
| Reading Assignment Status, R | New choice | Draft, Active, Ended |

### Directive Acknowledgment

**The policy office's team owns it.** One row is one person and one version.

**Name:** a number, because the other parts would be a person's name.

| Column | Type | Notes |
| --- | --- | --- |
| Acknowledgment Number, R | Text, numbered automatically | |
| Reading Assignment, R | Lookup | |
| Directive Version, R | Lookup | Copied |
| Reader Person, R, P | Lookup to Contact | |
| Supervisor Person, P | Lookup to Contact | |
| Sent Date | Date | |
| Due Date | Date | |
| Staff Question | Lookup to Process Automation's Staff Question | The email it went out in |
| Confirmed Date Time | Date and time | |
| Confirmed Method | Core's Method Of Contact | |
| Reader Question | Long text | What they didn't understand |
| Reminder Count | Whole number | |
| Last Reminder Date | Date | |
| Told Supervisor Date | Date | |
| Excuse Reason | Long text | Such as long leave |
| Acknowledgment Status, R | New choice | Not Sent, Sent, Late, Confirmed, Excused, Replaced |

**Replaced** means a newer version went out before they answered, so they only have to read the new one.

## Links and columns these add

| Table | Gains |
| --- | --- |
| Review Request, in Core | Directive Version, from this module. Must Answer, and one more value for Review Answer: No Answer, Taken As Agreed. *Changed January 1, 2027:* Core builds Must Answer with the table. |
| Corrective Action, in Core | Directive, from this module |
| Investigation Finding and Investigation Issue | Legal Authority, as already approved in the [design](policy-and-directives.md#core-one-list-of-rules-to-cite) |

That's 5 columns. **Must Answer and the new value change an approved Core table.** Without them, an office that said nothing would look the same as one that agreed.

**Nothing is needed for exceptions.** Risk Acceptance already has the rule, the section, what it covers and its end date. Work to put a policy in place is an Action Item, which points to the directive with its own Regarding column.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Treasury](https://home.treasury.gov/about/general-information/orders-and-directives/td00-05):** a review every five years, and the directive stays in force meanwhile | Yes |
| Small edits that keep the signature and the date | Partly. An edit is its own version, with its own date. The signature and date it came from stay on the version before. |
| The lawyers clear every action | Yes, with Offices That Must Answer. Added by this test. |
| **[NASA](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_1400_001I_&page_name=Chapter5):** it expires after five years, with two extensions of a year and no third | Yes. Most Extensions was added by this test. |
| A canceled directive when nobody answers the last notice | Yes, but a person confirms it. The design asks for that. |
| A procedure needs a policy above it | Yes, with Needs A Higher Directive. Added by this test. |
| One answer can cover several comments | Yes |
| A meeting, and then a ruling, when two offices can't agree | Partly. Each office's answer is kept. The ruling goes in the timeline. |
| A waiver names the rule, its scope, how long, why and the risk | Partly. NASA lets one end at an event, and ours needs a date. |
| **[Oregon's corrections department](https://www.oregon.gov/doc/rules-and-policies/Documents/10-4-1-directive-development.pdf):** a temporary policy at once, with written reasons | Yes. Skipped Steps Reason was added by this test. |
| A status report to each owner every quarter | Yes, as a view or an email |
| **[The National Archives](https://www.oversight.gov/sites/default/files/documents/reports/2026-01/OIG%20Management%20Letter%20-%20FY25%20NARA%20Financial%20Statement%20Audit.pdf):** interim guidance becomes a real directive within a year | Yes, with Longest Temporary Months. Added by this test. |
| **[California](https://california.public.law/codes/penal_code_section_13650):** police post their policies online | Partly. It marks what's public. The website is a [portal's](../backlog.md#portals) job. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Salt Lake City police](https://le.utah.gov/interim/2025/pdf/00004565.pdf): fewer than half the staff had confirmed every policy | Yes. Late ones show by person, group and supervisor. |
| Policies that name positions and units that are gone | Yes, as a question in each review. Added by this test. |
| [Cape Coral](https://www.capecoral.gov/Documents/Government/City%20Auditor/Audit%20Reports/FY%202021/20-05%20Administrative%20Regulations%20Audit.pdf?t=202503210702180): 39 of 66 rules had no review date | Yes. One is required. |
| No proof that the lawyers or the unions saw a draft | Yes. Union Notice Needed was added by this test. |
| [Metro Transit police](https://www.lrl.mn.gov/docs/2026/mandated/261638.pdf): an old policy still online | Partly. A website that reads these records would show the right one. Nothing finds copies elsewhere. |
| No quiz or refresher after a change | No. That's a course in Learning. |
| [Unified Fire Authority, Utah](https://unifiedfireut.gov/wp-content/uploads/Policy-Management-Software-Solution-FINAL.pdf): who has signed, who hasn't, and when, for each version | Yes |
| What changed, compared with the last version | Yes, with Marked Up Document. Someone has to make it in Word. Added by this test. |
| Searching the full text of every policy | Partly. Dataverse can search files, and I haven't tried it. |
| A full export at any time | Yes, with the usual Dataverse export for the records. The files need a separate step. |
| Links between policies that update together | No |
| [MD Anderson, Texas](https://media.governmentnavigator.com/media/bid/1706914568_2024-02-02_AIS-BUS-01431-RFP.pdf): groups that follow the staff directory | Yes, with Entra Group ID. Added by this test. |
| Publishing without the usual steps, by a few people | Yes, with the reason kept |
| The approval history of any policy, open to all | Partly. Everyone sees who signed each version. Offices' answers on drafts stay with the policy office. |
| A glossary that updates in every policy | No. The text is in Word. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Two lists of offices on each type, in place of one setting for silence | NASA's lawyers have to answer, and other offices can be taken to agree |
| A Legal Amendment for the first version too | The Legal Authority holds only the latest document. Someone looking into an old complaint needs the text from that day. |
| Groups come from Microsoft Entra | The design gives new people the policies for their job. Core doesn't hold people's jobs, and this module shouldn't need the Workforce foundation. |
| A limited directive puts only its number and title in Core | All staff read Core's list |
| The reader can ask a question | Auditors say a tick doesn't show that anyone understood. This is a small step short of a quiz. |

## Library changes

The domain isn't in the library yet. Its outline gains four things:

| Process | Add |
| --- | --- |
| Draft and clear it | Which offices must answer, and which can be taken to agree |
| Issue it | The reason, when steps are skipped |
| Get it read | What changed, a question from the reader, and people who join later |
| Look at it again | Whether it matches the law, what people do, and today's offices |

## Decisions

Every decision is approved.

1. **Build the first round,** four tables, with these columns. *Approved.*
2. **Build the second round,** three tables, after the emailed question test passes. *Approved.*
3. **Use two lists of offices:** those that must answer, and those whose silence counts as agreement. *Approved.* This changes the approved design.
4. **Add Must Answer and No Answer, Taken As Agreed to Review Request.** *Approved.* This changes approved Core columns.
5. **Add a Legal Amendment for every version,** the first one included. *Approved.*
6. **Get each group's members from Microsoft Entra.** *Approved.* The other choice is to need the Workforce foundation, which knows each person's position.
7. **Keep limited directives out of Core,** except for the number and title. *Approved.*
8. **Make a small edit a new version,** and don't ask people to confirm it again. *Approved.*
9. **Add the 11 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse.** That includes reading a group's members from Entra, and names put together from other records.
- **Emailed questions.** The [test](staff-without-a-license.md#a-test-for-you-to-approve-later) hasn't run, and this is the design that needs it most. Every employee has to confirm.
- **Who can read a limited directive.** The document sits in Core's Document, which has its own access. Sharing both records with a whole group hasn't been tried.
- **Supervisors.** They should see who on their team hasn't confirmed, but the policy office owns those rows. An emailed list may be simpler than sharing them.
- **How many rows.** An agency with 5,000 people and 100 policies could have 500,000 confirmations. Someone has to decide how long to keep them.
- **Police accreditation.** Atlanta ties its policies to it, and I haven't read the standards.
- **Forms, views, roles and flows.** Those come with the build.
