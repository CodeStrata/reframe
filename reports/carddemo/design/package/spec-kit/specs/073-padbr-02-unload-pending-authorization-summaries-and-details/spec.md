# Feature specification: Unload pending authorization summaries and details to GSAM files

**Feature:** PADBR-C02 · Pending Authorization Database Backup and Restore · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (PADBR-C02)

As an operations team member, I want pending authorization summaries and their details unloaded to separate summary and detail files, so that the authorization data can be backed up and later reloaded.

Operations staff run this scheduled job to back up pending authorizations into two files, one for account summaries and one for their authorization details, so the data can be reloaded later. Every summary with a valid numeric account ID is written with all of its details, whatever its age. Summaries without a valid account number are left out along with their details, and the backup must not stop other jobs from using the database while it runs.

**Acceptance scenarios:**

1. **Given** Job submitted: UNLDGSAM, **when** the pending authorization unload job (UNLDGSAM) processes these inputs, **then** Step STEP01 runs DFSRRC00 with 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N', so the IMS batch region runs DBUNLDGS. (PADBR-C02-AC-01)
2. **Given** Database: OEM.IMS.IMSP.PAUTHDB; Index: OEM.IMS.IMSP.PAUTHDBX, **when** the pending authorization unload job processes these inputs, **then** Both are allocated shared (DISP=SHR, DDPAUTP0 and DDPAUTX0). (PADBR-C02-AC-02)
3. **Given** Job outcome: abends in DBUNLDGS, **when** the pending authorization unload job processes these inputs, **then** Both files are still kept (DISP=(OLD,KEEP,KEEP) on PASFILOP and PADFILOP). (PADBR-C02-AC-03)
4. **Given** Job outcome: ends normally, **when** the pending authorization unload job processes these inputs, **then** Both files are kept, holding the unloaded summary and detail records. (PADBR-C02-AC-04)
5. **Given** summary read status: blank; account ID: 00000012345; detail records under the summary: 3, **when** the Pending Authorization Unload processes these inputs, **then** The summary is written to the summary output file and its 3 details are written to the detail output file. (PADBR-C02-AC-05)
6. **Given** summary read status: blank; account ID: non-numeric data, **when** the Pending Authorization Unload processes these inputs, **then** Nothing is written for this summary or its details, and no message is shown; the next summary is read. (PADBR-C02-AC-06)
7. **Given** detail read status: blank, **when** the Pending Authorization Unload processes these inputs, **then** The detail record is written to the detail output file and the next detail is read. (PADBR-C02-AC-07)
8. **Given** summaries read: 2 (one non-numeric account ID); details read: 3, **when** the Pending Authorization Unload processes these inputs, **then** Both counters reach 5, and no report or message shows them. (PADBR-C02-AC-08)
9. **Given** The database holds pending authorization summaries with numeric account IDs, some created long ago and some today, each with details, and run parameters for expiry days, checkpoint frequency, checkpoint display frequency and debug flag are supplied, **when** The summary-and-detail backup runs, **then** Every one of those summaries and all of their details are written to the summary and detail files regardless of age, the supplied parameters have no effect, and no checkpoint is taken (PADBR-C02-AC-09)
10. **Given** A summary with a numeric account ID has two details and both have been written to the detail file, **when** Reading the next detail under that summary returns status 'GE', **then** No further details are unloaded for that summary, 'CHILD SEG FLAG GE : ' is displayed with the end-of-details flag, and the next summary is read (PADBR-C02-AC-10)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **PADBR-C02-N-01**: The system shall run the summary-and-detail backup as a batch job that reads the pending authorization data without stopping other jobs from using it at the same time. (restates PADBR-REQ-F-005, PADBR-REQ-N-001)
- **PADBR-C02-N-02**: The system shall write summaries and details to two separate backup files, a summary file and a detail file, that are reserved for this job while it runs and kept whether the job succeeds or fails. (restates PADBR-REQ-F-006)
- **PADBR-C02-N-03**: The system shall back up every pending authorization summary and detail whatever its age, with no expiry filter and no restart checkpoints. (restates PADBR-REQ-F-007)
- **PADBR-C02-N-04**: The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read. (restates PADBR-REQ-F-008, PADBR-REQ-F-010, PADBR-REQ-F-011, PADBR-REQ-F-012)
- **PADBR-C02-N-05**: The system shall leave out, without a message, any summary whose account ID is not a valid number, together with all of its details. (restates PADBR-REQ-F-009)

## Requirements

### Functional requirements

- **PADBR-REQ-F-005** (design note): The system shall run the summary-and-detail backup as a batch job that reads the pending authorization data without stopping other jobs from using it at the same time. *As built today:* The system shall run the unload program DBUNLDGS as an IMS batch job ('DLI') under program specification DLIGSAMP, with parameter 'DLI,DBUNLDGS,DLIGSAMP,,,,,,,,,,,N'. Rules: PADBR-BR-003.
- **PADBR-REQ-N-001** (design note): The system shall run the summary-and-detail backup as a batch job that reads the pending authorization data without stopping other jobs from using it at the same time. *As built today:* The system shall read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode, so that other jobs can use them at the same time. Rules: PADBR-BR-004.
- **PADBR-REQ-F-006** (design note): The system shall write summaries and details to two separate backup files, a summary file and a detail file, that are reserved for this job while it runs and kept whether the job succeeds or fails. *As built today:* The system shall write to the existing summary (root) file AWS.M2.CARDDEMO.PAUTDB.ROOT.GSAM and detail (child) file AWS.M2.CARDDEMO.PAUTDB.CHILD.GSAM, holding each for exclusive use and keeping both whether the job succeeds or fails. Rules: PADBR-BR-005.
- **PADBR-REQ-F-007** (historical artifact): The system shall back up every pending authorization summary and detail whatever its age, with no expiry filter and no restart checkpoints. *As built today:* The system shall not read the unload run parameters (expiry days, checkpoint frequency, checkpoint display frequency, debug flag), so that every summary and detail is unloaded whatever its age and no checkpoint is taken. Rules: PADBR-BR-006.
- **PADBR-REQ-F-008** (business rule): The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read. *As built today:* When the unload reads the next pending-authorization summary successfully (blank status) and its account ID (PA-ACCT-ID) holds a valid number, the system shall write that summary to the summary output file (PASFLPCB) and then unload all of that summary's authorization details. Rules: PADBR-BR-007.
- **PADBR-REQ-F-009** (business rule): The system shall leave out, without a message, any summary whose account ID is not a valid number, together with all of its details. *As built today:* If the unload reads a pending-authorization summary successfully but its account ID (PA-ACCT-ID) does not hold a valid number, then the system shall skip it without a message, writing neither the summary nor any of its details, and go on to the next summary. Rules: PADBR-BR-008.
- **PADBR-REQ-F-010** (design note): The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read. *As built today:* While the details of a summary are being unloaded, the system shall read the next detail under that summary (function 'GNP ' on segment 'PAUTDTL1') and, when it is returned with a blank status, write it to the detail output file (PADFLPCB). Rules: PADBR-BR-009.
- **PADBR-REQ-F-011** (design note): The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read. *As built today:* When reading the next detail returns status 'GE' (no more details under the summary), the system shall stop unloading details for that summary, display 'CHILD SEG FLAG GE : ' with the end-of-details flag, and read the next summary. Rules: PADBR-BR-010.
- **PADBR-REQ-F-012** (historical artifact): The system shall back up every pending authorization summary whose account ID is a valid number, followed by all of that summary's authorization details, and need not report any totals of records read. *As built today:* The system shall add one to its read and processed counters for every summary read successfully, numeric account or not, and for every detail read, without displaying or using these counters. Rules: PADBR-BR-011.

### Business rules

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

### Key entities

- CIPAUDTY (working storage)
- CIPAUSMY (working storage)
- IMSFUNCS (working storage)
- PADFLPCB (working storage)
- PASFLPCB (working storage)
- PAUTBPCB (working storage)

### Needs clarification

- SME-231: Please confirm that the unload's 'summary output file' is the authorization root file and its 'detail output file' is the authorization child file named in the job. (Batch operations team) On PADBR-BR-005, PADBR-BR-009, PADBR-BR-010.
- SME-232: What should the authorization unload do when a read returns an unexpected status or a write to an output file fails? Should it stop abnormally, and with which return code? (Application architecture team) On PADBR-BR-005, PADBR-BR-009, PADBR-BR-010.
- SME-233: Pending-authorization summaries with a non-numeric account ID are left out of the unload without any notice, and their details go with them. Must these left-out records be counted, reported or kept somewhere before the backup counts as complete? (Business owner, pending authorizations) On PADBR-BR-005, PADBR-BR-009, PADBR-BR-010.
- SME-234: The detail records written by the DBUNLDGS unload carry no parent account key, but the PAUDBLOD reload expects one in front of each detail record. Is the DBUNLDGS output meant for a different reload path than PAUDBLOD, which reads the files written by PAUDBUNL? And should summaries with a non-numeric account ID be dropped without notice, or reported? (Batch operations lead) On PADBR-BR-011.
- SME-235: Should the pending-authorization unload leave out expired authorizations using an expiry-days setting, as another program in this module does, or is a full copy what is intended? (Batch operations lead) On PADBR-BR-006.
- DEF-031: Is this intended? A summary whose account ID is not a valid number is dropped from the unload silently: no message, no count kept apart, so the backup can be incomplete without anyone knowing. Detail reads are also added to the summary counters, though those counters are never shown. (Subject-matter expert) On PADBR-BR-009, PADBR-BR-010, PADBR-BR-011.
- DEF-195: Confirm this is deliberate: The expiry-days and checkpoint parameters are declared but never read, so expired authorizations are not filtered out and the long unload takes no checkpoints. (Subject-matter expert) On PADBR-BR-006.

### Decision table gaps

- GSAM unload of summaries and details (DBUNLDGS): No rule says what the unload does when reading the next summary returns a non-blank status (end of database or an error).
- GSAM unload of summaries and details (DBUNLDGS): No rule says what the unload does when reading a detail returns a status other than blank or 'GE'.
