# Goal, approach and progress

[Tracker](tracker.md) · [Handoff](handoff.md) · [Build order](proposals/patterns-and-build-order.md#a-build-order) · [Full list of domains](domain-list.md) · [Backlog](backlog.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

As of January 2, 2027. This page says what the project is for, how we work on it and how far it has got. The [handoff](handoff.md) has the details for whoever picks up the work next.

## In short

- **The goal:** a public reference for how government agencies do their work, and working Dataverse apps to match it.
- **The approach:** design every area first, share what repeats, check each design against real rules and real requests for software, and only then build.
- **The progress:** the design is done for every domain we chose to do now. The library describes 29 domains. The apps have a first round built for some of them, and of everything designed since December 29, 2026, only the tables and forms of step 1 are built.
- **What's next:** finishing the library, which means cleaning up its 29 domains and writing 28 more. Then the apps get built [in layers](proposals/patterns-and-build-order.md#the-six-phases).

## The goal

There are two projects, built in step:

- **The library,** [Enterprise Blueprints](https://enterprise-blueprints.github.io/), describes a public sector domain: who does the work, the steps, the records, the rules behind them and what software should do. It isn't tied to one product.
- **The apps,** in this repository, are Dataverse solutions for the same domains. An agency can install the ones it needs and change them. They continue Microsoft's archived [industry-apps](https://github.com/microsoft/industry-apps) project, and they're free under the MIT license.

The two should match wherever they can. An app can differ where Dataverse, or a sensible first version, calls for it, and its design page says where and why.

They're for people who buy, design or build software for federal, state and local agencies. Both are a starting point, not a finished product. An agency still has to test them, secure them and check them against its own law.

## The approach

1. **List every domain first.** The [list](domain-list.md) was checked against four other lists, and each domain has a priority.
2. **Design from the top down.** Each domain got a design, then its columns, one business area at a time. Looking at the areas together showed which records repeat.
3. **Share what repeats, and nothing else.** A table goes in Core or a shared feature only when at least three domains need the same fields, and having the rows in one place helps someone. A foundation holds what the modules in one area share. Domain modules never depend on each other.
4. **Use real evidence.** Designs rest on laws, audits and agencies' own manuals. We then compare them with what agencies ask for when they buy software, and fix what's missing.
5. **Review before building.** The maintainer approves every new table, column and choice.
6. **Try the risky parts early.** Three tests on made-up tables have settled who can see a record, which rules have to run on the server, and how names get filled in.
7. **Finish the library first,** then build the apps in layers: their structure, then what they do. One pair, Public Records with Fees and Debts, gets built completely before the rest.

A few rules hold everywhere. A person is a Contact unless there's a good reason. A record belongs to whoever moves it forward today. A name never gives away something private. The [design conventions](design-conventions.md) have the rest.

## Progress

The [tracker](tracker.md) shows each domain and app.

| Part of the work | Where it stands |
| --- | --- |
| **List of domains** | Done. 21 were in the library, and 57 more were added to the list. |
| **Designs** | Done for all 21, and for 34 of the 54. The other 20 are [sketched](proposals/remaining-domains.md) and can wait. |
| **Columns** | Written and approved for every step of the build order, on 30 pages, and [compared with each other](proposals/column-review.md). |
| **Table names** | Settled for [795 tables](proposals/name-columns.md), so a lookup shows something useful and nothing private. |
| **Library** | 29 domains published: the first 21 and eight new ones. 27 have been tested against real requests for software. 28 designed domains aren't written yet. |
| **Apps** | About 370 tables in 31 solutions. 11 solutions have security roles. |
| **Tests in Dataverse** | Three are done: [who can see what](proposals/access-test.md), [Legal Matters' riskiest parts](proposals/legal-matters-test.md) and [names](proposals/name-columns-test.md). |
| **Releases** | The last ones were on December 22, 2026: Core 1.5 and Investigations 3.0. Ten solutions have never been released, and 31 have changes waiting. |

### What's built

- **Shared layers:** Core, Process Automation, Knowledge Management, Records Management, Shift Scheduling, and the Adjudication and Workforce foundations.
- **Built or rebuilt to match the library:** Investigations, Appeals, Court Case Management, EEO, Misconduct, Positions and Personnel.
- **Older modules, mostly as Microsoft left them:** the other 17. The approved designs rework, split or replace most of them. Event Management and Request Tracker stay as [everyday apps](proposals/everyday-apps.md), with approved changes that aren't built. Gamification stays as it is for now.

### What's designed and not built

The [build order](proposals/patterns-and-build-order.md#a-build-order) has 22 steps. They cover the shared layers, money owed, public records, hiring, oversight, finance, regulation, the rest of workforce, public services, letters and legal matters, property, emergencies, internal controls, technology, planning, policy, safety, human services, projects, benefits, insurance and recreation.

## What we don't know yet

- **Whether it works as a whole.** Most of the design has never been tried in Dataverse. The three tests covered small parts.
- **What people who do the work think.** Nobody at an agency has reviewed it.
- **How long building takes.** We haven't estimated it.
- **How staff without a license, and the public, will use it.** Both have an approved plan and an untested one: [emails and forms](proposals/staff-without-a-license.md), and [portals](proposals/portals.md).
- **Several questions that need the maintainer or an expert,** such as a lawyer's view on medical privacy. The handoff [lists them](handoff.md#open-questions).
