# Tasks: Reload pending authorization details under their summaries (PADBR-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 65 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] PADBR-C05-T1 [data] Model the data the capability reads and writes. Requirements: PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-035, PADBR-REQ-F-036, PADBR-REQ-F-037, PADBR-REQ-F-038, PADBR-REQ-F-039.
  - Working records it passes or builds: CIPAUDTY, CIPAUSMY, IMSFUNCS, PAUTBPCB.
- [ ] PADBR-C05-T2 [business-rules] Implement the business rules. Requirements: PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-036, PADBR-REQ-F-037. Rules: PADBR-BR-033, PADBR-BR-034, PADBR-BR-036. After: PADBR-C05-T1.
  - Keep each business rule exactly as specified.
- [ ] PADBR-C05-T3 [business-rules] Implement error handling and messages. Requirements: PADBR-REQ-F-035, PADBR-REQ-F-038. Rules: PADBR-BR-035, PADBR-BR-037. After: PADBR-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] PADBR-C05-T4 [api] Build the scheduled job. Requirements: PADBR-REQ-F-039. Rules: PADBR-BR-038. After: PADBR-C05-T1, PADBR-C05-T2, PADBR-C05-T3.
  - PADBR-BR-038: Read the detail extract sequentially and treat end of input as the normal end of the detail pass, after which the inputs are closed and the restore finishes.
- [ ] PADBR-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-035, PADBR-REQ-F-036, PADBR-REQ-F-037, PADBR-REQ-F-038, PADBR-REQ-F-039. Criteria: PADBR-C05-AC-01, PADBR-C05-AC-02, PADBR-C05-AC-03, PADBR-C05-AC-04, PADBR-C05-AC-05, PADBR-C05-AC-06, PADBR-C05-AC-07. Golden cases: PADBR-C05-GD-01, PADBR-C05-GD-02, PADBR-C05-GD-03, PADBR-C05-GD-04, PADBR-C05-GD-05, PADBR-C05-GD-06, PADBR-C05-GD-07, PADBR-C05-GD-08, PADBR-C05-GD-09, PADBR-C05-GD-10. After: PADBR-C05-T1, PADBR-C05-T2, PADBR-C05-T3, PADBR-C05-T4.
  - 7 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/PADBR-C05.json: 10 cases, 4 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] PADBR-C05-T6 [compliance] Review the handling of card data. Requirements: PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-035, PADBR-REQ-F-036, PADBR-REQ-F-037, PADBR-REQ-F-038, PADBR-REQ-F-039. After: PADBR-C05-T1, PADBR-C05-T2, PADBR-C05-T3, PADBR-C05-T4.
  - Check storage, logs, screens and audit against the rules.
