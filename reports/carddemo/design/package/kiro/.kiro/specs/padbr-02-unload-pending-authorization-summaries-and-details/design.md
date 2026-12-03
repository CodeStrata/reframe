# Design: Unload pending authorization summaries and details to GSAM files (PADBR-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Operations staff run this scheduled job to back up pending authorizations into two files, one for account summaries and one for their authorization details, so the data can be reloaded later. Every summary with a valid numeric account ID is written with all of its details, whatever its age. Summaries without a valid account number are left out along with their details, and the backup must not stop other jobs from using the database while it runs.

Runs as scheduled job.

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