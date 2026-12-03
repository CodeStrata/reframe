# Load account and customer masters (SSOU-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · System Setup and Operational Utilities · runs as scheduled job · risk medium

## Introduction

Loads the account master and the customer master from their source extracts so that a CardDemo environment starts with current account and customer data. It serves the system operator who sets up or refreshes an environment. It must never lose, duplicate or change a record: every account and every customer in the source must be in the master, findable by its account ID or customer ID.

**User story:** As a system operator, I want to load the account master and the customer master from their flat files, so that the CardDemo environment starts with current account and customer data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SSOU-C01-N-01**: The system shall replace the whole account master with the contents of the account source file, so that it holds every account in that file, each findable by its 11-character account ID, and no account from before the load. (restates SSOU-REQ-F-001)
- **SSOU-C01-N-02**: The system shall load every customer record from the customer source file into the customer master, so that each customer can be found by its customer ID. (restates SSOU-REQ-F-002)

## Requirements

### Requirement 1: SSOU-REQ-F-001 (design note)

**Business need (SSOU-C01-N-01):** The system shall replace the whole account master with the contents of the account source file, so that it holds every account in that file, each findable by its 11-character account ID, and no account from before the load.

**As built today:** The system shall delete and redefine the account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) empty and then copy every record of the account flat file (AWS.M2.CARDDEMO.ACCTDATA.PS) into it, keyed on the 11-character account ID in each 300-character record.

#### Acceptance criteria

1. The system shall delete and redefine the account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) empty and then copy every record of the account flat file (AWS.M2.CARDDEMO.ACCTDATA.PS) into it, keyed on the 11-character account ID in each 300-character record. (rules SSOU-BR-001)
2. GIVEN account flat file: 50 account records; account master before the job: older records WHEN the Account Master Load job processes these inputs THEN After the job the account master holds exactly the 50 accounts, retrievable by account ID such as 00000000001. (SSOU-C01-AC-01; SSOU-BR-001)

### Requirement 2: SSOU-REQ-F-002 (design note)

**Business need (SSOU-C01-N-02):** The system shall load every customer record from the customer source file into the customer master, so that each customer can be found by its customer ID.

**As built today:** The system shall copy every customer record from the customer flat file (AWS.M2.CARDDEMO.CUSTDATA.PS) into the keyed customer master file (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS), opening both existing files in shared mode.

#### Acceptance criteria

1. The system shall copy every customer record from the customer flat file (AWS.M2.CARDDEMO.CUSTDATA.PS) into the keyed customer master file (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS), opening both existing files in shared mode. (rules SSOU-BR-002)
2. GIVEN customer flat file: 50 customer records; customer master file: just deleted and redefined, empty WHEN the Customer Master Refresh job processes these inputs THEN The customer master file holds the same 50 customer records, in key order. (SSOU-C01-AC-02; SSOU-BR-002)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SSOU-BR-001 | Load account master from account flat file | design note | THE Account Master Load job SHALL copy every record of the account flat file (AWS.M2.CARDDEMO.ACCTDATA.PS) into the account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS), which the same job has just deleted and redefined empty, keyed on the 11-character account ID in each 300-character record. | medium | app/jcl/ACCTFILE.jcl:22-27, app/jcl/ACCTFILE.jcl:33-49, app/jcl/ACCTFILE.jcl:54-61 |
| SSOU-BR-002 | Load customer master from flat file | design note | THE Customer Master Refresh job SHALL copy every customer record from the customer flat file (AWS.M2.CARDDEMO.CUSTDATA.PS) into the keyed customer master file (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS), opening both existing files in shared mode. | medium | app/jcl/CUSTFILE.jcl:64-71, app/jcl/CUSTFILE.jcl:32-59 |

### Worked examples

- SSOU-BR-001: account flat file = 50 account records; account master before the job = older records → After the job the account master holds exactly the 50 accounts, retrievable by account ID such as 00000000001.
- SSOU-BR-002: customer flat file = 50 customer records; customer master file = just deleted and redefined, empty → The customer master file holds the same 50 customer records, in key order.

## Decision tables

None.

## Design notes

- SSOU-BR-001: An operator-run or scheduled bulk-load job that empties the accounts table, or truncates and recreates it, and then inserts every 300-character source record with the 11-character account ID as the primary key. It should run as one unit of work, so that a failed load leaves no half-filled table, and it should report how many records it read and how many it loaded.
- SSOU-BR-002: A bulk-load job that inserts every customer record from the source extract into the existing customers table, keyed on customer ID. The table stays readable by other processes while the job runs. The job should report how many records it read and loaded, and list any key collisions.

## Open questions

- SME-001: When the account load finds a record whose account key already exists in the account master file, should it replace the existing record, skip the new one, or reject it? (Account data owner) On SSOU-BR-001.
- SME-002: If the account master load is interrupted partway, must the load be all-or-nothing, or should it be possible to restart it from where it stopped? (Batch operations) On SSOU-BR-001.
- SME-003: Other processes may read or update the account master file while the account load is running. Is that intended or acceptable, or should the file be locked for the length of the load? (Batch operations) On SSOU-BR-001.
- SME-226: When the customer load finds a customer record whose key is already in the customer master file, should it replace the existing record, reject the new one, or stop the load? (Data migration team) On SSOU-BR-002.
- SME-227: Should the customer load have the customer master file to itself while it runs, so that no other process can use the file until the load finishes? (Batch operations team) On SSOU-BR-002.
- SME-228: If the customer load stops partway, should a rerun empty the customer master file and start again, or carry on from where it stopped? (Batch operations team) On SSOU-BR-002.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
