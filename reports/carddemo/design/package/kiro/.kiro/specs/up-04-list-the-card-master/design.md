# Design: List the card master (UP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Lists every card on the card master so operations staff can review it. The listing reads the card data only and never changes it. It must stop the run with a clear error instead of producing a partial or silent listing when the card data cannot be opened, read or closed.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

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


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-009 | Read the card master for review | design note | THE Card Master Review job SHALL run the card master reader (CBACT02C) with shared read access to the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing. | medium | app/jcl/READCARD.jcl:22-28 |
| UP-BR-010 | List every card record until end | formatting | WHILE the end of the card file has not been reached (end-of-file flag `END-OF-FILE` is 'N', not 'Y'), THE Card Listing SHALL retrieve the next card record and show the card record (`CARD-RECORD`) whenever the retrieval did not reach end of file, stopping when the end-of-file flag becomes 'Y' | medium | app/cbl/CBACT02C.cbl:70,72,74-81, app/cbl/CBACT02C.cbl:70-87 |
| UP-BR-011 | Read outcome classification: status 00 continues, 10 ends the file, anything else stops the job with abend 999 | formatting | WHEN a read of the card master returns file status '00', THE Card Master Listing SHALL show the card record once and read the next one. | medium | app/cbl/CBACT02C.cbl:74-81, app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:154-174 |
| UP-BR-012 | Read outcome classification: status 00 continues, 10 ends the file, anything else stops the job with abend 999 | design note | WHEN a read of the card master returns file status '10' (end of file), THE Card Master Listing SHALL stop reading, close the file and end normally with 'END OF EXECUTION OF PROGRAM CBACT02C'. | medium | app/cbl/CBACT02C.cbl:74-81, app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:154-174 |
| UP-BR-013 | Fail-fast on open or close: any non-00 status abends the job with code 999 | error handling | WHEN the card master cannot be opened for reading (any file status other than '00'), THE Card Master Listing SHALL show 'ERROR OPENING CARDFILE' and the file status as 'FILE STATUS IS: NNNN' followed by the 4-digit status, then show 'ABENDING PROGRAM' and abend with code 999 before reading any record. | medium | app/cbl/CBACT02C.cbl:118-134, app/cbl/CBACT02C.cbl:136-152, app/cbl/CBACT02C.cbl:154-174 |
| UP-BR-014 | Read outcome classification: status 00 continues, 10 ends the file, anything else stops the job with abend 999 | error handling | WHEN a read of the card master returns any file status other than '00' or '10', THE Card Master Listing SHALL show 'ERROR READING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999. | medium | app/cbl/CBACT02C.cbl:74-81, app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:154-174 |
| UP-BR-015 | Fail-fast on open or close: any non-00 status abends the job with code 999 | error handling | WHEN closing the card master returns any file status other than '00', THE Card Master Listing SHALL show 'ERROR CLOSING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999. | medium | app/cbl/CBACT02C.cbl:118-134, app/cbl/CBACT02C.cbl:136-152, app/cbl/CBACT02C.cbl:154-174 |

### Worked examples

- UP-BR-009: Card master = contains card records → CBACT02C reads the card master without locking out other users, and its output appears in the job listing.
- UP-BR-010: Card file = 3 card records → Each of the 3 card records is printed to SYSOUT, then the program closes the file and shows 'END OF EXECUTION OF PROGRAM CBACT02C'
- UP-BR-010: Card file = empty → No card record is printed; the first read reaches end of file (status '10') and the listing stops
- UP-BR-011: Read file status = 00 → The card record is shown once in the job output and the listing continues
- UP-BR-012: Read file status = 10 → No more records are shown; the file is closed and 'END OF EXECUTION OF PROGRAM CBACT02C' is shown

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


## Design notes

- UP-BR-009: A scheduled report job with read-only access to the card store, so it can run while other work reads the cards. Its messages and listing go to the job's report or log output.
- UP-BR-012: The job reads cards in sequence until there are none left. It then releases the card store and ends successfully, logging 'END OF EXECUTION OF PROGRAM CBACT02C' (or its agreed equivalent) as the completion message.

## Open questions

None.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).