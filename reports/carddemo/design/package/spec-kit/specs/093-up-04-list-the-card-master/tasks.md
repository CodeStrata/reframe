# Tasks: List the card master (UP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 60 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Look up an account to view: they share CVACT02Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C04-T1 [data] Model the data the capability reads and writes. Requirements: UP-REQ-F-010, UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016.
  - Stored records (file records, tables or entities): CVACT02Y (see data-contracts.md).
- [ ] UP-C04-T2 [business-rules] Implement error handling and messages. Requirements: UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016, UP-REQ-F-011, UP-REQ-F-012. Rules: UP-BR-010, UP-BR-011, UP-BR-013, UP-BR-014, UP-BR-015. After: UP-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] UP-C04-T3 [api] Build the scheduled job. Requirements: UP-REQ-F-010, UP-REQ-F-013. Rules: UP-BR-009, UP-BR-012. After: UP-C04-T1, UP-C04-T2.
  - UP-BR-009: A scheduled report job with read-only access to the card store, so it can run while other work reads the cards. Its messages and listing go to the job's report or log output.
  - UP-BR-012: The job reads cards in sequence until there are none left. It then releases the card store and ends successfully, logging 'END OF EXECUTION OF PROGRAM CBACT02C' (or its agreed equivalent) as the completion message.
- [ ] UP-C04-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: UP-REQ-F-010, UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016. Criteria: UP-C04-AC-01, UP-C04-AC-02, UP-C04-AC-03, UP-C04-AC-04, UP-C04-AC-05, UP-C04-AC-06, UP-C04-AC-07, UP-C04-AC-08. Golden cases: UP-C04-GD-01, UP-C04-GD-02, UP-C04-GD-03, UP-C04-GD-04, UP-C04-GD-05, UP-C04-GD-06, UP-C04-GD-07, UP-C04-GD-08. After: UP-C04-T1, UP-C04-T2, UP-C04-T3.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C04.json: 8 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] UP-C04-T5 [compliance] Review the handling of card data. Requirements: UP-REQ-F-010, UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013, UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016. After: UP-C04-T1, UP-C04-T2, UP-C04-T3.
  - Check storage, logs, screens and audit against the rules.
