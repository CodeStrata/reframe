# Tasks: Build screen maps (UP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 16 of 144, read-only. Read-only, so first: it touches nothing on the list; low risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] UP-C02-T1 [api] Build the scheduled job. Requirements: UP-REQ-F-004, UP-REQ-F-005, UP-REQ-F-006. Rules: UP-BR-003, UP-BR-004, UP-BR-005.
  - UP-BR-003: A build step generates the runnable screen layout from the screen definition source as an intermediate artifact passed to the publishing step. In the new application this is the generation or compilation of the screen or view template from its definition.
  - UP-BR-004: A publishing step stores the generated screen layout in the runnable artifact store under the screen's name, keeps a cross-reference listing, and removes the intermediate artifact.
  - UP-BR-005: A code-generation step produces the screen's field model (a typed view model or DTO) from the same definition. It is stored in the shared definitions area under the screen's name, with its listing kept. No runnable artifact is produced. The generated field model and the published layout must come from the same source version.
- [ ] UP-C02-T2 [test-generation] Write a test for every acceptance criterion. Requirements: UP-REQ-F-004, UP-REQ-F-005, UP-REQ-F-006. Criteria: UP-C02-AC-01, UP-C02-AC-02, UP-C02-AC-03. After: UP-C02-T1.
  - 3 acceptance criteria, each a test named by its ID.
