# Implementation plan: List the customer master (UP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 58 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data, reporting only; medium risk. Follows Validate customer date of birth: they share CVCUS01Y.

- [ ] 1. UP-C06-T1 [data] Model the data the capability reads and writes
  - Stored records (file records, tables or entities): CVCUS01Y (see data-contracts.md).
  - _Requirements: UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023_
- [ ] 2. UP-C06-T2 [business-rules] Implement error handling and messages
  - Show every message word for word; formatting rules may be restyled to the design system.
  - _Requirements: UP-REQ-F-023, UP-REQ-F-021, UP-REQ-F-022_
  - _Rules: UP-BR-020, UP-BR-021, UP-BR-022_
  - _After: UP-C06-T1_
- [ ] 3. UP-C06-T3 [api] Build the scheduled job
  - UP-BR-019: A scheduled report job with read-only access to the customer store, so it can run alongside other readers. It reads customers in customer-number order and sends its messages and listing to the job's report or log output.
  - _Requirements: UP-REQ-F-020_
  - _Rules: UP-BR-019_
  - _After: UP-C06-T1, UP-C06-T2_
- [ ] 4. UP-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C06.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
  - _Requirements: UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023_
  - _Criteria: UP-C06-AC-01, UP-C06-AC-02, UP-C06-AC-03, UP-C06-AC-04, UP-C06-AC-05, UP-C06-AC-06_
  - _Golden cases: UP-C06-GD-01, UP-C06-GD-02_
  - _After: UP-C06-T1, UP-C06-T2, UP-C06-T3_
- [ ] 5. UP-C06-T5 [compliance] Review the handling of personal data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023_
  - _After: UP-C06-T1, UP-C06-T2, UP-C06-T3_
