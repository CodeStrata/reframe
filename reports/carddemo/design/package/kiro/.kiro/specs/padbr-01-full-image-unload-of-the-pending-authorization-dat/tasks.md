# Implementation plan: Full image unload of the pending authorization database (PADBR-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 68 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk.

- [ ] 1. PADBR-C01-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004_
  - _Rules: PADBR-BR-002_
- [ ] 2. PADBR-C01-T2 [api] Build the scheduled job
  - PADBR-BR-001: A scheduled backup job that exports every pending authorization summary and detail (with whatever indexes the store keeps) to a single backup artifact in one consistent read, without locking out online authorization work while it runs (a snapshot or read-consistent export).
  - _Requirements: PADBR-REQ-F-001_
  - _Rules: PADBR-BR-001_
  - _After: PADBR-C01-T1_
- [ ] 3. PADBR-C01-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C01.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: PADBR-REQ-F-001, PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004_
  - _Criteria: PADBR-C01-AC-01, PADBR-C01-AC-02, PADBR-C01-AC-03_
  - _Golden cases: PADBR-C01-GD-01, PADBR-C01-GD-02_
  - _After: PADBR-C01-T1, PADBR-C01-T2_
- [ ] 4. PADBR-C01-T4 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: PADBR-REQ-F-001, PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004_
  - _After: PADBR-C01-T1, PADBR-C01-T2_
