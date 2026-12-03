# List the customer master (UP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk medium

## Introduction

Lists every customer record, in customer-number order, so operations staff can review the customer master. The listing is read-only. If the customer data cannot be opened, read or closed, it must stop with a clear error and never deliver a partial listing silently. Note that the legacy listing prints each customer twice.

**User story:** As an operations user, I want every customer record printed in the job output, so that I can review the customer master.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C06-N-01**: The system shall give operations users a listing of every customer record in customer-number order, without changing the customer data. (restates UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022)
- **UP-C06-N-02**: The system shall stop the customer listing with abend code 999 and report 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE' with the file status whenever the customer data cannot be opened, read or closed. (restates UP-REQ-F-023)

## Requirements

### Requirement 1: UP-REQ-F-020 (design note)

**Business need (UP-C06-N-01):** The system shall give operations users a listing of every customer record in customer-number order, without changing the customer data.

**As built today:** The system shall run the customer master reader (CBCUS01C) with shared read access to the customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing.

#### Acceptance criteria

1. The system shall run the customer master reader (CBCUS01C) with shared read access to the customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing. (rules UP-BR-019)
2. GIVEN Customer master: contains customer records WHEN the Customer Master Reading job processes these inputs THEN CBCUS01C reads the customer master without locking out other users, and its output appears in the job listing. (UP-C06-AC-01; UP-BR-019)

### Requirement 2: UP-REQ-F-021 (formatting)

**Business need (UP-C06-N-01):** The system shall give operations users a listing of every customer record in customer-number order, without changing the customer data.

**As built today:** The system shall read the customer master file in customer-number order from first record to end of file and print every customer record to the job output.

#### Acceptance criteria

1. The system shall read the customer master file in customer-number order from first record to end of file and print every customer record to the job output. (rules UP-BR-020)
2. GIVEN customer file: 3 customer records WHEN the Customer Listing batch run processes these inputs THEN All 3 customer records are printed between 'START OF EXECUTION OF PROGRAM CBCUS01C' and 'END OF EXECUTION OF PROGRAM CBCUS01C' (UP-C06-AC-02; UP-BR-020)

### Requirement 3: UP-REQ-F-022 (formatting)

**Business need (UP-C06-N-01):** The system shall give operations users a listing of every customer record in customer-number order, without changing the customer data.

**As built today:** When a customer record is read successfully, the system shall print it twice: once right after the read and again in the main loop.

#### Acceptance criteria

1. When a customer record is read successfully, the system shall print it twice: once right after the read and again in the main loop. (rules UP-BR-021)
2. GIVEN customer file: 1 record for customer 000000001 WHEN the Customer Listing batch run processes these inputs THEN The record for customer 000000001 appears twice in the output (UP-C06-AC-03; UP-BR-021)

### Requirement 4: UP-REQ-F-023 (error handling)

**Business need (UP-C06-N-02):** The system shall stop the customer listing with abend code 999 and report 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE' with the file status whenever the customer data cannot be opened, read or closed.

**As built today:** If opening, reading or closing the customer file returns a status other than success (or end of file on a read), then the system shall print 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE', print the file status, and abend with code 999.

#### Acceptance criteria

1. If opening, reading or closing the customer file returns a status other than success (or end of file on a read), then the system shall print 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE', print the file status, and abend with code 999. (rules UP-BR-022)
2. GIVEN Opening the customer file returns a status other than success WHEN The customer listing starts THEN The output shows 'ERROR OPENING CUSTFILE' and the file status, and the job abends with code 999. (UP-C06-AC-04; UP-BR-022)
3. GIVEN The customer file is open and a read returns a status that is neither success nor end of file WHEN The listing reads the next customer record THEN The output shows 'ERROR READING CUSTOMER FILE' and the file status, and the job abends with code 999. (UP-C06-AC-05; UP-BR-022)
4. GIVEN All customer records have been listed and closing the customer file returns a status other than success WHEN The listing closes the customer file THEN The output shows 'ERROR CLOSING CUSTOMER FILE' and the file status, and the job abends with code 999. (UP-C06-AC-06; UP-BR-022)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVCUS01Y

File record of CBCUS01C. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters |  |  |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters |  |  |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters |  |  |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters |  |  |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters |  |  |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters |  |  |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters |  |  |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character |  |  |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| FILLER |  | X(168) | text, 168 characters |  |  |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-019 | Run the customer master reader | design note | THE Customer Master Reading job SHALL run the customer master reader (CBCUS01C) with shared read access to the customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing. | medium | app/jcl/READCUST.jcl:21-27 |
| UP-BR-020 | List every customer record until end of file | formatting | THE Customer Listing batch run SHALL read the customer master file in customer-number order from first record to end of file and print every customer record to the job output. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |
| UP-BR-021 | List every customer record until end of file | formatting | WHEN a customer record is read successfully, THE Customer Listing batch run SHALL print it twice: once right after the read (1000-CUSTFILE-GET-NEXT) and again in the main loop. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |
| UP-BR-022 | List every customer record until end of file | error handling | WHEN opening, reading or closing the customer file returns a status other than success (or end of file on a read), THE Customer Listing batch run SHALL print 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE', print the file status, and abend with code 999. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |

### Worked examples

- UP-BR-019: Customer master = contains customer records → CBCUS01C reads the customer master without locking out other users, and its output appears in the job listing.
- UP-BR-020: customer file = 3 customer records → All 3 customer records are printed between 'START OF EXECUTION OF PROGRAM CBCUS01C' and 'END OF EXECUTION OF PROGRAM CBCUS01C'
- UP-BR-021: customer file = 1 record for customer 000000001 → The record for customer 000000001 appears twice in the output

## Decision tables

None.

## Design notes

- UP-BR-019: A scheduled report job with read-only access to the customer store, so it can run alongside other readers. It reads customers in customer-number order and sends its messages and listing to the job's report or log output.

## Open questions

- SME-009: Today the card cross-reference listing and the customer listing print every record twice. Does any reconciliation or reporting process depend on that, or should the new system print each record once, as the card listing already does? (Application owner / reporting owner) On UP-BR-022.
- DEF-162: Is this intended? The job card notifies '&SYUID' instead of the system symbol '&SYSUID' used by the other jobs, so the submitter may not be notified when the job ends, or the job card may fail to resolve. (Subject-matter expert) On UP-BR-019.
- DEF-163: Is this intended? Each customer record is printed twice, once in the read paragraph and again in the main loop. (Subject-matter expert) On UP-BR-022.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (6 in all).
