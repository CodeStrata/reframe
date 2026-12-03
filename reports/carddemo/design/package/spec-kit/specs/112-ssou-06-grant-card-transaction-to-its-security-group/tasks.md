# Tasks: Grant card transaction to its security group (SSOU-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 141 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] SSOU-C06-T1 [business-rules] Implement the business rules. Requirements: SSOU-REQ-F-012. Rules: SSOU-BR-013.
  - Keep each business rule exactly as specified.
- [ ] SSOU-C06-T2 [api] Build the scheduled job. Requirements: SSOU-REQ-F-012. Rules: SSOU-BR-013. After: SSOU-C06-T1.
  - Build the scheduled job: RACFCMDS in the legacy source.
- [ ] SSOU-C06-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: SSOU-REQ-F-012. Criteria: SSOU-C06-AC-01. Golden cases: SSOU-C06-GD-01. After: SSOU-C06-T1, SSOU-C06-T2.
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SSOU-C06.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] SSOU-C06-T4 [compliance] Review the handling of security. Requirements: SSOU-REQ-F-012. After: SSOU-C06-T1, SSOU-C06-T2.
  - Check storage, logs, screens and audit against the rules.
