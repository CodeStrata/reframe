# Feature specification: Read transactions by processed timestamp

**Feature:** UP-C12 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C12)

As a batch program, I want an alternate index over the transaction master by processed timestamp, so that transactions can be read in the order they were processed.

Lets programs read transactions in the order they were processed, by their processed timestamp. Several transactions may share the same timestamp. The ordering must always include every transaction and stay current as transactions are added or changed.

**Acceptance scenarios:**

1. **Given** transaction master: 3 transactions with processed timestamps 2022-07-18, 2022-07-19, 2022-07-19, **when** the Transaction Alternate Index Maintenance processes these inputs, **then** The alternate index holds 3 entries and the transactions can be read by processed timestamp. (UP-C12-AC-01)
2. **Given** transaction A processed timestamp: 2022-07-19-10.00.00.000000; transaction B processed timestamp: 2022-07-19-10.00.00.000000, **when** the Transaction Alternate Index Maintenance processes these inputs, **then** Both transactions are indexed under the same timestamp and both can be found by it. (UP-C12-AC-02)
3. **Given** new transaction: added to the transaction master after the index is built, **when** the Transaction Alternate Index Maintenance processes these inputs, **then** The alternate index is updated automatically to include it. (UP-C12-AC-03)
4. **Given** program reads through: AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH, **when** the Transaction Alternate Index Maintenance processes these inputs, **then** The program receives transaction master records in processed-timestamp order. (UP-C12-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C12-N-01**: The system shall let programs read all transactions in order of their processed timestamp, including transactions that share the same timestamp, always reflecting the current transactions. (restates UP-REQ-F-054, UP-REQ-F-055, UP-REQ-F-056)

## Requirements

### Functional requirements

- **UP-REQ-F-054** (design note): The system shall let programs read all transactions in order of their processed timestamp, including transactions that share the same timestamp, always reflecting the current transactions. *As built today:* The system shall build the transactions-by-processed-timestamp alternate index (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) from every record of the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), so that transactions can be read in order of their processed timestamp. Rules: UP-BR-054.
- **UP-REQ-F-055** (design note): The system shall let programs read all transactions in order of their processed timestamp, including transactions that share the same timestamp, always reflecting the current transactions. *As built today:* The system shall key the alternate index on the 26-character processed timestamp at position 305 of the transaction record, allowing many transactions to share one timestamp, and keep the index up to date whenever the transaction master changes. Rules: UP-BR-055.
- **UP-REQ-F-056** (design note): The system shall let programs read all transactions in order of their processed timestamp, including transactions that share the same timestamp, always reflecting the current transactions. *As built today:* The system shall define an access path (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH) that ties the alternate index to the transaction master, so programs can read transactions through the alternate key. Rules: UP-BR-056.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-054 | Build transaction alternate index | design note | THE Transaction Alternate Index Maintenance SHALL build the transactions-by-processed-timestamp alternate index (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) from every record of the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), so that transactions can be read in order of their processed timestamp. | medium | app/jcl/TRANIDX.jcl:19-34, app/jcl/TRANIDX.jcl:36-44, app/jcl/TRANIDX.jcl:46-54 |
| UP-BR-055 | Build transaction alternate index | design note | THE Transaction Alternate Index Maintenance SHALL key the alternate index on the 26-character processed timestamp at position 305 of the transaction record (KEYS(26 304)), allowing many transactions to share one timestamp (NONUNIQUEKEY), and SHALL keep the index up to date whenever the transaction master changes (UPGRADE). | medium | app/jcl/TRANIDX.jcl:19-34, app/jcl/TRANIDX.jcl:36-44, app/jcl/TRANIDX.jcl:46-54 |
| UP-BR-056 | Build transaction alternate index | design note | THE Transaction Alternate Index Maintenance SHALL define an access path (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH) that ties the alternate index to the transaction master, so programs can read transactions through the alternate key. | medium | app/jcl/TRANIDX.jcl:19-34, app/jcl/TRANIDX.jcl:36-44, app/jcl/TRANIDX.jcl:46-54 |

### Key entities

None found in the source.

### Needs clarification

None.

### Decision table gaps

None.
