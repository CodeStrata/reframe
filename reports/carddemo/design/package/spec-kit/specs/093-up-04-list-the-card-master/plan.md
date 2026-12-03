# Implementation plan: List the card master (UP-C04)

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

#### CVACT02Y

File record of CBACT02C. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters |  |  |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| FILLER |  | X(59) | text, 59 characters |  |  |  |


## Design notes

- UP-BR-009: A scheduled report job with read-only access to the card store, so it can run while other work reads the cards. Its messages and listing go to the job's report or log output.
- UP-BR-012: The job reads cards in sequence until there are none left. It then releases the card store and ends successfully, logging 'END OF EXECUTION OF PROGRAM CBACT02C' (or its agreed equivalent) as the completion message.

## Decision tables

#### Card master file status handling

| File operation | File status | Listing action | Rule |
|---|---|---|---|
| open | other than '00' | Show 'ERROR OPENING CARDFILE' and status, 'ABENDING PROGRAM', abend 999 | UP-BR-013 |
| read | '00' | Show the card record once and read the next one | UP-BR-011 |
| read | '10' | Stop reading, close file, end normally with 'END OF EXECUTION OF PROGRAM CBACT02C' | UP-BR-012 |
| read | other than '00' or '10' | Show 'ERROR READING CARDFILE' and status, 'ABENDING PROGRAM', abend 999 | UP-BR-014 |
| close | other than '00' | Show 'ERROR CLOSING CARDFILE' and status, 'ABENDING PROGRAM', abend 999 | UP-BR-015 |
| open | '00' | **Gap:** No rule states the successful-open outcome explicitly (assumed to proceed to reading). | |
| close | '00' | **Gap:** No rule states the successful-close outcome on its own; R10 only says the job ends normally after end of file. | |

