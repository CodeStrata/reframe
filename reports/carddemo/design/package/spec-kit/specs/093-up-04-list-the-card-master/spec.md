# Feature specification: List the card master

**Feature:** UP-C04 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C04)

As an operations user, I want every card record listed in the job output, so that I can review the card master.

Lists every card on the card master so operations staff can review it. The listing reads the card data only and never changes it. It must stop the run with a clear error instead of producing a partial or silent listing when the card data cannot be opened, read or closed.

**Acceptance scenarios:**

1. **Given** Card master: contains card records, **when** the Card Master Review job processes these inputs, **then** CBACT02C reads the card master without locking out other users, and its output appears in the job listing. (UP-C04-AC-01)
2. **Given** Card file: 3 card records, **when** the Card Listing processes these inputs, **then** Each of the 3 card records is printed to SYSOUT, then the program closes the file and shows 'END OF EXECUTION OF PROGRAM CBACT02C' (UP-C04-AC-02)
3. **Given** Card file: empty, **when** the Card Listing processes these inputs, **then** No card record is printed; the first read reaches end of file (status '10') and the listing stops (UP-C04-AC-03)
4. **Given** Read file status: 00, **when** the Card Master Listing processes these inputs, **then** The card record is shown once in the job output and the listing continues (UP-C04-AC-04)
5. **Given** Read file status: 10, **when** the Card Master Listing processes these inputs, **then** No more records are shown; the file is closed and 'END OF EXECUTION OF PROGRAM CBACT02C' is shown (UP-C04-AC-05)
6. **Given** The card master cannot be opened for reading and the open returns a file status other than '00', **when** The card master listing starts, **then** The output shows 'ERROR OPENING CARDFILE', then 'FILE STATUS IS: NNNN' followed by the 4-digit file status, then 'ABENDING PROGRAM'. The job abends with code 999 and no card record is read or listed. (UP-C04-AC-06)
7. **Given** The card master is open and the next read returns a file status other than '00' or '10', **when** The listing reads the next card record, **then** The output shows 'ERROR READING CARDFILE' and the file status, then 'ABENDING PROGRAM', and the job abends with code 999. (UP-C04-AC-07)
8. **Given** All card records have been listed and closing the card master returns a file status other than '00', **when** The listing closes the card master, **then** The output shows 'ERROR CLOSING CARDFILE' and the file status, then 'ABENDING PROGRAM', and the job abends with code 999. (UP-C04-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C04-N-01**: The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed. (restates UP-REQ-F-010, UP-REQ-F-011, UP-REQ-F-012, UP-REQ-F-013)
- **UP-C04-N-02**: The system shall stop the card listing with abend code 999 and report the error and its file status ('ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', then 'ABENDING PROGRAM') whenever the card data cannot be opened, read or closed. (restates UP-REQ-F-014, UP-REQ-F-015, UP-REQ-F-016)

## Requirements

### Functional requirements

- **UP-REQ-F-010** (design note): The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed. *As built today:* The system shall run the card master reader (CBACT02C) with shared read access to the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing. Rules: UP-BR-009.
- **UP-REQ-F-011** (formatting): The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed. *As built today:* While the end-of-file flag is 'N', the system shall retrieve the next card record and show the card record whenever the retrieval did not reach end of file, stopping when the end-of-file flag becomes 'Y'. Rules: UP-BR-010.
- **UP-REQ-F-012** (formatting): The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed. *As built today:* When a read of the card master returns file status '00', the system shall show the card record once and read the next one. Rules: UP-BR-011.
- **UP-REQ-F-013** (design note): The system shall give operations users a listing of every card record, without changing the card data, ending with a completion message once the last card is listed. *As built today:* When a read of the card master returns file status '10' (end of file), the system shall stop reading, close the file and end normally with 'END OF EXECUTION OF PROGRAM CBACT02C'. Rules: UP-BR-012.
- **UP-REQ-F-014** (error handling): The system shall stop the card listing with abend code 999 and report the error and its file status ('ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', then 'ABENDING PROGRAM') whenever the card data cannot be opened, read or closed. *As built today:* If the card master cannot be opened for reading (any file status other than '00'), then the system shall show 'ERROR OPENING CARDFILE' and 'FILE STATUS IS: NNNN' with the 4-digit status, then show 'ABENDING PROGRAM' and abend with code 999 before reading any record. Rules: UP-BR-013.
- **UP-REQ-F-015** (error handling): The system shall stop the card listing with abend code 999 and report the error and its file status ('ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', then 'ABENDING PROGRAM') whenever the card data cannot be opened, read or closed. *As built today:* If a read of the card master returns any file status other than '00' or '10', then the system shall show 'ERROR READING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999. Rules: UP-BR-014.
- **UP-REQ-F-016** (error handling): The system shall stop the card listing with abend code 999 and report the error and its file status ('ERROR OPENING CARDFILE', 'ERROR READING CARDFILE' or 'ERROR CLOSING CARDFILE', then 'ABENDING PROGRAM') whenever the card data cannot be opened, read or closed. *As built today:* If closing the card master returns any file status other than '00', then the system shall show 'ERROR CLOSING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999. Rules: UP-BR-015.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-009 | Read the card master for review | design note | THE Card Master Review job SHALL run the card master reader (CBACT02C) with shared read access to the card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing. | medium | app/jcl/READCARD.jcl:22-28 |
| UP-BR-010 | List every card record until end | formatting | WHILE the end of the card file has not been reached (end-of-file flag `END-OF-FILE` is 'N', not 'Y'), THE Card Listing SHALL retrieve the next card record and show the card record (`CARD-RECORD`) whenever the retrieval did not reach end of file, stopping when the end-of-file flag becomes 'Y' | medium | app/cbl/CBACT02C.cbl:70,72,74-81, app/cbl/CBACT02C.cbl:70-87 |
| UP-BR-011 | Read outcome classification: status 00 continues, 10 ends the file, anything else stops the job with abend 999 | formatting | WHEN a read of the card master returns file status '00', THE Card Master Listing SHALL show the card record once and read the next one. | medium | app/cbl/CBACT02C.cbl:74-81, app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:154-174 |
| UP-BR-012 | Read outcome classification: status 00 continues, 10 ends the file, anything else stops the job with abend 999 | design note | WHEN a read of the card master returns file status '10' (end of file), THE Card Master Listing SHALL stop reading, close the file and end normally with 'END OF EXECUTION OF PROGRAM CBACT02C'. | medium | app/cbl/CBACT02C.cbl:74-81, app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:154-174 |
| UP-BR-013 | Fail-fast on open or close: any non-00 status abends the job with code 999 | error handling | WHEN the card master cannot be opened for reading (any file status other than '00'), THE Card Master Listing SHALL show 'ERROR OPENING CARDFILE' and the file status as 'FILE STATUS IS: NNNN' followed by the 4-digit status, then show 'ABENDING PROGRAM' and abend with code 999 before reading any record. | medium | app/cbl/CBACT02C.cbl:118-134, app/cbl/CBACT02C.cbl:136-152, app/cbl/CBACT02C.cbl:154-174 |
| UP-BR-014 | Read outcome classification: status 00 continues, 10 ends the file, anything else stops the job with abend 999 | error handling | WHEN a read of the card master returns any file status other than '00' or '10', THE Card Master Listing SHALL show 'ERROR READING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999. | medium | app/cbl/CBACT02C.cbl:74-81, app/cbl/CBACT02C.cbl:92-116, app/cbl/CBACT02C.cbl:154-174 |
| UP-BR-015 | Fail-fast on open or close: any non-00 status abends the job with code 999 | error handling | WHEN closing the card master returns any file status other than '00', THE Card Master Listing SHALL show 'ERROR CLOSING CARDFILE' and the file status, then show 'ABENDING PROGRAM' and abend with code 999. | medium | app/cbl/CBACT02C.cbl:118-134, app/cbl/CBACT02C.cbl:136-152, app/cbl/CBACT02C.cbl:154-174 |

### Key entities

- CVACT02Y (file record)

### Needs clarification

None.

### Decision table gaps

- Card master file status handling: No rule states the successful-open outcome explicitly (assumed to proceed to reading).
- Card master file status handling: No rule states the successful-close outcome on its own; R10 only says the job ends normally after end of file.
