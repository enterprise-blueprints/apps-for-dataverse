# Court Case Management Changelog

## Unreleased

### Added
- Court Case Management, for state and local trial courts, on the Adjudication Foundation. Its first round follows a civil case from service through a default or a judgment to enforcement. It requires Core 1.5.0.6 and the Adjudication Foundation. It reuses the unique name `appbase_courtcasemanagement`, which the module now called Appeals had until December 2026.
- Columns on the foundation's Adjudication Case: Track, Track Assigned Date, Amount Demanded and Next Event Date.
- Columns on the foundation's Decision, for a judgment: Entered Date, Notice Of Entry Date, Enforcement Stayed Until, Expiration Date and Renewed Date.
- Tables: Service, Default Request, Disposition, Judgment Award and Writ, with forms, views and nine choices.
- Flows: Court - Set the Response Deadline When Papers Are Served; Court - Update the Next Event Date When a Hearing Changes and When a Deadline Changes; and Court - Set the Case's Disposition When Its Last Claim Is Disposed Of.
- Views for the caseflow manager: Open Cases With No Next Event, Served Cases Past The Response Deadline, and Motions Under Submission.
- Security roles: Court - Clerk, Court - Judge and Court - Supervisor.
- The Court Case Management app, with a Court Case form for the case and a Court Judgment form for decisions.
- Sample data: service, the judgment's award and a writ on the foundation's Johnson v. Chen, and a default case, Sharma v. Wilson.
- Family and probate cases. Columns on the foundation's Adjudication Case: Decedent, Date Of Death and Estate Value. Columns on the foundation's Case Party: Appointment Order and Letters Issued Date.
- Tables: Protection Order, Mediation, Fiduciary Report and Bond, with forms, views and eleven choices.
- Flows: Court - Flag a Mediation When the Parties Have a Protection Order; Court - Keep a Fiduciary Report's Deadline Current; Court - Mark a Bond Replaced When a New One Is Filed; Court - Mark a Protection Order Replaced When a New One Is Issued; and Court - Copy the Service Date to a Protection Order.
- Views: Protection Orders Not Confirmed By The Registry, Protection Orders Expiring In 30 Days, Mediations Flagged For Safety, Fiduciary Reports Due In 15 Days, Overdue Fiduciary Reports, Reports Waiting For The Examiner, and Bonds Ordered But Not Filed.
- Security roles: Court - Mediator and Court - Probate Examiner. Court - Clerk, Court - Judge and Court - Supervisor cover the new tables.
- The app's Court Party form, Family and Probate tabs on the Court Case form, and Family and Probate groups in the site map, with the foundation's Conditions under Record.
- Sample data: a protection order case and the custody case that follows it, a guardianship and an estate, with family and probate case types.
- Participation and confidentiality. Columns on the foundation's Case Party: In Custody and Custody Facility, on the Court Party form with Notice Role and Address Confidential.
- An Access tab on the Court Case form, with access restrictions, interpreter requests and internal notes, and an Access group in the site map, with interpreter requests, accommodation requests and access restrictions. Appearances are under Calendar and Internal Notes under Record.
- Sample data: a sealed exhibit in the custody case and the order that seals it, the protection order case's confidential information form and Elena Varga's confidential address, the guardianship's confidential capacity declaration, an heir with a Required notice role in the estate, and the judge's note on the custody case.
- A Records tab on the Court Case form and public releases on the Court Judgment form, from the foundation's link to Records Management, with its tables in the app. It requires Records Management 1.0.0.2, so install that first.

### Changed
- Judgment awards, protection orders, services, default requests, fiduciary reports, mediations and writs number themselves, such as JA-00001. Rules name a bond after its case's number and its own, and a disposition after its case's number and its date. Records that are there keep their names until someone changes a column the name comes from.
- The Case Party form shows the Party Number. The party, decision and motion forms lock the name, which the Adjudication foundation fills in.
- The 34 date-only columns store a date with no time, so everyone sees the same date. Before, dates that flows or the sample data filled in showed a day early in US time zones. This can't be undone. After upgrading an installation that has records, convert its dates and turn its flows off and on again, as [`convert_dates.py`](https://github.com/enterprise-blueprints/apps-for-dataverse/blob/main/.scripts/dataverse/convert_dates.py) does.

### Fixed
- Court - Flag a Mediation When the Parties Have a Protection Order, Court - Keep a Fiduciary Report's Deadline Current, and Court - Set the Case's Disposition When Its Last Claim Is Disposed Of turn on. Apostrophes in their step names had broken their expressions.
- The two flows that update Next Event Date work when a case has no scheduled hearing.
- Court - Set the Case's Disposition When Its Last Claim Is Disposed Of waits until a disposition has a type. One with no type used to clear the case's Disposition Type.
- Court - Set the Response Deadline When Papers Are Served and Court - Keep a Fiduciary Report's Deadline Current name the deadline after the party, and quick changes to a record no longer make a second deadline.
- Lists of service, default requests, dispositions, judgment awards, writs, protection orders, mediations, fiduciary reports and bonds inside other records' forms show their own columns. Before, they showed only the name and an empty Created On.
