# Requirements: Define the customer master file (UP-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk medium

## Introduction

Creates the store that holds customer records, keyed by customer number, so customers can be saved and found by their number. It must make sure each customer number identifies exactly one customer record.

**User story:** As a system administrator, I want the keyed customer master file created, so that customer records can be stored and read by customer number.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C10-N-01**: The system shall provide a customer store in which each customer record is kept and found by its customer number. (restates UP-REQ-F-046)

## Requirements

### Requirement 1: UP-REQ-F-046 (design note)

**Business need (UP-C10-N-01):** The system shall provide a customer store in which each customer record is kept and found by its customer number.

**As built today:** The system shall create the customer master file AWS.CUSTDATA.CLUSTER as a keyed file of fixed 500-byte records whose key is the first 10 bytes of each record, with a data part (AWS.CUSTDATA.CLUSTER.DATA) and an index part (AWS.CUSTDATA.CLUSTER.INDEX).

#### Acceptance criteria

1. The system shall create the customer master file AWS.CUSTDATA.CLUSTER as a keyed file of fixed 500-byte records whose key is the first 10 bytes of each record, with a data part (AWS.CUSTDATA.CLUSTER.DATA) and an index part (AWS.CUSTDATA.CLUSTER.INDEX). (rules UP-BR-046)
2. GIVEN AWS.CUSTDATA.CLUSTER: does not exist WHEN the Customer File Definition job processes these inputs THEN An empty keyed file AWS.CUSTDATA.CLUSTER is created, ready for 500-byte customer records keyed on their first 10 bytes. (UP-C10-AC-01; UP-BR-046)
