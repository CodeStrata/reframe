# Tasks: Prepare card transactions for statements (ASG-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Built as part of ASG-C04 List card transactions and statement total.** This capability only moves or prepares data for that one: build its business needs there, not as a step of its own. Its legacy wording is kept below, as built today.

**Order of replacement:** 92 of 144, money, security and audit. Money, security or audit, so last: it touches money, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] ASG-C01-T1 [data] Within ASG-C04 List card transactions and statement total: model the data the capability reads and writes. Requirements: ASG-REQ-F-001, ASG-REQ-F-002, ASG-REQ-F-003, ASG-REQ-F-004, ASG-REQ-F-005, ASG-REQ-F-006.
  - Build this inside ASG-C04 List card transactions and statement total, not as a step of its own: this capability only moves or prepares data for it.
  - Working records it passes or builds: COSTM01, CUSTREC, CVACT01Y, CVACT03Y.
- [ ] ASG-C01-T2 [api] Within ASG-C04 List card transactions and statement total: build the scheduled job. Requirements: ASG-REQ-F-001, ASG-REQ-F-002, ASG-REQ-F-003, ASG-REQ-F-004, ASG-REQ-F-005, ASG-REQ-F-006. Rules: ASG-BR-001, ASG-BR-002, ASG-BR-003, ASG-BR-004, ASG-BR-005, ASG-BR-006. After: ASG-C01-T1.
  - Build this inside ASG-C04 List card transactions and statement total, not as a step of its own: this capability only moves or prepares data for it.
  - ASG-BR-001: Read the transactions ordered by card number and then transaction ID, both ascending. A database query with ORDER BY card_number, transaction_id is enough; no separate work file is needed. If the run fails, no partial result may be kept.
  - ASG-BR-002: Transactions must be reachable by card number plus transaction ID, for example through an index on (card_number, transaction_id). This step runs only when the earlier preparation steps succeeded, so the scheduled job should stop if any step fails.
  - ASG-BR-003: Collect all transactions for the run before producing statements, grouped by card with a count per card. A query that groups by card, or a single ordered pass, does the job. Loading everything into memory up front is not required as long as the statement output is the same.
  - ASG-BR-004: Grouping depends on the input being ordered by card number and then transaction ID. If the new design groups by key rather than by consecutive runs, it must still keep the transactions within each card in transaction ID order.
  - ASG-BR-005: Running out of transactions is the normal end of the stream, not an error. Use an ordinary end-of-results condition, such as an exhausted cursor or iterator, rather than a status code.
  - ASG-BR-006: When the transactions run out, finish the last card's count before starting statement production. Card, customer and account data then become available for the per-card statements.
- [ ] ASG-C01-T3 [test-generation] Within ASG-C04 List card transactions and statement total: write a test for every acceptance criterion. Requirements: ASG-REQ-F-001, ASG-REQ-F-002, ASG-REQ-F-003, ASG-REQ-F-004, ASG-REQ-F-005, ASG-REQ-F-006. Criteria: ASG-C01-AC-01, ASG-C01-AC-02, ASG-C01-AC-03, ASG-C01-AC-04, ASG-C01-AC-05, ASG-C01-AC-06, ASG-C01-AC-07, ASG-C01-AC-08, ASG-C01-AC-09. After: ASG-C01-T1, ASG-C01-T2.
  - Build this inside ASG-C04 List card transactions and statement total, not as a step of its own: this capability only moves or prepares data for it.
  - 9 acceptance criteria, each a test named by its ID.
- [ ] ASG-C01-T4 [compliance] Within ASG-C04 List card transactions and statement total: review the handling of money. Requirements: ASG-REQ-F-001, ASG-REQ-F-002, ASG-REQ-F-003, ASG-REQ-F-004, ASG-REQ-F-005, ASG-REQ-F-006. After: ASG-C01-T1, ASG-C01-T2.
  - Build this inside ASG-C04 List card transactions and statement total, not as a step of its own: this capability only moves or prepares data for it.
  - Check storage, logs, screens and audit against the rules.
