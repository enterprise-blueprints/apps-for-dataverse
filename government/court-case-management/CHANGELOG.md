# Court Case Management Changelog

## Unreleased

### Added
- Court Case Management, for state and local trial courts, on the Adjudication Foundation. Its first round follows a civil case from service through a default or a judgment to enforcement. It requires Core 1.5.0.0 and the Adjudication Foundation. It reuses the unique name `appbase_courtcasemanagement`, which the module now called Appeals had until December 2026.
- Columns on the foundation's Adjudication Case: Track, Track Assigned Date, Amount Demanded and Next Event Date.
- Columns on the foundation's Decision, for a judgment: Entered Date, Notice Of Entry Date, Enforcement Stayed Until, Expiration Date and Renewed Date.
- Tables: Service, Default Request, Disposition, Judgment Award and Writ, with forms, views and nine choices.
- Flows: Court - Set the Response Deadline When Papers Are Served; Court - Update the Next Event Date When a Hearing Changes and When a Deadline Changes; and Court - Set the Case's Disposition When Its Last Claim Is Disposed Of.
- Views for the caseflow manager: Open Cases With No Next Event, Served Cases Past The Response Deadline, and Motions Under Submission.
- Security roles: Court - Clerk, Court - Judge and Court - Supervisor.
- The Court Case Management app, with a Court Case form for the case and a Court Judgment form for decisions.
- Sample data: service, the judgment's award and a writ on the foundation's Johnson v. Chen, and a default case, Sharma v. Wilson.
