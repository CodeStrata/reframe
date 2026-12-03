# Tasks: Show holder and account details on the statement (ASG-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 94 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ASG-C03-T1 [data] Model the data the capability reads and writes. Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019.
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
- [ ] ASG-C03-T2 [business-rules] Implement error handling and messages. Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019. Rules: ASG-BR-013, ASG-BR-014, ASG-BR-015, ASG-BR-016, ASG-BR-017, ASG-BR-018, ASG-BR-019. After: ASG-C03-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ASG-C03-T3 [api] Build the scheduled job. Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019. Rules: ASG-BR-013, ASG-BR-014, ASG-BR-015, ASG-BR-016, ASG-BR-017, ASG-BR-018, ASG-BR-019. After: ASG-C03-T1, ASG-C03-T2.
  - Build the scheduled job: CBSTM03A in the legacy source.
- [ ] ASG-C03-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019. Criteria: ASG-C03-AC-01, ASG-C03-AC-02, ASG-C03-AC-03, ASG-C03-AC-04, ASG-C03-AC-05, ASG-C03-AC-06, ASG-C03-AC-07, ASG-C03-AC-08, ASG-C03-AC-09, ASG-C03-AC-10. Golden cases: ASG-C03-GD-01, ASG-C03-GD-02, ASG-C03-GD-03. After: ASG-C03-T1, ASG-C03-T2, ASG-C03-T3.
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C03.json: 3 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ASG-C03-T5 [compliance] Review the handling of money, personal data. Requirements: ASG-REQ-F-013, ASG-REQ-F-014, ASG-REQ-F-015, ASG-REQ-F-016, ASG-REQ-F-017, ASG-REQ-F-018, ASG-REQ-F-019. After: ASG-C03-T1, ASG-C03-T2, ASG-C03-T3.
  - Check storage, logs, screens and audit against the rules.
