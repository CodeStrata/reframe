# System Setup and Operational Utilities — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Account Master File Population
As a batch operations team, I want the account master populated from the account flat-file extract so that the account master holds the account records supplied by the flat file and is ready for account processing.

**Category:** setup
**Purpose:** Loads account records from the sequential account source file into the keyed account master data store.
**Migration relevance:** Defines the account data state that account processing starts from.

### Requirements

REQ-F-001: [Event-driven] When the account master load runs, the system shall read every account record from the Account source file (AWS.M2.CARDDEMO.ACCTDATA.PS) and copy each of those records into the keyed Account master data store (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS).

REQ-F-002: [Ubiquitous] The system shall perform the account master load against the already existing Account source file and Account master data store, and shall neither create nor delete either of them.

REQ-F-003: [Ubiquitous] The system shall treat the copy of every account record from the account flat file into the keyed account master data store as the load's only output operation, so that on completion the account master data store holds the account records supplied by the account flat file.

REQ-F-004: [Ubiquitous] The system shall write the account master load's processing report to the job's printed output.


### Non-Functional Requirements

REQ-N-001: [Ubiquitous] The system shall access both the Account source file and the Account master data store in shared mode during the account master load, without requiring exclusive access to either.


### Open Questions

OQ-001: The rule does not state what happens when a record from the Account source file has a key that already exists in the Account master data store (replace, skip, or reject). Which behavior is required? — Owner: account data owner

OQ-002: The rule does not describe failure, restart, or partial-load behavior if the copy is interrupted. Must the load be all-or-nothing or restartable? — Owner: batch operations team

OQ-003: Because both data stores are used in shared mode, other processes may read or update the Account master data store while the load runs. Is concurrent access during the load intended or acceptable? — Owner: batch operations team


---


## 2. Card Master Data Loading and Indexing
As a system operations team, I want every card record copied from the card source file into the card master data store and an alternate index built over the loaded records, so that the card master is populated and the card records can be reached through a secondary keyed access path.

**Category:** setup
**Purpose:** Loads the card master data store from the card source file, then builds the card alternate index over the loaded card master.
**Migration relevance:** Defines the initial state of the card master data store and its secondary keyed access path to card records.

### Requirements

REQ-F-005: [Ubiquitous] The system shall copy all card records from the card source file (AWS.M2.CARDDEMO.CARDDATA.PS) into the keyed card master data store (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS), so that afterwards the card master data store holds the card records from the card source file.

REQ-F-006: [Event-driven] When the card master data store has been loaded from the card source file, the system shall build the card alternate index file (AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX) from the records of the card master data store, giving a secondary keyed access path to the card records.


### Non-Functional Requirements

REQ-N-002: [Ubiquitous] The system shall access the card source file and the card master data store in shared use during the card master load, with both data sets already in place before the load begins.


### Open Questions

OQ-004: No condition is stated that gates building the card alternate index file on the outcome of the card master load. Should the index build be skipped or the job stopped if the load fails or completes only partially? — Owner: batch operations team

OQ-005: The card master data store is already in place before the load. Should the load replace any card records already held in it, merge with them, or reject duplicate keys? — Owner: data migration team


---


## 3. Customer Master File Population
As a batch operations team, I want every customer record copied from the customer flat file into the keyed customer master so that the customer master is populated with the flat-file customer data.

**Category:** setup
**Data flow:** Reads the customer data file and writes each customer record into the customer master data store.

### Requirements

REQ-F-007: [Event-driven] When the customer master load executes, the system shall copy every customer record from the customer data file (AWS.M2.CARDDEMO.CUSTDATA.PS) into the keyed customer master data store (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS).

REQ-F-008: [Ubiquitous] The customer master load shall use the customer data file and the customer master data store as existing data stores, and shall neither create nor delete either of them.

REQ-F-009: [Event-driven] When the customer master load copies the customer records, the system shall write a processing report of the copy to the job output.


### Non-Functional Requirements

REQ-N-003: [Ubiquitous] The customer master load shall access both the customer data file and the customer master data store in shared mode.


### Open Questions

OQ-006: The load behavior when a customer record from the customer data file has the same key as a record already in the customer master data store (replace, reject, or fail) is not stated. Should the modernized load replace, reject, or fail on such records? — Owner: data migration team

OQ-007: The load writes to the customer master data store while holding it in shared mode, so other processes may access it during the load. Should the modernized load require exclusive access to the customer master data store while it runs? — Owner: batch operations team

OQ-008: The load's restart and recovery behavior after an interruption is not stated, including whether a partially loaded customer master data store must be cleared before a rerun. Should a rerun clear the customer master data store first, or resume from the point of interruption? — Owner: batch operations team


---


## 4. External Data File Transfer
### Outbound Test File Delivery to Remote File Server

As a batch operations team, I want the FTP test file delivered to an external file server so that a text copy of it is available on the remote server under a known name and folder.

**Category:** interface
**Data flow:** Reads the FTP test file (AWS.M2.CARDEMO.FTP.TEST) and writes a text copy of it to the remote file server as `welcome.txt` in `/ftpfolder`.
**Modern equivalent:** The delivery outcome must be preserved: target server, target folder, target file name, and text-mode conversion. The transfer mechanism is implementation-specific.

### Requirements

REQ-F-010: [Event-driven] When the outbound file delivery job executes, the system shall open a file transfer session to server `172.31.21.124` and sign on as user `carddemousr` with password `ftpdemo1`, without applying the timeout parameter (`10.81.148.4 (EXIT TIMEOUT 20`), which is present only as a disabled line.

REQ-F-011: [Event-driven] When the file transfer session to server `172.31.21.124` is established and signed on as user `carddemousr`, the system shall switch the session to text transfer mode (`ASCII`) before sending the mainframe test dataset (`AWS.M2.CARDEMO.FTP.TEST`) as `welcome.txt`.

REQ-F-012: [Event-driven] When the session is in text transfer mode, the system shall request the remote working directory (`pwd`) and a listing of its contents (`dir`).

REQ-F-013: [Event-driven] When the remote directory listing is complete, the system shall change the remote working folder to `/ftpfolder`.

REQ-F-014: [Event-driven] When the remote working folder is `/ftpfolder`, the system shall send the FTP test file to the remote server as `welcome.txt`, leaving a text copy of the FTP test file in `/ftpfolder` on the remote server.

REQ-F-015: [Event-driven] When the FTP test file has been sent, the system shall end the file transfer session (`QUIT`).


### Open Questions

OQ-009: The server address `172.31.21.124`, user `carddemousr`, and password `ftpdemo1` are fixed values in the legacy job. Should the modernized system keep these values, or source the target server and credentials from a secured configuration or secrets store? — Owner: security team

OQ-010: The legacy job comments describe it as a job to receive a file, but the job sends the FTP test file to the remote server. The comments also say that changing the send command to a get command would receive a file. Is the intended business direction outbound delivery, inbound receipt, or both? — Owner: integration team

OQ-011: A timeout parameter (`'10.81.148.4 (EXIT TIMEOUT 20'`) appears only as a commented-out line, so the legacy job does not use it. Should the modernized transfer apply a connection timeout? If so, what value, and should the alternate address `10.81.148.4` play any role? — Owner: integration team

OQ-012: The rule does not describe any behavior when sign-on, the folder change, or the file send fails. What failure handling and notification does the modernized delivery require? — Owner: batch operations team

OQ-013: The remote working directory query and the directory listing produce no stated business outcome. Are these steps required in the modernized system, for example as diagnostic or audit output, or can they be omitted? — Owner: integration team


---


## 5. FTP Test Data Backup
As a batch operations team, I want the FTP test data copied into its backup data set so that a backup copy of the FTP test data is retained.

**Category:** setup

### Requirements

REQ-F-016: [Ubiquitous] The system shall copy the records of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) into the existing FTP test backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP), producing a backup that holds the copied records of the FTP test file.

REQ-F-017: [Ubiquitous] The system shall require that both the FTP test file and the FTP test backup file already exist, and shall neither create, replace nor delete either data set.


### Non-Functional Requirements

REQ-N-004: [Ubiquitous] The system shall access both the FTP test file and the FTP test backup file in shared mode, so that other jobs may use them at the same time as the backup runs.


### Open Questions

OQ-014: The job is documented as an internal-reader job intended to trigger another job, but no step submits one. Should the modernized backup trigger a follow-on job, and if so, which one? — Owner: batch operations team

OQ-015: The backup copies records into an existing backup data set. Should the copy replace the backup's prior contents or append to them? — Owner: batch operations team

OQ-016: Both data sets are opened in shared mode while the copy runs. Is it acceptable for another job to update the FTP test file or the FTP test backup file during the copy, given that this could produce an inconsistent backup? — Owner: batch operations team


---


## 6. Batch Job Stream Preparation
As a batch operations team, I want the stored follow-on job definition submitted automatically as a new job so that the next job in the stream runs without manual submission.

**Category:** setup
**Data flow:** Reads the stored job definition from the internal reader job file (AWS.M2.CARDDEMO.JCL(INTRDRJ2)) and submits it to batch scheduling as a new job.

### Requirements

REQ-F-018: [Event-driven] When the job stream preparation job executes, the system shall copy the stored job definition from the internal reader job file and submit it to batch scheduling as a new job, with no condition governing whether the submission occurs.

REQ-F-019: [Ubiquitous] The system shall submit the job definition exactly as stored in the internal reader job file, applying no selection, editing or transformation to its content.

REQ-F-020: [Ubiquitous] The system shall write the processing messages produced by the copy-and-submit operation to the job's printed output.


### Non-Functional Requirements

REQ-N-005: [Ubiquitous] The system shall read the internal reader job file in shared mode so that other jobs can read the same job library concurrently while the submission is in progress.


### Open Questions

OQ-017: The legacy submission specifies output class A for the submitted job. What scheduling or output-handling meaning does class A carry, and must the modernized scheduler preserve an equivalent classification for the follow-on job? — Owner: batch operations team

OQ-018: The submitted follow-on job is identified only by the stored definition name INTRDRJ2, and the business purpose of that follow-on job is not stated. What business outcome does the follow-on job deliver, and should the modernized system express this chaining as a scheduler dependency rather than a submitted job definition? — Owner: batch operations team


---


## 7. FTP Test Backup Replication
As a batch operations team, I want the FTP test backup records copied into the existing FTP backup reader file so that the target holds a copy of the FTP test backup records.

**Category:** setup
**Data flow:** Reads the FTP test backup file and writes its records into the FTP backup reader file.

### Requirements

REQ-F-021: [Ubiquitous] The system shall copy the records of the FTP test backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the FTP backup reader file (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR).

REQ-F-022: [Ubiquitous] The system shall use the FTP test backup file and the FTP backup reader file as existing data stores and shall not create or delete either of them.


### Non-Functional Requirements

REQ-N-006: [Ubiquitous] The system shall open both the FTP test backup file and the FTP backup reader file with shared access, so that other jobs may read them while the copy runs.


### Open Questions

OQ-019: The job's header comment says it creates a physical file for the IMS DEMODB database and its index DEMODX, but the job only copies the FTP test backup file into the FTP backup reader file. Which describes the intended purpose, and should the modernized system keep only the copy behavior? — Owner: batch operations team

OQ-020: Shared access lets other jobs use both data stores during the copy. Is this acceptable for the target, or must readers of the FTP backup reader file be prevented from seeing a partially copied state? — Owner: batch operations team


---


## 8. Online Transaction Security Administration
As a security administrator, I want the card transaction-group profile updated to include the transaction 'CT02', and the developer user connected to the application group, so that the transaction and the user receive the intended access permissions.

**Category:** setup
**Purpose:** Applies security administration commands that change transaction-group profile membership and user group membership.

### Requirements

REQ-F-023: [Event-driven] When the security administration job executes, the system shall unconditionally add the transaction 'CT02' as a member of the card transaction-group profile 'CARD' in the grouped online-transaction resource class 'GCICSTRN', so that 'CT02' is governed by the same access permissions as the other card transactions.

REQ-F-024: [Event-driven] When the security administration job applies the profile membership change, the system shall print the command responses to the job output.

REQ-F-025: [Ubiquitous] The system shall connect the user 'AWSCODR' to the group 'M2APPDEV', so that the user gains the group's access rights.


### Open Questions

OQ-021: The instruction that connects user 'AWSCODR' to group 'M2APPDEV' sits after the job's end-of-job marker and is not attached to any execution step, so it is not established that the legacy job ever processes it. Should the modernized process perform this group connection, and if so, as part of the same administration run or separately? — Owner: security team


---


## 9. Card Cross-Reference Store Loading and Indexing
As a system setup operator, I want card cross-reference records loaded from their flat-file source into the keyed card cross-reference store and an alternate index built over that store, so that the store is populated and has a current secondary keyed access path, ready for keyed lookups by either key.

**Category:** setup
**Purpose:** Populates the card xref data store from the card xref source file, then builds the card xref AIX file over the loaded store.
**Migration relevance:** Defines the initial data state of the card cross-reference records and their secondary access path.

### Requirements

REQ-F-026: [Ubiquitous] The system shall copy every card cross-reference record from the card xref source file (AWS.M2.CARDDEMO.CARDXREF.PS) into the existing card xref data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS).

REQ-F-027: [Ubiquitous] The system shall access both the card xref source file and the card xref data store as existing, shared data stores during the load, and shall neither create nor delete either of them.

REQ-F-028: [Event-driven] When the card cross-reference records have been loaded into the card xref data store, the system shall build the card xref AIX file (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) from the records of the card xref data store, providing a secondary keyed access path to the cross-reference records that reflects the data just loaded.


### Open Questions

OQ-022: No rule states whether the load replaces or adds to records already present in the existing card xref data store, nor how records with keys already present are handled. Which behavior is required? — Owner: data migration team

OQ-023: No rule describes the outcome when the load fails or is interrupted, including whether the alternate index build is still performed and whether the job can be safely rerun. What restart and recovery behavior is required? — Owner: batch operations team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
