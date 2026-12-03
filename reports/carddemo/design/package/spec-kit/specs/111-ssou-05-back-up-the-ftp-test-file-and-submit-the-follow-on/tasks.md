# Tasks: Back up the FTP test file and submit the follow-on job (SSOU-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 14 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] SSOU-C05-T1 [api] Build the scheduled job. Requirements: SSOU-REQ-F-008, SSOU-REQ-F-009, SSOU-REQ-F-010, SSOU-REQ-F-011. Rules: SSOU-BR-009, SSOU-BR-010, SSOU-BR-011, SSOU-BR-012.
  - SSOU-BR-009: A file-copy step that writes every record of the FTP test file into the existing backup location, such as an object-store key or file, without blocking other readers. It reports how many records it copied.
  - SSOU-BR-010: Job chaining in the scheduler or workflow engine: the backup job triggers the named follow-on job definition (INTRDRJ2) as a new, separately tracked run, instead of writing job text to a submission queue.
  - SSOU-BR-011: The trigger for the follow-on job is unconditional: it fires on success or failure of the backup step, for example an 'always' or 'on completion' dependency rather than 'on success'.
  - SSOU-BR-012: A file-copy step in the follow-on job that writes every record of the FTP test backup into the existing second-copy location, without blocking other readers. It reports how many records it copied.
- [ ] SSOU-C05-T2 [test-generation] Write a test for every acceptance criterion. Requirements: SSOU-REQ-F-008, SSOU-REQ-F-009, SSOU-REQ-F-010, SSOU-REQ-F-011. Criteria: SSOU-C05-AC-01, SSOU-C05-AC-02, SSOU-C05-AC-03, SSOU-C05-AC-04. After: SSOU-C05-T1.
  - 4 acceptance criteria, each a test named by its ID.
