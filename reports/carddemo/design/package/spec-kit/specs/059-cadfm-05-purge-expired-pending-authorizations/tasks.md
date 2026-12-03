# Tasks: Purge expired pending authorizations (CADFM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 131 of 144, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C05-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-029, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033.
  - Stored records (file records, tables or entities): CIPAUSMY (see data-contracts.md).
  - Working records it passes or builds: CIPAUDTY.
- [ ] CADFM-C05-T2 [business-rules] Implement the business rules. Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033. Rules: CADFM-BR-025, CADFM-BR-026, CADFM-BR-027, CADFM-BR-029, CADFM-BR-030, CADFM-BR-031, CADFM-BR-032. After: CADFM-C05-T1.
  - Keep each business rule exactly as specified.
- [ ] CADFM-C05-T3 [business-rules] Implement error handling and messages. Requirements: CADFM-REQ-F-029. Rules: CADFM-BR-028. After: CADFM-C05-T1.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] CADFM-C05-T4 [api] Build the scheduled job. Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-029, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033. Rules: CADFM-BR-025, CADFM-BR-026, CADFM-BR-027, CADFM-BR-028, CADFM-BR-029, CADFM-BR-030, CADFM-BR-031, CADFM-BR-032. After: CADFM-C05-T1, CADFM-C05-T2, CADFM-C05-T3.
  - Build the scheduled job: CBPAUP0C in the legacy source.
- [ ] CADFM-C05-T5 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-029, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033. Criteria: CADFM-C05-AC-01, CADFM-C05-AC-02, CADFM-C05-AC-03, CADFM-C05-AC-04, CADFM-C05-AC-05, CADFM-C05-AC-06, CADFM-C05-AC-07, CADFM-C05-AC-08, CADFM-C05-AC-09, CADFM-C05-AC-10, CADFM-C05-AC-11, CADFM-C05-AC-12, CADFM-C05-AC-13, CADFM-C05-AC-14. Golden cases: CADFM-C05-GD-01, CADFM-C05-GD-02, CADFM-C05-GD-03, CADFM-C05-GD-04, CADFM-C05-GD-05, CADFM-C05-GD-06, CADFM-C05-GD-07, CADFM-C05-GD-08, CADFM-C05-GD-09, CADFM-C05-GD-10, CADFM-C05-GD-11, CADFM-C05-GD-12, CADFM-C05-GD-13, CADFM-C05-GD-14, CADFM-C05-GD-15, CADFM-C05-GD-16, CADFM-C05-GD-17. After: CADFM-C05-T1, CADFM-C05-T2, CADFM-C05-T3, CADFM-C05-T4.
  - 14 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/CADFM-C05.json: 17 cases, 5 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] CADFM-C05-T6 [compliance] Review the handling of money. Requirements: CADFM-REQ-F-026, CADFM-REQ-F-027, CADFM-REQ-F-028, CADFM-REQ-F-029, CADFM-REQ-F-030, CADFM-REQ-F-031, CADFM-REQ-F-032, CADFM-REQ-F-033. After: CADFM-C05-T1, CADFM-C05-T2, CADFM-C05-T3, CADFM-C05-T4.
  - Check storage, logs, screens and audit against the rules.
