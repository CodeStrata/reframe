# Implementation plan: Seed the sequential and relative user security files (USPM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 144 of 144, money, security and audit. Money, security or audit, so last: it touches personal data, security, record updates; high risk.

- [ ] 1. USPM-C11-T1 [business-rules] Implement the business rules
  - Keep each business rule exactly as specified.
  - _Requirements: USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077_
  - _Rules: USPM-BR-080, USPM-BR-081, USPM-BR-082_
- [ ] 2. USPM-C11-T2 [api] Build the scheduled job
  - USPM-BR-083: A seed step that empties the relative-record user store and loads every seed user into it, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.
  - USPM-BR-084: A seed step that empties the entry-sequenced user store and loads every seed user into it in seed order, run regardless of earlier steps' outcome; if the modern design needs no separate store, it becomes a no-op on the single user store.
  - _Requirements: USPM-REQ-N-002, USPM-REQ-N-003_
  - _Rules: USPM-BR-083, USPM-BR-084_
  - _After: USPM-C11-T1_
- [ ] 3. USPM-C11-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/USPM-C11.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-N-002, USPM-REQ-N-003_
  - _Criteria: USPM-C11-AC-01, USPM-C11-AC-02, USPM-C11-AC-03, USPM-C11-AC-04, USPM-C11-AC-05, USPM-C11-AC-06_
  - _Golden cases: USPM-C11-GD-01, USPM-C11-GD-02, USPM-C11-GD-03_
  - _After: USPM-C11-T1, USPM-C11-T2_
- [ ] 4. USPM-C11-T4 [compliance] Review the handling of personal data, security
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: USPM-REQ-F-075, USPM-REQ-F-076, USPM-REQ-F-077, USPM-REQ-N-002, USPM-REQ-N-003_
  - _After: USPM-C11-T1, USPM-C11-T2_
