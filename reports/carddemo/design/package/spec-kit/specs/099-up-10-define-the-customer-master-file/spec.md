# Feature specification: Define the customer master file

**Feature:** UP-C10 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C10)

As a system administrator, I want the keyed customer master file created, so that customer records can be stored and read by customer number.

Creates the store that holds customer records, keyed by customer number, so customers can be saved and found by their number. It must make sure each customer number identifies exactly one customer record.

**Acceptance scenarios:**

1. **Given** AWS.CUSTDATA.CLUSTER: does not exist, **when** the Customer File Definition job processes these inputs, **then** An empty keyed file AWS.CUSTDATA.CLUSTER is created, ready for 500-byte customer records keyed on their first 10 bytes. (UP-C10-AC-01)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C10-N-01**: The system shall provide a customer store in which each customer record is kept and found by its customer number. (restates UP-REQ-F-046)

## Requirements

### Functional requirements

- **UP-REQ-F-046** (design note): The system shall provide a customer store in which each customer record is kept and found by its customer number. *As built today:* The system shall create the customer master file AWS.CUSTDATA.CLUSTER as a keyed file of fixed 500-byte records whose key is the first 10 bytes of each record, with a data part (AWS.CUSTDATA.CLUSTER.DATA) and an index part (AWS.CUSTDATA.CLUSTER.INDEX). Rules: UP-BR-046.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-046 | Create the keyed customer master file | design note | THE Customer File Definition job SHALL create the customer master file AWS.CUSTDATA.CLUSTER as a keyed file of fixed 500-byte records whose key is the first 10 bytes of each record, with a data part (AWS.CUSTDATA.CLUSTER.DATA) and an index part (AWS.CUSTDATA.CLUSTER.INDEX). | medium | app/jcl/DEFCUST.jcl:32-46 |

### Key entities

None found in the source.

### Needs clarification

- SME-236: Each customer record in the old system is a fixed 500 bytes. Must the new customer data store keep that size limit? (Data architect) On UP-BR-046.
- DEF-161: Is this intended? The clean-up step deletes AWS.CCDA.CUSTDATA.CLUSTER, not the AWS.CUSTDATA.CLUSTER the job defines, so a rerun fails on DEFINE because the file already exists. The job also uses a 10-byte key while the live customer file (CUSTFILE) uses a 9-byte key. Both steps are named STEP05, and the second step's comment says 'DELETE', which suggests a copy-and-paste slip. (Subject-matter expert) On UP-BR-046.

### Decision table gaps

None.
