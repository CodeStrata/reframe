# Implementation plan: Reload pending authorization summaries into the database (PADBR-C04)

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

- CIPAUDTY (working storage of PAUDBLOD): see data-contracts.md.
- CIPAUSMY (working storage of PAUDBLOD): see data-contracts.md.
- IMSFUNCS (working storage of PAUDBLOD): see data-contracts.md.
- PAUTBPCB (working storage of PAUDBLOD): see data-contracts.md.

## Design notes

- PADBR-BR-025: A scheduled restore job with write access to the pending authorization store that reads the summary extract and the detail extract as shared, read-only inputs.
- PADBR-BR-026: Load in two ordered passes: insert every summary from the summary extract to its end, then every detail from the detail extract to its end, so each detail's parent summary exists before the detail is attached; close both inputs afterwards.

## Decision tables

#### Reload: summary insert status (PAUDBLOD)

| Summary insert status | Reload action | Rule |
|---|---|---|
| blank | Display 'ROOT INSERT SUCCESS' | PADBR-BR-027 |
| 'II' | Display 'ROOT SEGMENT ALREADY IN DB' and continue with next record | PADBR-BR-028 |
| other than blank or 'II' | Display 'ROOT INSERT FAILED :' and 'IMS LOAD ABENDING ...', return code 16 | PADBR-BR-029 |

#### Reload: input file read status (PAUDBLOD)

| Input file | Read status | Reload action | Rule |
|---|---|---|---|
| summary | '00' or blank | Insert the summary record | PADBR-BR-026 |
| summary | '10' | Stop loading summaries; go on to load details | PADBR-BR-026 |
| detail | '10' | Stop loading details; close the files |  |
| summary or detail | other than '00', blank or '10' | Display read error, do not load the record, read again without stopping | PADBR-BR-030 |

