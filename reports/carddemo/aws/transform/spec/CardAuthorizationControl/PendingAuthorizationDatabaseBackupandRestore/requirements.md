# Pending Authorization Database Backup and Restore — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Pending Authorization Data Unload
As a batch operations team, I want the pending authorization database unloaded into a sequential unload file so that a portable copy of the authorization data exists for reload or migration.

**Restart/Recovery:** The job produces a new authorization database unload file on each run. If the run fails, the job deletes the unload file, so no partial copy survives. A rerun recreates the output from the start.

### Requirements

REQ-F-001: [Event-driven] When the pending authorization data unload job executes, the system shall run the unload in unload mode for database description DBPAUTP0. The unload reads the pending authorization database and its index.

REQ-F-002: [Event-driven] When the pending authorization data unload job executes, the system shall write the data it reads from the pending authorization database to a new authorization database unload file (AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0).

REQ-F-003: [Event-driven] When the unload completes successfully, the system shall retain the authorization database unload file as a persistent output that later processing can use.


### Non-Functional Requirements

REQ-N-001: [State-driven] While the unload is reading the pending authorization database and its index, the system shall hold them under shared access so that other users can keep using them.

REQ-N-002: [Unwanted] If the unload fails, then the system shall delete the authorization database unload file so that no partial unload survives.


### Open Questions

OQ-001: The legacy authorization database unload file allows records of up to 27990 bytes. Is this maximum a business constraint that the modernized unload output must keep, or is it a storage artifact? — Owner: data migration team

OQ-002: Shared access lets other users keep using the pending authorization database during the unload. Does the business require the unload to be a point-in-time consistent copy, or is a copy taken while updates continue acceptable? — Owner: authorization application owner


---


## 2. Pending Authorization Data Unload
As a batch operations team, I want the pending authorization database unloaded into sequential summary and detail files so that pending authorization data can be backed up and later restored.

**Category:** setup / interface (backup and restore support)
**Data flow:** Reads the authorization summary data store (DBPAUTP0/PAUTSUM0) and the authorization detail data store (DBPAUTP0/PAUTDTL1) within the pending authorization database. Writes summaries to the authorization root GSAM file (AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM) and details to the authorization child GSAM file (AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM).

| Run attribute | Value |
|---|---|
| Program | DBUNLDGS |
| Region type | DLI (batch database) |
| Program specification | DLIGSAMP |
| Full parameter string | 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N' |

### Requirements

REQ-F-004: [Ubiquitous] The system shall run the pending authorization unload as a single batch database step, invoked with the run parameter string 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N', that reads the pending authorization database and its index and writes to the existing authorization root GSAM file and the existing authorization child GSAM file.

REQ-F-005: [Event-driven] When a pending authorization summary is returned successfully (database status is spaces) and its account identifier is numeric, the system shall write the summary to the summary output file.

REQ-F-006: [Event-driven] When a summary with a numeric account identifier has been written to the summary output file, the system shall reset the end-of-details indicator and unload all authorization details under that summary until the end-of-details indicator is 'Y'.

REQ-F-007: [Unwanted] If a successfully returned pending authorization summary has an account identifier that is not numeric, then the system shall unload neither the summary nor any of its authorization details.

REQ-F-008: [Ubiquitous] The system shall obtain each authorization detail of the current summary by requesting the next detail record within that summary (get-next-within-parent, function code 'GNP ') from the authorization detail data store, using an unqualified search for detail segment 'PAUTDTL1'.

REQ-F-009: [Complex] While authorization details of the current summary are being unloaded, when the next detail under the summary is returned successfully (database status is spaces), the system shall write that detail to the detail output file.


### Non-Functional Requirements

REQ-N-003: [Ubiquitous] The system shall access the pending authorization database and its index in shared mode so that other users can use them concurrently during the unload.

REQ-N-004: [Ubiquitous] The system shall hold the authorization root GSAM file and the authorization child GSAM file for exclusive use for the duration of the unload.

REQ-N-005: [Ubiquitous] The system shall retain the authorization root GSAM file and the authorization child GSAM file whether the unload succeeds or fails.


### Open Questions

OQ-003: The unload logic refers to a "summary output file" and a "detail output file," while the run definition names a root-record file and a child-record file; confirm that the summary output file is the authorization root GSAM file and the detail output file is the authorization child GSAM file. — Owner: batch operations team

OQ-004: No rule states how the unload behaves when a summary or detail read returns a status other than success or end of data, or when a write to an output file fails (including any abnormal termination and return code); confirm the required error handling. — Owner: application architecture team

OQ-005: Summaries with a non-numeric account identifier are silently excluded together with their details; confirm whether excluded records must be counted, reported, or otherwise retained for the backup to be considered complete. — Owner: business owner, pending authorizations


---


## 3. Pending Authorization Database Reload
As a batch operations team, I want the pending authorization database reloaded from its root and child extract files so that every pending authorization summary is restored with its pending authorization details attached beneath it.

| Element | Legacy reference |
|---|---|
| Trigger | LOADPADB.JCL |
| Processing program | PAUDBLOD (BMP, PSB PSBPAUTB) |

**Restart/Recovery:** The run inserts records directly into the pending authorization database. An "already exists" insert status is tolerated, so a rerun proceeds past records that a prior run already loaded. Any other insert failure ends the run abnormally. No rollback of partial loads is described.

### Requirements

REQ-F-010: [Ubiquitous] The system shall run the pending authorization database load as a batch message processing program with program specification block PSBPAUTB (region parameter 'BMP,PAUDBLOD,PSBPAUTB'), reading two existing input files in shared mode, the pending-authorization root records extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and the pending-authorization child records extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO), and shall only read both input files and leave them unchanged.

REQ-F-011: [Ubiquitous] The system shall initialize the run, then load each pending authorization summary until the authorization root segment file is exhausted, and only then load each pending authorization detail until the authorization child segment file is exhausted, so that every summary is loaded before any detail is attached.

REQ-F-012: [Event-driven] When a pending authorization summary has been read from the authorization root segment file, the system shall insert it using the insert function ('ISRT') as a root summary record into the authorization summary data store (DBPAUTP0/PAUTSUM0), where the account identifier is unique for summaries.

REQ-F-013: [Unwanted] If the summary insert returns a status that is neither blank (success) nor 'II' (segment already exists), then the system shall terminate the run abnormally.

REQ-F-014: [Complex] While detail loading is active, when the next record is successfully read from the authorization child segment file and the account identifier of its parent summary is numeric, the system shall stage that account identifier as the parent lookup key and stage the record's detail data as the pending authorization detail for attachment.

REQ-F-015: [Unwanted] If the account identifier of the parent summary on a detail record is not numeric, then the system shall skip the record and insert nothing for it.

REQ-F-016: [Event-driven] When end of data is reached on the authorization child segment file, the system shall mark the detail input as exhausted and end detail loading.

REQ-F-017: [Event-driven] When a valid detail is staged for attachment, the system shall clear the database status and retrieve the parent summary from the authorization summary data store with the get-unique function ('GU ') where the account identifier equals the staged key.

REQ-F-018: [Event-driven] When a valid detail is staged for attachment, the system shall qualify the parent summary lookup as the summary segment 'PAUTSUM0'.

REQ-F-019: [Event-driven] When a valid detail is staged for attachment, the system shall qualify the parent summary lookup on the account identifier field 'ACCNTID '.

REQ-F-020: [Event-driven] When a valid detail is staged for attachment, the system shall qualify the parent summary lookup with the equal comparison 'EQ' between the account identifier and the staged key.

REQ-F-021: [Event-driven] When the parent summary lookup succeeds (blank status), the system shall insert the staged pending authorization detail using the insert function ('ISRT') as a child detail record under the located summary in the authorization detail data store (DBPAUTP0/PAUTDTL1), where the detail key is unique.

REQ-F-022: [Unwanted] If the detail insert returns a status that is neither blank nor 'II', then the system shall terminate the run abnormally.


### Non-Functional Requirements

REQ-N-006: [Unwanted] If a summary or detail insert returns status 'II' (segment already exists), then the system shall treat the insert as tolerated and continue processing, so that re-presenting already-loaded records does not end the run.


### Open Questions

OQ-006: No action is defined when the parent summary lookup for a staged detail does not succeed; the detail is not inserted, but it is unclear whether it should be reported, counted, or cause the run to fail. — Owner: authorization business owner

OQ-007: Detail records skipped because the parent account identifier is not numeric are not reported or counted; should the modernized reload log or report skipped records? — Owner: batch operations team

OQ-008: The abnormal termination outcome is not given a defined completion code in the load rules; confirm the completion code downstream scheduling expects when the reload fails. — Owner: batch operations team

OQ-009: Tolerating 'II' means a pre-existing summary or detail is left as is rather than replaced; confirm whether a reload should overwrite existing records with extract content or keep existing records. — Owner: authorization business owner


---


## 4. Pending Authorization Data Unload
As a batch operations team, I want the pending authorization database unloaded into separate summary (root) and detail (child) extract files so that a complete copy of pending authorization data is available for downstream backup and restore use.

**Restart/Recovery:** Both extract files are created new on each run. They are kept only when the extract step ends normally and are deleted if it fails, so a failed run leaves no partial extract and the job can be rerun from the start.

### Requirements

REQ-F-023: [Event-driven] When the pending authorization data unload job executes as a batch database job with the region parameter string 'DLI,PAUDBUNL,PAUTBUNL,,,,,,,,,,,N', the system shall read the pending authorization database and its index in shared mode and write the results to the root extract file and the child extract file.

REQ-F-024: [Event-driven] When the extract step ends normally, the system shall retain and register the newly created pending authorization root extract file so that it is ready for downstream use.

REQ-F-025: [Event-driven] When the extract step ends normally, the system shall retain and register the newly created authorization child segment file for downstream use.

REQ-F-026: [Event-driven] When the unload run starts, the system shall prepare the output files once before retrieving any pending authorization summary.

REQ-F-027: [State-driven] While the end-of-summaries indicator is not 'Y', the system shall repeatedly retrieve, using the get-next function ('GN '), and unload the next pending authorization summary from the authorization summary data store (DBPAUTP0/PAUTSUM0), and shall stop once the indicator is set to 'Y', meaning all summaries have been read.

REQ-F-028: [Event-driven] When a pending authorization summary is returned and its account identifier is numeric, the system shall write that summary to the summary unload file.


REQ-F-030: [Unwanted] If a returned pending authorization summary has a non-numeric account identifier, then the system shall not write the summary to the summary unload file and shall not read its detail records.


### Non-Functional Requirements

REQ-N-007: [Ubiquitous] The system shall read the pending authorization database and its index in shared mode so that other users can still read them while the unload runs.

REQ-N-008: [Unwanted] If the extract step fails, then the system shall delete both the authorization root segment file and the authorization child segment file so that no partial extract is left behind.


### Open Questions

OQ-010: It is not stated whether the summary unload file written for each numeric-account summary is the same output as the authorization root segment file, nor where the detail records read beneath each summary are written (the authorization child segment file is the likely target but is not confirmed). — Owner: authorization application team

OQ-011: The handling of returned summaries and details beyond what is stated (any transformation, filtering, or field mapping applied before writing) is defined inside the extract program and is not described; confirm the full record-handling logic. — Owner: authorization application team

OQ-012: The behavior when output-file preparation fails or an unexpected database status is returned (abnormal termination and resulting job completion code) is not stated as a business rule; confirm the required failure handling and completion signalling for the modernized job. — Owner: batch operations team


OQ-016: [Unverified — no traceable business rule; confirm] When a pending authorization summary with a numeric account identifier has been written, the system shall reset the end-of-details indicator and read all of that summary's detail records from the authorization detail data store (DBPAUTP0/PAUTDTL1) until the end-of-details indicator becomes 'Y'.

---


## 5. Pending Authorization Detail Unload
As a batch operations team, I want the pending authorization database unloaded into sequential root and child extract files so that the pending authorization summaries and their details are available for downstream backup and restore use.

**Restart/Recovery:** Both extract files are created new on each run. They are kept only when the extract ends normally and are deleted when it fails, so a failed run leaves no partial extract. The pending authorization database is only read, never updated.

### Requirements

REQ-F-031: [Event-driven] When the pending authorization detail unload job executes, the system shall run the pending authorization database extract as a batch database job with the region parameter string 'DLI,PAUDBUNL,PAUTBUNL,,,,,,,,,,,N' that reads the pending authorization database and its index and writes the results to the root and child extract files.

REQ-F-032: [Event-driven] When the pending authorization database extract runs, the system shall create the Authorization root segment file (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) as a new file.

REQ-F-033: [Event-driven] When the pending authorization database extract runs, the system shall create the Authorization child segment file (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) as a new file.

REQ-F-034: [State-driven] While the end-of-summaries indicator is not 'Y', the system shall request the next pending authorization summary from the Authorization summary data store (DBPAUTP0/PAUTSUM0) using a get-next read (function code 'GN ') on the summary segment.

REQ-F-035: [Event-driven] When a summary read returns the status 'GB' (end of database), the system shall set the end-of-summaries indicator to 'Y' and stop reading summaries.

REQ-F-036: [Event-driven] When a pending authorization summary is read successfully, the system shall clear the extract detail area and set the extract record key to the summary account identifier.

REQ-F-037: [Event-driven] When a pending authorization summary is read successfully and its account identifier is numeric, the system shall clear the end-of-details indicator and read all of the summary's details until the end-of-details indicator is 'Y'.

REQ-F-038: [Unwanted] If the account identifier of a successfully read pending authorization summary is not numeric, then the system shall read no details for that summary.

REQ-F-039: [State-driven] While the end-of-details indicator is not 'Y' for the current summary, the system shall request the next detail under the current summary from the Authorization detail data store (DBPAUTP0/PAUTDTL1) using a get-next-within-parent read (function code 'GNP ') on the detail segment, and clear the database status at the end of each pass.

REQ-F-040: [Event-driven] When a detail read returns the status 'GE' (no more details under the current summary), the system shall set the end-of-details indicator to 'Y'.

REQ-F-041: [Event-driven] When a pending authorization detail is read successfully, the system shall copy the full detail into the extract detail area and write one record to the authorization extract file containing the summary account identifier as its key and the detail data.


### Non-Functional Requirements

REQ-N-009: [Ubiquitous] The system shall read the pending authorization database and its index in shared mode so that other users can still read them while the extract runs.

REQ-N-010: [Event-driven] When the pending authorization database extract ends normally, the system shall retain the Authorization root segment file; if the extract fails, the system shall delete it so that no partial root extract is left behind.

REQ-N-011: [Event-driven] When the pending authorization database extract ends normally, the system shall retain the Authorization child segment file; if the extract fails, the system shall delete it so that no partial child extract survives.


### Open Questions

OQ-013: The detail-writing behaviour names an "authorization extract file" as the target of the per-detail records, while the job-level behaviour names root and child extract files; is the authorization extract file the same as the Authorization child segment file? — Owner: application architecture team

OQ-014: No behaviour describes what is written to the Authorization root segment file (for example, whether one record is written per summary). What content must the root extract contain? — Owner: application architecture team

OQ-015: Summaries with a non-numeric account identifier are skipped silently, with no details extracted. Should such summaries be reported or counted in the modernized system? — Owner: business operations


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
