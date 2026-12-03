# Tasks: Load card cross-reference and its account index (SSOU-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 71 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] SSOU-C03-T1 [api] Build the scheduled job. Requirements: SSOU-REQ-F-005, SSOU-REQ-F-006. Rules: SSOU-BR-005, SSOU-BR-006.
  - SSOU-BR-005: A bulk-load job that empties the card cross-reference table and inserts every 50-character source record, with the 16-character card number as the primary key and the account ID and customer ID as columns. It runs as one unit of work and reports how many records it read and loaded.
  - SSOU-BR-006: A non-unique secondary index on the account ID column of the cross-reference table, which the database maintains automatically, so that finding cards by account is a plain indexed query. The fixed source position of the account ID (position 26) matters only to the parser that reads the source file.
- [ ] SSOU-C03-T2 [test-generation] Write a test for every acceptance criterion. Requirements: SSOU-REQ-F-005, SSOU-REQ-F-006. Criteria: SSOU-C03-AC-01, SSOU-C03-AC-02. After: SSOU-C03-T1.
  - 2 acceptance criteria, each a test named by its ID.
- [ ] SSOU-C03-T3 [compliance] Review the handling of card data. Requirements: SSOU-REQ-F-005, SSOU-REQ-F-006. After: SSOU-C03-T1.
  - Check storage, logs, screens and audit against the rules.
