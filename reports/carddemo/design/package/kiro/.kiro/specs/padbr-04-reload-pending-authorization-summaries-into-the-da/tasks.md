# Implementation plan: Reload pending authorization summaries into the database (PADBR-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 64 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

- [ ] 1. PADBR-C04-T1 [data] Model the data the capability reads and writes
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
  - _Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026, PADBR-REQ-F-027, PADBR-REQ-F-028, PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032_
- [ ] 2. PADBR-C04-T2 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: PADBR-REQ-F-027, PADBR-REQ-F-028_
  - _Rules: PADBR-BR-027, PADBR-BR-028_
  - _After: PADBR-C04-T1_
- [ ] 3. PADBR-C04-T3 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032_
  - _Rules: PADBR-BR-029, PADBR-BR-030, PADBR-BR-031, PADBR-BR-032_
  - _After: PADBR-C04-T1_
- [ ] 4. PADBR-C04-T4 [api] Build the scheduled job
  - PADBR-BR-025: A scheduled restore job with write access to the pending authorization store that reads the summary extract and the detail extract as shared, read-only inputs.
  - PADBR-BR-026: Load in two ordered passes: insert every summary from the summary extract to its end, then every detail from the detail extract to its end, so each detail's parent summary exists before the detail is attached; close both inputs afterwards.
  - _Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026_
  - _Rules: PADBR-BR-025, PADBR-BR-026_
  - _After: PADBR-C04-T1, PADBR-C04-T2, PADBR-C04-T3_
- [ ] 5. PADBR-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C04.json: 10 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026, PADBR-REQ-F-027, PADBR-REQ-F-028, PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032_
  - _Criteria: PADBR-C04-AC-01, PADBR-C04-AC-02, PADBR-C04-AC-03, PADBR-C04-AC-04, PADBR-C04-AC-05, PADBR-C04-AC-06, PADBR-C04-AC-07, PADBR-C04-AC-08_
  - _Golden cases: PADBR-C04-GD-01, PADBR-C04-GD-02, PADBR-C04-GD-03, PADBR-C04-GD-04, PADBR-C04-GD-05, PADBR-C04-GD-06, PADBR-C04-GD-07, PADBR-C04-GD-08, PADBR-C04-GD-09, PADBR-C04-GD-10_
  - _After: PADBR-C04-T1, PADBR-C04-T2, PADBR-C04-T3, PADBR-C04-T4_
- [ ] 6. PADBR-C04-T6 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026, PADBR-REQ-F-027, PADBR-REQ-F-028, PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032_
  - _After: PADBR-C04-T1, PADBR-C04-T2, PADBR-C04-T3, PADBR-C04-T4_
