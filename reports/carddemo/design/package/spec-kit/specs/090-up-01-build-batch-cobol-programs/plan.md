# Implementation plan: Build batch COBOL programs (UP-C01)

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

- UP-BR-001: A build pipeline step compiles the named program from version-controlled source together with its shared definitions, keeps the compiler listing as a build artifact named after the program, and hands the intermediate output only to the packaging step.
- UP-BR-002: The packaging and publishing step runs only when the compile step reports success or warnings only (legacy threshold: return code 8 or lower). It publishes the artifact under the program's name to the runnable artifact store and cleans up intermediate output. On a compile error it publishes nothing and the store stays as it was.

## Decision tables

None.
