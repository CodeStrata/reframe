# Requirements: Load master files and produce account extracts (ABTP-C30)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as scheduled job · risk high

## Introduction

Operations jobs that seed the application's data and produce account extracts. They load disclosure groups, transaction category balances and the transaction history from their source files, keep transactions searchable by processing time, and write fresh account extracts on each run. A load must never be partial or mixed with old data, and a failed extract must never be left behind.

**User story:** As an operations team, I want to load the transaction, category balance and disclosure group masters from their flat files and extract the account master, so that the online and batch functions start from complete, correctly keyed data.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C30-N-01**: The system shall load every disclosure group and every transaction category balance from its source file into the application, complete and with no other updates during the load. (restates ABTP-REQ-F-252, ABTP-REQ-F-253)
- **ABTP-C30-N-02**: The system shall be able to reset the transaction history from the initial daily transaction file, each transaction keyed by its transaction ID. Online access to transactions is suspended during the reset and restored once it is complete. (restates ABTP-REQ-F-254, ABTP-REQ-F-255)
- **ABTP-C30-N-03**: The system shall let transactions be found by their processed timestamp, allowing several transactions with the same timestamp, and keep that search current as transactions change. (restates ABTP-REQ-F-256, ABTP-REQ-F-257)
- **ABTP-C30-N-04**: The system shall produce fresh account extracts from the account master on every run, in the three formats their consumers expect. It keeps them only when the run completes, deletes them when it fails, and lists the run's messages in its output. (restates ABTP-REQ-F-258, ABTP-REQ-F-259, ABTP-REQ-F-260)

## Requirements

### Requirement 1: ABTP-REQ-F-252 (design note)

**Business need (ABTP-C30-N-01):** The system shall load every disclosure group and every transaction category balance from its source file into the application, complete and with no other updates during the load.

**As built today:** The system shall copy every disclosure group record from the disclosure group flat file, read in shared mode, into the newly defined keyed disclosure group master, holding the master for exclusive use during the copy.

#### Acceptance criteria

1. The system shall copy every disclosure group record from the disclosure group flat file, read in shared mode, into the newly defined keyed disclosure group master, holding the master for exclusive use during the copy. (rules ABTP-BR-292)
2. GIVEN Disclosure group flat file: 3 records of 50 bytes each WHEN the Disclosure Group Master Load processes these inputs THEN The keyed disclosure group master holds the same 3 records after the weekly refresh. (ABTP-C30-AC-01; ABTP-BR-292)

### Requirement 2: ABTP-REQ-F-253 (design note)

**Business need (ABTP-C30-N-01):** The system shall load every disclosure group and every transaction category balance from its source file into the application, complete and with no other updates during the load.

**As built today:** The system shall copy every record of the flat transaction category balance file into the keyed transaction category balance file, reading the source with shared access and holding the target exclusively during the load.

#### Acceptance criteria

1. The system shall copy every record of the flat transaction category balance file into the keyed transaction category balance file, reading the source with shared access and holding the target exclusively during the load. (rules ABTP-BR-293)
2. GIVEN Flat file records: 120 category balance records WHEN the transaction category balance load job processes these inputs THEN The keyed balance file holds the same 120 records after the load. (ABTP-C30-AC-02; ABTP-BR-293)

### Requirement 3: ABTP-REQ-F-254 (design note)

**Business need (ABTP-C30-N-02):** The system shall be able to reset the transaction history from the initial daily transaction file, each transaction keyed by its transaction ID. Online access to transactions is suspended during the reset and restored once it is complete.

**As built today:** The system shall copy every record of the initial daily transaction file into the transaction master, which the same job has just deleted and redefined empty, keyed on the first 16 characters of each 350-character record.

#### Acceptance criteria

1. The system shall copy every record of the initial daily transaction file into the transaction master, which the same job has just deleted and redefined empty, keyed on the first 16 characters of each 350-character record. (rules ABTP-BR-294)
2. GIVEN initial daily transaction file: 500 transaction records; transaction master before the job: 1,200 older records WHEN the Transaction Master Load job processes these inputs THEN The old master is deleted and redefined, and after the copy it holds exactly the 500 transaction records, keyed by transaction ID. (ABTP-C30-AC-03; ABTP-BR-294)

### Requirement 4: ABTP-REQ-F-255 (design note)

**Business need (ABTP-C30-N-02):** The system shall be able to reset the transaction history from the initial daily transaction file, each transaction keyed by its transaction ID. Online access to transactions is suspended during the reset and restored once it is complete.

**As built today:** While the transaction master is reloaded, the system shall close the online files TRANSACT and CXACAIX in the CICS region CICSAWSA before the reload and reopen them after the index is rebuilt.

#### Acceptance criteria

1. While the transaction master is reloaded, the system shall close the online files TRANSACT and CXACAIX in the CICS region CICSAWSA before the reload and reopen them after the index is rebuilt. (rules ABTP-BR-295)
2. GIVEN job: TRANFILE submitted WHEN the Transaction Master Load job processes these inputs THEN Online access to TRANSACT and CXACAIX is closed ('CEMT SET FIL(TRANSACT ) CLO') during the reload and reopened ('CEMT SET FIL(TRANSACT ) OPE') at the end. (ABTP-C30-AC-04; ABTP-BR-295)

### Requirement 5: ABTP-REQ-F-256 (design note)

**Business need (ABTP-C30-N-03):** The system shall let transactions be found by their processed timestamp, allowing several transactions with the same timestamp, and keep that search current as transactions change.

**As built today:** When the transaction master is loaded, the system shall build the transaction alternate index over the 26-character processed timestamp at position 305, allowing several transactions to share a timestamp, and reach it through its path.

#### Acceptance criteria

1. When the transaction master is loaded, the system shall build the transaction alternate index over the 26-character processed timestamp at position 305, allowing several transactions to share a timestamp, and reach it through its path. (rules ABTP-BR-296)
2. GIVEN transactions in master: two transactions processed at 2022-07-19-10.15.00.000000 WHEN the Transaction Master Load job processes these inputs THEN Both transactions are found under that processed timestamp through the alternate index path. (ABTP-C30-AC-05; ABTP-BR-296)

### Requirement 6: ABTP-REQ-F-257 (design note)

**Business need (ABTP-C30-N-03):** The system shall let transactions be found by their processed timestamp, allowing several transactions with the same timestamp, and keep that search current as transactions change.

**As built today:** The system shall keep the transaction alternate index up to date automatically whenever the transaction master is changed afterwards.

#### Acceptance criteria

1. The system shall keep the transaction alternate index up to date automatically whenever the transaction master is changed afterwards. (rules ABTP-BR-297)
2. GIVEN new transaction written to master: processed timestamp 2022-08-01-09.00.00.000000 WHEN the transaction alternate index processes these inputs THEN The alternate index gains an entry for that timestamp without rerunning the job. (ABTP-C30-AC-06; ABTP-BR-297)

### Requirement 7: ABTP-REQ-F-258 (design note)

**Business need (ABTP-C30-N-04):** The system shall produce fresh account extracts from the account master on every run, in the three formats their consumers expect. It keeps them only when the run completes, deletes them when it fails, and lists the run's messages in its output.

**As built today:** The system shall first delete any account extract files left from an earlier run, so that each account master extract run creates them fresh.

#### Acceptance criteria

1. The system shall first delete any account extract files left from an earlier run, so that each account master extract run creates them fresh. (rules ABTP-BR-298)
2. GIVEN AWS.M2.CARDDEMO.ACCTDATA.PSCOMP: exists from yesterday's run WHEN the Account Master Extract job processes these inputs THEN The pre-delete step (PREDEL) deletes it before the extract step runs. (ABTP-C30-AC-07; ABTP-BR-298)

### Requirement 8: ABTP-REQ-F-259 (design note)

**Business need (ABTP-C30-N-04):** The system shall produce fresh account extracts from the account master on every run, in the three formats their consumers expect. It keeps them only when the run completes, deletes them when it fails, and lists the run's messages in its output.

**As built today:** The system shall read the account master with shared access and create three new extracts: fixed-length 107-byte records, fixed-length 110-byte records and variable-length records of up to 84 bytes.

#### Acceptance criteria

1. The system shall read the account master with shared access and create three new extracts: fixed-length 107-byte records, fixed-length 110-byte records and variable-length records of up to 84 bytes. (rules ABTP-BR-299)
2. GIVEN Account master: 50 account records WHEN the Account Master Extract job processes these inputs THEN The step reads the account master and writes the PSCOMP (107-byte), ARRYPS (110-byte) and VBPS (variable, up to 84-byte) extracts. (ABTP-C30-AC-08; ABTP-BR-299)

### Requirement 9: ABTP-REQ-F-260 (error handling)

**Business need (ABTP-C30-N-04):** The system shall produce fresh account extracts from the account master on every run, in the three formats their consumers expect. It keeps them only when the run completes, deletes them when it fails, and lists the run's messages in its output.

**As built today:** When the extract step ends normally, the system shall catalog the three account extracts, and when the step fails it shall delete them, with the program's messages and printed output going to the job's output listing.

#### Acceptance criteria

1. When the extract step ends normally, the system shall catalog the three account extracts, and when the step fails it shall delete them, with the program's messages and printed output going to the job's output listing. (rules ABTP-BR-300)
2. GIVEN Step STEP05 result: abends WHEN the Account Master Extract job processes these inputs THEN PSCOMP, ARRYPS and VBPS are deleted rather than cataloged. (ABTP-C30-AC-09; ABTP-BR-300)
3. GIVEN Step STEP05 result: ends normally WHEN the Account Master Extract job processes these inputs THEN The three extracts are cataloged and available to later jobs. (ABTP-C30-AC-10; ABTP-BR-300)
