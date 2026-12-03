# Implementation plan: Load card master and its account index (SSOU-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 70 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

- [ ] 1. SSOU-C02-T1 [api] Build the scheduled job
  - SSOU-BR-003: A maintenance job that puts card access in the online services into a maintenance state, or uses a swap-in table, then replaces the cards table with every 150-byte source record keyed on the 16-character card number, and restores access at the end, including when the load fails. One transaction, or a shadow table that is renamed into place, keeps readers from ever seeing a partial load.
  - SSOU-BR-004: A non-unique secondary index on the account number column of the cards table, which the database maintains on every insert and update. It is created with the table, or rebuilt after the bulk load, so no separate index-build step is needed.
  - _Requirements: SSOU-REQ-F-003, SSOU-REQ-F-004_
  - _Rules: SSOU-BR-003, SSOU-BR-004_
- [ ] 2. SSOU-C02-T2 [test-generation] Write a test for every acceptance criterion
  - 2 acceptance criteria, each a test named by its ID.
  - _Requirements: SSOU-REQ-F-003, SSOU-REQ-F-004_
  - _Criteria: SSOU-C02-AC-01, SSOU-C02-AC-02_
  - _After: SSOU-C02-T1_
- [ ] 3. SSOU-C02-T3 [compliance] Review the handling of card data
  - Check storage, logs, screens and audit against the rules.
  - _Requirements: SSOU-REQ-F-003, SSOU-REQ-F-004_
  - _After: SSOU-C02-T1_
