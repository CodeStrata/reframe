# Tasks: Reload pending authorization summaries into the database (PADBR-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 64 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] PADBR-C04-T1 [data] Model the data the capability reads and writes. Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026, PADBR-REQ-F-027, PADBR-REQ-F-028, PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032.
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
- [ ] PADBR-C04-T2 [business-rules] Implement the business rules. Requirements: PADBR-REQ-F-027, PADBR-REQ-F-028. Rules: PADBR-BR-027, PADBR-BR-028. After: PADBR-C04-T1.
  - Keep each business rule exactly as specified.
- [ ] PADBR-C04-T3 [business-rules] Implement error handling and messages. Requirements: PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032. Rules: PADBR-BR-029, PADBR-BR-030, PADBR-BR-031, PADBR-BR-032. After: PADBR-C04-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] PADBR-C04-T4 [api] Build the scheduled job. Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026. Rules: PADBR-BR-025, PADBR-BR-026. After: PADBR-C04-T1, PADBR-C04-T2, PADBR-C04-T3.
  - PADBR-BR-025: A scheduled restore job with write access to the pending authorization store that reads the summary extract and the detail extract as shared, read-only inputs.
  - PADBR-BR-026: Load in two ordered passes: insert every summary from the summary extract to its end, then every detail from the detail extract to its end, so each detail's parent summary exists before the detail is attached; close both inputs afterwards.
- [ ] PADBR-C04-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026, PADBR-REQ-F-027, PADBR-REQ-F-028, PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032. Criteria: PADBR-C04-AC-01, PADBR-C04-AC-02, PADBR-C04-AC-03, PADBR-C04-AC-04, PADBR-C04-AC-05, PADBR-C04-AC-06, PADBR-C04-AC-07, PADBR-C04-AC-08. Golden cases: PADBR-C04-GD-01, PADBR-C04-GD-02, PADBR-C04-GD-03, PADBR-C04-GD-04, PADBR-C04-GD-05, PADBR-C04-GD-06, PADBR-C04-GD-07, PADBR-C04-GD-08, PADBR-C04-GD-09, PADBR-C04-GD-10. After: PADBR-C04-T1, PADBR-C04-T2, PADBR-C04-T3, PADBR-C04-T4.
  - 8 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C04.json: 10 cases, 3 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] PADBR-C04-T6 [compliance] Review the handling of card data. Requirements: PADBR-REQ-F-025, PADBR-REQ-F-026, PADBR-REQ-F-027, PADBR-REQ-F-028, PADBR-REQ-F-029, PADBR-REQ-F-030, PADBR-REQ-F-031, PADBR-REQ-F-032. After: PADBR-C04-T1, PADBR-C04-T2, PADBR-C04-T3, PADBR-C04-T4.
  - Check storage, logs, screens and audit against the rules.
