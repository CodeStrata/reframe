# Requirements: List the card master (UP-C04)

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
