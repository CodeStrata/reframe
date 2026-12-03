# List the card master (UP-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk medium

## Introduction

Lists every card on the card master so operations staff can review it. The listing reads the card data only and never changes it. It must stop the run with a clear error instead of producing a partial or silent listing when the card data cannot be opened, read or closed.

**User story:** As an operations user, I want every card record listed in the job output, so that I can review the card master.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C04-N-01**: The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed. (restates UP-REQ-F-010, UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013)
- **UP-C04-N-02**: The system shall stop the card listing with abend code 999 and report the error and its file status ('ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', then 'ABENDING PROGRAM') whenever the card data cannot be opened, read or closed. (restates UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016)

## Requirements

### Requirement 1: UP-REQ-F-010 (design note)

**Business need (UP-C04-N-01):** The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed.

**As built today:** The system shall run the card master reader (CBACT02C) with shared read access to the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing.

#### Acceptance criteria

1. The system shall run the card master reader (CBACT02C) with shared read access to the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing. (rules UP-BR-009)
2. GIVEN Card master: contains card records WHEN the Card Master Review job processes these inputs THEN CBACT02C reads the card master without locking out other users, and its output appears in the job listing. (UP-C04-AC-01; UP-BR-009)

### Requirement 2: UP-REQ-F-011 (formatting)

**Business need (UP-C04-N-01):** The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed.

**As built today:** While the end-of-file flag is 'N', the system shall retrieve the next card record and show the card record whenever the retrieval did not reach end of file, stopping when the end-of-file flag becomes 'Y'.

#### Acceptance criteria

1. While the end-of-file flag is 'N', the system shall retrieve the next card record and show the card record whenever the retrieval did not reach end of file, stopping when the end-of-file flag becomes 'Y'. (rules UP-BR-010)
2. GIVEN Card file: 3 card records WHEN the Card Listing processes these inputs THEN Each of the 3 card records is printed to SYSOUT, then the program closes the file and shows 'END OF EXECUTION OF PROGRAM CBACT02C' (UP-C04-AC-02; UP-BR-010)
3. GIVEN Card file: empty WHEN the Card Listing processes these inputs THEN No card record is printed; the first read reaches end of file (status '10') and the listing stops (UP-C04-AC-03; UP-BR-010)

### Requirement 3: UP-REQ-F-012 (formatting)

**Business need (UP-C04-N-01):** The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed.

**As built today:** When a read of the card master returns file status '00', the system shall show the card record once and read the next one.

#### Acceptance criteria

1. When a read of the card master returns file status '00', the system shall show the card record once and read the next one. (rules UP-BR-011)
2. GIVEN Read file status: 00 WHEN the Card Master Listing processes these inputs THEN The card record is shown once in the job output and the listing continues (UP-C04-AC-04; UP-BR-011)

### Requirement 4: UP-REQ-F-013 (design note)

**Business need (UP-C04-N-01):** The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed.

**As built today:** When a read of the card master returns file status '10' (end of file), the system shall stop reading, close the file and end normally with 'END OF EXECUTION OF PROGRAM CBACT02C'.

#### Acceptance criteria

1. When a read of the card master returns file status '10' (end of file), the system shall stop reading, close the file and end normally with 'END OF EXECUTION OF PROGRAM CBACT02C'. (rules UP-BR-012)
2. GIVEN Read file status: 10 WHEN the Card Master Listing processes these inputs THEN No more records are shown; the file is closed and 'END OF EXECUTION OF PROGRAM CBACT02C' is shown (UP-C04-AC-05; UP-BR-012)

### Requirement 5: UP-REQ-F-014 (error handling)

**Business need (UP-C04-N-02):** The system shall stop the card listing with abend code 999 and report the error and its file status ('ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', then 'ABENDING PROGRAM') whenever the card data cannot be opened, read or closed.

**As built today:** If the card master cannot be opened for reading (any file status other than '00'), then the system shall show 'ERROR OPENING CARDFILE' and 'FILE STATUS IS: NNNN' with the 4-digit status, then show 'ABENDING PROGRAM' and abend with code 999 before reading any record.

#### Acceptance criteria

1. If the card master cannot be opened for reading (any file status other than '00'), then the system shall show 'ERROR OPENING CARDFILE' and 'FILE STATUS IS: NNNN' with the 4-digit status, then show 'ABENDING PROGRAM' and abend with code 999 before reading any record. (rules UP-BR-013)
2. GIVEN The card master cannot be opened for reading and the open returns a file status other than '00' WHEN The card master listing starts THEN The output shows 'ERROR OPENING CARDFILE', then 'FILE STATUS IS: NNNN' followed by the 4-digit file status, then 'ABENDING PROGRAM'. The job abends with code 999 and no card record is read or listed. (UP-C04-AC-06; UP-BR-013)

### Requirement 6: UP-REQ-F-015 (error handling)

**Business need (UP-C04-N-02):** The system shall stop the card listing with abend code 999 and report the error and its file status ('ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', then 'ABENDING PROGRAM') whenever the card data cannot be opened, read or closed.

**As built today:** If a read of the card master returns any file status other than '00' or '10', then the system shall show 'ERROR READING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999.

#### Acceptance criteria

1. If a read of the card master returns any file status other than '00' or '10', then the system shall show 'ERROR READING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999. (rules UP-BR-014)
2. GIVEN The card master is open and the next read returns a file status other than '00' or '10' WHEN The listing reads the next card record THEN The output shows 'ERROR READING CARDFILE' and the file status, then 'ABENDING PROGRAM', and the job abends with code 999. (UP-C04-AC-07; UP-BR-014)

### Requirement 7: UP-REQ-F-016 (error handling)

**Business need (UP-C04-N-02):** The system shall stop the card listing with abend code 999 and report the error and its file status ('ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', then 'ABENDING PROGRAM') whenever the card data cannot be opened, read or closed.

**As built today:** If closing the card master returns any file status other than '00', then the system shall show 'ERROR CLOSING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999.

#### Acceptance criteria

1. If closing the card master returns any file status other than '00', then the system shall show 'ERROR CLOSING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999. (rules UP-BR-015)
2. GIVEN All card records have been listed and closing the card master returns a file status other than '00' WHEN The listing closes the card master THEN The output shows 'ERROR CLOSING CARDFILE' and the file status, then 'ABENDING PROGRAM', and the job abends with code 999. (UP-C04-AC-08; UP-BR-015)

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
