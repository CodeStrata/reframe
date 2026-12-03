# Tasks: Define the customer master file (UP-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 74 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C10-T1 [api] Build the scheduled job. Requirements: UP-REQ-F-046. Rules: UP-BR-046.
  - UP-BR-046: A schema migration that creates the customer table (or collection) with the customer number (the legacy 10-character key) as primary key, so lookups by customer number are direct. The legacy fixed 500-byte record and its separate data and index parts are replaced by the database's own storage and index.
- [ ] UP-C10-T2 [test-generation] Write a test for every acceptance criterion. Requirements: UP-REQ-F-046. Criteria: UP-C10-AC-01. After: UP-C10-T1.
  - 1 acceptance criteria, each a test named by its ID.
- [ ] UP-C10-T3 [compliance] Review the handling of personal data. Requirements: UP-REQ-F-046. After: UP-C10-T1.
  - Check storage, logs, screens and audit against the rules.
