# Implementation plan: Grant card transaction to its security group (SSOU-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 141 of 144, money, security and audit. Money, security or audit, so last: it touches security; high risk.

- [ ] 1. SSOU-C06-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: SSOU-REQ-F-012_
  - _Rules: SSOU-BR-013_
- [ ] 2. SSOU-C06-T2 [api] Build the scheduled job
  - Build the scheduled job: RACFCMDS in the legacy source.
  - _Requirements: SSOU-REQ-F-012_
  - _Rules: SSOU-BR-013_
  - _After: SSOU-C06-T1_
- [ ] 3. SSOU-C06-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 1 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/SSOU-C06.json: 1 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: SSOU-REQ-F-012_
  - _Criteria: SSOU-C06-AC-01_
  - _Golden cases: SSOU-C06-GD-01_
  - _After: SSOU-C06-T1, SSOU-C06-T2_
- [ ] 4. SSOU-C06-T4 [compliance] Review the handling of security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SSOU-REQ-F-012_
  - _After: SSOU-C06-T1, SSOU-C06-T2_
