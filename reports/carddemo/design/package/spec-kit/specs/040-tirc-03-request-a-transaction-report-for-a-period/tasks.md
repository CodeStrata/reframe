# Tasks: Request a transaction report for a period (TIRC-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 112 of 144, money, security and audit. Money, security or audit, so last: it touches reporting only, security; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TIRC-C03-T1 [data] Model the data the capability reads and writes. Requirements: TIRC-REQ-F-019, TIRC-REQ-F-020, TIRC-REQ-F-021, TIRC-REQ-F-022, TIRC-REQ-F-023, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-026, TIRC-REQ-F-027, TIRC-REQ-F-028, TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031, TIRC-REQ-F-032, TIRC-REQ-F-033, TIRC-REQ-F-034, TIRC-REQ-F-035.
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVTRA05Y.
- [ ] TIRC-C03-T2 [business-rules] Implement the business rules. Requirements: TIRC-REQ-F-019, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-026, TIRC-REQ-F-027, TIRC-REQ-F-029, TIRC-REQ-F-031, TIRC-REQ-F-032, TIRC-REQ-F-033, TIRC-REQ-F-034, TIRC-REQ-F-035. Rules: TIRC-BR-017, TIRC-BR-021, TIRC-BR-022, TIRC-BR-023, TIRC-BR-024, TIRC-BR-027, TIRC-BR-029, TIRC-BR-030, TIRC-BR-031, TIRC-BR-032, TIRC-BR-033. After: TIRC-C03-T1.
  - Keep each business rule exactly as specified.
- [ ] TIRC-C03-T3 [business-rules] Implement error handling and messages. Requirements: TIRC-REQ-F-020. Rules: TIRC-BR-018. After: TIRC-C03-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TIRC-C03-T4 [api] Build the services behind the screens. Requirements: TIRC-REQ-F-028, TIRC-REQ-F-030. Rules: TIRC-BR-025, TIRC-BR-026, TIRC-BR-028. After: TIRC-C03-T1, TIRC-C03-T2, TIRC-C03-T3.
  - TIRC-BR-025: Pass the computed Monthly start and end dates (YYYY-MM-DD) as parameters of the report request that goes to confirmation and is then queued as the report job.
  - TIRC-BR-026: Pass the computed Yearly start and end dates (YYYY-MM-DD) as parameters of the report request that goes to confirmation and is then queued as the report job.
  - TIRC-BR-028: Normalise the custom date parts to numbers before validation, and show them back as two-digit month and day and four-digit year. Typed date inputs that parse to integers do this.
- [ ] TIRC-C03-T5 [ui-modernization] Build the screen Transaction reports (S-REPORT-REQUEST). Requirements: TIRC-REQ-F-020, TIRC-REQ-F-021, TIRC-REQ-F-023, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031, TIRC-REQ-F-033, TIRC-REQ-F-035, TIRC-REQ-F-022. Rules: TIRC-BR-018, TIRC-BR-019, TIRC-BR-020, TIRC-BR-021, TIRC-BR-022, TIRC-BR-027, TIRC-BR-028, TIRC-BR-029, TIRC-BR-031, TIRC-BR-033. After: TIRC-C03-T2, TIRC-C03-T3, TIRC-C03-T4.
  - To the prototype: ui-reference/index.html#/S-REPORT-REQUEST.
  - radio "Report period": One must be chosen: 'Select a report type to print report...'
  - date "Start date": Required for Custom: each missing part is reported ('Start Date - Month can NOT be empty...', likewise Day and Year). Month 1-12, day 1-31, numeric year: 'Start Date - Not a valid Month...', likewise Day and Year. Real calendar date: 'Start Date - Not a valid date...'
  - date "End date": Required for Custom: each missing part is reported ('End Date - Month can NOT be empty...', likewise Day and Year). Month 1-12, day 1-31, numeric year: 'End Date - Not a valid Month...', likewise Day and Year. Real calendar date: 'End Date - Not a valid date...'
  - button "Submit report"
  - message "Result"
  - button "Submit"
- [ ] TIRC-C03-T6 [ui-modernization] Build the screen Application header and navigation (S-APP-SHELL). Requirements: TIRC-REQ-F-019. Rules: TIRC-BR-017. After: TIRC-C03-T2, TIRC-C03-T3, TIRC-C03-T4.
  - To the prototype: ui-reference/index.html#/S-APP-SHELL.
  - display "Signed in as"
- [ ] TIRC-C03-T7 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TIRC-REQ-F-019, TIRC-REQ-F-020, TIRC-REQ-F-021, TIRC-REQ-F-022, TIRC-REQ-F-023, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-026, TIRC-REQ-F-027, TIRC-REQ-F-028, TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031, TIRC-REQ-F-032, TIRC-REQ-F-033, TIRC-REQ-F-034, TIRC-REQ-F-035. Criteria: TIRC-C03-AC-01, TIRC-C03-AC-02, TIRC-C03-AC-03, TIRC-C03-AC-04, TIRC-C03-AC-05, TIRC-C03-AC-06, TIRC-C03-AC-07, TIRC-C03-AC-08, TIRC-C03-AC-09, TIRC-C03-AC-10, TIRC-C03-AC-11, TIRC-C03-AC-12, TIRC-C03-AC-13, TIRC-C03-AC-14, TIRC-C03-AC-15, TIRC-C03-AC-16, TIRC-C03-AC-17, TIRC-C03-AC-18, TIRC-C03-AC-19, TIRC-C03-AC-20. Golden cases: TIRC-C03-GD-01, TIRC-C03-GD-02, TIRC-C03-GD-03, TIRC-C03-GD-04, TIRC-C03-GD-05, TIRC-C03-GD-06, TIRC-C03-GD-07, TIRC-C03-GD-08, TIRC-C03-GD-09, TIRC-C03-GD-10, TIRC-C03-GD-11, TIRC-C03-GD-12, TIRC-C03-GD-13, TIRC-C03-GD-14, TIRC-C03-GD-15, TIRC-C03-GD-16, TIRC-C03-GD-17, TIRC-C03-GD-18, TIRC-C03-GD-19, TIRC-C03-GD-20, TIRC-C03-GD-21, TIRC-C03-GD-22, TIRC-C03-GD-23, TIRC-C03-GD-24, TIRC-C03-GD-25, TIRC-C03-GD-26, TIRC-C03-GD-27. After: TIRC-C03-T1, TIRC-C03-T2, TIRC-C03-T3, TIRC-C03-T4, TIRC-C03-T5, TIRC-C03-T6.
  - 20 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C03.json: 27 cases, 11 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] TIRC-C03-T8 [compliance] Review the handling of security. Requirements: TIRC-REQ-F-019, TIRC-REQ-F-020, TIRC-REQ-F-021, TIRC-REQ-F-022, TIRC-REQ-F-023, TIRC-REQ-F-024, TIRC-REQ-F-025, TIRC-REQ-F-026, TIRC-REQ-F-027, TIRC-REQ-F-028, TIRC-REQ-F-029, TIRC-REQ-F-030, TIRC-REQ-F-031, TIRC-REQ-F-032, TIRC-REQ-F-033, TIRC-REQ-F-034, TIRC-REQ-F-035. After: TIRC-C03-T1, TIRC-C03-T2, TIRC-C03-T3, TIRC-C03-T4, TIRC-C03-T5, TIRC-C03-T6.
  - Check storage, logs, screens and audit against the rules.
