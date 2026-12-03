# Implementation plan: Confirm and submit the report job (TIRC-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 4 of 144, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] 1. TIRC-C04-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVTRA05Y.
  - _Requirements: TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038, TIRC-REQ-F-039, TIRC-REQ-F-040, TIRC-REQ-F-041, TIRC-REQ-F-042, TIRC-REQ-F-043_
- [ ] 2. TIRC-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038, TIRC-REQ-F-039_
  - _Rules: TIRC-BR-034, TIRC-BR-035, TIRC-BR-036, TIRC-BR-037_
  - _After: TIRC-C04-T1_
- [ ] 3. TIRC-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-042, TIRC-REQ-F-043_
  - _Rules: TIRC-BR-039, TIRC-BR-040, TIRC-BR-041_
  - _After: TIRC-C04-T1_
- [ ] 4. TIRC-C04-T4 [api] Build the services behind the screens
  - TIRC-BR-038: Submit the report as a parameterised job run of the transaction report (filter by date range, then the daily transaction report), passing the start and end dates as job parameters.
  - TIRC-BR-039: Hand the job request to the batch scheduler or job queue as one message, and report failure to the user if it cannot be enqueued. No line-by-line job text is needed.
  - _Requirements: TIRC-REQ-F-040, TIRC-REQ-F-041_
  - _Rules: TIRC-BR-038, TIRC-BR-039_
  - _After: TIRC-C04-T1, TIRC-C04-T2, TIRC-C04-T3_
- [ ] 5. TIRC-C04-T5 [ui-modernization] Build the screen Transaction reports (S-REPORT-REQUEST)
  - To the prototype: ui-reference/index.html#/S-REPORT-REQUEST.
  - message "Result"
  - dialog "Submit the <period> report for printing?"
  - button "Submit"
  - _Requirements: TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038, TIRC-REQ-F-040, TIRC-REQ-F-041, TIRC-REQ-F-042, TIRC-REQ-F-043_
  - _Rules: TIRC-BR-034, TIRC-BR-035, TIRC-BR-036, TIRC-BR-038, TIRC-BR-039, TIRC-BR-040, TIRC-BR-041_
  - _After: TIRC-C04-T2, TIRC-C04-T3, TIRC-C04-T4_
- [ ] 6. TIRC-C04-T6 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C04.json: 7 cases, 1 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-036, TIRC-REQ-F-037, TIRC-REQ-F-038, TIRC-REQ-F-039, TIRC-REQ-F-040, TIRC-REQ-F-041, TIRC-REQ-F-042, TIRC-REQ-F-043_
  - _Criteria: TIRC-C04-AC-01, TIRC-C04-AC-02, TIRC-C04-AC-03, TIRC-C04-AC-04, TIRC-C04-AC-05, TIRC-C04-AC-06, TIRC-C04-AC-07, TIRC-C04-AC-08_
  - _Golden cases: TIRC-C04-GD-01, TIRC-C04-GD-02, TIRC-C04-GD-03, TIRC-C04-GD-04, TIRC-C04-GD-05, TIRC-C04-GD-06, TIRC-C04-GD-07_
  - _After: TIRC-C04-T1, TIRC-C04-T2, TIRC-C04-T3, TIRC-C04-T4, TIRC-C04-T5_
