# Unload pending authorization summaries and details to GSAM files (PADBR-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Pending Authorization Database Backup and Restore · runs as scheduled job · risk medium

## Introduction

Operations staff run this scheduled job to back up pending authorizations into two files, one for account summaries and one for their authorization details, so the data can be reloaded later. Every summary with a valid numeric account ID is written with all of its details, whatever its age. Summaries without a valid account number are left out along with their details, and the backup must not stop other jobs from using the database while it runs.

**User story:** As an operations team member, I want pending authorization summaries and their details unloaded to separate summary and detail files, so that the authorization data can be backed up and later reloaded.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **PADBR-C02-N-01**: The system shall run the summary-and-detail backup as a batch job that reads the pending authorization data without stopping other jobs from using it at the same time. (restates PADBR-REQ-F-005, PADBR-REQ-N-001)
- **PADBR-C02-N-02**: The system shall write summaries and details to two separate backup files, a summary file and a detail file, that are reserved for this job while it runs and kept whether the job succeeds or fails. (restates PADBR-REQ-F-006)
- **PADBR-C02-N-03**: The system shall back up every pending authorization summary and detail whatever its age, with no expiry filter and no restart checkpoints. (restates PADBR-REQ-F-007)
- **PADBR-C02-N-04**: The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read. (restates PADBR-REQ-F-008, PADBR-REQ-F-010, PADBR-REQ-F-011, PADBR-REQ-F-012)
- **PADBR-C02-N-05**: The system shall leave out, without a message, any summary whose account ID is not a valid number, together with all of its details. (restates PADBR-REQ-F-009)

## Requirements

### Requirement 1: PADBR-REQ-F-005 (design note)

**Business need (PADBR-C02-N-01):** The system shall run the summary-and-detail backup as a batch job that reads the pending authorization data without stopping other jobs from using it at the same time.

**As built today:** The system shall run the unload program DBUNLDGS as an IMS batch job ('DLI') under program specification DLIGSAMP, with parameter 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N'.

#### Acceptance criteria

1. The system shall run the unload program DBUNLDGS as an IMS batch job ('DLI') under program specification DLIGSAMP, with parameter 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N'. (rules PADBR-BR-003)
2. GIVEN Job submitted: UNLDGSAM WHEN the pending authorization unload job (UNLDGSAM) processes these inputs THEN Step STEP01 runs DFSRRC00 with 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N', so the IMS batch region runs DBUNLDGS. (PADBR-C02-AC-01; PADBR-BR-003)

### Requirement 2: PADBR-REQ-N-001 (design note)

**Business need (PADBR-C02-N-01):** The system shall run the summary-and-detail backup as a batch job that reads the pending authorization data without stopping other jobs from using it at the same time.

**As built today:** The system shall read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode, so that other jobs can use them at the same time.

#### Acceptance criteria

1. The system shall read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode, so that other jobs can use them at the same time. (rules PADBR-BR-004)
2. GIVEN Database: OEM.IMS.IMSP.PAUTHDB; Index: OEM.IMS.IMSP.PAUTHDBX WHEN the pending authorization unload job processes these inputs THEN Both are allocated shared (DISP=SHR, DDPAUTP0 and DDPAUTX0). (PADBR-C02-AC-02; PADBR-BR-004)

### Requirement 3: PADBR-REQ-F-006 (design note)

**Business need (PADBR-C02-N-02):** The system shall write summaries and details to two separate backup files, a summary file and a detail file, that are reserved for this job while it runs and kept whether the job succeeds or fails.

**As built today:** The system shall write to the existing summary (root) file AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM and detail (child) file AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM, holding each for exclusive use and keeping both whether the job succeeds or fails.

#### Acceptance criteria

1. The system shall write to the existing summary (root) file AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM and detail (child) file AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM, holding each for exclusive use and keeping both whether the job succeeds or fails. (rules PADBR-BR-005)
2. GIVEN Job outcome: abends in DBUNLDGS WHEN the pending authorization unload job processes these inputs THEN Both files are still kept (DISP=(OLD,KEEP,KEEP) on PASFILOP and PADFILOP). (PADBR-C02-AC-03; PADBR-BR-005)
3. GIVEN Job outcome: ends normally WHEN the pending authorization unload job processes these inputs THEN Both files are kept, holding the unloaded summary and detail records. (PADBR-C02-AC-04; PADBR-BR-005)

### Requirement 4: PADBR-REQ-F-007 (historical artifact)

**Business need (PADBR-C02-N-03):** The system shall back up every pending authorization summary and detail whatever its age, with no expiry filter and no restart checkpoints.

**As built today:** The system shall not read the unload run parameters (expiry days, checkpoint frequency, checkpoint display frequency, debug flag), so that every summary and detail is unloaded whatever its age and no checkpoint is taken.

#### Acceptance criteria

1. The system shall not read the unload run parameters (expiry days, checkpoint frequency, checkpoint display frequency, debug flag), so that every summary and detail is unloaded whatever its age and no checkpoint is taken. (rules PADBR-BR-006)
2. GIVEN The database holds pending authorization summaries with numeric account IDs, some created long ago and some today, each with details, and run parameters for expiry days, checkpoint frequency, checkpoint display frequency and debug flag are supplied WHEN The summary-and-detail backup runs THEN Every one of those summaries and all of their details are written to the summary and detail files regardless of age, the supplied parameters have no effect, and no checkpoint is taken (PADBR-C02-AC-09; PADBR-BR-006)

### Requirement 5: PADBR-REQ-F-008 (business rule)

**Business need (PADBR-C02-N-04):** The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read.

**As built today:** When the unload reads the next pending-authorization summary successfully (blank status) and its account ID (PA-ACCT-ID) holds a valid number, the system shall write that summary to the summary output file (PASFLPCB) and then unload all of that summary's authorization details.

#### Acceptance criteria

1. When the unload reads the next pending-authorization summary successfully (blank status) and its account ID (PA-ACCT-ID) holds a valid number, the system shall write that summary to the summary output file (PASFLPCB) and then unload all of that summary's authorization details. (rules PADBR-BR-007)
2. GIVEN summary read status: blank; account ID: 00000012345; detail records under the summary: 3 WHEN the Pending Authorization Unload processes these inputs THEN The summary is written to the summary output file and its 3 details are written to the detail output file. (PADBR-C02-AC-05; PADBR-BR-007)

### Requirement 6: PADBR-REQ-F-009 (business rule)

**Business need (PADBR-C02-N-05):** The system shall leave out, without a message, any summary whose account ID is not a valid number, together with all of its details.

**As built today:** If the unload reads a pending-authorization summary successfully but its account ID (PA-ACCT-ID) does not hold a valid number, then the system shall skip it without a message, writing neither the summary nor any of its details, and go on to the next summary.

#### Acceptance criteria

1. If the unload reads a pending-authorization summary successfully but its account ID (PA-ACCT-ID) does not hold a valid number, then the system shall skip it without a message, writing neither the summary nor any of its details, and go on to the next summary. (rules PADBR-BR-008)
2. GIVEN summary read status: blank; account ID: non-numeric data WHEN the Pending Authorization Unload processes these inputs THEN Nothing is written for this summary or its details, and no message is shown; the next summary is read. (PADBR-C02-AC-06; PADBR-BR-008)

### Requirement 7: PADBR-REQ-F-010 (design note)

**Business need (PADBR-C02-N-04):** The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read.

**As built today:** While the details of a summary are being unloaded, the system shall read the next detail under that summary (function 'GNP ' on segment 'PAUTDTL1') and, when it is returned with a blank status, write it to the detail output file (PADFLPCB).

#### Acceptance criteria

1. While the details of a summary are being unloaded, the system shall read the next detail under that summary (function 'GNP ' on segment 'PAUTDTL1') and, when it is returned with a blank status, write it to the detail output file (PADFLPCB). (rules PADBR-BR-009)
2. GIVEN detail read status: blank WHEN the Pending Authorization Unload processes these inputs THEN The detail record is written to the detail output file and the next detail is read. (PADBR-C02-AC-07; PADBR-BR-009)

### Requirement 8: PADBR-REQ-F-011 (design note)

**Business need (PADBR-C02-N-04):** The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read.

**As built today:** When reading the next detail returns status 'GE' (no more details under the summary), the system shall stop unloading details for that summary, display 'CHILD SEG FLAG GE : ' with the end-of-details flag, and read the next summary.

#### Acceptance criteria

1. When reading the next detail returns status 'GE' (no more details under the summary), the system shall stop unloading details for that summary, display 'CHILD SEG FLAG GE : ' with the end-of-details flag, and read the next summary. (rules PADBR-BR-010)
2. GIVEN A summary with a numeric account ID has two details and both have been written to the detail file WHEN Reading the next detail under that summary returns status 'GE' THEN No further details are unloaded for that summary, 'CHILD SEG FLAG GE : ' is displayed with the end-of-details flag, and the next summary is read (PADBR-C02-AC-10; PADBR-BR-010)

### Requirement 9: PADBR-REQ-F-012 (historical artifact)

**Business need (PADBR-C02-N-04):** The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read.

**As built today:** The system shall add one to its read and processed counters for every summary read successfully, numeric account or not, and for every detail read, without displaying or using these counters.

#### Acceptance criteria

1. The system shall add one to its read and processed counters for every summary read successfully, numeric account or not, and for every detail read, without displaying or using these counters. (rules PADBR-BR-011)
2. GIVEN summaries read: 2 (one non-numeric account ID); details read: 3 WHEN the Pending Authorization Unload processes these inputs THEN Both counters reach 5, and no report or message shows them. (PADBR-C02-AC-08; PADBR-BR-011)

## Screens and components

No screens: it runs as scheduled job.

## Data models

- CIPAUDTY (working storage of DBUNLDGS): see data-contracts.md.
- CIPAUSMY (working storage of DBUNLDGS): see data-contracts.md.
- IMSFUNCS (working storage of DBUNLDGS): see data-contracts.md.
- PADFLPCB (working storage of DBUNLDGS): see data-contracts.md.
- PASFLPCB (working storage of DBUNLDGS): see data-contracts.md.
- PAUTBPCB (working storage of DBUNLDGS): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| PADBR-BR-003 | Run pending authorization database program | design note | THE pending authorization unload job (UNLDGSAM) SHALL run the program DBUNLDGS as an IMS batch job ('DLI') under program specification DLIGSAMP, with parameter 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N'. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:1-2, app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:26-43, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:159-179, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:222-245 |
| PADBR-BR-004 | Run pending authorization database program | design note | THE pending authorization unload job SHALL read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode, so that other jobs can use them at the same time. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:1-2, app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:26-43, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:159-179, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:222-245 |
| PADBR-BR-005 | Run pending authorization database program | design note | THE pending authorization unload job SHALL write to the existing summary (root) file AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM and the detail (child) file AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM, holding each for exclusive use and keeping both whether the job succeeds or fails. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:1-2, app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:26-43, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:159-179, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:222-245 |
| PADBR-BR-006 | Unload parameters for expiry days and checkpoint frequency are declared but not applied | historical artifact | THE pending authorization unload SHALL not read its run parameters (expiry days, checkpoint frequency, checkpoint display frequency, debug flag), so every summary and detail is unloaded whatever its age and no checkpoint is taken. | medium | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:123-133, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:188, app/app-authorization-ims-db2-mq/jcl/UNLDGSAM.JCL:26-49 |
| PADBR-BR-007 | Unload summaries with numeric account | business rule | WHEN the unload reads the next pending-authorization summary successfully (blank status) and its account ID (PA-ACCT-ID) holds a valid number, THE Pending Authorization Unload SHALL write that summary to the summary output file (PASFLPCB) and then unload all of that summary's authorization details. | high | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:115-121, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:216-257, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:263-296, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:300-336 |
| PADBR-BR-008 | Unload summaries with numeric account | business rule | WHEN the unload reads a pending-authorization summary successfully but its account ID (PA-ACCT-ID) does not hold a valid number, THE Pending Authorization Unload SHALL skip it without a message, writing neither the summary nor any of its details, and go on to the next summary. | high | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:115-121, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:216-257, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:263-296, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:300-336 |
| PADBR-BR-009 | Read and unload next authorization detail | design note | WHILE the details of a summary are being unloaded, THE Pending Authorization Unload SHALL read the next detail under that summary (function 'GNP ' on segment 'PAUTDTL1') and, when it is returned with a blank status, write it to the detail output file (PADFLPCB). | high | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:115-121, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:216-257, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:263-296, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:300-336 |
| PADBR-BR-010 | Unload summaries with numeric account | design note | WHEN reading the next detail returns status 'GE' (no more details under the summary), THE Pending Authorization Unload SHALL stop unloading details for that summary, display 'CHILD SEG FLAG GE : ' with the end-of-details flag, and read the next summary. | high | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:115-121, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:216-257, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:263-296, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:300-336 |
| PADBR-BR-011 | Only pending-authorization summaries with a numeric account ID are unloaded, each followed by its detail records | historical artifact | THE Pending Authorization Unload SHALL add one to its read and processed counters for every summary read successfully, numeric account or not, and for every detail read, but these counters are never displayed or used. | high | app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:115-121, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:216-257, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:263-296, app/app-authorization-ims-db2-mq/cbl/DBUNLDGS.CBL:300-336 |

### Worked examples

- PADBR-BR-003: Job submitted = UNLDGSAM → Step STEP01 runs DFSRRC00 with 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N', so the IMS batch region runs DBUNLDGS.
- PADBR-BR-004: Database = OEM.IMS.IMSP.PAUTHDB; Index = OEM.IMS.IMSP.PAUTHDBX → Both are allocated shared (DISP=SHR, DDPAUTP0 and DDPAUTX0).
- PADBR-BR-005: Job outcome = abends in DBUNLDGS → Both files are still kept (DISP=(OLD,KEEP,KEEP) on PASFILOP and PADFILOP).
- PADBR-BR-005: Job outcome = ends normally → Both files are kept, holding the unloaded summary and detail records.
- PADBR-BR-007: summary read status = blank; account ID = 00000012345; detail records under the summary = 3 → The summary is written to the summary output file and its 3 details are written to the detail output file.
- PADBR-BR-008: summary read status = blank; account ID = non-numeric data → Nothing is written for this summary or its details, and no message is shown; the next summary is read.
- PADBR-BR-009: detail read status = blank → The detail record is written to the detail output file and the next detail is read.
- PADBR-BR-011: summaries read = 2 (one non-numeric account ID); details read = 3 → Both counters reach 5, and no report or message shows them.

## Decision tables

#### GSAM unload of summaries and details (DBUNLDGS)

| Summary read status | Account ID (PA-ACCT-ID) is a valid number | Detail read status | Unload action | Rule |
|---|---|---|---|---|
| blank | yes | - | Write summary to PASFLPCB, then unload its details | PADBR-BR-007 |
| blank | no | - | Skip summary and its details without a message; read next summary | PADBR-BR-008 |
| blank | yes | blank | Write detail to PADFLPCB | PADBR-BR-009 |
| blank | yes | 'GE' | Stop details for this summary, display 'CHILD SEG FLAG GE : ', read next summary | PADBR-BR-010 |
| other than blank | - | - | **Gap:** No rule says what the unload does when reading the next summary returns a non-blank status (end of database or an error). | |
| blank | yes | other than blank or 'GE' | **Gap:** No rule says what the unload does when reading a detail returns a status other than blank or 'GE'. | |


## Design notes

- PADBR-BR-003: A scheduled batch job that runs the summary-and-detail backup against the pending authorization store; no run-time parameters are needed.
- PADBR-BR-004: Read the pending authorization summaries and details with non-blocking, read-only access (for example a consistent snapshot read), so that online authorization processing and other jobs keep working during the backup.
- PADBR-BR-005: Two output targets, a summary file and a detail file, that already exist before the run, are written only by this job while it runs, and are retained (not cleaned up) whatever the outcome.
- PADBR-BR-009: For each summary that is backed up, iterate its child authorization details in stored order and write each one to the detail file right after its summary, so the details stay grouped under their parent.
- PADBR-BR-010: When a summary has no more details, end that summary's detail loop, log 'CHILD SEG FLAG GE : ' with the end-of-details flag, and move on to the next summary.

## Open questions

- SME-231: Please confirm that the unload's 'summary output file' is the authorization root file and its 'detail output file' is the authorization child file named in the job. (Batch operations team) On PADBR-BR-005, PADBR-BR-009, PADBR-BR-010.
- SME-232: What should the authorization unload do when a read returns an unexpected status or a write to an output file fails? Should it stop abnormally, and with which return code? (Application architecture team) On PADBR-BR-005, PADBR-BR-009, PADBR-BR-010.
- SME-233: Pending-authorization summaries with a non-numeric account ID are left out of the unload without any notice, and their details go with them. Must these left-out records be counted, reported or kept somewhere before the backup counts as complete? (Business owner, pending authorizations) On PADBR-BR-005, PADBR-BR-009, PADBR-BR-010.
- SME-234: The detail records written by the DBUNLDGS unload carry no parent account key, but the PAUDBLOD reload expects one in front of each detail record. Is the DBUNLDGS output meant for a different reload path than PAUDBLOD, which reads the files written by PAUDBUNL? And should summaries with a non-numeric account ID be dropped without notice, or reported? (Batch operations lead) On PADBR-BR-011.
- SME-235: Should the pending-authorization unload leave out expired authorizations using an expiry-days setting, as another program in this module does, or is a full copy what is intended? (Batch operations lead) On PADBR-BR-006.
- DEF-031: Is this intended? A summary whose account ID is not a valid number is dropped from the unload silently: no message, no count kept apart, so the backup can be incomplete without anyone knowing. Detail reads are also added to the summary counters, though those counters are never shown. (Subject-matter expert) On PADBR-BR-009, PADBR-BR-010, PADBR-BR-011.
- DEF-195: Confirm this is deliberate: The expiry-days and checkpoint parameters are declared but never read, so expired authorizations are not filtered out and the long unload takes no checkpoints. (Subject-matter expert) On PADBR-BR-006.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).
