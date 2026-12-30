# Patterns across domains

[Backlog](backlog.md) · [Design conventions](design-conventions.md) · [Domain alignment](proposals/domain-alignment.md) · [Enterprise Blueprints library](https://enterprise-blueprints.github.io/)

The library and these modules are being designed across all their domains before anything else is built. This page tracks how far that has got, and collects the shapes that keep coming back, so each one can be designed once.

The library already shares twelve patterns, such as letters, tasks and conflict declarations. [Shared patterns](design-conventions.md#shared-patterns) says where each one lives here. The list below is what those twelve don't cover.

## How far the design has got

A domain is **compared** when it has a crosswalk, and **designed** when a page says what both sides should become.

| Business area | Domains | Where they stand |
| --- | --- | --- |
| Oversight | Investigations | Compared, and largely built |
| | Audits | Not compared. No module. |
| Adjudication | Appeals, Court case management | Compared, and built through their first rounds |
| Workforce | EEO, Misconduct | Compared, and first rounds built |
| | Positions, Hiring | Compared and [designed](proposals/positions-and-hiring.md) |
| | Personnel, Learning | Compared |
| | Performance, Separations, Retirement | Not compared. No modules. |
| Financial | Budget, Acquisition, Contract administration | Not compared. Financial Management has tables for all three. |
| | Grants | Not compared. No module. |
| Public services | Contact center | Compared |
| | Benefit claims, Public records, Civil rights | Not compared. Programs and Services and Request Tracker are rough starts for the first two. |

Ten of the 21 domains are compared and eleven aren't. The other direction needs work too: the [modules without a domain](backlog.md#modules-without-a-domain) may each suggest one for the library.

## Candidate patterns

These come from scanning the library's records for all 21 domains, by name and field, and from designing Positions and Hiring in detail. They're leads, not decisions. A lead becomes a pattern when at least three designed domains need the same record with the same fields.

| Pattern | What it is | Where it shows up in the library | Question to settle |
| --- | --- | --- | --- |
| **Proposed action** | An official proposes something unfavorable, the person gets notice and time to answer, and someone else decides | Misconduct's disciplinary action, Performance's removal, Hiring's suitability decision and pass-over request, EEO's proposed dismissal, Contracts' disallowance | One shared record, or one set of columns and rules that each module repeats? |
| **Decision by a group** | A board, panel or committee decides, and the record keeps who was there and why | The position management board, Hiring's selection review, Appeals' panels | Can Core's Formal Decision do this? Today it names one decision maker and one body, with no members. |
| **Request with items** | One request covers several things, each with its own details | Position requests, purchase requests | Is this a rule for how to design requests? |
| **Funds confirmed** | A budget analyst confirms that the money is there before a decision | Positions' funding check, hiring requests, purchase requests, training requests | One funding check that every request can use, in Core or the Financial foundation? |
| **Second look** | Another qualified person checks a decision before it stands | Classification evaluations, Hiring's priority claims, Misconduct's inquiry, Investigations' case review | Does the shared quality review cover it, or is that only for sampling finished work? |
| **Challenge outside the domain** | A person appeals to another body, and the domain tracks the outcome and carries it out | Classification appeals, reduction in force appeals, suitability appeals, EEO appeals, Misconduct's appeal or grievance | One record of an outside appeal, for every domain that can be appealed? |
| **Ranked list** | People are put in order by set rules, and the order has to be explained later | Hiring's certificate, Separations' retention register, and state eligible lists, which no domain has yet | Is a list with one entry per person the common shape? |
| **Extended deadline** | A due date moves, with a reason and someone who allowed it | Misconduct's inquiry and reply, EEO's complaint and investigation, Courts' deadline, Performance's opportunity to improve | Use the Adjudication foundation's deadline as the model? |
| **Agreement to keep** | Two sides agree to terms, and someone checks they're met | Civil rights' resolution agreement, EEO's settlement, Learning's service agreement, Personnel's telework agreement | Core has an Agreement table. Does it fit any of these? |
| **Report to a central body** | The agency tells OPM, OMB or a state office what it did, by a date | Positions' notices, Hiring's suitability decision, EEO's annual report, Personnel's actions | One submission record, or a date on each record? Retirement raises the same question. |

## Rules the first design suggests

- **Hand work over through a record both sides can see,** and let the receiver watch for it. The position does this between Positions and Hiring, as the personnel action does for seven domains.
- **When a requirement says "several", "each" or "in order", look for a missing record.** Both library gaps found in Positions and Hiring were rules that promised more than the record could hold.
- **Keep what the law requires apart from what the work requires.** Most of a domain's records serve any government. Federal steps such as notices to OPM should be marked as federal, not built into the shape.

## What's next

One business area at a time, comparing the domains that haven't been compared and then designing the area as a set:

1. **The rest of Workforce:** design Personnel and Learning, then compare and design Performance, Separations and Retirement. It's the largest area, and most of the patterns above show up in it.
2. **Financial:** Budget, Acquisition, Contract administration and Grants, with the Financial foundation.
3. **Oversight:** Audits with Investigations, the Oversight foundation, and where personnel vetting belongs.
4. **Public services:** Contact center, Benefit claims, Public records and Civil rights, with the shared Public Contact feature.
5. **Modules without a domain:** which ones the library should gain a domain for.
6. **The patterns, across everything:** settle each question above, then choose what to build and in what order.
