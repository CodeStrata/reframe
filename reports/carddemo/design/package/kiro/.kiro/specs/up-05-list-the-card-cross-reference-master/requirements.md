# Requirements: List the card cross-reference master (UP-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk medium

## Introduction

Lists every card cross-reference record so operations staff can review which card belongs to which account and customer. The listing is read-only. Every link must appear. Note that the legacy listing shows each record twice.

**User story:** As an operations user, I want every card cross-reference record listed in the job output, so that I can review which cards link to which accounts and customers.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C05-N-01**: The system shall give operations users a listing of every card cross-reference record, showing which card is linked to which account and customer, without changing the cross-reference, and end with a completion message once the last record is listed. (restates UP-REQ-F-017, UP-REQ-F-018, UP-REQ-F-019)

## Requirements

### Requirement 1: UP-REQ-F-017 (design note)

**Business need (UP-C05-N-01):** The system shall give operations users a listing of every card cross-reference record, showing which card is linked to which account and customer, without changing the cross-reference, and end with a completion message once the last record is listed.

**As built today:** The system shall run the cross-reference read program (CBACT03C) with shared read access to the card cross-reference master file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), sending its messages and printed output to the job's print output.

#### Acceptance criteria

1. The system shall run the cross-reference read program (CBACT03C) with shared read access to the card cross-reference master file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), sending its messages and printed output to the job's print output. (rules UP-BR-016)
2. GIVEN Job: READXREF; Input file: AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS WHEN the Card Cross-Reference Listing job processes these inputs THEN The program CBACT03C reads the cross-reference file in shared mode (other jobs may read it at the same time) and its messages such as 'START OF EXECUTION OF PROGRAM CBACT03C' appear in the job's print output. (UP-C05-AC-01; UP-BR-016)

### Requirement 2: UP-REQ-F-018 (formatting)

**Business need (UP-C05-N-01):** The system shall give operations users a listing of every card cross-reference record, showing which card is linked to which account and customer, without changing the cross-reference, and end with a completion message once the last record is listed.

**As built today:** The system shall read every card cross-reference record in turn until the end of the file, show each record in the job output, then close the file and show 'END OF EXECUTION OF PROGRAM CBACT03C'.

#### Acceptance criteria

1. The system shall read every card cross-reference record in turn until the end of the file, show each record in the job output, then close the file and show 'END OF EXECUTION OF PROGRAM CBACT03C'. (rules UP-BR-017)
2. GIVEN Cross-reference file records: 0 WHEN the Card Cross-Reference Listing processes these inputs THEN No records are shown; 'START OF EXECUTION OF PROGRAM CBACT03C' and 'END OF EXECUTION OF PROGRAM CBACT03C' appear (UP-C05-AC-02; UP-BR-017)

### Requirement 3: UP-REQ-F-019 (formatting)

**Business need (UP-C05-N-01):** The system shall give operations users a listing of every card cross-reference record, showing which card is linked to which account and customer, without changing the cross-reference, and end with a completion message once the last record is listed.

**As built today:** When a cross-reference record is read successfully, the system shall show that record twice in a row (once when it is read and once more by the listing loop).

#### Acceptance criteria

1. When a cross-reference record is read successfully, the system shall show that record twice in a row (once when it is read and once more by the listing loop). (rules UP-BR-018)
2. GIVEN Cross-reference file records: 2 records (card 4111111111111111, card 4222222222222222) WHEN the Card Cross-Reference Listing processes these inputs THEN 4 lines are shown: card 4111111111111111 twice, then card 4222222222222222 twice (UP-C05-AC-03; UP-BR-018)
