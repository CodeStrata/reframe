# Requirements: Load account and customer masters (SSOU-C01)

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
