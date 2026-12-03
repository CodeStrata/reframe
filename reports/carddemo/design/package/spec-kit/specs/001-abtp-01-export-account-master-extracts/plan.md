# Implementation plan: Export account master extracts (ABTP-C01)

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

#### CVACT01Y

File record of CBACT01C. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters |  |  |  |
| FILLER |  | X(178) | text, 178 characters |  |  |  |

- CODATECN (working storage of CBACT01C): see data-contracts.md.

## Design notes

- ABTP-BR-001: A scheduled export that reads every account in turn and writes, for each account, one full account extract row, one cycle-balance row and two short rows (id and status; id, balance, credit limit and reissue year) for downstream consumers. The downstream format contract decides the record shapes.
- ABTP-BR-002: Map each successfully read account straight to the status extract (id, active status) and the balance extract (id, current balance, credit limit, reissue year). The only transformation is taking the year from the reissue date.
- ABTP-BR-003: A field-for-field mapping from the account record to the full extract row. Values are copied unchanged, so the mapping can be checked by comparing the source with the extract.
- ABTP-BR-008: The export iterates over the whole account master and finishes normally when no accounts remain, closing its source. No end-of-file status handling is needed beyond the end of the iteration.

## Decision tables

#### Account master read outcome

| Account master read status | Export action | Rule |
|---|---|---|
| Read successfully | Write the fixed-format, array-format and two variable-length extract records for the account | ABTP-BR-001 |
| '10' (end of file) | Stop reading, close the account master and end normally | ABTP-BR-008 |
| Any other failure | Display 'ERROR READING ACCOUNT FILE' with the file status and abend with code 999 | ABTP-BR-010 |

