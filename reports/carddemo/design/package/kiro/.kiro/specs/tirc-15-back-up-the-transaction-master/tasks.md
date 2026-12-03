# Implementation plan: Back up the transaction master (TIRC-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 137 of 144, money, security and audit. Money, security or audit, so last: it touches card data, money; high risk.

- [ ] 1. TIRC-C15-T1 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: TIRC-REQ-F-152, TIRC-REQ-F-153_
  - _Rules: TIRC-BR-150_
- [ ] 2. TIRC-C15-T2 [api] Build the scheduled job
  - TIRC-BR-149: A scheduled full export of the transaction store. It reads every transaction while other readers and writers keep working, and writes them in the full transaction record layout to a new, versioned backup that sits beside the earlier versions.
  - _Requirements: TIRC-REQ-F-151_
  - _Rules: TIRC-BR-149_
  - _After: TIRC-C15-T1_
- [ ] 3. TIRC-C15-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TIRC-C15.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: TIRC-REQ-F-151, TIRC-REQ-F-152, TIRC-REQ-F-153_
  - _Criteria: TIRC-C15-AC-01, TIRC-C15-AC-02, TIRC-C15-AC-03_
  - _Golden cases: TIRC-C15-GD-01, TIRC-C15-GD-02_
  - _After: TIRC-C15-T1, TIRC-C15-T2_
- [ ] 4. TIRC-C15-T4 [compliance] Review the handling of card data, money
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: TIRC-REQ-F-151, TIRC-REQ-F-152, TIRC-REQ-F-153_
  - _After: TIRC-C15-T1, TIRC-C15-T2_
