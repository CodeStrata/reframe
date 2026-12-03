# Feature specification: Load master files and produce account extracts

**Feature:** ABTP-C30 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C30)

As an operations team, I want to load the transaction, category balance and disclosure group masters from their flat files and extract the account master, so that the online and batch functions start from complete, correctly keyed data.

Operations jobs that seed the application's data and produce account extracts. They load disclosure groups, transaction category balances and the transaction history from their source files, keep transactions searchable by processing time, and write fresh account extracts on each run. A load must never be partial or mixed with old data, and a failed extract must never be left behind.

**Acceptance scenarios:**

1. **Given** Disclosure group flat file: 3 records of 50 bytes each, **when** the Disclosure Group Master Load processes these inputs, **then** The keyed disclosure group master holds the same 3 records after the weekly refresh. (ABTP-C30-AC-01)
2. **Given** Flat file records: 120 category balance records, **when** the transaction category balance load job processes these inputs, **then** The keyed balance file holds the same 120 records after the load. (ABTP-C30-AC-02)
3. **Given** initial daily transaction file: 500 transaction records; transaction master before the job: 1,200 older records, **when** the Transaction Master Load job processes these inputs, **then** The old master is deleted and redefined, and after the copy it holds exactly the 500 transaction records, keyed by transaction ID. (ABTP-C30-AC-03)
4. **Given** job: TRANFILE submitted, **when** the Transaction Master Load job processes these inputs, **then** Online access to TRANSACT and CXACAIX is closed ('CEMT SET FIL(TRANSACT ) CLO') during the reload and reopened ('CEMT SET FIL(TRANSACT ) OPE') at the end. (ABTP-C30-AC-04)
5. **Given** transactions in master: two transactions processed at 2022-07-19-10.15.00.000000, **when** the Transaction Master Load job processes these inputs, **then** Both transactions are found under that processed timestamp through the alternate index path. (ABTP-C30-AC-05)
6. **Given** new transaction written to master: processed timestamp 2022-08-01-09.00.00.000000, **when** the transaction alternate index processes these inputs, **then** The alternate index gains an entry for that timestamp without rerunning the job. (ABTP-C30-AC-06)
7. **Given** AWS.M2.CARDDEMO.ACCTDATA.PSCOMP: exists from yesterday's run, **when** the Account Master Extract job processes these inputs, **then** The pre-delete step (PREDEL) deletes it before the extract step runs. (ABTP-C30-AC-07)
8. **Given** Account master: 50 account records, **when** the Account Master Extract job processes these inputs, **then** The step reads the account master and writes the PSCOMP (107-byte), ARRYPS (110-byte) and VBPS (variable, up to 84-byte) extracts. (ABTP-C30-AC-08)
9. **Given** Step STEP05 result: abends, **when** the Account Master Extract job processes these inputs, **then** PSCOMP, ARRYPS and VBPS are deleted rather than cataloged. (ABTP-C30-AC-09)
10. **Given** Step STEP05 result: ends normally, **when** the Account Master Extract job processes these inputs, **then** The three extracts are cataloged and available to later jobs. (ABTP-C30-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C30-N-01**: The system shall load every disclosure group and every transaction category balance from its source file into the application, complete and with no other updates during the load. (restates ABTP-REQ-F-252, ABTP-REQ-F-253)
- **ABTP-C30-N-02**: The system shall be able to reset the transaction history from the initial daily transaction file, each transaction keyed by its transaction ID. Online access to transactions is suspended during the reset and restored once it is complete. (restates ABTP-REQ-F-254, ABTP-REQ-F-255)
- **ABTP-C30-N-03**: The system shall let transactions be found by their processed timestamp, allowing several transactions with the same timestamp, and keep that search current as transactions change. (restates ABTP-REQ-F-256, ABTP-REQ-F-257)
- **ABTP-C30-N-04**: The system shall produce fresh account extracts from the account master on every run, in the three formats their consumers expect. It keeps them only when the run completes, deletes them when it fails, and lists the run's messages in its output. (restates ABTP-REQ-F-258, ABTP-REQ-F-259, ABTP-REQ-F-260)

## Requirements

### Functional requirements

- **ABTP-REQ-F-252** (design note): The system shall load every disclosure group and every transaction category balance from its source file into the application, complete and with no other updates during the load. *As built today:* The system shall copy every disclosure group record from the disclosure group flat file, read in shared mode, into the newly defined keyed disclosure group master, holding the master for exclusive use during the copy. Rules: ABTP-BR-292.
- **ABTP-REQ-F-253** (design note): The system shall load every disclosure group and every transaction category balance from its source file into the application, complete and with no other updates during the load. *As built today:* The system shall copy every record of the flat transaction category balance file into the keyed transaction category balance file, reading the source with shared access and holding the target exclusively during the load. Rules: ABTP-BR-293.
- **ABTP-REQ-F-254** (design note): The system shall be able to reset the transaction history from the initial daily transaction file, each transaction keyed by its transaction ID. Online access to transactions is suspended during the reset and restored once it is complete. *As built today:* The system shall copy every record of the initial daily transaction file into the transaction master, which the same job has just deleted and redefined empty, keyed on the first 16 characters of each 350-character record. Rules: ABTP-BR-294.
- **ABTP-REQ-F-255** (design note): The system shall be able to reset the transaction history from the initial daily transaction file, each transaction keyed by its transaction ID. Online access to transactions is suspended during the reset and restored once it is complete. *As built today:* While the transaction master is reloaded, the system shall close the online files TRANSACT and CXACAIX in the CICS region CICSAWSA before the reload and reopen them after the index is rebuilt. Rules: ABTP-BR-295.
- **ABTP-REQ-F-256** (design note): The system shall let transactions be found by their processed timestamp, allowing several transactions with the same timestamp, and keep that search current as transactions change. *As built today:* When the transaction master is loaded, the system shall build the transaction alternate index over the 26-character processed timestamp at position 305, allowing several transactions to share a timestamp, and reach it through its path. Rules: ABTP-BR-296.
- **ABTP-REQ-F-257** (design note): The system shall let transactions be found by their processed timestamp, allowing several transactions with the same timestamp, and keep that search current as transactions change. *As built today:* The system shall keep the transaction alternate index up to date automatically whenever the transaction master is changed afterwards. Rules: ABTP-BR-297.
- **ABTP-REQ-F-258** (design note): The system shall produce fresh account extracts from the account master on every run, in the three formats their consumers expect. It keeps them only when the run completes, deletes them when it fails, and lists the run's messages in its output. *As built today:* The system shall first delete any account extract files left from an earlier run, so that each account master extract run creates them fresh. Rules: ABTP-BR-298.
- **ABTP-REQ-F-259** (design note): The system shall produce fresh account extracts from the account master on every run, in the three formats their consumers expect. It keeps them only when the run completes, deletes them when it fails, and lists the run's messages in its output. *As built today:* The system shall read the account master with shared access and create three new extracts: fixed-length 107-byte records, fixed-length 110-byte records and variable-length records of up to 84 bytes. Rules: ABTP-BR-299.
- **ABTP-REQ-F-260** (error handling): The system shall produce fresh account extracts from the account master on every run, in the three formats their consumers expect. It keeps them only when the run completes, deletes them when it fails, and lists the run's messages in its output. *As built today:* When the extract step ends normally, the system shall catalog the three account extracts, and when the step fails it shall delete them, with the program's messages and printed output going to the job's output listing. Rules: ABTP-BR-300.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-292 | Load disclosure groups into keyed master | design note | THE Disclosure Group Master Load SHALL copy every disclosure group record from the disclosure group flat file (AWS.M2.CARDDEMO.DISCGRP.PS), read in shared mode, into the newly defined keyed disclosure group master (AWS.M2.CARDDEMO.DISCGRP.VSAM.KSDS), which it holds for exclusive use during the copy. | medium | app/jcl/DISCGRP.jcl:54-61, app/jcl/DISCGRP.jcl:22-49 |
| ABTP-BR-293 | Load category balances into keyed file | design note | THE transaction category balance load job SHALL copy every record of the flat transaction category balance file (AWS.M2.CARDDEMO.TCATBALF.PS) into the keyed transaction category balance file (AWS.M2.CARDDEMO.TCATBALF.VSAM.KSDS), reading the source with shared access and holding the target exclusively during the load. | medium | app/jcl/TCATBALF.jcl:54-61 |
| ABTP-BR-294 | Load transaction master from initial file | design note | THE Transaction Master Load job SHALL copy every record of the initial daily transaction file (AWS.M2.CARDDEMO.DALYTRAN.PS.INIT) into the transaction master (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), which the same job has just deleted and redefined empty, keyed on the first 16 characters of each 350-character record. | medium | app/jcl/TRANFILE.jcl:22-27, app/jcl/TRANFILE.jcl:32-40, app/jcl/TRANFILE.jcl:46-62, app/jcl/TRANFILE.jcl:67-74 |
| ABTP-BR-295 | Load transaction master from initial file | design note | WHILE the transaction master is reloaded, THE Transaction Master Load job SHALL close the online files TRANSACT and CXACAIX in the CICS region CICSAWSA before the reload and reopen them after the index is rebuilt. | medium | app/jcl/TRANFILE.jcl:22-27, app/jcl/TRANFILE.jcl:32-40, app/jcl/TRANFILE.jcl:46-62, app/jcl/TRANFILE.jcl:67-74 |
| ABTP-BR-296 | Build transaction alternate index | design note | AFTER the transaction master is loaded, THE Transaction Master Load job SHALL build the alternate index (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) over the transaction master on the 26-character processed timestamp at position 305, allowing several transactions to share a timestamp, and reach it through the path AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX.PATH. | medium | app/jcl/TRANFILE.jcl:76-91, app/jcl/TRANFILE.jcl:96-101, app/jcl/TRANFILE.jcl:106-111 |
| ABTP-BR-297 | Build transaction alternate index | design note | THE transaction alternate index SHALL be kept up to date automatically whenever the transaction master is changed afterwards (UPGRADE). | medium | app/jcl/TRANFILE.jcl:76-91, app/jcl/TRANFILE.jcl:96-101, app/jcl/TRANFILE.jcl:106-111 |
| ABTP-BR-298 | Produce account extracts from account master | design note | THE Account Master Extract job SHALL first delete any extract files left from an earlier run (AWS.M2.CARDDEMO.ACCTDATA.PSCOMP, AWS.M2.CARDDEMO.ACCTDATA.ARRYPS and AWS.M2.CARDDEMO.ACCTDATA.VBPS), so that each run creates them fresh. | medium | app/jcl/READACCT.jcl:22-28, app/jcl/READACCT.jcl:32-50, app/cbl/CBACT01C.cbl:29-45 |
| ABTP-BR-299 | Produce account extracts from account master | design note | THE Account Master Extract job SHALL run the account master reader (CBACT01C) with shared read access to the account master (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) and create three new extracts: fixed-length 107-byte records (AWS.M2.CARDDEMO.ACCTDATA.PSCOMP), fixed-length 110-byte records (AWS.M2.CARDDEMO.ACCTDATA.ARRYPS) and variable-length records of up to 84 bytes (AWS.M2.CARDDEMO.ACCTDATA.VBPS). | medium | app/jcl/READACCT.jcl:22-28, app/jcl/READACCT.jcl:32-50, app/cbl/CBACT01C.cbl:29-45 |
| ABTP-BR-300 | Produce account extracts from account master | error handling | WHEN the extract step ends normally, THE Account Master Extract job SHALL catalog the three extracts, and WHEN the step fails, it SHALL delete them; the program's messages and printed output go to the job's output listing. | medium | app/jcl/READACCT.jcl:22-28, app/jcl/READACCT.jcl:32-50, app/cbl/CBACT01C.cbl:29-45 |

### Key entities

None found in the source.

### Needs clarification

- SME-006: The account extract run uses fixed amounts: a current-cycle debit of 2,525.00 when the account's debit is zero, and 1,005.00, 1,525.00, -1,025.00 and -2,500.00 for the cycle debits and balances in the balance-array extract. Are these real business values or leftover test data that the new system can drop? And when an account's current-cycle debit is not zero, should the extract carry the account's actual debit? (Today that field is left unset.) (Finance / account data owner) On ABTP-BR-300.
- SME-007: In the account balance extract, which part of the card reissue date supplies the reissue year, and should the year be taken before or after the date is reformatted? (Business analyst, account processing) On ABTP-BR-300.
- SME-008: The account extract reformats the reissue date using date format type '2' for both input and output. What date layout does format type '2' mean? (Application architecture team) On ABTP-BR-300.
- SME-239: When disclosure groups are loaded into the existing disclosure group store, should a record whose key is already there replace the old one, be merged with it, or be rejected? What should happen to stored records that are no longer in the source file? (Data migration team) On ABTP-BR-292.
- SME-240: What is the key of the disclosure group store, and how should the load handle source records with duplicate or out-of-order keys? (Data migration team) On ABTP-BR-292.
- SME-241: If the disclosure group load stops partway, should a rerun empty the store first or carry on from where it stopped? (Batch operations team) On ABTP-BR-292.
- SME-278: When loading category balances, what should happen if the store already holds records, if the input file has duplicate keys, or if the input file is empty: replace, merge, reject, or fail? (Batch operations team) On ABTP-BR-293.
- SME-279: If the category balance load is interrupted, should the partly loaded store be cleared and the load restarted from the beginning? (Batch operations team) On ABTP-BR-293.
- SME-286: While the transaction master is being loaded, may other processes read or update the input file and the transaction master, or does the load need exclusive access? (Batch operations team) On ABTP-BR-295, ABTP-BR-297.
- SME-287: Which transaction attribute should serve as the secondary key of the transaction alternate index? (Data architecture team) On ABTP-BR-295, ABTP-BR-297.
- SME-288: When loading the transaction master, what should happen to a record whose key already exists? And should the alternate index still be built if the load fails? (Batch operations team) On ABTP-BR-295, ABTP-BR-297.

### Decision table gaps

None.
