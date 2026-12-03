# Implementation plan: Set up the keyed user security file for sign-on (USPM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 143 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk.

- [ ] 1. USPM-C10-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-073, USPM-REQ-F-074_
  - _Rules: USPM-BR-078, USPM-BR-079_
- [ ] 2. USPM-C10-T2 [api] Build the service
  - USPM-BR-077: Seed the user store from a versioned seed data set (migration or fixture) that is rebuilt from scratch on each run and applied all-or-nothing, so a failed load leaves no partial set.
  - _Requirements: USPM-REQ-N-001_
  - _Rules: USPM-BR-077_
  - _After: USPM-C10-T1_
- [ ] 3. USPM-C10-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 4 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C10.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-N-001, USPM-REQ-F-073, USPM-REQ-F-074_
  - _Criteria: USPM-C10-AC-01, USPM-C10-AC-02, USPM-C10-AC-03, USPM-C10-AC-04_
  - _Golden cases: USPM-C10-GD-01, USPM-C10-GD-02, USPM-C10-GD-03_
  - _After: USPM-C10-T1, USPM-C10-T2_
- [ ] 4. USPM-C10-T4 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-N-001, USPM-REQ-F-073, USPM-REQ-F-074_
  - _After: USPM-C10-T1, USPM-C10-T2_
