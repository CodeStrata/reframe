# Tasks: List the card cross-reference master (UP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 57 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Validate customer date of birth: they share CVACT03Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C05-T1 [data] Model the data the capability reads and writes. Requirements: UP-REQ-F-017, UP-REQ-F-018, UP-REQ-F-019.
  - Stored records (file records, tables or entities): CVACT03Y (see data-contracts.md).
- [ ] UP-C05-T2 [business-rules] Implement error handling and messages. Requirements: UP-REQ-F-018, UP-REQ-F-019. Rules: UP-BR-017, UP-BR-018. After: UP-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] UP-C05-T3 [api] Build the scheduled job. Requirements: UP-REQ-F-017. Rules: UP-BR-016. After: UP-C05-T1, UP-C05-T2.
  - UP-BR-016: A scheduled report job with read-only access to the card cross-reference store, so it can run alongside other readers. Its messages and listing go to the job's report or log output.
- [ ] UP-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: UP-REQ-F-017, UP-REQ-F-018, UP-REQ-F-019. Criteria: UP-C05-AC-01, UP-C05-AC-02, UP-C05-AC-03. Golden cases: UP-C05-GD-01, UP-C05-GD-02. After: UP-C05-T1, UP-C05-T2, UP-C05-T3.
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/UP-C05.json: 2 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] UP-C05-T5 [compliance] Review the handling of card data. Requirements: UP-REQ-F-017, UP-REQ-F-018, UP-REQ-F-019. After: UP-C05-T1, UP-C05-T2, UP-C05-T3.
  - Check storage, logs, screens and audit against the rules.
