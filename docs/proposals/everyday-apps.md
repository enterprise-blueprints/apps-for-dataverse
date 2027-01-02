# Proposal: Everyday apps

[Backlog](../backlog.md) · [List of domains](../domain-list.md) · [Design conventions](../design-conventions.md) · [IT services](it-services.md) · [Staff without a license](staff-without-a-license.md) · [Shared patterns and build order](patterns-and-build-order.md)

**Written January 1, 2027.** **The maintainer approved all ten decisions the same day.** Nothing here is built. These are first sketches, so they name tables but not columns. All four apps have columns since: [Request Tracker](request-tracker-columns.md), [Partner Relationships and Communications](partners-and-communications-columns.md) and [Event Management](event-management-columns.md), and all of them are approved. The [handoff](../handoff-extra-apps.md) says how to pick them up.

The domains cover work that belongs to government, such as permits, grants and appeals. But any department also takes requests, keeps up with other organizations, puts out news and runs events. This page asks which of that work deserves an app, and sketches six: requests, partners, communications, events, volunteers and ideas.

## In short

- **Build two and improve two.** Partner Relationships and Communications would be new. Request Tracker and Event Management exist and need work.
- **Volunteers is a real domain, not an everyday app.** It has its own law, and it needs background checks. It belongs on the [list of domains](../domain-list.md), and can wait.
- **Ideas doesn't need an app yet.** It can start as one kind of request. An agency that pays awards for savings would need more.
- **Start with Request Tracker.** It's the smallest, and nearly any office could try it.
- **Together they add 13 tables and drop one.** None of them should hold up the [build order](patterns-and-build-order.md#a-build-order).

## What counts as an everyday app

An everyday app passes all five tests:

1. **Most departments could use it,** whatever the agency does.
2. **Nobody's rights depend on it.** It doesn't decide a benefit, a license, a job or a penalty. Work that does needs a domain's rules and appeals.
3. **Microsoft 365 doesn't already do it well enough.** That leaves out booking rooms, simple surveys, personal task lists and storing files.
4. **It needs only Core and the Shared features.**
5. **It stays small,** at about ten tables or fewer.

| App | Most departments | No rights at stake | Not in Microsoft 365 | Only Core and Shared | Small | Answer |
| --- | --- | --- | --- | --- | --- | --- |
| Requests | Yes | Yes | Yes | Yes | 4 tables | **Improve Request Tracker** |
| Partners | Yes | Yes | Yes | Yes | 5 | **New** |
| Communications | One office, serving all | Yes | Yes | Yes | 5 | **New** |
| Events | Yes | Yes | Partly | Yes | 9 | **Improve Event Management** |
| Volunteers | Some | Partly: screening can turn someone away | Yes | No, it needs Vetting Request | 5 | **Make it a domain, and wait** |
| Ideas | Yes | Partly: some states pay awards | Partly | Yes | 4 | **Start as a kind of request** |

**They aren't a fifth layer.** Each is an ordinary module in the Domains layer, so the [rules](../design-conventions.md#small-modules-in-layers) don't change, and none of them depends on another. They'd sit in `administrative/`, and Request Tracker would move there from `operations/`, which is [due to empty out](../domain-list.md#decisions) anyway.

**They stay out of the library.** It describes areas of work with their own people, records and rules, and these don't qualify.

## Requests

**Any office can take in a request, decide who handles it, and show where it stands.**

### What goes wrong

[Las Vegas's auditor](https://files.lasvegasnevada.gov/city-audits/Audit-of-Office-of-Communications-Print-Shop-and-Mail-Room-Operations-(CO003-1617-06).pdf) looked at the city's print shop in 2017. Staff filled in a paper form, and the shop typed it in again. Managers couldn't readily see:

- where a job stood, or which jobs were waiting
- each job's deadline, and whether it was met
- how many days a job took
- which jobs went to an outside printer, and why

**That list is a good test for this app,** because it would suit almost any office that does work for others.

### What we have

Request Tracker has two tables. Request has 57 columns of its own, and Request Type has 22.

- **The people who act are contacts, not users.** That includes the approver and the default person assigned. Our [rule for people](people.md) says those should be users, because the app assigns work to them.
- **Hours to complete are typed in.** They should be worked out from the dates.
- **Every kind of request asks the same things.** A video needs a budget and a start date, as [Las Cruces](https://lascruces.gov/video-production-request-form/) asks. A data request needs neither.

### The tables

*Added January 1, 2027:* the [columns](request-tracker-columns.md) are written and approved.

| Round | Table | What it holds | Where it comes from |
| --- | --- | --- | --- |
| 1 | Request Type | One thing an office does for others: who handles it, who approves it, how many days it should take | Kept, with fewer columns |
| 1 | Request | One request: who asked, for which office, what they need and by when, who has it, and how it ended | Kept, with fewer columns |
| 2 | Request Question | One extra question a type asks, in order, and whether it's required | New |
| 2 | Request Answer | One answer, on one request | New |

**Reused, not rebuilt:** Action Items for the steps, Core's [Review Request](core-columns.md#review-request) for another office's opinion, and the usual four columns for an approval.

### Rules to build in

1. **Keep the first due date.** If the date moves, say why.
2. **Say when work goes outside the office, and why.**
3. **Let the person who asked say whether it's done,** as [IT services](it-services.md#rules-to-build-in) will.
4. **Send a request elsewhere without losing it.** It closes as sent on, with the other office's name and number.
5. **Keep sensitive matters out.** A complaint, a medical need or a pay problem belongs in the module made for it.
6. **Know when to stop.** When a kind of request needs its own tables, it has outgrown this app.

**The boundary stays where it was approved.** IT, facilities, HR, public records and letters to leaders [keep their own requests](it-services.md#decisions). This app is for offices with no module, such as a data team, a print shop or a policy office.

**Most people who ask won't have a license.** They'd use a form, and get an email when something changes, as in [staff without a license](staff-without-a-license.md). That approach still needs its test. Seeing a list of your own requests waits for the staff website.

## Partners

**Staff can see which organizations the agency works with, who knows them, and what each side promised.**

### What goes wrong

[Washington's Department of Commerce](https://www.commerce.wa.gov/wp-content/uploads/2018/12/COM-12220-12-19-2018.docx) described it well in a request for proposals in December 2018:

- It has over 100 programs, and many of them deal with the same local governments and nonprofits. The programs rarely coordinate.
- It wanted to know which contacts it has at each organization, and what's going on with them at any time.
- Its outreach staff had no good way to record what they heard, or to make sure a program followed up.
- It wanted to see which parts of the state were being missed.

**It wanted to avoid one thing, and so should we:** stretching this kind of system to cover every process.

**That's the best evidence I found, and it's one agency.** [Tulsa's 2025 request](https://cityoftulsa.org/media/28516/rfp-26-901-constituent-relationship-management-software.pdf) sounds similar but is for what residents ask and tell the city council. That's Contact Center and community service requests.

### What we have

Core has Account for the organization, Contact for the person, and Agreement for what was signed. Nothing says which office looks after the relationship.

### The tables

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Partner Relationship | One office's work with one organization: the purpose, how active it is, who looks after it, and when to review it. Two offices that work with the same organization have one each, so they can find each other. *Changed January 1, 2027:* it also says what kind of partner this is, the main region it covers, and the [initiative](what-agencies-are-buying.md#partners) it's part of. |
| 1 | Partner Role | One person's part at an organization, such as director or grants contact, with dates |
| 1 | Partner Commitment | One promise, by us or by them: what, by when, and whether it was kept |
| 2 | Partner Topic | The list of subjects an agency cares about, such as housing or broadband |
| 2 | Partner Coverage | One more topic or place that a partner covers, which shows the gaps |

**Meetings, calls and emails need no table.** Dataverse's own activities can point to the relationship, and they work with Outlook.

**Grants, contracts and agreements stay in their modules.** They already point to the same Account, so an agency can show them on the organization's page.

### Rules to build in

1. **Write down the business, not the person.** The federal Privacy Act [limits records](https://sourcebook.acus.gov/wiki/Privacy_Act/view) about how people use their First Amendment rights, such as their politics or who they associate with. Many partners are advocates, so this will come up.
2. **Assume every note could be released** under a public records law. Show that reminder on the form.
3. **Leave out an organization's bid or application while it's being decided.** Those talks belong in Acquisition or Grants.
4. **Hand it over when someone leaves.** List their relationships and open promises for the next person.
5. **Ask once a year whether a relationship is still active.**
6. **Don't rate a partner's influence.** It's an opinion, and rule 2 applies to it.

**Who sees what needs a decision.** The point is for offices to find each other, so everyone who uses the app should see that a relationship exists and who looks after it. Notes and meetings stay with the office. Our [security rules](../design-conventions.md#security-roles) don't let a role read work records across the agency, so this would be an exception.

## Communications

**A communications office tracks press questions, and everything it plans to make or publish.**

### What the rules say

I found no general law on tracking press questions. Agencies write their own rules:

| Who | Rule |
| --- | --- |
| [Library of Congress](https://www.law.cornell.edu/cfr/text/36/701.1) | Staff send press questions to the Public Affairs Office, and tell it promptly about any contact that matters |
| [Moreno Valley, California, 2025](https://moval.org/departments/media/flipbooks/2025-CommunicationsPlan/files/basic-html/page17.html) | Most work starts with a request form. A division manager approves it first. Public health, safety and emergencies go ahead of everything else. |
| [Las Cruces, New Mexico](https://lascruces.gov/video-production-request-form/) | Allow three to five weeks for a video. Work with no funding waits until no funded work is under way. |

### What we have

Nothing. The [list of domains](../domain-list.md#part-of-another-domain) puts public information inside Contact center. That fits answering the public. It doesn't fit a reporter with a deadline this afternoon, or a plan for next month's news.

### The tables

| Round | Table | What it holds |
| --- | --- | --- |
| 1 | Press Question | One question from a reporter: the outlet, the deadline, who's finding the answer, what we said, who cleared it, and when it went out |
| 1 | Communication Item | One thing to make or publish, such as a release, a post, a video or a flyer: who asked, who it's for, when it's needed, and where it stands |
| 2 | Communication Plan | A campaign or announcement that groups several items, with its goal and audience |
| 2 | Communication Channel | The list of places the agency publishes, and who runs each one |
| 2 | Communication Posting | One item on one channel: when it's planned, when it went out, and the link |

**A request for design work is a Communication Item that hasn't been accepted yet.** So this app doesn't need Request Tracker, and an office can use either one alone.

**Reused, not rebuilt:** Review Request for clearance, which already has Communications as a type, and Core's Document for the text.

**What stays out:** designing, scheduling posts and counting clicks. Other tools do those.

### Rules to build in

1. **Show the reporter's deadline first,** with the time, not only the date.
2. **Record the answer exactly as it was sent,** and lock it.
3. **Never rate a reporter,** or keep notes on their views. Record the question and the answer.
4. **Accept a request before promising a date.**
5. **Say why urgent work went ahead.**

## Events

**Staff can plan a conference, a town hall or an open house, and show what it cost.**

### What the rules say

Federal conferences have rules about money:

- Each year, an agency [publishes](https://trumpwhitehouse.archives.gov/sites/whitehouse.gov/files/omb/memoranda/2012/m-12-12_0.pdf) every conference it sponsored that cost it more than $100,000: the cost, the place, the date, how it helped the mission, and how many people it paid for.
- Above $500,000, a named official has to approve it in writing. The 2012 memo banned that spending without a waiver, and a [2016 change](https://www.slideshare.net/slideshow/m1708/69821040) eased it. That link is a copy, not the official page.
- For fiscal year 2013, [Congress also required](https://www.energy.gov/management/articles/hr-933-consolidated-and-further-continuing-appropriations-act-2013-pub-l-113-6) a notice to the inspector general within 15 days of any conference that cost more than $20,000. I didn't check later years.

### What we have

Event Management has nine tables, and most of the parts are there. Two gaps stand out:

- **It can't say what an event cost.** It records fees and sponsors' money, but no spending.
- **Event Request was never filled in.** It has a name and a link to the event, and nothing else.

### The changes

| Change | Why |
| --- | --- |
| Add Event Cost: one planned or actual cost, its kind and amount | Every rule above starts with the total |
| Add to Event: the purpose, the approval, and how many people the agency paid for | The yearly report needs them |
| Drop Event Request | An event that hasn't been approved is the request |
| Take the fee columns off Event Participant | Fees and Debts collects money |
| Ask the ethics office about each sponsor, with a Review Request | A sponsor may also want a contract, a permit or a grant |

Event, Event Type, Session, Session Participant, Participant, Sponsor, Track and Entry all stay.

### Rules to build in

1. **Warn before the limit, not after.** The limits are data, because each agency has its own.
2. **Delete food and access needs soon after the event.** They can reveal a religion or a health condition, so only the organizers should see them.
3. **Count people without collecting names** when an event has no sign-up.

**What stays out:** public meetings of a board (Boards and Commissions), classes for staff (Learning), and recreation classes (Recreation programs).

## Volunteers and interns

**This one fails the tests, and that's useful to know.** I'd suggested it as an everyday app. The rules say it's a domain.

### What the rules say

| Who | Rule |
| --- | --- |
| Federal agencies | They [can't accept free work](https://www.law.cornell.edu/uscode/text/31/1342) unless a law allows it or there's an emergency. They [may accept students](https://www.law.cornell.edu/uscode/text/5/3111) who are enrolled at least half-time, with the school's permission, unpaid, and not in place of an employee. |
| State and local agencies | A volunteer [works freely and without pay](https://www.law.cornell.edu/cfr/text/29/553.101). An agency's own employee can't volunteer to do the same type of work they're paid for. [Expenses and a small fee](https://www.law.cornell.edu/cfr/text/29/553.106) are allowed. |

### What goes wrong

[Fort Worth's auditor](https://www.fortworthtexas.gov/files/assets/public/internal-audit/documents/fy2021/2021-9-30-volunteer-and-intern-recruitment-audit.pdf) reported in 2021:

- **The system didn't match reality.** For 2020, it held 1,626 fewer volunteers and 552,309 fewer hours than the department reported, because not every office used it.
- **Background checks couldn't be confirmed.** Of 770 volunteers on the list of checks, only 337 were in the system.
- **Two policies disagreed** about who needs a check.
- **HR might not know about unpaid interns.** Paid interns went through normal hiring, and the auditor found no problems there.

### What I'd do

**Add Volunteer programs to the list of domains, at priority 3.** Three things argue for waiting:

- **Good products are cheap.** Fort Worth paid $4,185 in 2020 for up to 9,000 volunteers.
- **Volunteers need a website** to sign up and log hours, so it depends on the [portals](portals.md).
- **It needs the Workforce foundation.** Its [Vetting Request](positions-hiring-vetting-columns.md#vetting-request) already covers volunteers.

**A first sketch, for whoever designs it:**

| Table | What it holds |
| --- | --- |
| Volunteer Program | One program, who runs it, and what it requires, such as a check or a minimum age |
| Volunteer Opportunity | One kind of work, with its description and how many people it needs |
| Volunteer Application | One person's offer to help, and the answer |
| Volunteer Placement | One person in one opportunity, with dates, the supervisor, and a school's or parent's permission |
| Volunteer Hours | Hours given, and who confirmed them. Check first whether Core's Time Entry fits. |

**Paid interns stay in Hiring and Personnel.** An unpaid student is a volunteer with a school's permission.

## Ideas

**Staff suggest a better way to do something, and someone answers.**

### What the rules say

Some states run this by law, and pay for savings:

| State | How it works |
| --- | --- |
| [Tennessee](https://www.tn.gov/content/dam/tn/hr/documents/ESAP_ProcessingSteps.pdf) | Staff send ideas through a Power App. An evaluator should answer within 30 days, and a team decides. The agency tracks savings for a year and pays 15 percent, up to $100,000. Ideas that improve safety or service can earn recognition instead. |
| [Washington](https://apps.leg.wa.gov/rcw/default.aspx?cite=41.60.041) | An award is the smaller of $10,000 or 10 percent of the first year's net savings |

**Tennessee already does this on Microsoft's platform,** which shows it can work.

### What I'd do

**Start with a request type called "Idea" in Request Tracker.** It already gives each idea an owner, a due date and an answer. That's enough for an agency that pays nothing.

**Build a module only when an agency with an award program wants one.** It would have four tables:

| Table | What it holds |
| --- | --- |
| Staff Idea | The problem, the idea, who sent it and what was decided |
| Idea Evaluation | One evaluator's view: whether it would work, what it would cost and save, and any harm |
| Idea Saving | What was saved in one period, who checked it, and how |
| Idea Award | The money or recognition, the rule used, who approved it, and when it was paid |

**Two rules hold either way.** Every idea gets an answer with a reason. And a report of fraud or danger isn't an idea, so the form should point to the hotline or the safety report.

## What it costs, and when

| App | Tables today | Added | Dropped | Needs first |
| --- | --- | --- | --- | --- |
| Request Tracker | 2 | 2 | 0 | Nothing for round 1, except Review Request (step 4) for another office's opinion |
| Partner Relationships | 0 | 5 | 0 | Nothing beyond Core |
| Communications | 0 | 5 | 0 | Review Request, in step 4 |
| Event Management | 9 | 1 | 1 | Fees and Debts (step 2) and Review Request (step 4) |
| **Total** | **11** | **13** | **1** | |

**I'd build them in that order, between other steps.** Each is a small, separate piece of work. None should go ahead of a step in the build order unless an agency asks for it.

**Request Tracker is also a good first trial.** Nobody at an agency has [reviewed our work](../overview.md#what-we-dont-know-yet) yet. Asking an office to try two tables is a much smaller favor than asking it to try Hiring.

## Decisions

Every decision is approved. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Accept the five tests** for an everyday app. *Approved.*
2. **Keep them as ordinary modules** in `administrative/`, and out of the library. *Approved.*
3. **Improve Request Tracker,** and build it first. *Approved.* This changes the December 29 decision to leave it as it is.
4. **Add Partner Relationships,** with five tables in two rounds. *Approved.*
5. **Let everyone who uses that app see which relationships exist** and who looks after them, but not the notes. *Approved.* This is an exception to our security rules. It also covers the people at each partner and their roles, since [the columns](partners-and-communications-columns.md#decisions) were approved.
6. **Add Communications,** with five tables in two rounds. *Approved.* This takes press and publishing work out of Contact center. Answering the public stays there.
7. **Improve Event Management,** and keep it for good. *Approved.* This settles the December 30 decision to keep it for now.
8. **Add Volunteer programs to the list of domains** at priority 3, for both projects. *Approved.*
9. **Start Ideas as a request type,** and build a module only when an agency with an award program wants it. *Approved.*
10. **Fit them between steps** of the build order. *Approved.*

## What hasn't been checked

- **Whether agencies want these.** I found one strong request for partners. I found no request for software to track press questions, and none for a general request app.
- **Finished products.** Many exist for all six, and I compared none of them.
- **Advisory committee law.** An agency that regularly asks the same outside group for advice may have to follow it. A lawyer should look at this before Partners is built.
- **The Privacy Act's own wording** on First Amendment records. I read summaries of it. State laws may differ.
- **Whether the conference rules still apply.** I read the 2012 memo, a copy of the 2016 change and the 2013 law, and nothing newer.
- **Laws that let certain federal agencies use volunteers,** such as those with parks. I only read the general ones.
- **Election rules on what a city can publish.** Moreno Valley's plan mentions California's.
- **Accessibility and translation** of what Communications publishes.
- **Gamification.** It also has no domain, and this page leaves it alone.
- **Anything in Dataverse.** Nothing here was tried.
