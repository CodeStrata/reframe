# Implementation plan: Stop the statement run on file errors (ASG-C05)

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

- COSTM01 (working storage of CBSTM03A): see data-contracts.md.
- CUSTREC (working storage of CBSTM03A): see data-contracts.md.
- CVACT01Y (working storage of CBSTM03A): see data-contracts.md.
- CVACT03Y (working storage of CBSTM03A): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Statement run outcome by file operation and status

| File operation | Returned status | What the statement run does | Rule |
|---|---|---|---|
| Open or close of transaction, cross-reference, customer or account file | '00' or '04' | Continue processing | ASG-BR-026 |
| Open or close of transaction, cross-reference, customer or account file | Any other code | Display 'ERROR OPENING <file>' or 'ERROR CLOSING <file>' with 'RETURN CODE: ' and the code, 'ABENDING PROGRAM', and abend | ASG-BR-027 |
| First transaction read | '00' or '04' | Continue processing | ASG-BR-026 |
| First transaction read | Any other code | Display 'ERROR READING TRNXFILE' with 'RETURN CODE: ' and the code, 'ABENDING PROGRAM', and abend | ASG-BR-027 |
| Transaction read during loading | Other than '00' or '10' | Display 'ERROR READING TRNXFILE' and the return code, 'ABENDING PROGRAM', and abend | ASG-BR-028 |
| Cross-reference read | Other than '00' or '10' | Display 'ERROR READING XREFFILE' and the return code, 'ABENDING PROGRAM', and abend | ASG-BR-029 |
| Customer lookup | Other than '00' (including record not found) | Display 'ERROR READING CUSTFILE' and the return code, 'ABENDING PROGRAM', and abend | ASG-BR-030 |
| Account lookup | Other than '00' (including record not found) | Display 'ERROR READING ACCTFILE' and the return code, 'ABENDING PROGRAM', and abend | ASG-BR-031 |

