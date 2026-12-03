# Reload pending authorization details under their summaries (PADBR-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Pending Authorization Database Backup and Restore · runs as scheduled job · risk medium

## Introduction

During a restore, this job puts each pending authorization detail back under its account's summary, so the restored database holds every summary with its authorization details. Details with a non-numeric account key or no matching summary are skipped quietly, and details already present are not duplicated. A detail insert that fails for any other reason must stop the job with return code 16.

**User story:** As an operations team member, I want each pending authorization detail reattached under its account's summary during reload, so that the restored database holds every summary with its authorization details.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **PADBR-C05-N-01**: The system shall reattach each restored authorization detail under the pending authorization summary of its account, and skip without a message any detail whose account key is not numeric or whose account has no summary. (restates PADBR-REQ-F-033, PADBR-REQ-F-034, PADBR-REQ-F-035)
- **PADBR-C05-N-02**: The system shall confirm each detail restored with 'CHILD SEGMENT INSERTED SUCCESS' and, for a detail already in the database, report 'CHILD SEGMENT ALREADY IN DB' and carry on without a duplicate. (restates PADBR-REQ-F-036, PADBR-REQ-F-037)
- **PADBR-C05-N-03**: The system shall stop the restore with return code 16, reporting 'INSERT CALL FAIL FOR CHILD:' and 'IMS LOAD ABENDING ...', when a detail cannot be inserted for any reason other than already being present. (restates PADBR-REQ-F-038)
- **PADBR-C05-N-04**: The system shall load every detail in the detail extract to its end before finishing the restore. (restates PADBR-REQ-F-039)

## Requirements

### Requirement 1: PADBR-REQ-F-033 (business rule)

**Business need (PADBR-C05-N-01):** The system shall reattach each restored authorization detail under the pending authorization summary of its account, and skip without a message any detail whose account key is not numeric or whose account has no summary.

**As built today:** If a pending authorization detail record read from the detail input has an account key that is not numeric (ROOT-SEG-KEY), then the system shall skip that record without any message and read the next one.

#### Acceptance criteria

1. If a pending authorization detail record read from the detail input has an account key that is not numeric (ROOT-SEG-KEY), then the system shall skip that record without any message and read the next one. (rules PADBR-BR-033)
2. GIVEN detail record account key: non-numeric (e.g. spaces) WHEN the pending authorization reload job processes these inputs THEN The record is not loaded; no message is displayed; the job reads the next detail record. (PADBR-C05-AC-01; PADBR-BR-033)

### Requirement 2: PADBR-REQ-F-034 (business rule)

**Business need (PADBR-C05-N-01):** The system shall reattach each restored authorization detail under the pending authorization summary of its account, and skip without a message any detail whose account key is not numeric or whose account has no summary.

**As built today:** When a detail record has a numeric account key, the system shall look up the pending authorization summary with that account ID and, when it is found, display 'GU CALL TO ROOT SEG SUCCESS' and insert the detail under that summary.

#### Acceptance criteria

1. When a detail record has a numeric account key, the system shall look up the pending authorization summary with that account ID and, when it is found, display 'GU CALL TO ROOT SEG SUCCESS' and insert the detail under that summary. (rules PADBR-BR-034)
2. GIVEN detail record account key: 100; summary for account 100 in database: exists WHEN the pending authorization reload job processes these inputs THEN 'GU CALL TO ROOT SEG SUCCESS' is displayed and the detail is inserted under account 100's summary. (PADBR-C05-AC-02; PADBR-BR-034)

### Requirement 3: PADBR-REQ-F-035 (error handling)

**Business need (PADBR-C05-N-01):** The system shall reattach each restored authorization detail under the pending authorization summary of its account, and skip without a message any detail whose account key is not numeric or whose account has no summary.

**As built today:** If the summary lookup for a detail's account returns any status other than blank (for example 'GE', not found), then the system shall skip that detail with no message, no count and no abend, and continue with the next detail record.

#### Acceptance criteria

1. If the summary lookup for a detail's account returns any status other than blank (for example 'GE', not found), then the system shall skip that detail with no message, no count and no abend, and continue with the next detail record. (rules PADBR-BR-035)
2. GIVEN detail record account key: 999; summary for account 999 in database: does not exist (status 'GE') WHEN the pending authorization reload job processes these inputs THEN The detail is silently dropped; the job continues and can still end with return code 0. (PADBR-C05-AC-03; PADBR-BR-035)

### Requirement 4: PADBR-REQ-F-036 (business rule)

**Business need (PADBR-C05-N-02):** The system shall confirm each detail restored with 'CHILD SEGMENT INSERTED SUCCESS' and, for a detail already in the database, report 'CHILD SEGMENT ALREADY IN DB' and carry on without a duplicate.

**As built today:** When the detail insert returns a blank status, the system shall display 'CHILD SEGMENT INSERTED SUCCESS'.

#### Acceptance criteria

1. When the detail insert returns a blank status, the system shall display 'CHILD SEGMENT INSERTED SUCCESS'. (rules PADBR-BR-036)
2. GIVEN detail already loaded: no WHEN the pending authorization reload job processes these inputs THEN 'CHILD SEGMENT INSERTED SUCCESS' is displayed. (PADBR-C05-AC-04; PADBR-BR-036)

### Requirement 5: PADBR-REQ-F-037 (business rule)

**Business need (PADBR-C05-N-02):** The system shall confirm each detail restored with 'CHILD SEGMENT INSERTED SUCCESS' and, for a detail already in the database, report 'CHILD SEGMENT ALREADY IN DB' and carry on without a duplicate.

**As built today:** When the detail insert returns 'II', the system shall display 'CHILD SEGMENT ALREADY IN DB' and continue without inserting a duplicate.

#### Acceptance criteria

1. When the detail insert returns 'II', the system shall display 'CHILD SEGMENT ALREADY IN DB' and continue without inserting a duplicate. (rules PADBR-BR-036)
2. GIVEN detail already loaded: yes (status 'II') WHEN the pending authorization reload job processes these inputs THEN 'CHILD SEGMENT ALREADY IN DB' is displayed and the job continues. (PADBR-C05-AC-05; PADBR-BR-036)

### Requirement 6: PADBR-REQ-F-038 (error handling)

**Business need (PADBR-C05-N-03):** The system shall stop the restore with return code 16, reporting 'INSERT CALL FAIL FOR CHILD:' and 'IMS LOAD ABENDING ...', when a detail cannot be inserted for any reason other than already being present.

**As built today:** If the detail insert returns any status other than blank or 'II', then the system shall display 'INSERT CALL FAIL FOR CHILD:' with the status and the key feedback area, display 'IMS LOAD ABENDING ...' and end with return code 16.

#### Acceptance criteria

1. If the detail insert returns any status other than blank or 'II', then the system shall display 'INSERT CALL FAIL FOR CHILD:' with the status and the key feedback area, display 'IMS LOAD ABENDING ...' and end with return code 16. (rules PADBR-BR-037)
2. GIVEN A detail record with a numeric account key whose summary was found ('GU CALL TO ROOT SEG SUCCESS' displayed) WHEN Inserting the detail under that summary returns a status other than blank or 'II' (for example 'AI') THEN 'INSERT CALL FAIL FOR CHILD:' is displayed with the status and the key feedback area, 'IMS LOAD ABENDING ...' is displayed and the job ends with return code 16 (PADBR-C05-AC-07; PADBR-BR-037)

### Requirement 7: PADBR-REQ-F-039 (design note)

**Business need (PADBR-C05-N-04):** The system shall load every detail in the detail extract to its end before finishing the restore.

**As built today:** When the detail input reports end of file (status '10'), the system shall stop loading details and go on to close the files.

#### Acceptance criteria

1. When the detail input reports end of file (status '10'), the system shall stop loading details and go on to close the files. (rules PADBR-BR-038)
2. GIVEN detail input file status: '10' WHEN the pending authorization reload job processes these inputs THEN Detail loading ends and the input files are closed. (PADBR-C05-AC-06; PADBR-BR-038)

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
| PADBR-BR-033 | Read and validate detail record | business rule | WHEN a pending authorization detail record read from the detail input has an account key that is not numeric (ROOT-SEG-KEY), THE pending authorization reload job SHALL skip that record without any message and read the next one. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-034 | Read and validate detail record | business rule | WHEN a detail record has a numeric account key, THE pending authorization reload job SHALL look up the pending authorization summary with that account ID and, when it is found, display 'GU CALL TO ROOT SEG SUCCESS' and insert the detail under that summary. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-035 | Locate parent summary before attaching detail | error handling | WHEN the summary lookup for a detail's account returns any status other than blank (for example 'GE', not found), THE pending authorization reload job SHALL skip that detail with no message, no count and no abend, and continue with the next detail record. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-036 | Insert pending authorization detail | business rule | WHEN the detail insert returns a blank status, THE pending authorization reload job SHALL display 'CHILD SEGMENT INSERTED SUCCESS'; WHEN it returns 'II', it SHALL display 'CHILD SEGMENT ALREADY IN DB' and continue without inserting a duplicate. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-037 | Locate parent summary before attaching detail | error handling | WHEN the detail insert returns any status other than blank or 'II', THE pending authorization reload job SHALL display 'INSERT CALL FAIL FOR CHILD:' with the status and the key feedback area, display 'IMS LOAD ABENDING ...' and end with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |
| PADBR-BR-038 | Read and validate detail record | design note | WHEN the detail input reports end of file (status '10'), THE pending authorization reload job SHALL stop loading details and go on to close the files. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:269-291, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:292-316, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:318-339, app/app-authorization-ims-db2-mq/cbl/PAUDBLOD.CBL:113-119 |

### Worked examples

- PADBR-BR-033: detail record account key = non-numeric (e.g. spaces) → The record is not loaded; no message is displayed; the job reads the next detail record.
- PADBR-BR-034: detail record account key = 100; summary for account 100 in database = exists → 'GU CALL TO ROOT SEG SUCCESS' is displayed and the detail is inserted under account 100's summary.
- PADBR-BR-035: detail record account key = 999; summary for account 999 in database = does not exist (status 'GE') → The detail is silently dropped; the job continues and can still end with return code 0.
- PADBR-BR-036: detail already loaded = no → 'CHILD SEGMENT INSERTED SUCCESS' is displayed.
- PADBR-BR-036: detail already loaded = yes (status 'II') → 'CHILD SEGMENT ALREADY IN DB' is displayed and the job continues.
- PADBR-BR-038: detail input file status = '10' → Detail loading ends and the input files are closed.

## Decision tables

#### Reload: attaching a detail to its summary (PAUDBLOD)

| Account key (ROOT-SEG-KEY) is numeric | Summary lookup status | Detail insert status | Reload action | Rule |
|---|---|---|---|---|
| no | - | - | Skip the detail without a message; read next | PADBR-BR-033 |
| yes | other than blank (e.g. 'GE') | - | Skip the detail with no message, no count, no abend; continue | PADBR-BR-035 |
| yes | blank | blank | Display 'GU CALL TO ROOT SEG SUCCESS', insert detail, display 'CHILD SEGMENT INSERTED SUCCESS' | PADBR-BR-036 |
| yes | blank | 'II' | Display 'CHILD SEGMENT ALREADY IN DB'; continue without inserting a duplicate | PADBR-BR-036 |
| yes | blank | other than blank or 'II' | Display 'INSERT CALL FAIL FOR CHILD:' and key feedback, 'IMS LOAD ABENDING ...', return code 16 | PADBR-BR-037 |


## Design notes

- PADBR-BR-038: Read the detail extract sequentially and treat end of input as the normal end of the detail pass, after which the inputs are closed and the restore finishes.

## Open questions

- SME-260: During the pending-authorization reload, some detail records cannot be attached: either their parent summary is not found, or their parent account number is not numeric. Today they are skipped without any notice. Should the reload stop with an error, log or report each rejected record, count them, or keep skipping them silently? (Batch operations lead / authorization business owner) On PADBR-BR-037, PADBR-BR-038.
- SME-261: When the pending-authorization reload fails, what completion code must it return so that downstream scheduling reacts correctly? (Batch operations team) On PADBR-BR-037, PADBR-BR-038.
- SME-262: When a pending-authorization summary or detail already exists during a reload, should the reload overwrite it with the extract's content or leave the existing record unchanged, as it does today? (Authorization business owner) On PADBR-BR-037, PADBR-BR-038.
- DEF-032: Is this intended? The check that should report 'ROOT GU CALL FAIL:' and abend on a failed summary lookup is nested inside the success branch (missing END-IF after line 309), so it can never fire for a GU failure; any detail whose summary lookup fails, for any reason, is silently dropped and the job can still end with return code 0. (Subject-matter expert) On PADBR-BR-037, PADBR-BR-038.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).
