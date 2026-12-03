# Start here

This package was written by Reframe from aws-mainframe-modernization's legacy source (COBOL, mainframe), its reconciled requirements and rules, and the reviewers' sign-offs. It holds what
those settle. What only your team can give is marked `[FILL IN: ...]`. These steps make it ready for forward engineering.

**kiro**

- Specifications: `.kiro/specs/<capability>/` (requirements.md, design.md, tasks.md).
- Stack and house conventions: `.kiro/steering/tech.md` and `house-conventions.md`.

**claude-code**

- Specifications: `specs/`; tasks: `tasks.md`; the UI to build to: `ui-reference/index.html`.
- Stack and house conventions: `CLAUDE.md`. Skills: `.claude/skills/`.

**spec-kit**

- Specifications: `specs/<nnn-capability>/` (spec.md, plan.md, tasks.md).
- Stack, technical context and house conventions: `.specify/memory/constitution.md`. Roles: `.claude/agents/`; skills: `.claude/skills/`.

- Every form: `data-contracts.md` (the copybooks, tables or entities as typed records), `traceability.md` (every ID back to the legacy source) and `golden/`
  (each capability's golden dataset, the cases the new system must answer as the legacy one does, and `compare.py`).

## 1. Copy the package

`reframe design --package <empty folder> --form kiro|claude-code|spec-kit|all` (today: `python -m reframe.design.package --out <empty folder>`).
Work in the copy. Reframe will not copy over files you have filled in: when the design changes, copy the new version into a new folder and
carry your filled-in files across; `CHANGES.md` says what changed, by ID.

## 2. Give the target stack

The stack is not given yet. Give or change it with
`reframe design --stack "<front end>; <back end>; <data>"` (today: `python -m reframe.design.specs --stack ...`, then write the package again).
Reframe adds the stack's code and column types to the data contracts, with no model step. It never chooses a stack for you.

## 3. Fill in the placeholders

- **Target architecture:** versions, build, testing, hosting, security, integration and non-functional needs. Put them in `target-architecture.md`
  in the design context folder and write the package again with `--context <folder>`, or fill them where they are.
- **House conventions:** coding standards, naming, error handling and logging, style reference, review rules, definition of done.
- **Skills** (`.claude/skills/`): the build and test commands, frameworks and libraries each skill uses.
- **Roles** (`.claude/agents/`): the *On this stack* section of each role.

`personas.md` and `decisions.md` in the context folder are added to the product description the same way.

## 4. Settle what is still open

- **Draft capabilities:** 144 of 144 are draft because their function is not signed off. Sign off
  each function on the reconciliation page, read the review download with `reframe reconcile --context <folder>`, and write the design again.
  - Account Balance and Transaction Processing: 30 draft
  - Account Statement Generation: 7 draft
  - Application Menu and Signon: 3 draft
  - Branch Migration Data Export and Import: 5 draft
  - Card Authorization Decision and Fraud Management: 17 draft
  - Credit Card Record Management: 13 draft
  - Pending Authorization Database Backup and Restore: 5 draft
  - System Setup and Operational Utilities: 6 draft
  - Transaction Inquiry Reporting and Consolidation: 17 draft
  - Transaction Type Reference Data Maintenance: 18 draft
  - Unassigned-Programs: 12 draft
  - User Security Profile Management: 11 draft
- **SME questions:** 485 open. Answer them in `reconcile/questions.csv` and run `reframe reconcile --context <folder>`.
- **Decision table gaps:** 87 combinations no rule covers, listed in each design. Decide each with the owner.
- **Historical artifacts:** rules to keep or drop with the owner before anyone builds them: ABTP-BR-005, ABTP-BR-007, ABTP-BR-017, ABTP-BR-217, ABTP-BR-278, ABTP-BR-279, ABTP-BR-280, ABTP-BR-281, ABTP-BR-282, ABTP-BR-283, ABTP-BR-284, ABTP-BR-285, ABTP-BR-289, AMS-BR-028, AMS-BR-036, ASG-BR-038, BMDEI-BR-036, CADFM-BR-064, PADBR-BR-006, PADBR-BR-011, PADBR-BR-018, TIRC-BR-139, TIRC-BR-140, TIRC-BR-141, TIRC-BR-142, TIRC-BR-143, TIRC-BR-144, TIRC-BR-145, TTRDM-BR-099, TTRDM-BR-100, TTRDM-BR-107, UP-BR-025.

## 5. Check what is left

`python -m reframe.design.package --check <your copy>` lists every `[FILL IN: ...]` still there and the draft capabilities. It is ready when no
placeholder is left and the capabilities you are building are final.

## 6. Prove it: build Find and view an account

In a scratch repository, with the Claude Code form and the stack filled in, ask Claude Code to build the slice behind the screen most journeys
start on (COSGN0A):
  - AMS-C01 Sign on to CardDemo and be routed by user type (15 acceptance criteria; draft: confirm it with the owner first, or sign off its function)

Use the `build-capability` and `write-acceptance-tests` skills. Record whether it builds and which acceptance criteria pass, by ID, then run
the slice's golden datasets through `golden/compare.py` (`golden/README.md` says how). A failure here is a gap in the package or the
placeholders: fix it before the full build.

## 7. Build

Final capabilities first; each task names its role and the requirement, rule and criterion IDs it implements. Keep every ID in code and tests.
A capability is done when its acceptance criteria pass and its golden dataset shows no business difference. Until legacy outputs are
captured, the golden datasets' expected outputs come from the rules: they assert equivalence, they do not prove it.
