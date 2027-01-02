# EEO: design notes

[Design conventions](../../docs/design-conventions.md) · [Workforce foundation](../../foundation/workforce/DESIGN.md) · [Proposal](../../docs/proposals/eeo-and-misconduct.md)

EEO handles equal employment opportunity matters, from a request for resolution through the formal complaint, investigation and final decision to relief and any appeal. It's the library's federal EEO complaints domain, and one of the two modules that replace Dispute Resolution. The other is [Misconduct](../misconduct/DESIGN.md), and the two share no records.

## Tables

| Table | Display name | What it holds |
| --- | --- | --- |
| `appbase_EEORequest` | Request For Resolution | An employee's or applicant's request for help with possible discrimination, before any formal complaint. |
| `appbase_EEOComplaint` | EEO Complaint | A formal complaint of discrimination, from filing through investigation and decision to relief and any appeal. The parent of the complaint's records. |
| `appbase_EEOClaim` | EEO Claim | One challenged action with its bases, the decision to accept or dismiss it, and the finding on liability. |
| `appbase_EEOProposedDismissal` | Proposed Dismissal | The notice sent before any claim is dismissed, with the complainant's response and what the agency decided. |
| `appbase_EEOADRSession` | ADR Session | An offer of alternative dispute resolution, such as mediation, and the session that follows. What is said in it stays out of the complaint file. |
| `appbase_EEOSettlement` | EEO Settlement | A signed agreement that resolves a request or complaint, with its terms. |
| `appbase_EEOInvestigation` | EEO Investigation | An investigation of a complaint's liability or relief, from the plan to the file sent for decision. |
| `appbase_EEOSwornStatement` | EEO Sworn Statement | A witness's sworn statement for an investigation, or a note that the witness didn't answer. |
| `appbase_EEOFinalDecision` | Final Agency Decision | The agency's final decision on a complaint: a dismissal, whether discrimination happened, or the relief owed. |
| `appbase_EEORelief` | EEO Relief | One term of a settlement or decision that the agency must carry out, with who's responsible and proof it was done. |
| `appbase_EEOAppeal` | EEO Appeal | An appeal of the agency's final decision to the EEOC, the Merit Systems Protection Board or a state or local agency. |

Proposed Dismissal and EEO Claim have a many-to-many relationship, since one notice can cover several claims.

The module adds an EEO Complaint lookup to Core's Document and Conflict Declaration, and an EEO Relief lookup to the Workforce foundation's Personnel Action. It adds EEO Complaint and Request For Resolution lookups to [Records Management](../../features/records-management/DESIGN.md)'s Retention Record and Records Search. All of these lookups are [hidden](#hidden-links-to-cases) from people who don't work EEO cases. Letters are emails and letters regarding the request or complaint, and tasks are Core's Action Items.

## Which rules a matter follows

The module is built for the EEOC's final rule of December 9, 2026, which applies to matters started on or after April 8, 2027. It replaces counseling with a request for resolution. Applicable Rules marks each request and complaint. The date flows run only for Revised Part 1614, so staff enter the dates of older matters, and of state and local ones, by hand. There are no counseling or hearing tables.

## Flows

- **EEO - Set a Request's Resolution Date** sets the resolution due date to 45 days after receipt.
- **EEO - Set a Complaint's Deadlines** sets the investigation due date to 180 days after filing, with 30 more once a dismissal is proposed. It sets the decision due date to 60 days after the investigation file is sent, or 120 days after filing for a mixed case. It runs when a complaint is filed and each time its status changes, so record the proposed dismissal or the file's sent date before changing the status. It never replaces a date staff changed.
- **EEO - Request the Personnel Action for Relief** requests the personnel action when a relief item has a personnel action type and an effective date.
- **EEO - Start a Closed Complaint's Retention** and **EEO - Start a Closed Request's Retention** start the retention period when Closed Date is set. See [Records Management](../../features/records-management/DESIGN.md#how-a-closed-case-starts-its-retention). A complaint finds the schedule item whose Default For is "EEO Complaint", and a request the one for "EEO Request".

All of them are saved off. The maintainer picks a connection for Core's Dataverse connection reference and turns them on after import. Dates that land on a weekend move to Monday. Core has no holiday calendar, so staff move a date that lands on a holiday.

## People

Every person in a record is a Contact, including contractors who do part of the work. These lookups point to users instead, because they record what someone did in the app, or give them access to do it: EEO Investigation's Investigator and Plan Approved By; Final Agency Decision's Drafted By and Issued By.

## App and security roles

The EEO app is shown to people who hold one of these roles. Hold each one with Core - User.

| Role | Access |
| --- | --- |
| EEO - Specialist | Works the requests and complaints they own or whose team they're on, including dispute resolution and settlements. |
| EEO - Investigator | Reads the complaint and its claims, and works investigations and sworn statements, on the complaints whose team they're on. Sees no requests, dispute resolution or settlements. |
| EEO - Decision Writer | Reads the complaint, its claims and the investigation, and writes decisions, on the complaints whose team they're on. Sees no dispute resolution or settlements. |
| EEO - Director | Everything across the business unit, including delete, assign and share. |

- **The complaint's access team** gives Read and Append To. Sharing cascades to its claims, proposed dismissals, investigations, sworn statements, decisions, relief and appeals. Someone on the team sees only the kinds of record their role covers.
- **Requests, ADR sessions and settlements don't come with the team,** so what happens in dispute resolution stays out of the complaint's file. The complaint still shows the name of its request, which is only the request's number.
- **An ADR session has no notes column,** on purpose.
- **Documents and conflict declarations** don't come with the team. Share a document with the people who need it.
- **Agency representatives and responsible officials** get no role. They see only what they're sent.

## Hidden links to cases

A lookup shows a record's name even to people who can't open it, so a personnel action that pointed to "Retroactive promotion" told HR staff that the promotion came from an EEO case. The lookups this module adds to shared tables are secured columns, and only people with the **EEO - Case Links** field security profile read or set them.

- **Add everyone who holds an EEO role to the profile,** or a team they're all in. Without it, they can't add a document or conflict declaration to a complaint, and its lists of those look empty.
- **The profile also covers a complaint's and a request's number.** Dataverse fills it in and nobody can change it, and a rule copies it to the name. Without the profile, people can't start a complaint or a request, or see its number. What the case is about goes in Short Title.
- **Add the account the flows run as,** unless it's a system administrator. Otherwise the personnel action flow can't see the actions it already requested.
- **Don't add HR staff** who only process personnel actions.
- **A retention record's name is still visible** to records officers. The flows name it with the case number, never a person's name.

## Later rounds

- Offers of resolution, age discrimination notices, finding of discrimination notices, noncompliance claims and the complaint data report.
- A workspace for agency representatives and responsible officials that shows only what's sent to them.
