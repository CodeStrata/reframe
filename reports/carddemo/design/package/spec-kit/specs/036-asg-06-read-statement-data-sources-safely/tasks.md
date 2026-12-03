# Tasks: Read statement data sources safely (ASG-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 135 of 144, money, security and audit. Money, security or audit, so last: it touches money, personal data, reporting only; high risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ASG-C06-T1 [business-rules] Implement the business rules. Requirements: ASG-REQ-F-036, ASG-REQ-F-037. Rules: ASG-BR-038.
  - Keep each business rule exactly as specified.
  - Ask the owner before carrying the historical artifacts: ASG-BR-038.
- [ ] ASG-C06-T2 [api] Build the scheduled job. Requirements: ASG-REQ-N-001, ASG-REQ-F-031, ASG-REQ-F-032, ASG-REQ-F-033, ASG-REQ-F-034, ASG-REQ-F-035. Rules: ASG-BR-032, ASG-BR-033, ASG-BR-034, ASG-BR-035, ASG-BR-036, ASG-BR-037. After: ASG-C06-T1.
  - ASG-BR-032: Give the statement job read-only credentials or a read-only data-access interface for transactions, cards, customers and accounts, for example a read-only database role or replica. Writing must be impossible, not just avoided.
  - ASG-BR-033: Each data-access call must report success, not found, end of data or failure in a form the job can act on, such as a result type or exceptions. The two-character status codes are not needed, but the error messages in capability #5 still have to show a return code.
  - ASG-BR-034: Provide a keyed lookup of a customer by customer ID. The legacy truncation of the key to a caller-supplied length goes away when the lookup takes a typed customer ID.
  - ASG-BR-035: Provide a keyed lookup of an account by account ID. The legacy truncation of the key to a caller-supplied length goes away when the lookup takes a typed account ID.
  - ASG-BR-036: Provide ordered, forward-only reads: transactions sorted by card number and then transaction ID, and cards sorted by card number, for example as an ordered query or stream.
  - ASG-BR-037: Customers and accounts need only a lookup by ID, so no scan or iteration operations need to be offered for them.
- [ ] ASG-C06-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: ASG-REQ-N-001, ASG-REQ-F-031, ASG-REQ-F-032, ASG-REQ-F-033, ASG-REQ-F-034, ASG-REQ-F-035, ASG-REQ-F-036, ASG-REQ-F-037. Criteria: ASG-C06-AC-01, ASG-C06-AC-02, ASG-C06-AC-03, ASG-C06-AC-04, ASG-C06-AC-05, ASG-C06-AC-06, ASG-C06-AC-07, ASG-C06-AC-08, ASG-C06-AC-09, ASG-C06-AC-10. Golden cases: ASG-C06-GD-01, ASG-C06-GD-02, ASG-C06-GD-03, ASG-C06-GD-04, ASG-C06-GD-05. After: ASG-C06-T1, ASG-C06-T2.
  - 10 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/ASG-C06.json: 5 cases, 0 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
- [ ] ASG-C06-T4 [compliance] Review the handling of money, personal data. Requirements: ASG-REQ-N-001, ASG-REQ-F-031, ASG-REQ-F-032, ASG-REQ-F-033, ASG-REQ-F-034, ASG-REQ-F-035, ASG-REQ-F-036, ASG-REQ-F-037. After: ASG-C06-T1, ASG-C06-T2.
  - Check storage, logs, screens and audit against the rules.
