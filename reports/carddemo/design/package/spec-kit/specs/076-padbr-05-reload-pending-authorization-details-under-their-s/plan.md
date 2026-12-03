# Implementation plan: Reload pending authorization details under their summaries (PADBR-C05)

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

- PADBR-BR-038: Read the detail extract sequentially and treat end of input as the normal end of the detail pass, after which the inputs are closed and the restore finishes.

## Decision tables

#### Reload: attaching a detail to its summary (PAUDBLOD)

| Account key (ROOT-SEG-KEY) is numeric | Summary lookup status | Detail insert status | Reload action | Rule |
|---|---|---|---|---|
| no | - | - | Skip the detail without a message; read next | PADBR-BR-033 |
| yes | other than blank (e.g. 'GE') | - | Skip the detail with no message, no count, no abend; continue | PADBR-BR-035 |
| yes | blank | blank | Display 'GU CALL TO ROOT SEG SUCCESS', insert detail, display 'CHILD SEGMENT INSERTED SUCCESS' | PADBR-BR-036 |
| yes | blank | 'II' | Display 'CHILD SEGMENT ALREADY IN DB'; continue without inserting a duplicate | PADBR-BR-036 |
| yes | blank | other than blank or 'II' | Display 'INSERT CALL FAIL FOR CHILD:' and key feedback, 'IMS LOAD ABENDING ...', return code 16 | PADBR-BR-037 |

