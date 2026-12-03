# Tasks: Load account and customer masters (SSOU-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 69 of 144, updates. It changes data, so after the read-only capabilities: it touches personal data, record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] SSOU-C01-T1 [api] Build the scheduled job. Requirements: SSOU-REQ-F-001, SSOU-REQ-F-002. Rules: SSOU-BR-001, SSOU-BR-002.
  - SSOU-BR-001: An operator-run or scheduled bulk-load job that empties the accounts table, or truncates and recreates it, and then inserts every 300-character source record with the 11-character account ID as the primary key. It should run as one unit of work, so that a failed load leaves no half-filled table, and it should report how many records it read and how many it loaded.
  - SSOU-BR-002: A bulk-load job that inserts every customer record from the source extract into the existing customers table, keyed on customer ID. The table stays readable by other processes while the job runs. The job should report how many records it read and loaded, and list any key collisions.
- [ ] SSOU-C01-T2 [test-generation] Write a test for every acceptance criterion. Requirements: SSOU-REQ-F-001, SSOU-REQ-F-002. Criteria: SSOU-C01-AC-01, SSOU-C01-AC-02. After: SSOU-C01-T1.
  - 2 acceptance criteria, each a test named by its ID.
- [ ] SSOU-C01-T3 [compliance] Review the handling of personal data. Requirements: SSOU-REQ-F-001, SSOU-REQ-F-002. After: SSOU-C01-T1.
  - Check storage, logs, screens and audit against the rules.
