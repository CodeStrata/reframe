# Requirements: List the customer master (UP-C06)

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
