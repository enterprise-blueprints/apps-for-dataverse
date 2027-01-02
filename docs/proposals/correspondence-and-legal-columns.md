# Columns: Correspondence and Tasking, and Legal Matters

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [The design](correspondence-and-legal-matters.md) · [Core's columns](core-columns.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day,** including decision 8, on [what writing the library's Correspondence domain adds](#what-writing-correspondence-adds), and decision 9, on [what writing Legal matters adds](#what-writing-legal-matters-adds). Decision 10 covers [what testing Legal matters adds](#what-testing-legal-matters-adds). Nothing here is built. It covers step 9 in the build order: two modules, and one more table for Records Management. That's 19 tables and 357 columns, with 35 new choices. Decision 8 adds three more tables, and decision 9 adds another three. Decision 10 adds eight.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** All its tables are here, for all three rounds of Legal Matters, because the money tables depend on each other.
- **Testing it against real rules adds two tables.** One lists everyone else on a letter, because [several members of Congress](https://fam.state.gov/fam/05fah01/05fah010510.html) can sign one. The other says which offices review each kind of item, and in what order.
- **A claim can restart its own clock.** [Changing a federal claim](https://www.law.cornell.edu/cfr/text/28/14.2), or [asking for a second look](https://www.law.cornell.edu/cfr/text/28/14.9), gives the agency another six months.
- **A lost lawsuit costs money too.** So a settlement record also covers a court's judgment, or the total paid would come up short.
- **What the agency expects to pay is hidden.** The other side would like to know it, and [Washington's law](https://app.leg.wa.gov/rcw/default.aspx?cite=4.92.210) keeps it confidential.

**How to read it:** every table also has a Name. **R** means required. **P** means a person or an account, or details that identify one. **M** means it's in Executive Coordination today, and its values move. "New choice" means a list we'd add. **The approval** means Approval Status (Core's), Approved By (a user), Approval Date and Approval Notes. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

A user or team owns every table here, except the ones marked as the agency's. A part has the same owner as its parent unless it says otherwise.

## Correspondence and Tasking

**Table names start with Executive,** as our conventions ask. So the design's Item Type becomes Executive Item Type, and Reply becomes Executive Reply.

### Executive Item

**The person in the executive secretary's office who's tracking it owns it.** It comes from Executive Action. One item is a letter, an assignment or a package to sign.

| Column | Type | Notes |
| --- | --- | --- |
| Item Number, R, M | Text, numbered automatically | |
| Executive Item Type, R, M | Lookup to Executive Item Type | |
| Description, M | Long text | What it asks for |
| Received Date Time, R | Date and time | |
| Received Method | Core's Method Of Contact | |
| Letter Date | Date | The date on the letter |
| Sender Kind, R | New choice | Member Of Congress, State Or Local Legislator, President Or Governor, Other Elected Official, Court, Tribe, Another Agency, Organization, Member Of The Public, Inside The Agency |
| Sender First Name, Sender Last Name, P | Text | As typed |
| Sender Title, Sender Organization Name, P | Text | |
| Sender Email, Sender Phone, P | Text | |
| Sender Address Line 1, Sender Address Line 2, Sender City, Sender Postal Code, P | Text | |
| Sender State Or Province | Lookup to State or Province | |
| Sender Person, Sender Account, P | Lookups | Optional. Staff fill them in when they match the sender. |
| Sender Reference Number | Text | Such as the governor's office's own number |
| Addressed To Person, P | Lookup to Contact | Who the letter was written to |
| Action Needed, R | New choice | Written Reply, Signature, Decision, Advice, Other Action, Information Only |
| Priority, M | Core's choice | |
| Rush Reason | Long text | Needed when there's less time than the type allows |
| Is Sensitive, R | Yes or no | Some types set it to yes, and nobody can change it |
| Lead Organization Unit, M | Lookup to Organization Unit | Worked out, from the lead assignment |
| First Due Date | Date | Copied once, then locked |
| Due Date, R, M | Date | |
| Interim Reply Due Date | Date | Worked out, from the type |
| Package Due Date | Date | Worked out. When it has to reach the signer's office. |
| Signer Person, P | Lookup to Contact | Some leaders never sign in |
| Primary Legal Authority, M | Lookup to Legal Authority | When a law asks for it |
| Required Report | Lookup to Core's Required Report | When the item is a report the agency owes |
| Parent Executive Item | Lookup to Executive Item | Many letters on one subject go under one |
| Standard Reply | Lookup to Core's Content Template | |
| Incoming Document, Draft Document | Lookups to Core's Document | |
| Draft Version | Text | A review counts only when it names this version |
| Quality Checked By, P | Lookup to User | |
| Quality Checked Date | Date | |
| Missing Review Reason | Long text | Needed to go for signature without a review |
| Missing Review Allowed By, P | Lookup to User | |
| Executive Item Status, R | New choice | New, With The Lead Office, Being Reviewed, Ready To Sign, Signed, Closed, Canceled |
| Close Reason | New choice | Reply Sent, Answered By Phone Or In Person, Sent To Another Agency, Action Finished, No Reply Needed, Duplicate |
| Transferred To Account | Lookup to Account | |
| Closed Date, M | Date | Actual Completion Date today |

**Most of the project columns stay behind,** as approved: the budget, the effort, the percent complete, the success criteria, the lifecycle stage and the counts. So does Security Classification, because classified letters don't belong in this app.

### Executive Item Type

**The agency owns it.** It comes from Executive Action Type.

| Column | Type | Notes |
| --- | --- | --- |
| Description, M | Long text | |
| Default Priority, M | Core's Priority | |
| Reply Days | Whole number | |
| Interim Reply Days | Whole number | |
| Package Days | Whole number | How long before the due date it has to reach the signer's office |
| Send Back Days | Whole number | How long an office has to say an assignment isn't its own |
| Review Good For Days | Whole number | Sets a review's expiration date |
| Day Count Type | Core's choice | For every number above except the last, which is calendar days |
| Usual Signer Person, P | Lookup to Contact | |
| Always Sensitive, R | Yes or no | |
| Always Needs Written Reply, R | Yes or no | |
| Effective Start Date, Effective End Date | Date | |

### Executive Item Review Rule

**New, and not in the design.** **The agency owns it.** One row is one office that has to review one type of item. A flow makes the Review Requests from it.

| Column | Type | Notes |
| --- | --- | --- |
| Executive Item Type, R | Lookup to Executive Item Type | |
| Organization Unit, R | Lookup to Organization Unit | |
| Review Type, R | Core's choice | |
| Review Order, R | Whole number | Two offices with the same number review at once. The lawyers often go last. |
| Review Days | Whole number | |
| Is Required, R | Yes or no | |

### Executive Item Person

**New, and not in the design.** One row is one more person on the item, besides the main sender.

| Column | Type | Notes |
| --- | --- | --- |
| Executive Item, R | Lookup to Executive Item | |
| Item Person Role, R | New choice | Also Signed, Asked For Help, Staff Contact, Gets A Copy |
| First Name, Last Name, P | Text | As typed |
| Title, Organization Name, P | Text | |
| Email, P | Text | |
| Mailing Address, P | Long text | |
| Person, Account, P | Lookups | Optional |
| Gets Own Reply | Yes or no | Everyone who signed usually does |

### Executive Item Assignment

**The office's team owns it,** then the person who picks it up. A flow shares the item with that team to read.

| Column | Type | Notes |
| --- | --- | --- |
| Executive Item, R | Lookup to Executive Item | |
| Parent Assignment | Lookup to Executive Item Assignment | When an office splits its part |
| Organization Unit, R | Lookup to Organization Unit | |
| Is Lead, R | Yes or no | Only one for each item |
| Instructions | Long text | |
| Assigned By, R, P | Lookup to User | |
| Assigned Date Time, R | Date and time | |
| Send Back By Date | Date | Worked out |
| First Due Date | Date | Copied once, then locked |
| Due Date, R | Date | |
| New Date Reason | Long text | Needed when the date moves |
| New Date Allowed By, P | Lookup to User | |
| Next Update Due Date | Date | For work that runs for months |
| Item Assignment Status, R | New choice, Executive Assignment Status | Assigned, Accepted, Sent Back, Finished, Canceled |
| Accepted Date | Date | |
| Sent Back Reason | Long text | |
| Sent Back By, P | Lookup to User | So someone can ask them |
| Suggested Organization Unit | Lookup to Organization Unit | Whose they think it is |
| Response | Long text | |
| Response Document | Lookup to Core's Document | |
| Finished Date | Date | |

### Executive Reply

One row is one answer that went out.

| Column | Type | Notes |
| --- | --- | --- |
| Executive Item, R | Lookup to Executive Item | |
| Reply Type, R | New choice | Interim, Final, Follow Up |
| Signer Person, P | Lookup to Contact | |
| Signer Title | Text | As it was that day |
| Signed As Acting | Yes or no | |
| Signed Date | Date | |
| Sent Date | Date | |
| Sent Method | Core's Method Of Contact | A phone call counts |
| Final Reply Expected Date | Date | What an interim reply promised |
| Reply Summary | Long text | Needed when there's no document |
| Document | Lookup to Core's Document | |
| Document Version | Text | Copied and locked |

### Executive Status Update

**Whoever writes it owns it.** It has 18 columns today, besides its name.

| Column | Type | Notes |
| --- | --- | --- |
| Executive Item, R, M | Lookup to Executive Item | |
| Executive Item Assignment | Lookup to Executive Item Assignment | |
| Status Date, R, M | Date | |
| Item Health, R, M | Core's Item Health Status | Overall Health today, whose values don't fit |
| Progress, M | Long text | Key Accomplishments today |
| Problems, M | Long text | Challenges and Risks today |
| Decisions Needed, M | Long text | |
| Next Steps, M | Long text | |
| Reported By, R, P, M | Lookup to User | |

## Legal Matters

### Legal Matter

**The lead attorney owns it,** or a team while it waits for one. Only the matter's team sees it, and everything under it follows.

| Column | Type | Notes |
| --- | --- | --- |
| Matter Number, R | Text, numbered automatically, a locked column | A rule copies it to Name, which other records show, so a lookup [doesn't give the matter away](legal-matters-test.md#a-matters-name) |
| Legal Matter Type, R | Lookup to Legal Matter Type | |
| Matter Kind, R | New choice | Advice, Claim, Lawsuit, Administrative Case, Subpoena Or Demand, Transaction, Other |
| Description | Long text | |
| Client Organization Unit, Client Account | Lookups | One of these two is filled in |
| Client Contact Person, P | Lookup to Contact | |
| Received Date, R | Date | |
| Lead Attorney, P | Lookup to User | People ask later who it was |
| Priority | Core's choice | |
| Matter Status, R | New choice | New, Conflict Check, Open, On Hold, Closed |
| Conflict Check Result | New choice | None Found, Possible Conflict, Handled, Can't Take It |
| Names Checked | Long text | What was searched for |
| Conflict Checked By, P | Lookup to User | |
| Conflict Checked Date | Date | |
| Parent Legal Matter | Lookup to Legal Matter | Such as the advice that became a lawsuit |
| Related Case Number | Text | The number in another module, such as an EEO complaint |
| Court Account, P | Lookup to Account | |
| Case Title | Text | |
| Court Case Number | Text | |
| Agency Side | New choice | Being Sued, Suing, Neither |
| Filed Date, Served Date | Date | Being served starts the time to answer |
| Represented By | New choice | Our Own Lawyers, Justice Department Or Attorney General, Outside Counsel, Insurer's Lawyers |
| Representing Account, P | Lookup to Account | |
| Amount At Stake | Money | What the other side asks for |
| Expected Cost | Money, a hidden column | |
| Matter Result | New choice | Won, Lost, Won In Part, Settled, Dismissed, Withdrawn, Advice Given, Finished |
| Result Summary | Long text | |
| Closed Date, First Closed Date | Date | The second is worked out, and it stays when a matter reopens |
| Reopened Date | Date | |
| Reopen Reason | Long text | |

**The conflict check runs in a flow.** An attorney can't open other teams' matters, so they can't search them. The flow can, and it tells a supervisor what it found. The attorney only learns that there's a possible conflict.

### Legal Matter Type

**The agency owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Description | Long text | |
| Parent Legal Matter Type | Lookup to Legal Matter Type | Such as employment, under lawsuits |
| Usual Matter Kind | Legal Matter's choice | |
| Default Organization Unit | Lookup to Organization Unit | The team that gets new ones |
| Is Active, R | Yes or no | |

### Legal Matter Party

One row is one person or business in the matter. The conflict check searches these.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Party Person, Party Account, P | Lookups | One is required. A party has a part in the case, so they get a contact. |
| Other Names, P | Text | Such as a former name |
| Matter Party Role, R | New choice | Party, Attorney, Witness, Expert, Judge, Mediator, Insurer, Guardian, Other |
| Matter Side, R | New choice | Ours, The Other Side, Neither |
| We Represent | Yes or no | Such as an employee the agency defends |
| Attorney For | Lookup to Legal Matter Party | |
| Start Date, End Date | Date | |

### Legal Matter Date

One row is one deadline, hearing or deposition. **When a date moves, a new row replaces the old one.**

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Matter Date Type, R | New choice | Last Day To Sue, Answer Due, Filing Due, Evidence Due, Deposition, Hearing, Mediation, Trial, Appeal Due, Decision Due, Other |
| Matter Date, R | Date | |
| Start Date Time, End Date Time | Date and time | For an appearance |
| Place | Text | |
| Set By, R | New choice | Court Order, Court Rule, Law, Agreement, Our Own Plan |
| Citation Section | Text | |
| Responsible User, R, P | Lookup to User | It isn't always the lead attorney |
| Backup User, P | Lookup to User | |
| Confirmed By, P | Lookup to User | An attorney. The app only suggests a date. |
| Confirmed Date | Date | |
| Matter Date Status, R | New choice | Suggested, Confirmed, Done, Missed, Moved, Canceled |
| Done Date | Date | |
| Replaces Matter Date | Lookup to Legal Matter Date | |
| Moved Reason | Long text | |

### Legal Advice

**The attorney answering owns it.** Someone outside the team asks with a Review Request, and gets the answer there.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Question Text, R | Long text | |
| Facts Relied On | Long text | If they change, the advice may too |
| Short Answer | Long text | |
| Reasoning | Long text, formatted | |
| Search Words | Text | So the next attorney finds it |
| Answered By, P | Lookup to User | |
| Answered Date | Date | |
| Document | Lookup to Core's Document | |
| Advice Sharing, R | New choice | The Matter's Team, All Of Our Lawyers, The Client, Anyone |
| Replaced By | Lookup to Legal Advice | When the law or the answer changes |

### Legal Claim

**The person working the claim owns it.** One row is one claim against the agency.

| Column | Type | Notes |
| --- | --- | --- |
| Claim Number, R | Text, numbered automatically | |
| Legal Matter, R | Lookup to Legal Matter | |
| Legal Claim Type, R | New choice | Injury, Death, Property Damage, Employee's Property, Contract, Civil Rights, Other |
| Claimant First Name, Claimant Last Name, P | Text | As typed |
| Claimant Organization Name, P | Text | |
| Claimant Email, Claimant Phone, P | Text | |
| Claimant Address Line 1, Claimant Address Line 2, Claimant City, Claimant Postal Code, P | Text | |
| Claimant State Or Province | Lookup to State or Province | |
| Claimant Person, Claimant Account, P | Lookups | |
| Signed By Kind | New choice | The Claimant, An Attorney, A Guardian Or Executor, Someone With Power Of Attorney, Not Signed |
| Signer Name, P | Text | When it isn't the claimant |
| Authority Shown | Yes or no | Proof that they can sign for the claimant |
| Received Date Time, R | Date and time | |
| Received Method | Core's Method Of Contact | |
| Claim Document | Lookup to Core's Document | The signed form |
| Incident Date Time | Date and time | |
| Incident Place | Text | |
| What Happened, R | Long text | In their words |
| Injury Or Damage | Long text | |
| Safety Incident | Lookup to Core's Safety Incident | |
| Organization Unit | Lookup to Organization Unit | Where it happened |
| Amount Asked | Money | Blank when they gave no exact amount |
| Claim By Date | Date | |
| Is On Time | Yes or no | |
| Changed Date | Date | When they last amended it. The clock starts again. |
| Decide By Date | Date | |
| Earliest Suit Date | Date | When they can sue without an answer |
| Reserve Amount | Money, a hidden column | What the agency sets aside |
| Agency Loss | Lookup to Core's Agency Loss, a hidden column | A flow sends it the amounts *Added January 1, 2027.* |
| Findings | Long text | |
| Recommended Amount | Money, a hidden column | |
| Claim Decision | New choice | Pay In Full, Settle, Deny, Send To Another Agency, Withdrawn, Now A Lawsuit |
| Decision Reason | Long text | |
| Decided By, P | Lookup to User | |
| Decision Date | Date | |
| Transferred To Account | Lookup to Account | |
| Answer Sent Date | Date | |
| Answer Sent Method | Notice Delivery Method, moved to Core | |
| Mail Tracking Number | Text | Proof of the day that starts the time to sue |
| Sue By Date | Date | |
| Second Look Asked Date | Date | |
| Second Look Due Date | Date | |
| Second Look Result | New choice | Decision Stands, Changed |

**It doesn't hold a date of birth.** Washington's form asks for one, and it stays on the form.

### Legal Settlement

**The attorney recommending it owns it.** It covers a court's judgment too.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Legal Claim | Lookup to Legal Claim | |
| How It Ended, R | New choice | Settled Before A Lawsuit, Settled During A Lawsuit, Court Judgment, Arbitration Award |
| Total Amount, R | Money | Zero when no money is paid |
| Lawyer Fees Included | Money | The other side's |
| Terms, R | Long text | |
| Other Promises | Long text | What the agency has to do besides pay. Each one gets an Action Item. |
| Recommended By, R, P | Lookup to User | Never the person who approves it |
| Recommended Reason, R | Long text | |
| Signing Authority | Lookup to Core's Signing Authority | The one that covers this amount |
| Formal Decision | Lookup to Core's Formal Decision | When a council or board approves it |
| Outside Approver Account | Lookup to Account | Such as the Justice Department |
| Outside Approval Date | Date | |
| The approval | Four columns | Needed before anyone signs |
| Agreement Document | Lookup to Core's Document | |
| Agreement Signed Date | Date | |
| Release Document | Lookup to Core's Document | |
| Release Signed Date | Date | No payment goes out before this, unless a court ordered it |
| Payment Source, R | New choice | Our Own Money, A Shared Government Fund, An Insurer, More Than One, No Payment |
| Amount We Pay | Money | |
| Insurer Account | Lookup to Account | |
| Charged Organization Unit | Lookup to Organization Unit | |
| Is Public | Yes or no | |
| Cause | Long text | |
| What Should Change | Long text | |
| Nothing To Change Reason | Long text | Needed when there's no Corrective Action |
| Settlement Status, R | New choice | Being Negotiated, Waiting For Approval, Approved, Signed, Paid, Fell Through |

### Legal Demand

**The attorney handling it owns it.** One row is one subpoena, or one demand for records or testimony.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Legal Demand Type, R | New choice | Records, Testimony, Records And Testimony, Inspection, Interview |
| Demand Source, R | New choice | Court Subpoena, Agency Subpoena, Grand Jury, Court Order, Letter Or Informal Request |
| Agency Is A Party, R | Yes or no | Different rules apply when it isn't |
| Issuing Court Account, P | Lookup to Account | |
| Case Title | Text | |
| Court Case Number | Text | |
| Asked By Person, Asked By Account, P | Lookups | Usually the other side's attorney |
| Directed To Person, P | Lookup to Contact | The employee it names |
| Served Date, R | Date | |
| What They Want, R | Long text | |
| Why They Want It | Long text | |
| Reason Received Date | Date | When their statement came |
| Object By Date | Date | |
| Comply By Date Time, R | Date and time | |
| Comply Place | Text | |
| Demand Answer | New choice | Comply, Comply In Part, Object, Ask The Court To Cancel It, Refuse |
| Answer Reason | Long text | |
| Testimony Limits | Long text | What the employee may and may not discuss |
| The approval | Four columns | Nobody testifies or sends files without it |
| Answer Sent Date | Date | |
| Court Ruling | Long text | When the two sides don't agree |
| Finished Date | Date | |
| Legal Demand Status, R | New choice | New, Being Reviewed, Waiting For Approval, Being Answered, In Court, Closed |

### Counsel Engagement

**The attorney who manages the firm owns it.** One row is one outside firm on one matter.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Firm Account, R, P | Lookup to Account | |
| Lead Counsel Person, P | Lookup to Contact | |
| Agreement | Lookup to Core's Agreement | The contract with the firm |
| Scope Of Work, R | Long text | |
| Fee Type, R | New choice | Hourly, Flat Fee, Share Of The Recovery, Mixed |
| Estimated Cost, R | Money | |
| Budget Limit | Money | |
| Billed To Date | Money | Worked out |
| Paying Organization Unit, R | Lookup to Organization Unit | Often the client, not the lawyers |
| Funding Source | Lookup to Core's Funding Source | |
| Start Date, R | Date | |
| End Date | Date | |
| The approval | Four columns | |

### Counsel Rate

The same owner as its engagement.

| Column | Type | Notes |
| --- | --- | --- |
| Counsel Engagement, R | Lookup to Counsel Engagement | |
| Counsel Person, P | Lookup to Contact | Blank for a rate that covers a whole role |
| Counsel Role, R | New choice | Partner, Associate, Paralegal, Expert, Other |
| Hourly Rate, R | Money | |
| Effective Start Date, R; Effective End Date | Date | |

### Legal Matter Cost

**Whoever checks the bill owns it.** One row is one line of one bill, for one matter.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | A bill for three cases gets rows for each |
| Counsel Engagement | Lookup to Counsel Engagement | |
| Counsel Rate | Lookup to Counsel Rate | Blank means the name or rate isn't in the engagement |
| Matter Cost Type, R | New choice | Outside Lawyer, Expert, Court Fee, Transcript, Travel, Records, Investigation, Other |
| Paid To Person, Paid To Account, P | Lookups | |
| Invoice Number | Text | The same number twice from one firm is a warning |
| Invoice Date | Date | |
| Work Date | Date | |
| Work Description | Long text | |
| Billed Name, P | Text | As the bill has it |
| Hours | Decimal | |
| Billed Rate | Money | |
| Billed Amount, R | Money | |
| Cost Problems | New choice, several allowed | Person Not Listed, Rate Too High, Wrong Matter, Billed Twice, Over Budget, Outside The Scope |
| Approved Amount | Money | |
| The approval | Four columns | |

## Records Management

### Hold Notice

**The person who placed the hold owns it.** One row is one person told to keep records.

| Column | Type | Notes |
| --- | --- | --- |
| Records Hold, R | Lookup to Records Hold | |
| Told Person, R, P | Lookup to Contact | |
| Records They Keep | Long text | Such as a phone, a shared drive or paper |
| Notice Document | Lookup to Core's Document | What it said that day |
| Sent Date Time | Date and time | |
| Confirm By Date | Date | |
| Confirmed Date Time | Date and time | |
| Confirmed Method | Core's Method Of Contact | Many people told have no license, so an email counts |
| Reminder Count | Whole number | |
| Last Reminder Date Time | Date and time | |
| Raised To Person, P | Lookup to Contact | Their supervisor, when they don't answer |
| Left Agency Date | Date | Their records need a new keeper |
| Hold Ended Sent Date Time | Date and time | When they were told it's over |
| Hold Notice Status, R | New choice | Not Sent, Sent, Confirmed, No Answer, Ended |

## Links these modules add

| Table | Gains |
| --- | --- |
| Review Request, in Core | Executive Item, from Correspondence. Legal Matter and Legal Settlement, from Legal Matters. |
| Time Entry, in Core | Legal Matter |
| Conflict Declaration, in Core | Legal Matter. A person who's recused can't join its team. |
| Disbursement, in Core | Legal Settlement and Legal Matter Cost |
| Corrective Action, in Core | Legal Settlement |
| Records Hold, in Records Management | Legal Matter |
| Records Search, in Records Management | Legal Demand |
| Retention Record, in Records Management | Legal Matter. Executive Item, from Correspondence. |
| Legal Advice and Core's Legal Authority | A many-to-many link, for the laws it rests on |
| Legal Matter and itself | A many-to-many link, for related matters |

**Every link to a matter is hidden from people outside the legal office.** Otherwise the name of a matter would tell them it exists.

**Two choices in Core change.** Corrective Action Source gains Claim Or Lawsuit. Notice Delivery Method, planned for the Workforce foundation, moves to Core and gains Registered Mail. *Changed January 1, 2027:* step 7 builds it in Core, so nothing has to move.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Veterans Affairs](https://department.va.gov/policies/wp-content/uploads/sites/93/2026/09/VA_Directive_6320_Correspondence_Business_Rules_and_Policy_24_Mar_25.pdf):** seven facts on every case, including the office, the due date, who signs and whether it's sensitive | Yes |
| One business day to send back an assignment, and extensions in writing with a reason | Yes |
| Reviews expire after 90 days, and the lawyers go last | Yes. The order was added by this test. |
| An official can allow an exception to the reviews | Yes. Added by this test. |
| A reason when a package needs signing in under 10 business days | Yes. Added by this test. |
| **[State Department](https://fam.state.gov/fam/05fah01/05fah010510.html):** a reply to each member who signed one letter | Yes, with Executive Item Person. Added by this test. |
| A status report every 30 days while the answer waits | Yes. Added by this test. |
| **[Washington's governor](https://wsdot.wa.gov/sites/default/files/2021-02/Executive%20Correspondence%20Guidelines_2020.pdf):** whether a letter needs an answer, advice or nothing | Yes. Added by this test. |
| Many letters on one topic, answered together | Yes |
| **[Federal injury claims](https://www.law.cornell.edu/cfr/text/28/14.2):** an exact amount, and proof that someone can sign for the claimant | Yes. The second part was added by this test. |
| Changing the claim, or asking for a second look, starts another six months | Yes. Added by this test. |
| Sending the claim to the right agency, and telling the person | Yes |
| When several agencies are involved, one is chosen to decide | Partly. The note goes in Findings. |
| Settlements over $25,000 need the [Attorney General's written approval](https://www.govinfo.gov/content/pkg/USCODE-2023-title28/html/USCODE-2023-title28-partVI-chap171-sec2672.htm), unless it's been delegated | Yes. Added by this test. |
| Those over $2,500 are paid from a fund that isn't the agency's | Yes. Added by this test. |
| **[Washington's claim form](https://app.leg.wa.gov/rcw/default.aspx?cite=4.92.100):** who it happened to, what, where, when, who was involved and how much | Yes. The people involved are parties to the matter. |
| Where they lived when it happened, and their date of birth | No. Both stay on the form. |
| An [early estimate, and money set aside](https://app.leg.wa.gov/rcw/default.aspx?cite=4.92.210), both confidential | Yes, in hidden columns. Added by this test. |
| **[A federal subpoena](https://www.law.cornell.edu/rules/frcp/rule_45):** object within 14 days, or before the date to comply if that's sooner | Yes. A person confirms the date. |
| **[The Justice Department](https://www.law.cornell.edu/cfr/text/28/16.22):** a statement of what's wanted and why, and testimony kept inside it | Yes. The limits were added by this test. |

**And against what auditors and buyers asked for:**

| What they asked for | This design |
| --- | --- |
| [Corpus Christi](https://corpuschristitx.gov/media/5jrlsl2t/ctyaud-reports-fy2015-au14-007.pdf): five levels of approval, from the adjuster up to the council | Yes, with Core's Signing Authority and Formal Decision |
| A signed release before the check, and no invoice paid twice | Yes for the release. A second invoice with the same number only gets a warning. |
| [Maryland](https://dls.maryland.gov/pubs/prod/NoPblTabPDF/OAG26.pdf): each cost on its own case, billed people and rates checked against the contract, and an estimate | Yes |
| [Santa Clara County](https://media.governmentnavigator.com/media/bid/1753293461_2025-07-23_RFP-PRC-FY26-0394.pdf): saved conflict checks, walls between teams, and reopening a matter without losing the first closing | Yes. The first and last were added by this test. |
| Each court's rules, loaded and kept up to date | No. Products sell those. With decision 10, an office can load a set it buys. |
| Billing the county's own departments for lawyers' time | No. Time Entry has the hours and the matter, and nothing makes the bill. Decision 10 adds that. |
| [Tulsa](https://www.cityoftulsa.org/media/21665/rfp-23-934-plus-addendum-2.pdf): stamping, blacking out and indexing evidence | No. Offices use separate tools. |
| [San Diego County](https://media.governmentnavigator.com/media/bid/1742325349_RFP_1284_-_Legal_Case_and_Document_Management_System.pdf): the county's own claims against others | Partly. It's a matter, and the money owed is a debt in Fees and Debts. Nothing links the two. |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Executive Item Review Rule, new | The design says a type knows which offices review. Each one needs an order and a number of days. |
| Executive Item Person, new | One letter can have many signers, and each gets a reply |
| Longer table names | "Item Type", "Reply", "Claim" and "Settlement" could belong to any module |
| Legal Settlement covers judgments | Otherwise nobody can add up what was paid |
| A settlement leads to a Corrective Action, not an Action Item | Core's Corrective Action was designed later. It records the cause, and someone checks the fix. |
| The claim's decision sits on the claim | One person decides it, and it has one answer |
| Legal Matters' three rounds are written together | The settlement needs the claim, and the cost needs the engagement. They can still be built in rounds. |

## Library changes

The library's Executive correspondence domain is written and published. It has the first two rows below. Legal matters is written and published too, and has the next two. These columns add five things to the [design's](correspondence-and-legal-matters.md#library-changes) outline:

| Domain | Add |
| --- | --- |
| Executive correspondence | The offices that review each kind of item, in order |
| Executive correspondence | Everyone who signed a letter, and a reply to each |
| Legal matters | A claim that changes, or gets a second look, with its new date |
| Legal matters | Judgments beside settlements, and who pays when it isn't the agency |
| Records searches and holds pattern | Each person told to keep records, and when they confirmed. Legal matters has this in records of its own, a legal hold and a hold notice. The shared pattern stays as it is until a second domain needs them. |

## What writing Correspondence adds

**The maintainer approved these on December 31, 2026.** I wrote the library's Executive correspondence domain, then compared its records with the tables above. The approved tables hold. The domain keeps three things the tables would lose, because they have room for only the latest one.

### Three more tables

#### Executive Item Question

One row is one thing a letter asks. A letter with four questions can go to three offices, and nobody should have to reread it to see whether each one got an answer.

| Column | Type | Notes |
| --- | --- | --- |
| Executive Item, R | Lookup to Executive Item | |
| Question Order | Whole number | |
| Question Text, R | Long text | In the sender's own words |
| Executive Item Assignment | Lookup to Executive Item Assignment | The office that answers it |
| Where Answered | Text | Such as the paragraph. An empty one shows a warning before the draft goes to other offices. |
| Not Answered Reason | Long text | When the agency won't answer it |

#### Executive Package

One row is one try at a signature. The office's contact owns it. Once it's sent up, the person who owns the item does. A package that comes back gets a new row, so the agency can count how often that happens, and why.

| Column | Type | Notes |
| --- | --- | --- |
| Executive Item, R | Lookup to Executive Item | |
| Package Summary, R | Long text | Half a page: what was asked, what the reply says and who agreed |
| Document | Lookup to Core's Document | |
| Document Version | Text | Copied and locked |
| Open Disagreement | Long text | When an office still disagrees |
| Missing Review Reason | Long text | Moves here from Executive Item |
| Missing Review Allowed By, P | Lookup to User | Moves here from Executive Item |
| Sent Up By, P | Lookup to User | |
| Sent Up Date | Date | |
| Late Reason | Long text | Needed after the item's Package Due Date |
| Checked By, P | Lookup to User | Quality Checked By on Executive Item today |
| Checked Date | Date | Quality Checked Date on Executive Item today |
| Package Status, R | New choice | Being Put Together, Being Checked, With The Signer, Signed, Returned |
| Return Reason | New choice | Question Not Answered, Review Missing Or Expired, Wrong Fact, Enclosure Missing, Unclear Or Wrong Tone, Signer Wants A Change |
| Return Notes | Long text | In the signer's own words, when it was the signer |
| Returned Date | Date | |

#### Executive Assignment Date Change

It's the same shape as Core's [Corrective Action Date Change](core-columns.md#corrective-action-date-change). A request that's turned down stays on file too.

| Column | Type | Notes |
| --- | --- | --- |
| Executive Item Assignment, R | Lookup to Executive Item Assignment | |
| Old Due Date, R | Date | A flow copies it |
| New Due Date, R | Date | |
| Change Reason, R | Long text | |
| The approval | Four columns | The due date moves once it's approved |

### Fifteen columns on other tables

| Table | Column | Type | Why |
| --- | --- | --- | --- |
| Executive Item | Expected Result | Long text | A leader's request needs one sentence on what will prove it's done |
| Executive Item | Due Date Set By Law, R | Yes or no | Nobody can move that date here |
| Executive Item | Earlier Executive Item | Lookup to Executive Item | When the sender writes back after the item closed |
| Executive Item | Transfer Accepted Date | Date | The item stays open until the other office says it has the letter |
| Executive Item, Executive Item Person | Preferred Reply Method, P | Core's Method Of Contact | One column on each. Each person can ask for a letter or an email. |
| Executive Item Assignment | Handed In Date | Date | The result can wait for someone to accept it |
| Executive Item Assignment | Result Accepted By, P | Lookup to User | The office that did the work can't accept its own |
| Executive Item Assignment | Result Accepted Date | Date | |
| Executive Reply | Executive Package | Lookup to Executive Package | It ties the reply to the version that was signed |
| Executive Reply | Signing Authority | Lookup to Core's Signing Authority | It shows that the signer could sign |
| Review Request, in Core | Executive Item Review Rule | Lookup to Executive Item Review Rule | Correspondence adds it, as it adds Executive Item |
| Review Request, in Core | Settled By, P | Lookup to User | Who decided when an office disagreed. Any module can use it. *Changed January 1, 2027:* built in Core with the table. |
| Review Request, in Core | Settlement Notes | Long text | What they decided, and why *Changed January 1, 2027:* built in Core with the table. |
| Quality Review, in Core | Executive Reply | Lookup to Executive Reply | Correspondence adds it. A sample of replies is read each month. |

**Six columns leave.** Four move from Executive Item to Executive Package, as marked above. New Date Reason and New Date Allowed By leave Executive Item Assignment, because the date change table holds them.

### Six values on approved choices

| Choice | Gains |
| --- | --- |
| Executive Assignment Status | Handed In |
| Reply Type | Correction |
| Close Reason on Executive Item | Passed To Another Process, such as a records request or a report of fraud |
| Signing Authority Type, in Core | Correspondence, and Office Review for the people who can answer for their office |
| Quality Error Type, in Core | Question Not Answered |

### What stays different

- **Drafts have no table.** The library has a record for each version. The app uses Core's Document and a version number, which the review and the package copy.
- **The lowest person who may sign has no column.** The library's item type has one. In the app, Limitations on Signing Authority can say it.
- **The type doesn't name a records schedule item.** The library's does. Records Management picks it on its Retention Record.
- **Messages and tasks use the shared features,** as in every other module.

## What writing Legal matters adds

**The maintainer approved these on December 31, 2026.** I wrote the library's Legal matters domain, then compared its records with the tables above. The approved tables hold. Three things need a table of their own, and some rules in the library have nowhere to keep their facts here.

### Three more tables for Legal Matters

#### Legal Conflict Check

One row is one check. A matter gets one when it opens, and another each time someone joins it. **A team for the chief lawyer owns it,** and nobody else can open it, because what matched can give away a private matter. The attorney sees only that the matter is waiting.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Names Checked, R | Long text | Moves here from Legal Matter |
| Conflict Checked Date, R | Date | Moves here from Legal Matter |
| Conflict Check Result, R | New choice, already approved | Moves here from Legal Matter |
| What Matched | Long text | |
| Conflict Checked By, P | Lookup to User | Who looked at the result. Moves here from Legal Matter. |
| Conflict Decision Reason | Long text | Why it matters, or doesn't |

#### Legal Claim Proof

One row is one paper that a claim needs. It has the same owner as its claim. The agency can ask for everything at once, and count how often it had to ask again.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Claim, R | Lookup to Legal Claim | |
| Claim Proof Type, R | New choice | Itemized Bill, Repair Estimate, Medical Report, Employer's Statement, Photo Or Video, Death Certificate, Proof They Can Sign, Other |
| Asked Date | Date | |
| Due Date | Date | |
| Received Date | Date | |
| Document | Lookup to Core's Document | |
| Is Medical, R | Yes or no | Its file goes in a folder that only the people deciding the claim can open |
| Proof Notes | Long text | Such as what's still wrong with it |

#### Legal Date Rule

**The agency owns it.** One row says which date follows from an event, such as 60 days to answer after being served. The app suggests the date, and an attorney confirms it. It's a short list of common dates, not every court's rules.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter Type | Lookup to Legal Matter Type | Blank when it's true for all of them |
| Matter Date Type, R | Legal Matter Date's choice | The date it sets |
| Counted From, R | New choice | Received, Changed, Filed, Served, Answer Mailed, Second Look Asked, Judgment |
| Time Amount, R | Whole number | |
| Time Unit, R | Core's choice | |
| Day Count Type | Core's choice | Needed when the unit is days |
| Citation Section | Text | |
| Legal Authority | Lookup to Core's Legal Authority | |
| Effective Start Date, R; Effective End Date | Date | A change starts a new row |

### Thirty-seven columns on other tables

| Table | Column | Type | Why |
| --- | --- | --- | --- |
| Legal Matter | Backup Attorney, P | Lookup to User | Someone has to see the dates when the lead is away |
| Legal Matter | Served Method | Text | How the papers arrived can change the time to answer |
| Legal Matter | Employee Sued Personally | Yes or no | Different rules can apply |
| Legal Matter | Who Decides To Settle | Text | It isn't always the agency |
| Legal Matter | Facts Sent Date | Date | When court counsel got the agency's file |
| Legal Matter | Result Final Date | Date | After the time to appeal |
| Legal Matter Type | Usual Proof | Long text | What to ask for |
| Legal Matter Type | Fix Plan Needed Above | Money | Los Angeles County asks for a plan above [$100,000](https://riskmanagement.lacounty.gov/risk-management-inspector-general/) |
| Legal Matter Date | Legal Date Rule | Lookup to Legal Date Rule | Where a suggested date came from |
| Legal Matter Date | Counted From Date | Date | |
| Legal Advice | Facts Confirmed By, P | Lookup to Contact | Someone in the office that asked |
| Legal Advice | Facts Confirmed Date | Date | |
| Legal Advice | What Changed | Long text | When it replaces an older answer |
| Legal Claim | Legal Claim Status, R | New choice | Received, Finding The Facts, Waiting For A Decision, Denied, Agreed, Sent To Another Agency, Ended |
| Legal Claim | Recommended By, P | Lookup to User | They can't decide it too |
| Legal Claim | Reserve Set Date | Date, a hidden column | |
| Legal Claim | Signing Authority | Lookup to Core's Signing Authority | It shows that the person could decide this amount |
| Legal Claim | Second Look By, P | Lookup to User | Someone who had no part in the first answer |
| Legal Settlement | Cost So Far | Money | Our hours and bills when it's recommended. The approver sees it next to the amount. |
| Legal Settlement | Needs Court Approval | Yes or no | Such as a settlement for a child |
| Legal Settlement | Paid Back To Fund Date | Date | Some payments from a [shared fund](https://fiscal.treasury.gov/payments-from-government/judgment-fund/faqs) have to be paid back |
| Legal Demand | Signing Authority | Lookup to Core's Signing Authority | |
| Legal Demand | What Was Held Back | Long text | A federal subpoena needs [a description of it](https://www.law.cornell.edu/rules/frcp/rule_45) |
| Legal Demand | Asked Back Date | Date | When something private went out by mistake |
| Counsel Engagement | No Conflict Confirmed Date | Date | The firm's own answer |
| Counsel Engagement | Paying Office Agreed By, P | Lookup to User | |
| Counsel Engagement | Paying Office Agreed Date | Date | |
| Legal Matter Cost | Checked By, P | Lookup to User | They can't approve the line too |
| Legal Matter Cost | Cost Problem Decision | Long text | Why a line with a problem was accepted or lowered |
| Hold Notice, in Records Management | New Keeper Person, P | Lookup to Contact | Who took over when someone left |
| Hold Notice, in Records Management | Others Named | Long text | Who else may have something |
| Records Hold, in Records Management | Covers Start Date | Date | The records it covers, not the hold itself |
| Records Hold, in Records Management | Covers End Date | Date | |
| Records Hold, in Records Management | Reminder Months | Whole number | A long hold needs repeating |
| Records Hold, in Records Management | Systems On Hold | Long text | Such as email or cameras that delete by themselves |
| Review Request, in Core | First Due Date | Date | Worked out. It shows whether advice came by the date first agreed. *Changed January 1, 2027:* built in Core with the table. |
| Recusal, in Core | Legal Matter | Lookup to Legal Matter | Legal Matters adds it, and a wall is a recusal. It never points to the check, because a recusal gives no reason. |

**Four columns leave Legal Matter** for Legal Conflict Check, as marked above. The matter's status still shows that a check is open.

**Signing Authority Type, in Core, gains three values:** Claims, Testimony And Records, and Outside Lawyers.

### What stays different here

- **How sure an attorney is** has no column. It goes in Reasoning.
- **A promise in a settlement** is an Action Item, as already approved. The library uses its shared task.
- **The proof to ask for** is a note on the type here. The library keeps it as a list.
- **The type doesn't name a records schedule item,** as in Correspondence.

## What testing Legal matters adds

**The maintainer approved these on December 31, 2026.** I scored the library's Legal matters domain against four procurements: Santa Clara County, Tulsa, San Diego County and King County. They ask for 428 things. The library's test page, `docs/rfi-analysis-legal.md`, has every item. It isn't a blind test, because I'd read parts of all four before writing these columns.

The approved tables hold. Four things had no place: what a lawyer did before, what happens in court, an outside firm's contract, and charging offices for the lawyers' time.

### Eight tables from the test

#### Legal Past Job

One row is one firm, client or major case from before. **The lawyer owns it,** and only the chief lawyer's team can also read it. The conflict check searches these, which it couldn't do before.

| Column | Type | Notes |
| --- | --- | --- |
| Attorney, R, P | Lookup to Contact | |
| Worked For Account, Worked For Person, P | Lookups | |
| Worked For Name, R, P | Text | As typed. Most old clients aren't contacts here. |
| Past Job Type, R | New choice | Firm, Client, Major Case |
| Work Description | Long text | Nothing that the old client would want kept private |
| Matter Side | Legal Matter Party's choice | Which side they were on. Ours means the agency's. |
| Start Date, End Date | Date | |
| Signed Date | Date | The row locks |
| Last Reviewed Date | Date | The lawyer checks the list again each year |

#### Legal Filing

One row is one paper filed with the court, by either side. It has the same owner as its matter. The adjudication modules have a filing table for cases that the agency decides. This one is for cases that someone else decides.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Legal Filing Type, R | New choice | Complaint, Answer, Motion, Response, Brief, Notice Of Appeal, Order, Other |
| Matter Side, R | Legal Matter Party's choice | Neither, when it's the court's own |
| Filed Date, R | Date | |
| Docket Number | Text | The court's number for this paper |
| Answers Filing | Lookup to Legal Filing | |
| Answer Due Matter Date, Hearing Matter Date | Lookups to Legal Matter Date | So each date has an owner and a backup |
| Court Ruling | Long text | |
| Ruling Date | Date | |
| Legal Filing Status, R | New choice | Waiting For An Answer, Waiting For A Ruling, Granted, Granted In Part, Denied, Withdrawn, Finished |

#### Legal Discovery Request

Discovery is when each side asks the other for facts and papers before a trial. One row is one set of requests. It has the same owner as its matter.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Request Set Number | Text | Such as "second set" |
| Asked By Side, R | Legal Matter Party's choice | |
| Discovery Type, R | New choice | Written Questions, Documents, Admissions, Inspection, Other |
| Served Date, R | Date | |
| What It Asks, R | Long text | |
| Answer Due Matter Date | Lookup to Legal Matter Date | More time gets a new date there, with the reason |
| Objection | Long text | |
| Signed By, P | Lookup to User | The attorney who signed the answer |
| Answered Date | Date | |
| Corrected Date | Date | When the agency learned that an answer was wrong |
| Discovery Status, R | New choice | New, Being Answered, Waiting For Signature, Answered, In Dispute, Withdrawn |

Each part goes to someone as an Action Item. Its Regarding column points to the request, so it needs no new lookup.

#### Legal Evidence Set

One row is one set of papers that went out or came in. It has the same owner as its matter. It answers a discovery request or a demand.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Matter, R | Lookup to Legal Matter | |
| Legal Discovery Request | Lookup to Legal Discovery Request | |
| Legal Demand | Lookup to Legal Demand | |
| Is Coming In, R | Yes or no | |
| Other Side Party, P | Lookup to Legal Matter Party | Who got it, or who sent it |
| Page Numbers | Text | First and last, as stamped by the evidence tool |
| What Is In It, R | Long text | |
| What Was Held Back | Long text | Moves here from Legal Demand |
| The approval | Four columns | Nothing goes out without it |
| Sent Date | Date | |
| Sent Method | Core's Notice Delivery Method | |
| Received Date | Date | |
| Asked Back Date | Date | Moves here from Legal Demand |

#### Counsel Firm

One row is one outside firm, or one lawyer who works alone. **The person who manages outside firms owns it.** An account can't hold this, because every module reads accounts.

| Column | Type | Notes |
| --- | --- | --- |
| Firm Account, R, P | Lookup to Account | |
| Agreement | Lookup to Core's Agreement | The current contract, with its dates and its limit |
| Billed To Date | Money | Worked out, across every matter on the contract |
| Practice Areas | Long text | What they're good at |
| Insurance End Date | Date | A reminder goes out before it ends |
| Performance Notes | Long text | How earlier work went |
| Counsel Firm Status, R | New choice | Can Take Work, Not Now, Ended |

#### Counsel Request

One row is one time that a firm asks before spending more. **The attorney who manages the firm owns it.**

| Column | Type | Notes |
| --- | --- | --- |
| Counsel Engagement, R | Lookup to Counsel Engagement | |
| Counsel Request Type, R | New choice | Expert, Another Person, More Money, Travel, Other |
| Request Details, R | Long text | |
| Request Reason, R | Long text | |
| Amount Asked | Money | |
| Asked By Person, P | Lookup to Contact | |
| Asked Date, R | Date | |
| Needed By Date | Date | |
| Signing Authority | Lookup to Core's Signing Authority | |
| The approval | Four columns | |

#### Legal Office Rate

**The agency owns it.** One row is what an hour of the office's own work costs. The rate for one matter wins over the rate for a client, and that one wins over the usual rate.

| Column | Type | Notes |
| --- | --- | --- |
| Legal Office Role, R | New choice | Attorney, Senior Attorney, Paralegal, Investigator, Other |
| Client Organization Unit, Client Account | Lookups | Blank for the usual rate |
| Legal Matter | Lookup to Legal Matter | |
| Is Flat Fee, R | Yes or no | |
| Rate Amount, R | Money | |
| Effective Start Date, R; Effective End Date | Date | A change starts a new row |

#### Legal Statement

One row is what one office owes for one month. **The billing person owns it.** The finance system collects the money.

| Column | Type | Notes |
| --- | --- | --- |
| Statement Number, R | Text, numbered automatically | |
| Client Organization Unit, Client Account | Lookups | One of these two is filled in |
| Period Start Date, R; Period End Date, R | Date | |
| Total Hours | Decimal | Worked out |
| Total Amount | Money | Worked out |
| Credited Amount | Money | Worked out |
| Credits Statement | Lookup to Legal Statement | The earlier one that it corrects |
| Checked Date | Date | When the last attorney checked their lines |
| Sent Date | Date | The lines lock |
| Finance Reference Number | Text | |
| Paid Date | Date | |
| Legal Statement Status, R | New choice | Draft, Being Checked, Sent, Paid, Canceled |

A statement shows a matter's number, and never its name.

### Thirty-five columns from the test

| Table | Column | Type | Why |
| --- | --- | --- | --- |
| Legal Matter | Court Stage | New choice: Answer, Trading Evidence, Motions, Mediation, Trial, Appeal | Status can't say how far a lawsuit has gone |
| Legal Matter | Appeal Court Account, P | Lookup to Account | An appeal stays on the same matter |
| Legal Matter | Appeal Case Number | Text | |
| Legal Matter Type | Usual Folders | Long text | Each new matter starts with these |
| Legal Matter Type | Closing Steps | Long text | A flow makes an Action Item for each one |
| Legal Matter Party | What They Know | Long text | |
| Legal Matter Party | Last Talked To Date | Date | |
| Legal Matter Party | Talked To By, P | Lookup to User | |
| Legal Matter Party | Dates They Can't Come | Text | |
| Legal Matter Party | Agreed To Come Date | Date | |
| Legal Date Rule | Court Account | Lookup to Account | Blank when every court counts the same way |
| Legal Date Rule | Closed Day Rule | New choice: Move Later, Move Earlier, Don't Move | A [federal court](https://www.law.cornell.edu/rules/frcp/rule_6) moves a last day that lands on a weekend or a holiday |
| Legal Date Rule | Holiday Calendar | Core's choice | |
| Legal Date Rule | Rule Set Name | Text | When the office bought the rule as part of a set |
| Legal Date Rule | Is Active, R | Yes or no | Someone checks a new rule before it's used |
| Counsel Engagement | Counsel Firm, R | Lookup to Counsel Firm | Takes the place of Firm Account |
| Counsel Engagement | Firm Accepted Date | Date | |
| Counsel Engagement | Latest News | Long text | |
| Counsel Engagement | Latest News Date | Date | A firm that goes quiet shows up |
| Legal Matter Cost | Counsel Request | Lookup to Counsel Request | It shows that the cost was agreed to first |
| Legal Matter Cost | Legal Statement | Lookup to Legal Statement | When an office pays for it |
| Time Entry, in Core | Legal Office Rate | Lookup to Legal Office Rate | Legal Matters adds these seven |
| Time Entry, in Core | Legal Statement | Lookup to Legal Statement | |
| Time Entry, in Core | Legal Chargeable | Yes or no | |
| Time Entry, in Core | Legal Charged Amount | Money | Copied when the statement goes out |
| Time Entry, in Core | Legal Held From Statement Date | Date | An attorney can hold a line back |
| Time Entry, in Core | Legal Charge Question | Long text | What the office asked about the line |
| Time Entry, in Core | Legal Charge Answer | Long text | |
| Document, in Core | Legal Matter | Lookup to Legal Matter | Legal Matters adds these four, as EEO and Misconduct add theirs |
| Document, in Core | Legal Filing | Lookup to Legal Filing | |
| Document, in Core | Legal Evidence Set | Lookup to Legal Evidence Set | |
| Document, in Core | Legal Matter Party, P | Lookup to Legal Matter Party | Such as a witness's statement |
| Document, in Core | Final Date | Date | The final copy locks. Any module can use it. *Changed January 1, 2027:* built in Core with the table. |
| Document, in Core | Is Privileged | Yes or no | It can't go out by mistake. Any module can use it. *Changed January 1, 2027:* built in Core with the table. |
| Recusal, in Core | Recused Organization Unit | Lookup to Organization Unit | It keeps out a whole team. Then Recused Person isn't required. *Changed January 1, 2027:* built in Core with the table. |

**Two columns move, and one leaves.** What Was Held Back and Asked Back Date move from Legal Demand to Legal Evidence Set. One demand can be answered in several sets. Firm Account leaves Counsel Engagement, because the firm has a row of its own. Agreement stays there, so an old engagement keeps the contract that it started under.

### What stays different after the test

- **One entry for each person** is Core's Contact or Account. The library needed a new record for it. Dataverse can find and join doubles.
- **Notes** use Dataverse's timeline, as in the other modules. So everyone who can open the matter can read them. Santa Clara County and Tulsa both ask for private notes, and this design doesn't have them.
- **A copied matter, a locked matter and a reminder about a short week** are things the app does. They need no columns.
- **Old balances, refunds and write-offs** stay in the finance system.
- **Money the agency asks others to pay** waits. Only San Diego County asks for it.

## Decisions

1. **Add the 19 tables** with these columns, for all three rounds of Legal Matters. *Approved.*
2. **Add Executive Item Review Rule and Executive Item Person,** which the design didn't have. *Approved.*
3. **Use the longer table names,** such as Legal Claim and Executive Reply. *Approved.*
4. **Put court judgments in Legal Settlement.** *Approved.*
5. **Send "what should change" to a Corrective Action,** in place of an Action Item. *Approved.*
6. **Hide the amounts the agency expects to pay,** even from people who can open the matter but don't need them. *Approved.*
7. **Move Notice Delivery Method to Core,** and add Claim Or Lawsuit to Corrective Action Source. *Approved.*
8. **Add what [writing Correspondence](#what-writing-correspondence-adds) showed was missing:** three tables with 30 columns, 15 columns on other tables, two new choices and six values. Six approved columns move or leave. *Approved.*
9. **Add what [writing Legal matters](#what-writing-legal-matters-adds) showed was missing:** three tables with 25 columns, 37 columns on other tables, three new choices and three values. Four approved columns move. *Approved.*
10. **Add what [testing Legal matters](#what-testing-legal-matters-adds) showed was missing:** eight tables with 92 columns, 35 columns on other tables and 11 new choices. Two approved columns move and one leaves. *Approved.*

## What hasn't been checked

- **Most of this wasn't tried in Dataverse.** The four riskiest parts were, on made-up tables: the conflict check across teams, hiding a matter's name in a lookup, blocking a payment until the release is signed, and matching a review to the latest draft. The [test](legal-matters-test.md) has the results, and six approved decisions.
- **Lawyers' own ethics rules** still weren't studied. They decide who may see a matter, including system administrators.
- **State rules on claims,** beyond Washington's. The dates are data, so each agency enters its own.
- **How far a conflict check can go.** It searches this module's parties. It can't see cases in other modules. With decision 10, it also searches each attorney's past jobs.
- **King County's detailed checklists** are in attachments I haven't read, and San Diego County's are in a workbook I haven't read. The test used only their main documents.
- **Nobody who works in either office has seen this.** A small office may find Executive Item long, though only eight of its columns are required.
