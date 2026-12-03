# Tasks: List the customer master (UP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 58 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data, reporting only; medium risk. Follows Validate customer date of birth: they share CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C06-T1 [data] Model the data the capability reads and writes. Requirements: UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023.
  - Stored records (file records, tables or entities): CVCUS01Y (see data-contracts.md).
- [ ] UP-C06-T2 [business-rules] Implement error handling and messages. Requirements: UP-REQ-F-023, UP-REQ-F-021, UP-REQ-F-022. Rules: UP-BR-020, UP-BR-021, UP-BR-022. After: UP-C06-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] UP-C06-T3 [api] Build the scheduled job. Requirements: UP-REQ-F-020. Rules: UP-BR-019. After: UP-C06-T1, UP-C06-T2.
  - UP-BR-019: A scheduled report job with read-only access to the customer store, so it can run alongside other readers. It reads customers in customer-number order and sends its messages and listing to the job's report or log output.
- [ ] UP-C06-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023. Criteria: UP-C06-AC-01, UP-C06-AC-02, UP-C06-AC-03, UP-C06-AC-04, UP-C06-AC-05, UP-C06-AC-06. Golden cases: UP-C06-GD-01, UP-C06-GD-02. After: UP-C06-T1, UP-C06-T2, UP-C06-T3.
  - 6 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C06.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] UP-C06-T5 [compliance] Review the handling of personal data. Requirements: UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022, UP-REQ-F-023. After: UP-C06-T1, UP-C06-T2, UP-C06-T3.
  - Check storage, logs, screens and audit against the rules.
