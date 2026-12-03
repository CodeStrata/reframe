# Requirements: Read transactions by processed timestamp (UP-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as service · risk low

## Introduction

Lets programs read transactions in the order they were processed, by their processed timestamp. Several transactions may share the same timestamp. The ordering must always include every transaction and stay current as transactions are added or changed.

**User story:** As a batch program, I want an alternate index over the transaction master by processed timestamp, so that transactions can be read in the order they were processed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C12-N-01**: The system shall let programs read all transactions in order of their processed timestamp, including transactions that share the same timestamp, always reflecting the current transactions. (restates UP-REQ-F-054, UP-REQ-F-055, UP-REQ-F-056)

## Requirements

### Requirement 1: UP-REQ-F-054 (design note)

**Business need (UP-C12-N-01):** The system shall let programs read all transactions in order of their processed timestamp, including transactions that share the same timestamp, always reflecting the current transactions.

**As built today:** The system shall build the transactions-by-processed-timestamp alternate index (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) from every record of the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), so that transactions can be read in order of their processed timestamp.

#### Acceptance criteria

1. The system shall build the transactions-by-processed-timestamp alternate index (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) from every record of the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), so that transactions can be read in order of their processed timestamp. (rules UP-BR-054)
2. GIVEN transaction master: 3 transactions with processed timestamps 2022-07-18, 2022-07-19, 2022-07-19 WHEN the Transaction Alternate Index Maintenance processes these inputs THEN The alternate index holds 3 entries and the transactions can be read by processed timestamp. (UP-C12-AC-01; UP-BR-054)

### Requirement 2: UP-REQ-F-055 (design note)

**Business need (UP-C12-N-01):** The system shall let programs read all transactions in order of their processed timestamp, including transactions that share the same timestamp, always reflecting the current transactions.

**As built today:** The system shall key the alternate index on the 26-character processed timestamp at position 305 of the transaction record, allowing many transactions to share one timestamp, and keep the index up to date whenever the transaction master changes.

#### Acceptance criteria

1. The system shall key the alternate index on the 26-character processed timestamp at position 305 of the transaction record, allowing many transactions to share one timestamp, and keep the index up to date whenever the transaction master changes. (rules UP-BR-055)
2. GIVEN transaction A processed timestamp: 2022-07-19-10.00.00.000000; transaction B processed timestamp: 2022-07-19-10.00.00.000000 WHEN the Transaction Alternate Index Maintenance processes these inputs THEN Both transactions are indexed under the same timestamp and both can be found by it. (UP-C12-AC-02; UP-BR-055)
3. GIVEN new transaction: added to the transaction master after the index is built WHEN the Transaction Alternate Index Maintenance processes these inputs THEN The alternate index is updated automatically to include it. (UP-C12-AC-03; UP-BR-055)

### Requirement 3: UP-REQ-F-056 (design note)

**Business need (UP-C12-N-01):** The system shall let programs read all transactions in order of their processed timestamp, including transactions that share the same timestamp, always reflecting the current transactions.

**As built today:** The system shall define an access path (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH) that ties the alternate index to the transaction master, so programs can read transactions through the alternate key.

#### Acceptance criteria

1. The system shall define an access path (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH) that ties the alternate index to the transaction master, so programs can read transactions through the alternate key. (rules UP-BR-056)
2. GIVEN program reads through: AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH WHEN the Transaction Alternate Index Maintenance processes these inputs THEN The program receives transaction master records in processed-timestamp order. (UP-C12-AC-04; UP-BR-056)
