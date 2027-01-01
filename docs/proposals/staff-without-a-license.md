# Proposal: staff without a license

[Backlog](../backlog.md) · [Internal controls](internal-controls.md) · [Strategic planning](strategic-planning.md) · [Policy and directives](policy-and-directives.md) · [Workplace safety](workplace-safety.md) · [IT services](it-services.md) · [Shared patterns and build order](patterns-and-build-order.md)

**Written December 30, 2026, for the backlog.** **The maintainer approved its recommendations on December 30, 2026.** Nothing here is built or tested. Five designs need something small from nearly everyone in an agency. Most of those people would have no license to open the apps. This page compares the ways to reach them, and plans a test.

It isn't legal or purchasing advice. Prices are Microsoft's list prices for businesses. I found no government prices.

## In short

- **Yes, it can be done, and cheaply.** Send a question by email, or give people a form. A flow writes the answer into the app.
- **License the flow, not the people.** Microsoft's guide and its FAQ both allow this with a Power Automate Process license, listed at $150 a month.
- **Don't do it with an ordinary license and hope.** Microsoft calls that a violation in some cases, and its own two documents disagree about others.
- **Add one shared table, Staff Question,** to Process Automation. All five designs can use the same few flows.
- **A form or an email can't show someone their own records.** That takes a license or a website, so it belongs with the portals.
- **Teams messages come last.** The usual way to send them doesn't work in Microsoft's government cloud.

## What each design needs

| Design | What staff do | How many, how often |
| --- | --- | --- |
| [Policy and directives](policy-and-directives.md#rules-to-build-in) | Confirm they've read a policy | Everyone, a few times a year |
| [Internal controls](internal-controls.md#rules-to-build-in) | Answer two short questions about a control | 548 people a year in South Dakota |
| [Strategic planning](strategic-planning.md#rules-to-build-in) | Enter one number | Perhaps dozens, each quarter |
| [Workplace safety](workplace-safety.md#rules-to-build-in) | Report an injury or a danger, and hear back | Anyone, at any time |
| [IT services](it-services.md#rules-to-build-in) | Ask for help, and see where it stands | Everyone, often |

**These are two different jobs.** In the first three, the app asks and a person answers. In the last two, the person starts it.

## What Microsoft's rules say

There are two sources, and they don't quite match: the [licensing guide](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/bizapps/PowerPlatformLicensingGuide.pdf) for December 2026, and the [Power Automate FAQ](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/faqs).

| Question | The guide | The FAQ |
| --- | --- | --- |
| Does someone need a license to put data in through a form or a flow? | Yes. Anyone who puts data in or views it, "directly or indirectly", must be licensed. | Not always. Someone who adds an item to a list that starts a flow doesn't need one. |
| What if the flow then emails that person? | The same | Then they do, because they get something from it. Skipping it is a violation. |
| What if someone only answers an approval request? | Not mentioned | They don't need a Premium license |
| What if the flow has a Process license? | It can serve the whole organization without licensing each person | Nobody using the flow needs a license |

**The last row is the one to build on,** because both sources agree. It also covers the case that catches people out: someone reports a hazard, and the flow writes back to thank them.

**One thing still needs an answer from Microsoft.** The FAQ says a Process license doesn't replace the license for an app when a flow works on that app's data. It says this about people who run the flow themselves. Someone filling in a form doesn't, but I'd want that in writing before an agency relies on it.

**A flow owned by an app registration needs a Process license anyway,** or a licensed person named on it. Microsoft recommends that kind of owner over a shared account.

## The choices

The cost column is for 548 people, to match South Dakota.

| Way | Good for | Not good for | Cost a month |
| --- | --- | --- | --- |
| **Approval email.** The person picks an answer in the email or in Teams. | Confirming, yes or no, a few choices with a comment | Numbers, several questions, people outside the agency | $150 for the flows |
| **Microsoft Forms.** The person opens a link or scans a code. | Reports, numbers, several questions, answers with no name | Showing anything back | $150 for the flows |
| **Teams card** | Quick answers | Government cloud, for now | $150 for the flows |
| **Staff website,** in Power Pages | Seeing your own requests, policies and access | One quick answer | $1,200, or $4 for each person who signs in |
| **Pay for each use** of one app | People who come back a few times a year | Everyone, often | $10 for each person who opens it that month |
| **Power Apps Premium** | People who work in the apps | Everyone else | $10,960, at $20 each |

**One Process license may go a long way.** The FAQ says up to 25 flows can share one, if they're put in a group. The guide says each main flow needs its own, so the $150 could be several times that. It's still far below a license for each person.

**A cheaper license may be gone.** The [Power Platform FAQ](https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq) still lists one at $5 a person for each app. The December guide offers that only as pay for each use.

## What I'd recommend

| Need | Use |
| --- | --- |
| Confirm a policy | Approval email with one answer: "I've read it" |
| Answer about a control | Approval email with a few answers and a comment |
| Enter a number | A form link, or pay for each use |
| Report a danger or an injury | A form, with a code to scan on the wall |
| Ask IT for help | A form, then an email when something changes |
| See your own requests and access | A staff website, later, with the portals |

**The first five need no website.** An agency can start with one Process license and the Microsoft 365 it already has.

**The exit survey can use a form too.** The [Separations design](separations-and-retirement.md) worries that Dataverse records who created each answer. A form that doesn't ask for a sign-in avoids that.

### One shared table: Staff Question

*Changed December 30, 2026:* it also replaces Process Automation's [Interactive Prompt and Interactive Response](table-review.md#tables-a-shared-one-already-covers), which were never filled in.

*Added December 31, 2026:* its [columns](internal-controls-columns.md#staff-question) are written and wait for review.

**Staff Question** would hold one question sent to one person:

- who was asked, what was asked, and what kind of answer it wants
- the record it's about, and the module it came from
- when it was sent, when it's due, and when they were last reminded
- the answer, the comment, who gave it and when

A module adds the question, and shared flows send it, remind people and record the answer. The module then copies the answer to its own record.

**Why share it?** Three designs need the same columns, and the gain is real. One set of flows means one license, one place to fix a problem, and one list of who hasn't answered. It also stops a person from getting three reminders on the same morning.

**Why not Core's Action Item or Review Request?** An Action Item is work to do and has no answer. A Review Request goes to an office for its opinion, and the people there have a license.

**It goes in Process Automation,** next to the other shared flows. Modules can already depend on it.

**Reports from staff don't need a table.** Each form's flow creates the hazard or the IT request directly.

## Rules to build in

1. **Send one approval to each person.** Microsoft warns that an approval with custom answers [can fail](https://learn.microsoft.com/en-us/connectors/approvals/) when it goes to many people who must all reply.
2. **Don't leave a flow waiting.** A flow [stops after 30 days](https://learn.microsoft.com/en-us/power-automate/limits-and-config). Send the question in one flow and pick up the answer in another.
3. **Pace a big mailing.** Each flow can create 50 approvals a minute, so 5,000 people take under two hours.
4. **Choose the flows' owner with care.** Every approval email shows that name.
5. **Record who answered, not only who was asked.**
6. **No answer is no answer.** Never count silence as a yes.
7. **Keep anything sensitive out of the message.** Emails get forwarded. Never put a name or an injury in one.
8. **Copy the answer, then delete it from the form.** Otherwise there are two copies to protect and keep for the right time.
9. **Leave a way in for people with no email,** such as road crews. A supervisor can enter it, and the record says so.
10. **Offer a form with no sign-in only where names don't matter.** Anyone can fill it in, so someone has to check for junk.

## What this doesn't solve

- **People who work in the apps** still need a license, such as supervisors writing appraisals.
- **Long or private filings,** such as a financial disclosure. Those need a page where people can save, come back and see what they sent.
- **Government cloud.** Microsoft says the usual way of sending Teams cards [doesn't work there](https://learn.microsoft.com/en-us/connectors/teams/). It says to send them as a person instead, and I don't know how well that works for answers.

## A test, for you to approve later

It needs a development environment, one Microsoft 365 account with no Power Apps or Power Automate Premium license, and about six flows that would be thrown away.

| # | Try | It passes if |
| --- | --- | --- |
| 1 | Send that account an approval with one answer | They answer from the email, and the row shows who and when |
| 2 | Send one with three answers and a comment | Both reach the row |
| 3 | Send a form link that carries the question's number | The number arrives, and the person can't easily change it |
| 4 | Report a hazard with a form, signed in and not | A row appears, with a name only when they signed in |
| 5 | Send one, let the flow end, and answer the next day | The second flow picks it up |
| 6 | Send 200 at once | None are lost, and the time matches the limit |
| 7 | Answer the same question twice, and answer for someone else | Only the first right answer counts |

**The flows need a Process license or a Premium owner while we test.** I haven't checked whether Microsoft offers a trial of the first. The test wouldn't prove anything about government cloud. Someone with a government tenant would have to repeat tests 1 to 4.

## What it does to the patterns and the build order

- **A new shared record:** a question for someone outside the app, in Process Automation.
- **Five designs stop waiting,** once the test passes.
- **Build Staff Question with the first module that needs it.** In today's order that's Internal Controls, step 12, in its third round.
- **The staff website joins the portals.** IT services needs it most.

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Use emails and forms first,** and leave Teams cards for later. *Approved.*
2. **Tell agencies to put a Process license on these flows.** *Approved.* Don't rely on the cases where Microsoft's two documents disagree.
3. **Add Staff Question to Process Automation.** *Approved.* The other choice is for each module to send its own.
4. **Let each form create the module's record directly,** with no shared table for reports. *Approved.*
5. **Put the staff website with the portals,** not in the modules. *Approved.*
6. **Use a form for the exit survey.** *Approved.*
7. **Run the test before building any round that depends on it.** *Approved.*

## What hasn't been checked

- **Anything in practice.** This all comes from reading Microsoft's pages.
- **Government prices and features.** Microsoft's page points to a separate file, which I didn't open.
- **Whether a form link can carry the question's number.** I believe it can, and test 3 checks it.
- **How accessible the emails and forms are** for people who use a screen reader.
- **Microsoft's answers** on whether flows can share a Process license, and whether a form that feeds an app's data needs anything more than the flow's license.
- **What agencies already do.** I didn't look for one that works this way.
