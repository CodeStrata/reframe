# Tasks: Load card master and its account index (SSOU-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 70 of 144, updates. It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] SSOU-C02-T1 [api] Build the scheduled job. Requirements: SSOU-REQ-F-003, SSOU-REQ-F-004. Rules: SSOU-BR-003, SSOU-BR-004.
  - SSOU-BR-003: A maintenance job that puts card access in the online services into a maintenance state, or uses a swap-in table, then replaces the cards table with every 150-byte source record keyed on the 16-character card number, and restores access at the end, including when the load fails. One transaction, or a shadow table that is renamed into place, keeps readers from ever seeing a partial load.
  - SSOU-BR-004: A non-unique secondary index on the account number column of the cards table, which the database maintains on every insert and update. It is created with the table, or rebuilt after the bulk load, so no separate index-build step is needed.
- [ ] SSOU-C02-T2 [test-generation] Write a test for every acceptance criterion. Requirements: SSOU-REQ-F-003, SSOU-REQ-F-004. Criteria: SSOU-C02-AC-01, SSOU-C02-AC-02. After: SSOU-C02-T1.
  - 2 acceptance criteria, each a test named by its ID.
- [ ] SSOU-C02-T3 [compliance] Review the handling of card data. Requirements: SSOU-REQ-F-003, SSOU-REQ-F-004. After: SSOU-C02-T1.
  - Check storage, logs, screens and audit against the rules.
