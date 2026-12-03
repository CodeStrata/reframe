# Tasks: Read transactions by processed timestamp (UP-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 20 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C12-T1 [api] Build the service. Requirements: UP-REQ-F-054, UP-REQ-F-055, UP-REQ-F-056. Rules: UP-BR-054, UP-BR-055, UP-BR-056.
  - UP-BR-054: A secondary index on the transaction table over the processed timestamp, built over all existing rows when it is created.
  - UP-BR-055: The index key is the 26-character processed timestamp (a timestamp column). It is non-unique and maintained automatically by the database on every insert, update and delete, so no separate rebuild job is needed.
  - UP-BR-056: Programs read transactions through the timestamp index with an ordered query (ORDER BY processed timestamp) or a repository method. No separate access-path object is needed.
- [ ] UP-C12-T2 [test-generation] Write a test for every acceptance criterion. Requirements: UP-REQ-F-054, UP-REQ-F-055, UP-REQ-F-056. Criteria: UP-C12-AC-01, UP-C12-AC-02, UP-C12-AC-03, UP-C12-AC-04. After: UP-C12-T1.
  - 4 acceptance criteria, each a test named by its ID.
