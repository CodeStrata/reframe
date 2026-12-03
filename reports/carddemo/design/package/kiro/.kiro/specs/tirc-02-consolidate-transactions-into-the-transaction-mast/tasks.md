# Implementation plan: Consolidate transactions into the transaction master (TIRC-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 67 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

- [ ] 1. TIRC-C02-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: TIRC-REQ-F-015_
  - _Rules: TIRC-BR-014_
- [ ] 2. TIRC-C02-T2 [api] Build the scheduled job
  - TIRC-BR-015: Make the merge atomic. Write the combined set to a staging area, publish it as the new version only when the merge succeeds, and discard the staging output when it fails.
  - TIRC-BR-016: After a successful merge, load (upsert) every combined record into the transaction master store, keyed by transaction ID.
  - _Requirements: TIRC-REQ-F-016, TIRC-REQ-F-017, TIRC-REQ-F-018_
  - _Rules: TIRC-BR-015, TIRC-BR-016_
  - _After: TIRC-C02-T1_
- [ ] 3. TIRC-C02-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C02.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-015, TIRC-REQ-F-016, TIRC-REQ-F-017, TIRC-REQ-F-018_
  - _Criteria: TIRC-C02-AC-01, TIRC-C02-AC-02, TIRC-C02-AC-03, TIRC-C02-AC-04_
  - _Golden cases: TIRC-C02-GD-01_
  - _After: TIRC-C02-T1, TIRC-C02-T2_
