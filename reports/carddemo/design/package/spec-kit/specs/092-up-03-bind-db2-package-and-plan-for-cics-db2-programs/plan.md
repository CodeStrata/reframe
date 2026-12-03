# Implementation plan: Bind DB2 package and plan for CICS-DB2 programs (UP-C03)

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

- UP-BR-006: A deployment step registers the program's database access (bind or migration of its SQL) in the CARDDEMO collection and schema, replacing the previous registration. It uses cursor-stability isolation with current data and no explain. It runs only when all earlier build steps (precompile, translate, compile, link) succeeded with code 0. Encoding is EBCDIC only while the platform is unchanged.
- UP-BR-007: A follow-on deployment step refreshes the application-level database access (default plan 'CARDDEMO') over every program registered in the CARDDEMO collection. It replaces the old access but retains existing grants, with cursor-stability isolation and current data. It runs when the package step returned 4 or less, and also when the package step was skipped, because its condition only looks at the package step.

## Decision tables

#### Package and plan bind by step outcome

| Earlier steps (precompile, translate, compile, link-edit) return code | Package bind return code | Bind actions taken | Rule |
|---|---|---|---|
| all 0 | any | Bind the package in collection 'CARDDEMO' | UP-BR-006 |
| any | 4 or less | Bind the application plan over 'CARDDEMO.*' | UP-BR-007 |
| link-edit non-zero | did not run | Package not bound; application plan still bound | UP-BR-008 |
| all 0 | above 4 | **Gap:** No rule says what happens when the package bind returns above 4 (plan bind skipped and how the failure is reported is not stated). | |

