# Implementation plan: Build screen maps (UP-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

None found in the source.

## Design notes

- UP-BR-003: A build step generates the runnable screen layout from the screen definition source as an intermediate artifact passed to the publishing step. In the new application this is the generation or compilation of the screen or view template from its definition.
- UP-BR-004: A publishing step stores the generated screen layout in the runnable artifact store under the screen's name, keeps a cross-reference listing, and removes the intermediate artifact.
- UP-BR-005: A code-generation step produces the screen's field model (a typed view model or DTO) from the same definition. It is stored in the shared definitions area under the screen's name, with its listing kept. No runnable artifact is produced. The generated field model and the published layout must come from the same source version.

## Decision tables

None.
