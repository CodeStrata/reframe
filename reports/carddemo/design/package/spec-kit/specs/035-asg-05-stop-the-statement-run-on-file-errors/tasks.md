# Tasks: Stop the statement run on file errors (ASG-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 2 of 144, read-only. Read-only, so first: it touches reporting only; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ASG-C05-T1 [data] Model the data the capability reads and writes. Requirements: ASG-REQ-F-025, ASG-REQ-F-026, ASG-REQ-F-027, ASG-REQ-F-028, ASG-REQ-F-029, ASG-REQ-F-030.
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
- [ ] ASG-C05-T2 [business-rules] Implement error handling and messages. Requirements: ASG-REQ-F-025, ASG-REQ-F-026, ASG-REQ-F-027, ASG-REQ-F-028, ASG-REQ-F-029, ASG-REQ-F-030. Rules: ASG-BR-026, ASG-BR-027, ASG-BR-028, ASG-BR-029, ASG-BR-030, ASG-BR-031. After: ASG-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ASG-C05-T3 [api] Build the scheduled job. Requirements: ASG-REQ-F-025, ASG-REQ-F-026, ASG-REQ-F-027, ASG-REQ-F-028, ASG-REQ-F-029, ASG-REQ-F-030. Rules: ASG-BR-026, ASG-BR-027, ASG-BR-028, ASG-BR-029, ASG-BR-030, ASG-BR-031. After: ASG-C05-T1, ASG-C05-T2.
  - Build the scheduled job: CBSTM03A in the legacy source.
- [ ] ASG-C05-T4 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ASG-REQ-F-025, ASG-REQ-F-026, ASG-REQ-F-027, ASG-REQ-F-028, ASG-REQ-F-029, ASG-REQ-F-030. Criteria: ASG-C05-AC-01, ASG-C05-AC-02, ASG-C05-AC-03, ASG-C05-AC-04, ASG-C05-AC-05, ASG-C05-AC-06, ASG-C05-AC-07. Golden cases: ASG-C05-GD-01, ASG-C05-GD-02, ASG-C05-GD-03, ASG-C05-GD-04, ASG-C05-GD-05, ASG-C05-GD-06, ASG-C05-GD-07, ASG-C05-GD-08, ASG-C05-GD-09, ASG-C05-GD-10. After: ASG-C05-T1, ASG-C05-T2, ASG-C05-T3.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C05.json: 10 cases, 8 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
