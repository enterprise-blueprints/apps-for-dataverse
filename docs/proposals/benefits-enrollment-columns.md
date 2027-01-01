# Columns: Benefits Enrollment

[Backlog](../backlog.md) · [Build order](patterns-and-build-order.md#a-build-order) · [Benefits enrollment design](projects-and-benefits.md#benefits-enrollment) · [Projects columns](projects-columns.md) · [Personnel and Learning columns](personnel-and-learning-columns.md) · [Fees and Debts columns](fees-and-debts-columns.md) · [Portals](portals.md) · [The rule for people](people.md) · [Who owns a record](ownership.md) · [Design conventions](../design-conventions.md)

**Written December 31, 2026.** **The maintainer approved every decision the same day.** Nothing here is built. It covers step 20 in the build order: both rounds of Benefits Enrollment, which reworks today's HR Benefits. That's 13 tables and 219 columns, with 24 new choices.

**Changed January 1, 2027,** after a [review of every column](column-review.md): some names, types and choices here now match the other pages. Totals on this page are from before that.

## In short

- **The approved design holds.** All 13 tables are here, and [everything that differs](#where-this-differs-from-the-design) is listed together.
- **Dependents need one hidden column for a Social Security number.** Federal tax law asks whoever provides health coverage to report one for each person covered. Beneficiaries still don't need one.
- **An insurer saying "accepted" isn't proof.** Nebraska sent an end date, and the insurer's system ignored it. So someone also checks the insurer's own list.
- **Retirees and survivors are here too,** with a yearly check that they're still living.
- **No record's name holds a person's name.** Most are numbers.

**How to read it:** **R** means required. **P** means a person or an account, or details that identify one. **M** means the column exists today, sometimes under another name, and its values move. "New choice" means a list we'd add. **Worked out** means a flow or Dataverse fills it in, and nobody can edit it.

Each table starts with [what its name shows](property-columns.md#what-a-name-shows): a title, a number, or parts of other columns. The agency owns the first six tables, and all staff can read them. **The benefits office's team owns the rest, and nobody else can open them.** That includes supervisors.

## First round: what's offered

Six tables. It needs the Workforce foundation.

### HR Benefit Plan

**Name:** a title, such as "State Health Plan".

| Column | Type | Notes |
| --- | --- | --- |
| Plan Code, R, M | Text | |
| Benefit Category, R, M | Choice, kept as it is | |
| Insurer Account, P, M | Lookup to Account | Or the company that runs it |
| Agency Pays The Claims, R, M | Yes or no | When the agency is its own insurer |
| Agreement, M | Lookup to Core's Agreement | |
| Group Number, M | Text | |
| Payroll Code, M | Text | |
| Is Taken Before Tax, R, M | Yes or no | Then a change during the year has to fit an event |
| Covers Dependents, R, M | Yes or no | |
| Needs Beneficiary, R, M | Yes or no | |
| Can Be Refused, R, M | Yes or no | |
| Child Age Limit | Whole number | |
| Days To Send Proof | Whole number | |
| Covered While Proof Is Due, R | Yes or no | |
| Event Days Before, Event Days After | Whole number | When someone can change plans. 31 and 60 for federal staff. |
| Missed Premiums Allowed | Whole number | Before the steps to end coverage start |
| Offers Continued Coverage, R | Yes or no | |
| Organization Unit, M | Lookup | Who runs it |
| Legal Authority, M | Lookup | |
| Coverage Summary, M | Long text | |
| Start Date, R, M | Date | |
| End Date, M | Date | |
| Open To New People, R, M | Yes or no | |

**A many-to-many link to Core's Document** holds the plan's papers.

### HR Benefit Option

**Name:** a title, such as "High deductible".

| Column | Type | Notes |
| --- | --- | --- |
| HR Benefit Plan, R, M | Lookup | |
| Option Code, M | Text | |
| Option Summary, M | Long text | |
| Is Default, R, M | Yes or no | For someone who doesn't choose |
| Where It's Offered | Text | Such as certain counties |
| Most Without Health Questions | Money | For life insurance |
| Highest Amount | Money | |
| Start Date, R, M | Date | |
| End Date, M | Date | |

### HR Benefit Coverage Level

**Name:** a title, such as "Employee and children".

| Column | Type | Notes |
| --- | --- | --- |
| HR Benefit Plan, R, M | Lookup | |
| Coverage Code, M | Text | |
| Coverage Type, R, M | Choice, kept as it is | |
| Covers Spouse, Covers Children, R, M | Yes or no | One column today |
| Most Dependents, M | Whole number | |

### HR Benefit Rate

One row is one price, from a date. **It's locked once someone is enrolled at it,** so a new price is a new row.

**Name:** parts. The plan's code, the level and the start date.

| Column | Type | Notes |
| --- | --- | --- |
| HR Benefit Plan, R, M | Lookup | |
| HR Benefit Option, M | Lookup | |
| HR Benefit Coverage Level, M | Lookup | |
| Benefit Rate Kind, R | New choice | Price, Extra Charge, Discount |
| Enrollee Kind, R | New choice | Employee, Retiree, Survivor, Former Spouse, Continued Coverage |
| Workforce Audience, M | Lookup to Workforce Audience | Text today |
| From Age, To Age, M | Whole number | |
| From Salary, To Salary, M | Money | |
| Total Price, R, M | Money | |
| Person's Share, R, M | Money | |
| Agency's Share, R, M | Money | |
| Price Period, R, M | Choice, kept as it is | The list for how often pay is reduced |
| Start Date, R, M | Date | |
| End Date, M | Date | |

### HR Benefit Eligibility Rule

One row is one group of people who can enroll in a plan.

**Name:** a title, such as "Half time or more".

| Column | Type | Notes |
| --- | --- | --- |
| HR Benefit Plan, R, M | Lookup | |
| Enrollee Kind, R | The same choice | |
| Workforce Audience, M | Lookup to Workforce Audience | Three text boxes today |
| Bargaining Unit, M | Lookup to Bargaining Unit | Text today |
| Employment Type, M | The foundation's Employment Type | Text today |
| Least Share Of Full Time, M | Decimal | |
| Lowest Age, Highest Age, M | Whole number | |
| Wait Days, R, M | Whole number | Today this and the next one are their own table |
| Coverage Starts, R, M | New choice | The Same Day, The Next Pay Period, The First Of The Next Month |
| Coverage Ends, R | New choice | The Last Day, The End Of The Pay Period, The End Of The Month |
| Days To Enroll, R | Whole number | 60 for federal staff, and 31 in Washington |
| Rule Notes, M | Long text | |
| Start Date, R | Date | |
| End Date | Date | |

### HR Benefit Enrollment Period

**Name:** a title, such as "Open enrollment for 2028".

| Column | Type | Notes |
| --- | --- | --- |
| Enrollment Period Kind, R, M | New choice | Yearly, Special. A new employee's time is their own, and isn't a row here. |
| Plan Year, R, M | Text | |
| Start Date, End Date, R, M | Date | |
| Late Days Allowed, M | Whole number | |
| Coverage Start Date, R, M | Date | |
| If They Don't Choose, R | New choice | Keep The Same Plan, Move To The Default, No Coverage |
| Workforce Audience, M | Lookup to Workforce Audience | Text today |
| Notice Date, Reminder Date, M | Date | |
| Enrollment Period Status, R, M | Core's Term Status | |

**A many-to-many link to HR Benefit Plan** says which plans are part of it.

## First round: who's covered

Five tables.

### HR Benefit Life Event

One row is one thing that happened to one person.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Event Number, R, M | Text, numbered automatically | |
| Person, R, P, M | Lookup to Contact | The employee or retiree |
| Life Event Type, R, M | Choice, kept, with three more | Death Of The Member, Child Past The Age Limit, Public Coverage Started Or Ended |
| Event Date, R, M | Date | |
| Reported Date, R, M | Date | |
| Reported By Person, P, M | Lookup to Contact | |
| How We Heard, R | New choice | The Person, Their Family, Personnel Action, Insurer, Death Records, Our Yearly Check, Other |
| Personnel Action | Lookup to Personnel Action | |
| Act By Date, M | Date | Worked out from the plan |
| Late Reason | Long text | Required to accept a late one |
| What They Asked For | Long text | |
| Change Fits The Event | Yes or no | Required for a plan taken before tax |
| Needs Proof, R, M | Yes or no | |
| Proof Received Date, M | Date | |
| Benefit Proof Result, M | New choice | Waiting, Accepted, Not Accepted |
| Proof Checked By, P, M | Lookup to User | |
| Proof Checked Date, M | Date | |
| Document, M | Lookup to Core's Document | |
| Life Event Status, R, M | New choice | Reported, Waiting For Proof, Ready, Done, Turned Down, Too Late |

### HR Benefit Enrollment

One row is one person's choice or refusal of one plan. **A change ends this row and starts another.**

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Enrollment Number, R, M | Text, numbered automatically | |
| Person, R, P, M | Lookup to Contact | |
| Enrollee Kind, R | The same choice | |
| Enrolled Through Person, P | Lookup to Contact | The late or former employee, for a survivor or former spouse |
| HR Benefit Plan, R, M | Lookup | |
| HR Benefit Option, M | Lookup | |
| HR Benefit Coverage Level, M | Lookup | |
| Enrollment Type, R, M | Choice, kept as it is | A refusal is a Waiver |
| Enrollment Source, R, M | Choice, kept, with four more | Retirement, Survivor, Continued Coverage, Didn't Choose |
| HR Benefit Enrollment Period, M | Lookup | |
| HR Benefit Life Event, M | Lookup | |
| Replaces Enrollment | Lookup to HR Benefit Enrollment | |
| Submitted By Person, P, M | Lookup to Contact | |
| Submitted Date, M | Date | |
| Enroll By Date | Date | Worked out |
| Late Reason | Long text | Such as something they couldn't control |
| Coverage Start Date, M | Date | |
| Coverage End Date, M | Date | |
| Coverage End Reason | New choice | Changed Plans, Left The Job, Hours Cut, Didn't Pay, Died, Asked To Stop, Plan Ended, Entered By Mistake, Other |
| Total Price, Person's Share, Agency's Share, M | Money | Copied from the rate, and locked |
| Extra Charge | Money | Such as for tobacco use |
| Extra Charge Reason | Text | |
| Price Period, M | Choice, kept as it is | |
| Coverage Amount, M | Money | For life insurance |
| Yearly Amount, M | Money | For a spending account |
| Amount Waiting For Approval | Money | Above what's allowed without health questions |
| Health Question Result | New choice | Waiting, Approved, Not Approved. **Only the answer, never the reasons.** |
| How They Pay, R | New choice | From Pay, From A Pension, By Bill, Nothing To Pay |
| Paid Through Date | Date | Worked out, for By Bill |
| Premiums Missed | Whole number | Worked out |
| Warning Sent Date | Date | Before coverage ends for not paying |
| Confirm By Date | Date | The yearly check, for anyone who isn't an employee |
| Last Confirmed Date | Date | When someone made sure they're living and still qualify |
| Confirmation Sent Date, M | Date | |
| Document, M | Lookup to Core's Document | |
| Enrollment Status, R, M | New choice | Draft, Sent In, Waiting For Proof, Waiting On Health Questions, Active, Refused, Ended, Voided |

**An enrollment that's voided stays,** along with every update sent for it. San Francisco's get dropped.

### HR Benefit Dependent

One row is one family member of one employee or retiree.

**Name:** a number. It can't be their name, because lookups show names to people who can't open the record.

| Column | Type | Notes |
| --- | --- | --- |
| Dependent Number, R | Text, numbered automatically | |
| Member Person, R, P | Lookup to Contact | The employee or retiree |
| First Name, Last Name, R, P | Text | |
| Middle Name, P | Text | |
| Birth Date, R, P | Date | |
| Dependent Kind, R | New choice | Spouse, Domestic Partner, Child, Stepchild, Adopted Child, Foster Child, Child In Their Legal Care, Other |
| Social Security Number, P | Text, hidden column | Only for a plan that has to report it. Seen by the few staff who do that. |
| No Number Reason | Text | Such as a newborn who doesn't have one yet |
| Dependent Person, P | Lookup to Contact | Only when they have rights of their own, such as a former spouse |
| Different Address, P | Long text | |
| Relationship Start Date | Date | The marriage, birth or adoption |
| Dependent Proof Kind | New choice | Birth Certificate, Marriage Certificate, Partner Certificate, Court Papers, Tax Return, Other |
| Proof Due Date | Date | Worked out |
| Proof Received Date | Date | |
| Benefit Proof Result | The same choice | |
| Proof Checked By, P | Lookup to User | |
| Proof Checked Date | Date | |
| Document | Lookup to Core's Document | |
| Court Says To Cover | Yes or no | |
| Court Order End Date | Date | |
| Covered Past The Age Limit | Yes or no | For a disability that the plan accepted. It doesn't say what it is. |
| Check Again Date | Date | |
| Stops Qualifying Date | Date | Worked out from the birth date, or typed for a divorce |
| Stopped Reason | New choice | Too Old, Divorce, Died, No Proof, Court Order Ended, Other |
| Notice Sent Date | Date | Before coverage ends |
| May Be Covered Twice | Yes or no | Worked out. The same name and birth date is under someone else. |
| Dependent Status, R | New choice | Waiting For Proof, Qualifies, Proof Not Accepted, Stopped |

### HR Benefit Covered Dependent

One row puts one dependent on one enrollment.

**Name:** parts. The enrollment's number and the dependent's.

| Column | Type | Notes |
| --- | --- | --- |
| HR Benefit Enrollment, R | Lookup | |
| HR Benefit Dependent, R | Lookup | |
| Coverage Start Date, R | Date | A newborn's is the day of birth |
| Coverage End Date | Date | |
| Coverage Amount | Money | For life insurance |

**It can't end early while a court says to cover them.**

### HR Benefit Beneficiary

One row is one person, trust or estate named to get a payment.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Beneficiary Number, R | Text, numbered automatically | |
| HR Benefit Enrollment, R, M | Lookup | |
| Beneficiary Type, R, M | Choice, kept as it is | |
| Beneficiary Name, R, P, M | Text | As typed |
| Relationship, R, M | Choice, kept as it is | |
| Birth Date, P, M | Date | |
| Phone, Email, P, M | Text | |
| Address, P, M | Long text | |
| Share Percent, R, M | Decimal | Shares of one type add up to 100 |
| Signed Date, R | Date | |
| Start Date, R, M | Date | |
| End Date, M | Date | |
| Document, M | Lookup to Core's Document | |

**A new form replaces the whole list,** so the old rows all end on the same day. Nobody's share is left over.

## Second round: telling others, and keeping coverage

Two tables.

### HR Benefit Carrier Update

One row is one thing to tell an insurer or payroll. A flow makes it.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Update Number, R | Text, numbered automatically | Also the order to send them in |
| HR Benefit Enrollment, R | Lookup | |
| HR Benefit Covered Dependent | Lookup | |
| Update Goes To, R | New choice | Insurer, Payroll, Retirement System |
| Carrier Update Kind, R | New choice | Start, Change, End, Undo |
| Effective Date, R | Date | |
| Sent Date Time | Date and time | |
| File Name | Text | |
| Answered Date | Date | |
| Refused Reason | Long text | |
| Replaces Update | Lookup to HR Benefit Carrier Update | When it's fixed and sent again |
| Seen On Their List Date | Date | When the insurer's own list matched ours |
| Carrier Update Status, R | New choice | Waiting, Sent, Accepted, Refused, Confirmed |

**An End is done only at Confirmed.** Until then it stays on a list that someone works through.

### HR Benefit Continuation Offer

One row is one household's right to keep paying for coverage.

**Name:** a number.

| Column | Type | Notes |
| --- | --- | --- |
| Offer Number, R | Text, numbered automatically | |
| HR Benefit Enrollment, R | Lookup | The one that's ending |
| Offered Person, R, P | Lookup to Contact | |
| Continuation Event, R | New choice | Died, Job Ended, Hours Cut, Divorce Or Separation, Started Medicare, Child Past The Age Limit |
| Event Date, R | Date | |
| Heard Date, R | Date | |
| Tell Plan By Date | Date | Worked out. 30 days for a state or local employer. |
| Told Plan Date | Date | |
| Notice Due Date | Date | Worked out. 14 days after that. |
| Notice Sent Date | Date | |
| Notice Sent To, P | Long text | The address used, copied and locked |
| Not Offered Reason | Long text | Such as gross misconduct |
| Answer By Date | Date | Worked out. At least 60 days. |
| Continuation Answer | New choice | Yes, No, No Answer |
| Answered Date | Date | |
| First Payment Due Date | Date | Worked out. 45 days after a yes. |
| First Payment Date | Date | |
| Longest End Date | Date | Worked out. 18 or 36 months. |
| Longer Reason | New choice | Disability, Second Event, Other |
| New Enrollment | Lookup to HR Benefit Enrollment | |
| Continuation Status, R | New choice | Event Reported, Notice Due, Waiting For An Answer, Waiting For Payment, Covered, Turned Down, Ended |

**A many-to-many link to HR Benefit Dependent** lists everyone it covers. A family member who wants something different gets their own offer.

## What goes away

| Today | Where it goes |
| --- | --- |
| Claim | Nowhere. Insurers and the companies that run plans handle them. |
| Cost Allocation | The finance system |
| Deduction Code | Payroll Code and Is Taken Before Tax, on the plan |
| Election | The amounts on the enrollment |
| Life Event Change | A new enrollment that points to the one it replaces |
| Plan Document | Core's Document |
| Provider | The insurer's Account, and the Agreement |
| Waiting Period | The eligibility rule |
| Beneficiary: Social Security number, and links to contacts | Nowhere |
| Plan: parent plan, plan year, framework, life cycle and several enrollments | The option, the period and the dates |
| Option: premium | The rate |
| Rate: percentages and contribution types | The amounts themselves |
| Eligibility rule: locations, rule type and order | Where It's Offered, on the option |

## Links and columns these add

| Table | Gains |
| --- | --- |
| Fee, in Fees and Debts | HR Benefit Enrollment, for a monthly bill |
| Debt, in Fees and Debts | HR Benefit Enrollment |

That's two columns. Debt Type already has Unpaid Premium.

## Tested against real rules

| What the rule asks for | This design |
| --- | --- |
| **[Federal enrollment](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol2/xml/CFR-2025-title5-vol2-sec890-301.xml):** 60 days for a new employee, and from 31 days before to 60 days after a family change | Yes |
| Late enrollment, for something they couldn't control | Yes. Late Reason was added by this test. |
| A child that a court says to cover | Yes. Three columns were added by this test. |
| **[Removing a family member](https://www.govinfo.gov/content/pkg/CFR-2025-title5-vol2/xml/CFR-2025-title5-vol2-sec890-308.xml):** ask for proof, allow 60 days, and then allow 60 days to object | Yes. The objection is Core's Decision Appeal. |
| **[Washington's 31 days](https://app.leg.wa.gov/WAC/default.aspx?cite=182-08-197):** then the state picks plans, leaves out dependents, and adds a tobacco charge | Yes. Extra Charge was added by this test. |
| More life insurance, with the insurer's approval | Yes |
| **[Washington's dependents](https://app.leg.wa.gov/WAC/default.aspx?cite=182-12-262):** 60 days to say someone stopped qualifying. Late reports can mean bills. | Mostly. It shows a report was late, and a person decides what to bill. |
| **[Changes before tax](https://www.govinfo.gov/content/pkg/CFR-2025-title26-vol2/xml/CFR-2025-title26-vol2-sec1-125-4.xml)** have to fit the event | Yes. Someone says so, and no rule checks it. |
| **[Continued coverage](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap6A-subchapXX-sec300bb-2.htm):** 18 months for a job ending, 36 for most other events, and 29 with a disability | Yes. Longer Reason was added by this test. |
| A price of up to 102 percent | Yes, as its own rate |
| **[At least 60 days to choose](https://www.govinfo.gov/content/pkg/USCODE-2023-title42/html/USCODE-2023-title42-chap6A-subchapXX-sec300bb-5.htm),** with each person free to choose differently | Yes |
| **[A yearly tax report](https://www.govinfo.gov/content/pkg/USCODE-2023-title26/html/USCODE-2023-title26-subtitleF-chap61-subchapA-partIII-subpartD-sec6055.htm)** on each covered person, with a taxpayer number and the dates | Mostly. It holds the facts, and something else has to make the form. |

**And against what auditors and buyers found:**

| What they found or asked for | This design |
| --- | --- |
| [Maryland](https://dls.maryland.gov/pubs/prod/NoPblTabPDF/OPSB25.pdf): coverage went on after people stopped paying | Yes, for people who are billed |
| [Nebraska](https://auditors.nebraska.gov/APA_Reports/2026/SA65-04152026-April_15_2026_State_Employee_Health_Insurance_Program_Letter.pdf): a retiree's death went unreported while forms kept coming in | Mostly. The yearly check has to be more than a form in the mail. |
| An end date that the insurer's system ignored | Yes. Seen On Their List Date was added by this test. |
| [San Francisco, 2026](https://sfhss.org/sites/default/files/2026-05/Appendix%20A_PSoft%20Phase%20II%20Implementation%20Scope%20of%20Services.pdf): proof dates for each kind of paper | Mostly. One paper for each dependent. |
| Two people covering the same child, or a spouse covered twice | Partly. It flags a match on name and birth date, and a person looks. |
| Updates sent in the right order | Yes |
| [New York City, 2025](https://www.nyc.gov/assets/olr/downloads/pdf/rfp/olr-na-deva-03102025-final.pdf): check every dependent's proof, in stages | Mostly. It has the facts for each dependent, and no record of the check itself. |
| A final letter that allows 14 business days, and 60 days to get coverage back | Yes |
| [South Carolina, 2019](https://www.procurement.sc.gov/files/2019%20PEBA%20NEW%20BAS%20RFP.docx): bill employers and members each month, and match every payment | Partly. Fees and Debts bills a person. Billing hundreds of employers isn't designed. |
| Deaths reported from several places, which stop coverage and start the survivors' | Yes. How We Heard was added by this test. |
| Retirement and insurance in one system | No. [Retirement](performance-separations-retirement-labor-columns.md) is another module. |
| [Williamson County, Texas](https://ebids.wilco.org/files/bid951/Exhibit%20C%20RFP%20Web%20Based%20Enrollment%20Requirements%20fillable.pdf): enroll online at any hour, and compare plans | No. Both need a portal. |
| A list of children about to reach the age limit | Yes |

## Where this differs from the design

| Change | Why |
| --- | --- |
| Dependent gains a hidden Social Security number | The tax law asks for it. The design said I'd bring this back to you. |
| Carrier Update has a second check | An accepted update can still go wrong |
| Enrollment covers survivors and former spouses | They enroll in their own right, and the case Nebraska found was about one |
| The Workforce foundation's audiences replace six text boxes | Learning already uses them, and a flow can read them |
| An enrollment period is only for everyone at once | A new employee's 60 days is a date on their own enrollment |

## Library changes

The domain isn't in the library yet. Its outline gains four things:

| Process | Add |
| --- | --- |
| Enroll someone | What happens when they don't choose |
| Cover a family | Court orders, and someone covered twice |
| Tell the insurer | Checking against the insurer's own list |
| Keep people who leave covered | How long it lasts, and why it can last longer |

## Decisions

Every decision is approved.

1. **Build the first round,** 11 tables, with these columns. *Approved.*
2. **Build the second round,** two tables. *Approved.*
3. **Remove eight tables** and the columns listed under [What goes away](#what-goes-away). *Approved.*
4. **Keep a Social Security number for a dependent,** in one hidden column, and only when the plan has to report it. *Approved.* This is the most sensitive column in the project. An agency whose insurer does the reporting should leave it empty.
5. **Check the insurer's own list** before an ended enrollment counts as done. *Approved.*
6. **Include survivors and former spouses,** with a yearly check. *Approved.*
7. **Use numbers for names,** even for dependents. *Approved.* Staff will see "DEP-00412" in a list, so each view also needs the name column.
8. **Add HR Benefit Enrollment to Fee and Debt.** *Approved.* Fee is a shared feature, and this lookup belongs to our module.
9. **Add the 24 new choices.** *Approved.*

## What hasn't been checked

- **Nothing was tried in Dataverse for this page.** Hidden columns worked in the [Legal Matters test](legal-matters-test.md).
- **Medical privacy.** The federal rule leaves [an employer's own employment records](https://www.law.cornell.edu/cfr/text/45/160.103) out. A plan may also [tell the employer who's enrolled](https://www.law.cornell.edu/cfr/text/45/164.504). An agency that pays its own claims may be running a plan that the rule covers. **A lawyer should decide that,** and I haven't read the rest of the rule.
- **Other facts insurers need,** such as sex, or a Medicare number. What to ask about people is [still open](../backlog.md) for every domain.
- **South Carolina's detailed requirements.** I read the request's main document. The list of system functions is in other files.
- **Whether agencies would enroll people here at all.** It's still worth asking one before step 20.
- **Forms, views, roles and flows.** Those come with the build.
