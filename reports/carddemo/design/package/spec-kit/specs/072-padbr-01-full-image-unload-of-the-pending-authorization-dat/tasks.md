# Tasks: Full image unload of the pending authorization database (PADBR-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 68 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] PADBR-C01-T1 [business-rules] Implement error handling and messages. Requirements: PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004. Rules: PADBR-BR-002.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] PADBR-C01-T2 [api] Build the scheduled job. Requirements: PADBR-REQ-F-001. Rules: PADBR-BR-001. After: PADBR-C01-T1.
  - PADBR-BR-001: A scheduled backup job that exports every pending authorization summary and detail (with whatever indexes the store keeps) to a single backup artifact in one consistent read, without locking out online authorization work while it runs (a snapshot or read-consistent export).
- [ ] PADBR-C01-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: PADBR-REQ-F-001, PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004. Criteria: PADBR-C01-AC-01, PADBR-C01-AC-02, PADBR-C01-AC-03. Golden cases: PADBR-C01-GD-01, PADBR-C01-GD-02. After: PADBR-C01-T1, PADBR-C01-T2.
  - 3 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C01.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] PADBR-C01-T4 [compliance] Review the handling of card data. Requirements: PADBR-REQ-F-001, PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004. After: PADBR-C01-T1, PADBR-C01-T2.
  - Check storage, logs, screens and audit against the rules.
