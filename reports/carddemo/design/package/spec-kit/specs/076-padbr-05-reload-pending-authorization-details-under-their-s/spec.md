# Feature specification: Reload pending authorization details under their summaries

**Feature:** PADBR-C05 · Pending Authorization Database Backup and Restore · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (PADBR-C05)

As an operations team member, I want each pending authorization detail reattached under its account's summary during reload, so that the restored database holds every summary with its authorization details.

During a restore, this job puts each pending authorization detail back under its account's summary, so the restored database holds every summary with its authorization details. Details with a non-numeric account key or no matching summary are skipped quietly, and details already present are not duplicated. A detail insert that fails for any other reason must stop the job with return code 16.

**Acceptance scenarios:**

1. **Given** detail record account key: non-numeric (e.g. spaces), **when** the pending authorization reload job processes these inputs, **then** The record is not loaded; no message is displayed; the job reads the next detail record. (PADBR-C05-AC-01)
2. **Given** detail record account key: 100; summary for account 100 in database: exists, **when** the pending authorization reload job processes these inputs, **then** 'GU CALL TO ROOT SEG SUCCESS' is displayed and the detail is inserted under account 100's summary. (PADBR-C05-AC-02)
3. **Given** detail record account key: 999; summary for account 999 in database: does not exist (status 'GE'), **when** the pending authorization reload job processes these inputs, **then** The detail is silently dropped; the job continues and can still end with return code 0. (PADBR-C05-AC-03)
4. **Given** detail already loaded: no, **when** the pending authorization reload job processes these inputs, **then** 'CHILD SEGMENT INSERTED SUCCESS' is displayed. (PADBR-C05-AC-04)
5. **Given** detail already loaded: yes (status 'II'), **when** the pending authorization reload job processes these inputs, **then** 'CHILD SEGMENT ALREADY IN DB' is displayed and the job continues. (PADBR-C05-AC-05)
6. **Given** detail input file status: '10', **when** the pending authorization reload job processes these inputs, **then** Detail loading ends and the input files are closed. (PADBR-C05-AC-06)
7. **Given** A detail record with a numeric account key whose summary was found ('GU CALL TO ROOT SEG SUCCESS' displayed), **when** Inserting the detail under that summary returns a status other than blank or 'II' (for example 'AI'), **then** 'INSERT CALL FAIL FOR CHILD:' is displayed with the status and the key feedback area, 'IMS LOAD ABENDING ...' is displayed and the job ends with return code 16 (PADBR-C05-AC-07)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **PADBR-C05-N-01**: The system shall reattach each restored authorization detail under the pending authorization summary of its account, and skip without a message any detail whose account key is not numeric or whose account has no summary. (restates PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-035)
- **PADBR-C05-N-02**: The system shall confirm each detail restored with 'CHILD SEGMENT INSERTED SUCCESS' and, for a detail already in the database, report 'CHILD SEGMENT ALREADY IN DB' and carry on without a duplicate. (restates PADBR-REQ-F-036, PADBR-REQ-F-037)
- **PADBR-C05-N-03**: The system shall stop the restore with return code 16, reporting 'INSERT CALL FAIL FOR CHILD:' and 'IMS LOAD ABENDING ...', when a detail cannot be inserted for any reason other than already being present. (restates PADBR-REQ-F-038)
- **PADBR-C05-N-04**: The system shall load every detail in the detail extract to its end before finishing the restore. (restates PADBR-REQ-F-039)

## Requirements

### Functional requirements

- **PADBR-REQ-F-033** (business rule): The system shall reattach each restored authorization detail under the pending authorization summary of its account, and skip without a message any detail whose account key is not numeric or whose account has no summary. *As built today:* If a pending authorization detail record read from the detail input has an account key that is not numeric (ROOT-SEG-KEY), then the system shall skip that record without any message and read the next one. Rules: PADBR-BR-033.
- **PADBR-REQ-F-034** (business rule): The system shall reattach each restored authorization detail under the pending authorization summary of its account, and skip without a message any detail whose account key is not numeric or whose account has no summary. *As built today:* When a detail record has a numeric account key, the system shall look up the pending authorization summary with that account ID and, when it is found, display 'GU CALL TO ROOT SEG SUCCESS' and insert the detail under that summary. Rules: PADBR-BR-034.
- **PADBR-REQ-F-035** (error handling): The system shall reattach each restored authorization detail under the pending authorization summary of its account, and skip without a message any detail whose account key is not numeric or whose account has no summary. *As built today:* If the summary lookup for a detail's account returns any status other than blank (for example 'GE', not found), then the system shall skip that detail with no message, no count and no abend, and continue with the next detail record. Rules: PADBR-BR-035.
- **PADBR-REQ-F-036** (business rule): The system shall confirm each detail restored with 'CHILD SEGMENT INSERTED SUCCESS' and, for a detail already in the database, report 'CHILD SEGMENT ALREADY IN DB' and carry on without a duplicate. *As built today:* When the detail insert returns a blank status, the system shall display 'CHILD SEGMENT INSERTED SUCCESS'. Rules: PADBR-BR-036.
- **PADBR-REQ-F-037** (business rule): The system shall confirm each detail restored with 'CHILD SEGMENT INSERTED SUCCESS' and, for a detail already in the database, report 'CHILD SEGMENT ALREADY IN DB' and carry on without a duplicate. *As built today:* When the detail insert returns 'II', the system shall display 'CHILD SEGMENT ALREADY IN DB' and continue without inserting a duplicate. Rules: PADBR-BR-036.
- **PADBR-REQ-F-038** (error handling): The system shall stop the restore with return code 16, reporting 'INSERT CALL FAIL FOR CHILD:' and 'IMS LOAD ABENDING ...', when a detail cannot be inserted for any reason other than already being present. *As built today:* If the detail insert returns any status other than blank or 'II', then the system shall display 'INSERT CALL FAIL FOR CHILD:' with the status and the key feedback area, display 'IMS LOAD ABENDING ...' and end with return code 16. Rules: PADBR-BR-037.
- **PADBR-REQ-F-039** (design note): The system shall load every detail in the detail extract to its end before finishing the restore. *As built today:* When the detail input reports end of file (status '10'), the system shall stop loading details and go on to close the files. Rules: PADBR-BR-038.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| PADBR-BR-033 | Read and validate detail record | business rule | WHEN a pending authorization detail record read from the detail input has an account key that is not numeric (ROOT-SEG-KEY), THE pending authorization reload job SHALL skip that record without any message and read the next one. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-034 | Read and validate detail record | business rule | WHEN a detail record has a numeric account key, THE pending authorization reload job SHALL look up the pending authorization summary with that account ID and, when it is found, display 'GU CALL TO ROOT SEG SUCCESS' and insert the detail under that summary. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-035 | Locate parent summary before attaching detail | error handling | WHEN the summary lookup for a detail's account returns any status other than blank (for example 'GE', not found), THE pending authorization reload job SHALL skip that detail with no message, no count and no abend, and continue with the next detail record. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-036 | Insert pending authorization detail | business rule | WHEN the detail insert returns a blank status, THE pending authorization reload job SHALL display 'CHILD SEGMENT INSERTED SUCCESS'; WHEN it returns 'II', it SHALL display 'CHILD SEGMENT ALREADY IN DB' and continue without inserting a duplicate. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-037 | Locate parent summary before attaching detail | error handling | WHEN the detail insert returns any status other than blank or 'II', THE pending authorization reload job SHALL display 'INSERT CALL FAIL FOR CHILD:' with the status and the key feedback area, display 'IMS LOAD ABENDING ...' and end with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-038 | Read and validate detail record | design note | WHEN the detail input reports end of file (status '10'), THE pending authorization reload job SHALL stop loading details and go on to close the files. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |

### Key entities

- CIPAUDTY (working storage)
- CIPAUSMY (working storage)
- IMSFUNCS (working storage)
- PAUTBPCB (working storage)

### Needs clarification

- SME-260: During the pending-authorization reload, some detail records cannot be attached: either their parent summary is not found, or their parent account number is not numeric. Today they are skipped without any notice. Should the reload stop with an error, log or report each rejected record, count them, or keep skipping them silently? (Batch operations lead / authorization business owner) On PADBR-BR-037, PADBR-BR-038.
- SME-261: When the pending-authorization reload fails, what completion code must it return so that downstream scheduling reacts correctly? (Batch operations team) On PADBR-BR-037, PADBR-BR-038.
- SME-262: When a pending-authorization summary or detail already exists during a reload, should the reload overwrite it with the extract's content or leave the existing record unchanged, as it does today? (Authorization business owner) On PADBR-BR-037, PADBR-BR-038.
- DEF-032: Is this intended? The check that should report 'ROOT GU CALL FAIL:' and abend on a failed summary lookup is nested inside the success branch (missing END-IF after line 309), so it can never fire for a GU failure; any detail whose summary lookup fails, for any reason, is silently dropped and the job can still end with return code 0. (Subject-matter expert) On PADBR-BR-037, PADBR-BR-038.

### Decision table gaps

None.
