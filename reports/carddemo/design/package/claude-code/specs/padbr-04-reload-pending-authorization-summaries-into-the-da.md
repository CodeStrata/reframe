# Reload pending authorization summaries into the database (PADBR-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Pending Authorization Database Backup and Restore · runs as scheduled job · risk medium

## Introduction

Operations staff run this scheduled job to restore the pending authorization database after maintenance or migration, loading every account summary from the summary extract first and then the details from the detail extract. Summaries already in the database are reported and not duplicated. It must never carry on after a failed summary insert or an input file that cannot be opened: those end the job with return code 16.

**User story:** As an operations team member, I want pending authorization summaries reloaded from the root extract into the IMS database, so that the authorization database is restored after maintenance or migration.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **PADBR-C04-N-01**: The system shall restore the pending authorization database from the summary and detail extracts, loading every summary before any detail and reading both extracts to their end. (restates PADBR-REQ-F-025, PADBR-REQ-F-026)
- **PADBR-C04-N-02**: The system shall confirm each summary restored with 'ROOT INSERT SUCCESS'. (restates PADBR-REQ-F-027)
- **PADBR-C04-N-03**: The system shall not duplicate a summary that is already in the database; it shall report 'ROOT SEGMENT ALREADY IN DB' and carry on with the next record. (restates PADBR-REQ-F-028)
- **PADBR-C04-N-04**: The system shall stop the restore with return code 16 and report 'IMS LOAD ABENDING ...' when a summary cannot be inserted for any reason other than already being present, or when an input extract cannot be opened. (restates PADBR-REQ-F-029, PADBR-REQ-F-031)
- **PADBR-C04-N-05**: The system shall report an unreadable input record ('ERROR READING ROOT SEG INFILE' or 'ERROR READING CHILD SEG INFILE'), leave it out and carry on with the restore. (restates PADBR-REQ-F-030)
- **PADBR-C04-N-06**: The system shall report a failure to close an input extract ('ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:') without failing the restore. (restates PADBR-REQ-F-032)

## Requirements

### Requirement 1: PADBR-REQ-F-025 (design note)

**Business need (PADBR-C04-N-01):** The system shall restore the pending authorization database from the summary and detail extracts, loading every summary before any detail and reading both extracts to their end.

**As built today:** When the pending-authorization database load job runs, the system shall run the load program (PAUDBLOD) as an IMS batch message processing program (BMP) under program specification block PSBPAUTB, reading the root extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and child extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) with shared access.

#### Acceptance criteria

1. When the pending-authorization database load job runs, the system shall run the load program (PAUDBLOD) as an IMS batch message processing program (BMP) under program specification block PSBPAUTB, reading the root extract (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and child extract (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) with shared access. (rules PADBR-BR-025)
2. GIVEN AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO: 50 authorization summary records; AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO: 200 authorization detail records WHEN the pending authorization database load processes these inputs THEN PAUDBLOD runs as BMP with PSBPAUTB and reads both extracts to load the pending authorization database. (PADBR-C04-AC-01; PADBR-BR-025)

### Requirement 2: PADBR-REQ-F-026 (design note)

**Business need (PADBR-C04-N-01):** The system shall restore the pending authorization database from the summary and detail extracts, loading every summary before any detail and reading both extracts to their end.

**As built today:** The system shall open the summary and detail input files, insert every summary record until the summary file ends (status '10'), then insert every detail record until the detail file ends, then close both files.

#### Acceptance criteria

1. The system shall open the summary and detail input files, insert every summary record until the summary file ends (status '10'), then insert every detail record until the detail file ends, then close both files. (rules PADBR-BR-026)
2. GIVEN summary input: accounts 100 and 200; detail input: 3 details for account 100 WHEN the pending authorization reload job processes these inputs THEN Both summaries are inserted first, then the 3 details, then the files are closed. (PADBR-C04-AC-02; PADBR-BR-026)

### Requirement 3: PADBR-REQ-F-027 (business rule)

**Business need (PADBR-C04-N-02):** The system shall confirm each summary restored with 'ROOT INSERT SUCCESS'.

**As built today:** When a summary record is inserted with a blank status, the system shall display 'ROOT INSERT SUCCESS'.

#### Acceptance criteria

1. When a summary record is inserted with a blank status, the system shall display 'ROOT INSERT SUCCESS'. (rules PADBR-BR-027)
2. GIVEN summary account: 200; account 200 already in database: no WHEN the pending authorization reload job processes these inputs THEN The summary is inserted and 'ROOT INSERT SUCCESS' is displayed. (PADBR-C04-AC-03; PADBR-BR-027)

### Requirement 4: PADBR-REQ-F-028 (business rule)

**Business need (PADBR-C04-N-03):** The system shall not duplicate a summary that is already in the database; it shall report 'ROOT SEGMENT ALREADY IN DB' and carry on with the next record.

**As built today:** When a summary insert returns 'II' because the account's summary is already in the database, the system shall display 'ROOT SEGMENT ALREADY IN DB' and continue with the next record.

#### Acceptance criteria

1. When a summary insert returns 'II' because the account's summary is already in the database, the system shall display 'ROOT SEGMENT ALREADY IN DB' and continue with the next record. (rules PADBR-BR-028)
2. GIVEN summary account: 100; account 100 already in database: yes WHEN the pending authorization reload job processes these inputs THEN 'ROOT SEGMENT ALREADY IN DB' is displayed and loading continues. (PADBR-C04-AC-04; PADBR-BR-028)

### Requirement 5: PADBR-REQ-F-029 (error handling)

**Business need (PADBR-C04-N-04):** The system shall stop the restore with return code 16 and report 'IMS LOAD ABENDING ...' when a summary cannot be inserted for any reason other than already being present, or when an input extract cannot be opened.

**As built today:** If a summary insert returns any status other than blank or 'II', then the system shall display 'ROOT INSERT FAILED :' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16.

#### Acceptance criteria

1. If a summary insert returns any status other than blank or 'II', then the system shall display 'ROOT INSERT FAILED :' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16. (rules PADBR-BR-029)
2. GIVEN The reload is inserting summary records from the summary extract WHEN Inserting a summary returns a status other than blank or 'II' (for example 'AI') THEN 'ROOT INSERT FAILED :' is displayed with the status, 'IMS LOAD ABENDING ...' is displayed and the job ends with return code 16 (PADBR-C04-AC-06; PADBR-BR-029)

### Requirement 6: PADBR-REQ-F-030 (error handling)

**Business need (PADBR-C04-N-05):** The system shall report an unreadable input record ('ERROR READING ROOT SEG INFILE' or 'ERROR READING CHILD SEG INFILE'), leave it out and carry on with the restore.

**As built today:** If reading a summary or detail input record returns a status other than '00', blank or '10', then the system shall display 'ERROR READING ROOT SEG INFILE' (summary) or 'ERROR READING CHILD SEG INFILE' (detail), not load the record, and read again without stopping the job.

#### Acceptance criteria

1. If reading a summary or detail input record returns a status other than '00', blank or '10', then the system shall display 'ERROR READING ROOT SEG INFILE' (summary) or 'ERROR READING CHILD SEG INFILE' (detail), not load the record, and read again without stopping the job. (rules PADBR-BR-030)
2. GIVEN summary input read status: '30' WHEN the pending authorization reload job processes these inputs THEN 'ERROR READING ROOT SEG INFILE' is displayed and the job tries the next read; it does not abend. (PADBR-C04-AC-05; PADBR-BR-030)

### Requirement 7: PADBR-REQ-F-031 (error handling)

**Business need (PADBR-C04-N-04):** The system shall stop the restore with return code 16 and report 'IMS LOAD ABENDING ...' when a summary cannot be inserted for any reason other than already being present, or when an input extract cannot be opened.

**As built today:** If opening the summary or detail input file returns a status other than '00' or blank, then the system shall display 'ERROR IN OPENING INFILE1:' or 'ERROR IN OPENING INFILE2:' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16.

#### Acceptance criteria

1. If opening the summary or detail input file returns a status other than '00' or blank, then the system shall display 'ERROR IN OPENING INFILE1:' or 'ERROR IN OPENING INFILE2:' with the status, display 'IMS LOAD ABENDING ...' and end with return code 16. (rules PADBR-BR-031)
2. GIVEN The reload is starting WHEN Opening the summary input file returns status '35' (or opening the detail input file returns a status other than '00' or blank) THEN 'ERROR IN OPENING INFILE1:' (or 'ERROR IN OPENING INFILE2:' for the detail file) is displayed with the status, 'IMS LOAD ABENDING ...' is displayed and the job ends with return code 16 (PADBR-C04-AC-07; PADBR-BR-031)

### Requirement 8: PADBR-REQ-F-032 (error handling)

**Business need (PADBR-C04-N-06):** The system shall report a failure to close an input extract ('ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:') without failing the restore.

**As built today:** If closing an input file returns a status other than '00' or blank, then the system shall only display 'ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:' with the status and end normally.

#### Acceptance criteria

1. If closing an input file returns a status other than '00' or blank, then the system shall only display 'ERROR IN CLOSING 1ST FILE:' or 'ERROR IN CLOSING 2ND FILE:' with the status and end normally. (rules PADBR-BR-032)
2. GIVEN All summary and detail records have been loaded WHEN Closing the first input file returns a status other than '00' or blank (for example '42') THEN 'ERROR IN CLOSING 1ST FILE:' is displayed with the status (or 'ERROR IN CLOSING 2ND FILE:' for the second file) and the job ends normally, not with return code 16 (PADBR-C04-AC-08; PADBR-BR-032)

## Screens and components

No screens: it runs as scheduled job.

## Data models

- CIPAUDTY (working storage of PAUDBLOD): see data-contracts.md.
- CIPAUSMY (working storage of PAUDBLOD): see data-contracts.md.
- IMSFUNCS (working storage of PAUDBLOD): see data-contracts.md.
- PAUTBPCB (working storage of PAUDBLOD): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- PADBR-BR-025: AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO = 50 authorization summary records; AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO = 200 authorization detail records → PAUDBLOD runs as BMP with PSBPAUTB and reads both extracts to load the pending authorization database.
- PADBR-BR-026: summary input = accounts 100 and 200; detail input = 3 details for account 100 → Both summaries are inserted first, then the 3 details, then the files are closed.
- PADBR-BR-027: summary account = 200; account 200 already in database = no → The summary is inserted and 'ROOT INSERT SUCCESS' is displayed.
- PADBR-BR-028: summary account = 100; account 100 already in database = yes → 'ROOT SEGMENT ALREADY IN DB' is displayed and loading continues.
- PADBR-BR-030: summary input read status = '30' → 'ERROR READING ROOT SEG INFILE' is displayed and the job tries the next read; it does not abend.

## Decision tables

#### Reload: summary insert status (PAUDBLOD)

| Summary insert status | Reload action | Rule |
|---|---|---|
| blank | Display 'ROOT INSERT SUCCESS' | PADBR-BR-027 |
| 'II' | Display 'ROOT SEGMENT ALREADY IN DB' and continue with next record | PADBR-BR-028 |
| other than blank or 'II' | Display 'ROOT INSERT FAILED :' and 'IMS LOAD ABENDING ...', return code 16 | PADBR-BR-029 |

#### Reload: input file read status (PAUDBLOD)

| Input file | Read status | Reload action | Rule |
|---|---|---|---|
| summary | '00' or blank | Insert the summary record | PADBR-BR-026 |
| summary | '10' | Stop loading summaries; go on to load details | PADBR-BR-026 |
| detail | '10' | Stop loading details; close the files |  |
| summary or detail | other than '00', blank or '10' | Display read error, do not load the record, read again without stopping | PADBR-BR-030 |


## Design notes

- PADBR-BR-025: A scheduled restore job with write access to the pending authorization store that reads the summary extract and the detail extract as shared, read-only inputs.
- PADBR-BR-026: Load in two ordered passes: insert every summary from the summary extract to its end, then every detail from the detail extract to its end, so each detail's parent summary exists before the detail is attached; close both inputs afterwards.

## Open questions

- SME-260: During the pending-authorization reload, some detail records cannot be attached: either their parent summary is not found, or their parent account number is not numeric. Today they are skipped without any notice. Should the reload stop with an error, log or report each rejected record, count them, or keep skipping them silently? (Batch operations lead / authorization business owner) On PADBR-BR-025, PADBR-BR-026, PADBR-BR-029.
- SME-261: When the pending-authorization reload fails, what completion code must it return so that downstream scheduling reacts correctly? (Batch operations team) On PADBR-BR-025, PADBR-BR-026, PADBR-BR-029.
- SME-262: When a pending-authorization summary or detail already exists during a reload, should the reload overwrite it with the extract's content or leave the existing record unchanged, as it does today? (Authorization business owner) On PADBR-BR-025, PADBR-BR-026, PADBR-BR-029.
- DEF-184: Is this intended? A read error neither stops the job nor sets the end flag, so a persistent read error (e.g. status '30') can repeat the read and message endlessly, and an unreadable record is dropped while the job can still end with return code 0. (Subject-matter expert) On PADBR-BR-032.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
