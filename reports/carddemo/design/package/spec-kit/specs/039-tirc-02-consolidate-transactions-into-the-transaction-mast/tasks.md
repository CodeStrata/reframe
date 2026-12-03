# Tasks: Consolidate transactions into the transaction master (TIRC-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 67 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TIRC-C02-T1 [business-rules] Implement the business rules. Requirements: TIRC-REQ-F-015. Rules: TIRC-BR-014.
  - Keep each business rule exactly as specified.
- [ ] TIRC-C02-T2 [api] Build the scheduled job. Requirements: TIRC-REQ-F-016, TIRC-REQ-F-017, TIRC-REQ-F-018. Rules: TIRC-BR-015, TIRC-BR-016. After: TIRC-C02-T1.
  - TIRC-BR-015: Make the merge atomic. Write the combined set to a staging area, publish it as the new version only when the merge succeeds, and discard the staging output when it fails.
  - TIRC-BR-016: After a successful merge, load (upsert) every combined record into the transaction master store, keyed by transaction ID.
- [ ] TIRC-C02-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TIRC-REQ-F-015, TIRC-REQ-F-016, TIRC-REQ-F-017, TIRC-REQ-F-018. Criteria: TIRC-C02-AC-01, TIRC-C02-AC-02, TIRC-C02-AC-03, TIRC-C02-AC-04. Golden cases: TIRC-C02-GD-01. After: TIRC-C02-T1, TIRC-C02-T2.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C02.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
