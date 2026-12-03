# Feature specification: List the customer master

**Feature:** UP-C06 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C06)

As an operations user, I want every customer record printed in the job output, so that I can review the customer master.

Lists every customer record, in customer-number order, so operations staff can review the customer master. The listing is read-only. If the customer data cannot be opened, read or closed, it must stop with a clear error and never deliver a partial listing silently. Note that the legacy listing prints each customer twice.

**Acceptance scenarios:**

1. **Given** Customer master: contains customer records, **when** the Customer Master Reading job processes these inputs, **then** CBCUS01C reads the customer master without locking out other users, and its output appears in the job listing. (UP-C06-AC-01)
2. **Given** customer file: 3 customer records, **when** the Customer Listing batch run processes these inputs, **then** All 3 customer records are printed between 'START OF EXECUTION OF PROGRAM CBCUS01C' and 'END OF EXECUTION OF PROGRAM CBCUS01C' (UP-C06-AC-02)
3. **Given** customer file: 1 record for customer 000000001, **when** the Customer Listing batch run processes these inputs, **then** The record for customer 000000001 appears twice in the output (UP-C06-AC-03)
4. **Given** Opening the customer file returns a status other than success, **when** The customer listing starts, **then** The output shows 'ERROR OPENING CUSTFILE' and the file status, and the job abends with code 999. (UP-C06-AC-04)
5. **Given** The customer file is open and a read returns a status that is neither success nor end of file, **when** The listing reads the next customer record, **then** The output shows 'ERROR READING CUSTOMER FILE' and the file status, and the job abends with code 999. (UP-C06-AC-05)
6. **Given** All customer records have been listed and closing the customer file returns a status other than success, **when** The listing closes the customer file, **then** The output shows 'ERROR CLOSING CUSTOMER FILE' and the file status, and the job abends with code 999. (UP-C06-AC-06)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C06-N-01**: The system shall give operations users a listing of every customer record in customer-number order, without changing the customer data. (restates UP-REQ-F-020, UP-REQ-F-021, UP-REQ-F-022)
- **UP-C06-N-02**: The system shall stop the customer listing with abend code 999 and report 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE' with the file status whenever the customer data cannot be opened, read or closed. (restates UP-REQ-F-023)

## Requirements

### Functional requirements

- **UP-REQ-F-020** (design note): The system shall give operations users a listing of every customer record in customer-number order, without changing the customer data. *As built today:* The system shall run the customer master reader (CBCUS01C) with shared read access to the customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing. Rules: UP-BR-019.
- **UP-REQ-F-021** (formatting): The system shall give operations users a listing of every customer record in customer-number order, without changing the customer data. *As built today:* The system shall read the customer master file in customer-number order from first record to end of file and print every customer record to the job output. Rules: UP-BR-020.
- **UP-REQ-F-022** (formatting): The system shall give operations users a listing of every customer record in customer-number order, without changing the customer data. *As built today:* When a customer record is read successfully, the system shall print it twice: once right after the read and again in the main loop. Rules: UP-BR-021.
- **UP-REQ-F-023** (error handling): The system shall stop the customer listing with abend code 999 and report 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE' with the file status whenever the customer data cannot be opened, read or closed. *As built today:* If opening, reading or closing the customer file returns a status other than success (or end of file on a read), then the system shall print 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE', print the file status, and abend with code 999. Rules: UP-BR-022.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-019 | Run the customer master reader | design note | THE Customer Master Reading job SHALL run the customer master reader (CBCUS01C) with shared read access to the customer master (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) and send its messages and printed output to the job's output listing. | medium | app/jcl/READCUST.jcl:21-27 |
| UP-BR-020 | List every customer record until end of file | formatting | THE Customer Listing batch run SHALL read the customer master file in customer-number order from first record to end of file and print every customer record to the job output. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |
| UP-BR-021 | List every customer record until end of file | formatting | WHEN a customer record is read successfully, THE Customer Listing batch run SHALL print it twice: once right after the read (1000-CUSTFILE-GET-NEXT) and again in the main loop. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |
| UP-BR-022 | List every customer record until end of file | error handling | WHEN opening, reading or closing the customer file returns a status other than success (or end of file on a read), THE Customer Listing batch run SHALL print 'ERROR OPENING CUSTFILE', 'ERROR READING CUSTOMER FILE' or 'ERROR CLOSING CUSTOMER FILE', print the file status, and abend with code 999. | medium | app/cbl/CBCUS01C.cbl:70-87, app/cbl/CBCUS01C.cbl:92-116, app/cbl/CBCUS01C.cbl:118-158 |

### Key entities

- CVCUS01Y (file record)

### Needs clarification

- SME-009: Today the card cross-reference listing and the customer listing print every record twice. Does any reconciliation or reporting process depend on that, or should the new system print each record once, as the card listing already does? (Application owner / reporting owner) On UP-BR-022.
- DEF-162: Is this intended? The job card notifies '&SYUID' instead of the system symbol '&SYSUID' used by the other jobs, so the submitter may not be notified when the job ends, or the job card may fail to resolve. (Subject-matter expert) On UP-BR-019.
- DEF-163: Is this intended? Each customer record is printed twice, once in the read paragraph and again in the main loop. (Subject-matter expert) On UP-BR-022.

### Decision table gaps

None.
