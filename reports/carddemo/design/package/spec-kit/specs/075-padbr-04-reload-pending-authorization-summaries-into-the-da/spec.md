# Feature specification: Reload pending authorization summaries into the database

**Feature:** PADBR-C04 · Pending Authorization Database Backup and Restore · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (PADBR-C04)

As an operations team member, I want pending authorization summaries reloaded from the root extract into the IMS database, so that the authorization database is restored after maintenance or migration.

Operations staff run this scheduled job to restore the pending authorization database after maintenance or migration, loading every account summary from the summary extract first and then the details from the detail extract. Summaries already in the database are reported and not duplicated. It must never carry on after a failed summary insert or an input file that cannot be opened: those end the job with return code 16.

**Acceptance scenarios:**

1. **Given** AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO: 50 authorization summary records; AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO: 200 authorization detail records, **when** the pending authorization database load processes these inputs, **then** PAUDBLOD runs as BMP with PSBPAUTB and reads both extracts to load the pending authorization database. (PADBR-C04-AC-01)
2. **Given** summary input: accounts 100 and 200; detail input: 3 details for account 100, **when** the pending authorization reload job processes these inputs, **then** Both summaries are inserted first, then the 3 details, then the files are closed. (PADBR-C04-AC-02)
3. **Given** summary account: 200; account 200 already in database: no, **when** the pending authorization reload job processes these inputs, **then** The summary is inserted and 'ROOT INSERT SUCCESS' is displayed. (PADBR-C04-AC-03)
4. **Given** summary account: 100; account 100 already in database: yes, **when** the pending authorization reload job processes these inputs, **then** 'ROOT SEGMENT ALREADY IN DB' is displayed and loading continues. (PADBR-C04-AC-04)
5. **Given** summary input read status: '30', **when** the pending authorization reload job processes these inputs, **then** 'ERROR READING ROOT SEG INFILE' is displayed and the job tries the next read; it does not abend. (PADBR-C04-AC-05)
6. **Given** The reload is inserting summary records from the summary extract, **when** Inserting a summary returns a status other than blank or 'II' (for example 'AI'), **then** 'ROOT INSERT FAILED :' is displayed with the status, 'IMS LOAD ABENDING ...' is displayed and the job ends with return code 16 (PADBR-C04-AC-06)
7. **Given** The reload is starting, **when** Opening the summary input file returns status '35' (or opening the detail input file returns a status other than '00' or blank), **then** 'ERROR IN OPENING INFILE1:' (or 'ERROR IN OPENING INFILE2:' for the detail file) is displayed with the status, 'IMS LOAD ABENDING ...' is displayed and the job ends with return code 16 (PADBR-C04-AC-07)
8. **Given** All summary and detail records have been loaded, **when** Closing the first input file returns a status other than '00' or blank (for example '42'), **then** 'ERROR IN CLOSING 1ST FILE:' is displayed with the status (or 'ERROR IN CLOSING 2ND FILE:' for the second file) and the job ends normally, not with return code 16 (PADBR-C04-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **PADBR-C04-N-01**: The system shall restore the pending authorization database from the summary and detail extracts, loading every summary before any detail and reading both extracts to their end. (restates PADBR-REQ-F-025, PADBR-REQ-F-026)
- **PADBR-C04-N-02**: The system shall confirm each summary restored with 'ROOT INSERT SUCCESS'. (restates PADBR-REQ-F-027)
- **PADBR-C04-N-03**: The system shall not duplicate a summary that is already in the database; it shall report 'ROOT SEGMENT ALREADY IN DB' and carry on with the next record. (restates PADBR-REQ-F-028)
- **PADBR-C04-N-04**: The system shall stop the restore with return code 16 and report 'IMS LOAD ABENDING ...' when a summary cannot be inserted for any reason other than already being present, or when an input extract cannot be opened. (restates PADBR-REQ-F-029, PADBR-REQ-F-031)
- **PADBR-C04-N-05**: The system shall report an unreadable input record ('ERROR READING ROOT SEG INFILE' or 'ERROR READING CHILD SEG INFILE'), leave it out and carry on with the restore. (restates PADBR-REQ-F-030)
- **PADBR-C04-N-06**: The system shall report a failure to close an input extract ('ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:') without failing the restore. (restates PADBR-REQ-F-032)

## Requirements

### Functional requirements

- **PADBR-REQ-F-025** (design note): The system shall restore the pending authorization database from the summary and detail extracts, loading every summary before any detail and reading both extracts to their end. *As built today:* When the pending-authorization database load job runs, the system shall run the load program (PAUDBLOD) as an IMS batch message processing program (BMP) under program specification block PSBPAUTB, reading the root extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and child extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) with shared access. Rules: PADBR-BR-025.
- **PADBR-REQ-F-026** (design note): The system shall restore the pending authorization database from the summary and detail extracts, loading every summary before any detail and reading both extracts to their end. *As built today:* The system shall open the summary and detail input files, insert every summary record until the summary file ends (status '10'), then insert every detail record until the detail file ends, then close both files. Rules: PADBR-BR-026.
- **PADBR-REQ-F-027** (business rule): The system shall confirm each summary restored with 'ROOT INSERT SUCCESS'. *As built today:* When a summary record is inserted with a blank status, the system shall display 'ROOT INSERT SUCCESS'. Rules: PADBR-BR-027.
- **PADBR-REQ-F-028** (business rule): The system shall not duplicate a summary that is already in the database; it shall report 'ROOT SEGMENT ALREADY IN DB' and carry on with the next record. *As built today:* When a summary insert returns 'II' because the account's summary is already in the database, the system shall display 'ROOT SEGMENT ALREADY IN DB' and continue with the next record. Rules: PADBR-BR-028.
- **PADBR-REQ-F-029** (error handling): The system shall stop the restore with return code 16 and report 'IMS LOAD ABENDING ...' when a summary cannot be inserted for any reason other than already being present, or when an input extract cannot be opened. *As built today:* If a summary insert returns any status other than blank or 'II', then the system shall display 'ROOT INSERT FAILED :' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16. Rules: PADBR-BR-029.
- **PADBR-REQ-F-030** (error handling): The system shall report an unreadable input record ('ERROR READING ROOT SEG INFILE' or 'ERROR READING CHILD SEG INFILE'), leave it out and carry on with the restore. *As built today:* If reading a summary or detail input record returns a status other than '00', blank or '10', then the system shall display 'ERROR READING ROOT SEG INFILE' (summary) or 'ERROR READING CHILD SEG INFILE' (detail), not load the record, and read again without stopping the job. Rules: PADBR-BR-030.
- **PADBR-REQ-F-031** (error handling): The system shall stop the restore with return code 16 and report 'IMS LOAD ABENDING ...' when a summary cannot be inserted for any reason other than already being present, or when an input extract cannot be opened. *As built today:* If opening the summary or detail input file returns a status other than '00' or blank, then the system shall display 'ERROR IN OPENING INFILE1:' or 'ERROR IN OPENING INFILE2:' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16. Rules: PADBR-BR-031.
- **PADBR-REQ-F-032** (error handling): The system shall report a failure to close an input extract ('ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:') without failing the restore. *As built today:* If closing an input file returns a status other than '00' or blank, then the system shall only display 'ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:' with the status and end normally. Rules: PADBR-BR-032.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| PADBR-BR-025 | Run pending authorization program on root and child extracts | design note | WHEN the pending-authorization database load job runs, THE pending authorization database load SHALL run the load program (PAUDBLOD) as an IMS batch message processing program (BMP) under program specification block PSBPAUTB, reading the root extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and child extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) with shared access. | medium | app/app-authorization-ims-db2-mq/jcl/LOADPADB.JCL:26-38, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:26-33, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:177-181 |
| PADBR-BR-026 | Sequence summary then detail loading | design note | THE pending authorization reload job SHALL open the summary and detail input files, insert every summary record until the summary file ends (status '10'), then insert every detail record until the detail file ends, then close both files. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| PADBR-BR-027 | Insert pending authorization summary | business rule | WHEN a summary record is inserted with a blank status, THE pending authorization reload job SHALL display 'ROOT INSERT SUCCESS'. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| PADBR-BR-028 | Insert pending authorization summary | business rule | WHEN a summary insert returns 'II' because the account's summary is already in the database, THE pending authorization reload job SHALL display 'ROOT SEGMENT ALREADY IN DB' and continue with the next record. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| PADBR-BR-029 | Insert pending authorization summary | error handling | WHEN a summary insert returns any status other than blank or 'II', THE pending authorization reload job SHALL display 'ROOT INSERT FAILED :' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:169-187, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:222-265, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:360-366 |
| PADBR-BR-030 | An unreadable input record in the reload is reported but does not stop the job | error handling | WHEN reading a summary or detail input record returns a status other than '00', blank or '10', THE pending authorization reload job SHALL display 'ERROR READING ROOT SEG INFILE' (summary) or 'ERROR READING CHILD SEG INFILE' (detail), not load the record, and read again without stopping the job. | medium | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:201-215, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:226-237, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:272-289, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:341-358 |
| PADBR-BR-031 | An unreadable input record in the reload is reported but does not stop the job | error handling | WHEN opening the summary or detail input file returns a status other than '00' or blank, THE pending authorization reload job SHALL display 'ERROR IN OPENING INFILE1:' or 'ERROR IN OPENING INFILE2:' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16. | medium | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:201-215, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:226-237, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:272-289, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:341-358 |
| PADBR-BR-032 | An unreadable input record in the reload is reported but does not stop the job | error handling | WHEN closing an input file returns a status other than '00' or blank, THE pending authorization reload job SHALL only display 'ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:' with the status and end normally. | medium | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:201-215, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:226-237, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:272-289, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:341-358 |

### Key entities

- CIPAUDTY (working storage)
- CIPAUSMY (working storage)
- IMSFUNCS (working storage)
- PAUTBPCB (working storage)

### Needs clarification

- SME-260: During the pending-authorization reload, some detail records cannot be attached: either their parent summary is not found, or their parent account number is not numeric. Today they are skipped without any notice. Should the reload stop with an error, log or report each rejected record, count them, or keep skipping them silently? (Batch operations lead / authorization business owner) On PADBR-BR-025, PADBR-BR-026, PADBR-BR-029.
- SME-261: When the pending-authorization reload fails, what completion code must it return so that downstream scheduling reacts correctly? (Batch operations team) On PADBR-BR-025, PADBR-BR-026, PADBR-BR-029.
- SME-262: When a pending-authorization summary or detail already exists during a reload, should the reload overwrite it with the extract's content or leave the existing record unchanged, as it does today? (Authorization business owner) On PADBR-BR-025, PADBR-BR-026, PADBR-BR-029.
- DEF-184: Is this intended? A read error neither stops the job nor sets the end flag, so a persistent read error (e.g. status '30') can repeat the read and message endlessly, and an unreadable record is dropped while the job can still end with return code 0. (Subject-matter expert) On PADBR-BR-032.

### Decision table gaps

None.
