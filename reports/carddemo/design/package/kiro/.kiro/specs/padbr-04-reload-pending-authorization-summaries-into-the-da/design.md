# Design: Reload pending authorization summaries into the database (PADBR-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Operations staff run this scheduled job to restore the pending authorization database after maintenance or migration, loading every account summary from the summary extract first and then the details from the detail extract. Summaries already in the database are reported and not duplicated. It must never carry on after a failed summary insert or an input file that cannot be opened: those end the job with return code 16.

Runs as scheduled job.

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