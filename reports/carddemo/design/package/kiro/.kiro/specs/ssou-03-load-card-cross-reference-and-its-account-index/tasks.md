# Implementation plan: Load card cross-reference and its account index (SSOU-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 71 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

- [ ] 1. SSOU-C03-T1 [api] Build the scheduled job
  - SSOU-BR-005: A bulk-load job that empties the card cross-reference table and inserts every 50-character source record, with the 16-character card number as the primary key and the account ID and customer ID as columns. It runs as one unit of work and reports how many records it read and loaded.
  - SSOU-BR-006: A non-unique secondary index on the account ID column of the cross-reference table, which the database maintains automatically, so that finding cards by account is a plain indexed query. The fixed source position of the account ID (position 26) matters only to the parser that reads the source file.
  - _Requirements: SSOU-REQ-F-005, SSOU-REQ-F-006_
  - _Rules: SSOU-BR-005, SSOU-BR-006_
- [ ] 2. SSOU-C03-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: SSOU-REQ-F-005, SSOU-REQ-F-006_
  - _Criteria: SSOU-C03-AC-01, SSOU-C03-AC-02_
  - _After: SSOU-C03-T1_
- [ ] 3. SSOU-C03-T3 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SSOU-REQ-F-005, SSOU-REQ-F-006_
  - _After: SSOU-C03-T1_
