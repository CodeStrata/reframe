# Implementation plan: Extract pending authorizations to root and child sequential files (PADBR-C03)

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

- CIPAUDTY (working storage of PAUDBUNL): see data-contracts.md.
- CIPAUSMY (working storage of PAUDBUNL): see data-contracts.md.
- IMSFUNCS (working storage of PAUDBUNL): see data-contracts.md.
- PAUTBPCB (working storage of PAUDBUNL): see data-contracts.md.

## Design notes

- PADBR-BR-012: A scheduled extract job with read-only access to pending authorization summaries and their details that writes two output files, the summary extract and the detail extract.
- PADBR-BR-013: The summary extract is recreated from scratch on every run (previous one removed first) and holds one fixed-format record per authorization summary, in the format the reload expects.
- PADBR-BR-014: The detail extract is recreated from scratch on every run and holds one fixed-format record per authorization detail, each prefixed with its parent account number as the key the reload uses to find the summary.
- PADBR-BR-017: Open both outputs once, stream every summary in database order until the end of the data, then close both outputs; a single sequential pass, no random access needed.
- PADBR-BR-019: For each summary whose account ID is a valid number, write the summary record and then iterate that summary's child details; summaries without a numeric account ID are skipped with their details.
- PADBR-BR-021: Each detail record written carries the parent summary's account number followed by the full authorization detail, so the reload can reattach it to its summary by a keyed lookup on account ID.

## Decision tables

#### Extract unload: summary read (PAUDBUNL)

| Summary read status | Account number (PA-ACCT-ID) is numeric | Unload action | Rule |
|---|---|---|---|
| blank | yes | Write 100-byte summary to OUTFIL1 and unload its details | PADBR-BR-019 |
| 'GB' | - | End of database: close both files and end | PADBR-BR-017 |
| other than blank or 'GB' | - | Display 'AUTH SUM GN FAILED :' and key, 'IMSUNLOD ABENDING ...', return code 16, stop | PADBR-BR-022 |
| blank | no | **Gap:** No rule says what the extract does with a summary read successfully whose account number is not numeric. | |

#### Extract unload: detail read (PAUDBUNL)

| Detail read status | Unload action | Rule |
|---|---|---|
| blank | Write 206-byte record (packed account key + 200-byte detail) to OUTFIL2 | PADBR-BR-021 |
| 'GE' | No more details for this summary; go on to next summary | PADBR-BR-020 |
| other than blank or 'GE' | Display 'GNP CALL FAILED :' and 'KFB AREA IN CHILD:', 'IMSUNLOD ABENDING ...', return code 16, stop | PADBR-BR-023 |

