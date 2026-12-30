# Proposal: portals

[Backlog](../backlog.md#portals) · [Public services](public-services.md) · [Regulatory](regulatory.md) · [Staff without a license](staff-without-a-license.md) · [Records Management](../../features/records-management/DESIGN.md) · [Shared patterns and build order](patterns-and-build-order.md)

**Written December 30, 2026, for the backlog.** **The maintainer approved its recommendations on December 30, 2026.** Nothing here is built or tested, and no repository exists. The maintainer decided on December 29 that public websites are a separate kind of app. This page answers the four questions the backlog said to settle first.

**A portal** is a website for people who don't work in the apps: residents, businesses, contractors, board members, and staff without a license.

## In short

- **Never let an anonymous visitor read Dataverse.** That's how a gang has been stealing data from Power Pages sites since the middle of 2026. Publish a separate copy of what's public instead.
- **Use Power Pages for what people sign in to do.** It handles sign-in and permissions, which are the hardest parts to get right.
- **Give each agency one website, not one for each module.** That's better for people, and Microsoft charges for each site.
- **Keep it in its own repository, `portals-for-dataverse`.** The modules never depend on it.
- **Start with Public Records.** It's the first new module in the build order, and it needs a bit of everything.

## What the designs ask for

The backlog has 15 rows. Sorted by what people do, they're four different jobs:

| Job | Areas | Sign in? |
| --- | --- | --- |
| **Read** what's public | Boards' agendas and minutes, released records, goals and results, audit recommendations, policies, license lookup, surplus property, shelters, systems that use AI | No |
| **Send** something once | A records request, a letter to an official, a claim, a report of damage or danger, an offer to volunteer | No, but give a number, and email the status when asked |
| **Follow** your own things | Permits and licenses, a records request, surplus you asked for, your own IT requests | Yes |
| **Work** with the agency | Contractors updating security weaknesses or confirming equipment, representatives in an EEO complaint, board members, officials filing disclosures | Yes, by invitation |

**Reading is the largest group and the easiest.** It's also the one where most of the harm has happened, because it tempts people to open the database to everyone.

## What the rules say

| Topic | Rule |
| --- | --- |
| Accessibility, state and local | Websites have to meet [WCAG 2.1, Level AA](https://www.ada.gov/resources/2024-03-08-web-rule/). The date [moved in April 2026](https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web) to April 26, 2027 for governments serving 50,000 people or more, and April 26, 2028 for smaller ones and special districts. |
| Work done by a vendor | It counts as the government's own. A portal built from this project would have to pass. |
| Federal records requests | If a request takes over ten days, the person gets a number and can [check its status](https://www.justice.gov/oip/freedom-information-act-5-usc-552) by phone or online, with an estimated finish date |

**The first deadline is four months away.** A portal can't treat accessibility as a later round.

## What goes wrong

**Open permissions.** In 2026, the [Financial Industry Regulatory Authority](https://www.finra.org/rules-guidance/guidance/cybersecurity-alert-threat-actors-targeting-firms-via-microsoft-power-pages) warned about a group called ExfilSquad. It looks for Power Pages sites where the role for anonymous visitors can read too much, then copies the tables and demands a ransom. Its victims include governments. The alert describes a setup mistake, not a flaw in the product. Researchers had [warned about the same mistake](https://cyberscoop.com/microsoft-power-pages-misconfiguration-appomni/) before.

**A list of links.** [Washington State](https://watech.wa.gov/sites/default/files/2024-10/WA%20Resident%20Portal%20Roadmap%20Executive%20Summary%20-%20Final%20-%202024-10-15.pdf) looked at 18 states' portals in 2024 and found few real ones. The most common feature was a search with links to each agency. Half had no single sign-in, two-thirds couldn't translate, and three-quarters had no online forms or notices.

**The website and the back office drift apart.** The same study says South Dakota's portal isn't fully connected to its agencies' systems, so nobody can trust it as the official record.

**What residents complain about** isn't mainly the website. Washington's top complaint was customer service, and trouble with websites came fifth. A portal helps most by answering "where is my request?"

## What to build it with

| Choice | Good | Bad |
| --- | --- | --- |
| **Power Pages, ordinary pages** | Sign-in, permissions and forms are built in. An agency can edit it. It [ships in a solution](https://learn.microsoft.com/en-us/power-pages/configure/power-pages-solutions), like the modules. | Pages look alike, and changes are harder to review in GitHub |
| **Power Pages, [our own code](https://learn.microsoft.com/en-us/power-pages/configure/create-code-sites)** | The same sign-in and permissions, with real source code we can test | An agency needs a developer to change it. Search engines read it poorly. |
| **Our own website, connected to Dataverse** | Full control | We'd write the sign-in and permissions ourselves, and people outside the agency would [still need a license](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/bade/documents/products-and-services/en-us/bizapps/PowerPlatformLicensingGuide.pdf) |
| **A published copy** on any website | Nothing to break into, cheap, fast, and easy to search | Read only, and as old as the last copy |

**I'd use two of them together:** a published copy for reading, and ordinary Power Pages for everything else. Our own code is the fallback if ordinary pages can't be made accessible, or can't be kept in GitHub.

**What it costs an agency:** the [list price](https://learn.microsoft.com/en-us/power-platform/admin/powerapps-flow-licensing-faq) is $200 a month for each 100 people who sign in, and $75 for each 500 who don't. That's for each website, which is another reason to have only one. People who only read a published copy elsewhere don't count.

## How it keeps data safe

1. **Turn off anonymous reading for the whole site.** Microsoft has [one setting](https://learn.microsoft.com/en-us/power-pages/security/disable-anonymous-access) for this, and it overrides mistakes made on single tables. People can still send in a form.
2. **Publish only what someone approved.** Records Management already has a Public Release with an approval, editions and a withdrawal. The copy is made from that.
3. **A person sees a row only if it's theirs.** Each table a portal shows needs a path to that person's Contact.
4. **Never show a table's private columns.** The portal gets a short list of columns for each table, and everything else stays hidden.
5. **Test it as a stranger.** Before each release, a script tries to read every table without signing in, and again as the wrong person. Any answer stops the release.

## Signing in, and who you are

**Power Pages keeps its users as Contacts.** That matches our rule that every person is a Contact. The danger is matching someone to the wrong one.

- **Don't match on an email address alone.** Families share them, and so do offices.
- **Someone new gets a new Contact.** Staff merge duplicates later.
- **Someone already on file gets an [invitation](https://learn.microsoft.com/en-us/power-pages/security/invite-contacts)** with a code, sent the way the agency already reaches them.
- **Turn off open sign-up** where only invited people belong. If it's left on, anyone can [get in without a code](https://learn.microsoft.com/en-us/power-pages/security/authentication/configure-site).
- **Let each agency choose the sign-in service.** Power Pages accepts the common standards, so a state's own service should work.

**Acting for someone else is still open.** A contractor applies for a homeowner, a lawyer writes for a client, and an office manager renews ten licenses. Several designs will need to say who may act for whom, and until when. I'd design that with Regulatory, which needs it most.

## One repository, one website, many parts

**`portals-for-dataverse` would hold:**

- **A shell:** the menu, the sign-in, the look, the translations and the safety tests.
- **A part for each area,** such as Public Records or Permits, which an agency can leave out.
- **The publishing job** that copies approved releases.
- **A list of module versions** each part needs. The shell checks it at installation.

**Why not keep it here?** The tools, the tests and the risks are different, and most agencies will install modules without a website. The cost is keeping two repositories in step. The library and the apps already work that way.

**When a portal needs a new column,** the module gets it first, through the usual review. The portal never adds its own columns to a module's tables.

## What order

| Step | Part | Needs |
| --- | --- | --- |
| 1 | The shell, the publishing job and the safety tests | Records Management, which is built |
| 2 | **Public Records:** ask, get a number, check the status, collect the records | The Public Records module, step 2 of the [build order](patterns-and-build-order.md#a-build-order) |
| 3 | **Reading pages:** boards, goals, policies, audit recommendations, AI systems | Each module, as it's built |
| 4 | **Permits, inspections and licenses,** with payment | Regulatory, Fees and Debts, and the answer on acting for someone else |
| 5 | **The staff site:** your requests, policies and access | IT services. It's a second website, because staff and the public shouldn't share one. |
| 6 | The rest, when an agency asks | Their modules |

**The Public Records design had a gap:** it never said what the requester sees. *Changed December 30, 2026:* a [proposal](public-services.md#what-the-requester-sees) covers it and waits for the maintainer.

## Rules to build in

1. **Nothing needs an account unless it has to.** Someone can ask for records or report a danger without one.
2. **Say what happens next, and by when,** on every confirmation.
3. **Use the public's words for a status.** "We're looking for the records" is better than "Search".
4. **Write once, translate with care.** Keep the words apart from the code, and mark what a machine translated.
5. **Work on a phone first.**
6. **Save long forms** as people go.
7. **Keep a way to do it by phone, mail or in person.**
8. **Try each part with real people** before release, including someone who uses a screen reader.

## A test, for you to approve later

It would be a throwaway site in a development environment, with made-up data.

| # | Try | It passes if |
| --- | --- | --- |
| 1 | Turn off anonymous reading, then ask for every table without signing in | Nothing comes back, and a form still goes through |
| 2 | Sign in as one person and ask for another's request | Nothing comes back |
| 3 | Put the shell and one part in two separate solutions | The part installs, updates and comes out without harming the shell |
| 4 | Save the site to GitHub and build it again from there | It's the same site |
| 5 | Check a form, a list and a page for accessibility, by tool and by hand | They pass, or we know exactly what to fix |
| 6 | Invite a Contact who's already on file | The account links to that Contact and no copy is made |

**Test 3 matters most.** If parts can't be installed separately, each area has to be a page an agency turns on or off instead.

## Decisions

Every decision is approved except the last, which waits for the Regulatory portal. New tables, columns and choices still go to the maintainer for review before anything is built.

1. **Never let anonymous visitors read Dataverse.** *Approved.* Publish a copy instead.
2. **Use Power Pages with ordinary pages** for everything that isn't reading. *Approved.* Our own code is the fallback.
3. **Keep portals in their own repository,** created only when the test is approved. *Approved.*
4. **Build one public website with a part for each area,** and a second one for staff later. *Approved.*
5. **Start with Public Records,** and add what the requester sees to its design. *Approved.*
6. **Never match a person on an email address alone.** *Approved.*
7. **Meet WCAG 2.1, Level AA in the first release.** *Approved.*
8. **Decide how one person acts for another.** *Undecided.* It belongs with the Regulatory portal.

## What hasn't been checked

- **Anything in practice.** The six tests are there for that.
- **How accessible Power Pages is by itself.**
- **How our own code would be kept in GitHub.** Microsoft's [planning page](https://learn.microsoft.com/en-us/power-platform/alm/power-pages/plan-alm) says its built-in Git connection covers those sites, and its [setup page](https://learn.microsoft.com/en-us/power-pages/configure/create-code-sites) says it doesn't. We'd keep the source in our own repository either way.
- **Government cloud.** Microsoft lists government web addresses for portals, so they exist there. I didn't check which features are missing, or the prices.
- **Login.gov.** Search results say states and cities can use it. I didn't open a source, check its price or find out whether it works with Power Pages.
- **Where the published copy would live.** An agency's own website or its open data site would both do.
- **Taking payments.** The [Public services design](public-services.md) has fees, and nobody has looked at how a website would collect one.
- **What agencies buy.** The two permit requests I read, from [Richland County, Ohio](https://www.richlandsource.com/wp-content/uploads/2026/04/Permit-Software-RFP-04092026.pdf) and [Kitsap County, Washington](https://www.kitsap.gov/das/Documents/2025-005%20RFP%20Kitsap%20County%20Community%20Develpment%20Permitting%20Software.pdf), want the portal as part of the permit system. I found none for a portal alone.
