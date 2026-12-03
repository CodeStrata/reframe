# Tasks: Build batch COBOL programs (UP-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 15 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C01-T1 [api] Build the scheduled job. Requirements: UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003. Rules: UP-BR-001, UP-BR-002.
  - UP-BR-001: A build pipeline step compiles the named program from version-controlled source together with its shared definitions, keeps the compiler listing as a build artifact named after the program, and hands the intermediate output only to the packaging step.
  - UP-BR-002: The packaging and publishing step runs only when the compile step reports success or warnings only (legacy threshold: return code 8 or lower). It publishes the artifact under the program's name to the runnable artifact store and cleans up intermediate output. On a compile error it publishes nothing and the store stays as it was.
- [ ] UP-C01-T2 [test-generation] Write a test for every acceptance criterion. Requirements: UP-REQ-F-001, UP-REQ-F-002, UP-REQ-F-003. Criteria: UP-C01-AC-01, UP-C01-AC-02, UP-C01-AC-03. After: UP-C01-T1.
  - 3 acceptance criteria, each a test named by its ID.
