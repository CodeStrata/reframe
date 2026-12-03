# Tasks: Extract one day's transactions (TIRC-C16)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 138 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TIRC-C16-T1 [business-rules] Implement the business rules. Requirements: TIRC-REQ-F-154. Rules: TIRC-BR-151.
  - Keep each business rule exactly as specified.
- [ ] TIRC-C16-T2 [api] Build the scheduled job. Requirements: TIRC-REQ-F-155, TIRC-REQ-F-156. Rules: TIRC-BR-152. After: TIRC-C16-T1.
  - TIRC-BR-152: The extract writes a new version of the daily transaction file in the same record structure as the transaction backup, so downstream steps can read it without conversion. That version is published all at once when the step succeeds and discarded when it fails.
- [ ] TIRC-C16-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TIRC-REQ-F-154, TIRC-REQ-F-155, TIRC-REQ-F-156. Criteria: TIRC-C16-AC-01, TIRC-C16-AC-02, TIRC-C16-AC-03, TIRC-C16-AC-04. Golden cases: TIRC-C16-GD-01, TIRC-C16-GD-02. After: TIRC-C16-T1, TIRC-C16-T2.
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C16.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] TIRC-C16-T4 [compliance] Review the handling of card data, money. Requirements: TIRC-REQ-F-154, TIRC-REQ-F-155, TIRC-REQ-F-156. After: TIRC-C16-T1, TIRC-C16-T2.
  - Check storage, logs, screens and audit against the rules.
