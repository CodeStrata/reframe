# Tasks: Load master files and produce account extracts (ABTP-C30)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 134 of 144, money, security and audit. Money, security or audit, so last: it touches money, record updates; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ABTP-C30-T1 [business-rules] Implement error handling and messages. Requirements: ABTP-REQ-F-260. Rules: ABTP-BR-300.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] ABTP-C30-T2 [api] Build the scheduled job. Requirements: ABTP-REQ-F-252, ABTP-REQ-F-253, ABTP-REQ-F-254, ABTP-REQ-F-255, ABTP-REQ-F-256, ABTP-REQ-F-257, ABTP-REQ-F-258, ABTP-REQ-F-259. Rules: ABTP-BR-292, ABTP-BR-293, ABTP-BR-294, ABTP-BR-295, ABTP-BR-296, ABTP-BR-297, ABTP-BR-298, ABTP-BR-299. After: ABTP-C30-T1.
  - ABTP-BR-292: A bulk-load job that recreates the disclosure group table and inserts every source record in one transaction. Writers to the table are locked out until the load finishes.
  - ABTP-BR-293: A bulk-load job that inserts every transaction category balance record into its keyed table in one transaction. The source is read-only, and the table is held exclusively during the load.
  - ABTP-BR-294: A reset-and-load job that empties the transaction table and bulk-inserts the initial daily transaction file. The 16-character transaction ID is the primary key.
  - ABTP-BR-295: During the reload, put online access to transactions and to the account-to-card lookup into maintenance mode, for example a feature flag or a maintenance message. Restore access only after the load and the index rebuild are complete.
  - ABTP-BR-296: A non-unique secondary index on the transaction's processed timestamp, built after the bulk load.
  - ABTP-BR-297: The database maintains the timestamp index on every insert, update and delete, with no separate rebuild step.
  - ABTP-BR-298: The extract job removes or overwrites any extract files left by an earlier run before writing, so that each run's output is complete and new.
  - ABTP-BR-299: A scheduled read-only export of the account table to three files in the formats their consumers agree. Two have fixed-length records (107 and 110 bytes) and one has variable-length records of up to 84 bytes.
- [ ] ABTP-C30-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ABTP-REQ-F-252, ABTP-REQ-F-253, ABTP-REQ-F-254, ABTP-REQ-F-255, ABTP-REQ-F-256, ABTP-REQ-F-257, ABTP-REQ-F-258, ABTP-REQ-F-259, ABTP-REQ-F-260. Criteria: ABTP-C30-AC-01, ABTP-C30-AC-02, ABTP-C30-AC-03, ABTP-C30-AC-04, ABTP-C30-AC-05, ABTP-C30-AC-06, ABTP-C30-AC-07, ABTP-C30-AC-08, ABTP-C30-AC-09, ABTP-C30-AC-10. Golden cases: ABTP-C30-GD-01, ABTP-C30-GD-02. After: ABTP-C30-T1, ABTP-C30-T2.
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ABTP-C30.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ABTP-C30-T4 [compliance] Review the handling of money. Requirements: ABTP-REQ-F-252, ABTP-REQ-F-253, ABTP-REQ-F-254, ABTP-REQ-F-255, ABTP-REQ-F-256, ABTP-REQ-F-257, ABTP-REQ-F-258, ABTP-REQ-F-259, ABTP-REQ-F-260. After: ABTP-C30-T1, ABTP-C30-T2.
  - Check storage, logs, screens and audit against the rules.
