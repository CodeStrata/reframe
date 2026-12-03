# Tasks: Pause processing for a set interval (UP-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 18 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C09-T1 [api] Build the scheduled job. Requirements: UP-REQ-F-044, UP-REQ-F-045. Rules: UP-BR-044, UP-BR-045.
  - UP-BR-044: A wait step in the job scheduler (or a delay task) that reads its duration, an 8-digit value in hundredths of a second, from the job's parameters, waits that long, and completes with exit code 0.
  - UP-BR-045: A shared delay function that callers invoke with a duration in hundredths of a second. It suspends the caller for that interval and returns success (code 0). A non-blocking timer or scheduler delay is acceptable when the caller is asynchronous.
- [ ] UP-C09-T2 [test-generation] Write a test for every acceptance criterion. Requirements: UP-REQ-F-044, UP-REQ-F-045. Criteria: UP-C09-AC-01, UP-C09-AC-02. After: UP-C09-T1.
  - 2 acceptance criteria, each a test named by its ID.
