# Extract pending authorizations to root and child sequential files (PADBR-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Pending Authorization Database Backup and Restore · runs as scheduled job · risk medium

## Introduction

Operations staff run this scheduled job to extract every pending authorization summary and its details into a root (summary) file and a child (detail) file, from which the database can later be restored. Each detail record carries its parent account number so it can be put back under the right summary. The job must never leave half-written extract files behind: on any unexpected database or file error it stops with return code 16 and both extract files are removed.

**User story:** As an operations team member, I want pending authorization summaries and details extracted to fixed-length root and child files, so that the authorization database can be restored from them later.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **PADBR-C03-N-01**: The system shall extract all pending authorization summaries and their details, reading the database read-only from start to end, into a summary extract and a detail extract. (restates PADBR-REQ-F-013, PADBR-REQ-F-018)
- **PADBR-C03-N-02**: The system shall hold one authorization summary per record in the summary extract, and in the detail extract each authorization detail together with its parent summary's account number, so that every detail can be put back under its summary on restore. (restates PADBR-REQ-F-014, PADBR-REQ-F-015, PADBR-REQ-F-021)
- **PADBR-C03-N-03**: The system shall replace the previous extracts on each run, keep the new extracts when the run ends normally, and remove them when it fails. (restates PADBR-REQ-F-016, PADBR-REQ-F-017)
- **PADBR-C03-N-04**: The system shall extract every pending authorization whatever its age, with no expiry filter and no restart checkpoints. (restates PADBR-REQ-F-019)
- **PADBR-C03-N-05**: The system shall extract only summaries whose account ID is a valid number, each followed by all of its authorization details. (restates PADBR-REQ-F-020)
- **PADBR-C03-N-06**: The system shall stop the extract with return code 16 and report the failure, with the status and key involved, when an extract file cannot be opened or the database returns an unexpected status while reading summaries or details. (restates PADBR-REQ-F-022, PADBR-REQ-F-023, PADBR-REQ-F-024)

## Requirements

### Requirement 1: PADBR-REQ-F-013 (design note)

**Business need (PADBR-C03-N-01):** The system shall extract all pending authorization summaries and their details, reading the database read-only from start to end, into a summary extract and a detail extract.

**As built today:** The system shall run the extract program (PAUDBUNL) as an IMS batch job with program specification PAUTBUNL, reading the pending authorization database and its index read-only (summaries and their details), and writing the root and child extract files.

#### Acceptance criteria

1. The system shall run the extract program (PAUDBUNL) as an IMS batch job with program specification PAUTBUNL, reading the pending authorization database and its index read-only (summaries and their details), and writing the root and child extract files. (rules PADBR-BR-012)
2. GIVEN job parameter: 'DLI,PAUDBUNL,PAUTBUNL,,,,,,,,,,,N' WHEN the pending authorization database extract job processes these inputs THEN IMS runs PAUDBUNL in batch, reading summary (PAUTSUM0) and detail (PAUTDTL1) segments without updating the database. (PADBR-C03-AC-01; PADBR-BR-012)

### Requirement 2: PADBR-REQ-F-014 (design note)

**Business need (PADBR-C03-N-02):** The system shall hold one authorization summary per record in the summary extract, and in the detail extract each authorization detail together with its parent summary's account number, so that every detail can be put back under its summary on restore.

**As built today:** The system shall first delete the previous root extract file (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and then create it again as fixed-length 100-byte records holding one authorization summary per record.

#### Acceptance criteria

1. The system shall first delete the previous root extract file (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and then create it again as fixed-length 100-byte records holding one authorization summary per record. (rules PADBR-BR-013)
2. GIVEN previous root extract: exists from last run WHEN the pending authorization database extract job processes these inputs THEN It is deleted by the first step and a new empty 100-byte-record file is allocated for the extract. (PADBR-C03-AC-02; PADBR-BR-013)

### Requirement 3: PADBR-REQ-F-015 (design note)

**Business need (PADBR-C03-N-02):** The system shall hold one authorization summary per record in the summary extract, and in the detail extract each authorization detail together with its parent summary's account number, so that every detail can be put back under its summary on restore.

**As built today:** The system shall first delete the previous child extract file (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) and then create it again as fixed-length 206-byte records, each holding the parent account number (6 bytes packed) followed by a 200-byte authorization detail.

#### Acceptance criteria

1. The system shall first delete the previous child extract file (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) and then create it again as fixed-length 206-byte records, each holding the parent account number (6 bytes packed) followed by a 200-byte authorization detail. (rules PADBR-BR-014)
2. GIVEN authorization detail: belongs to account 00000012345 WHEN the pending authorization database extract job processes these inputs THEN A 206-byte record is written: account 12345 packed in 6 bytes, then the 200-byte detail. (PADBR-C03-AC-03; PADBR-BR-014)

### Requirement 4: PADBR-REQ-F-016 (error handling)

**Business need (PADBR-C03-N-03):** The system shall replace the previous extracts on each run, keep the new extracts when the run ends normally, and remove them when it fails.

**As built today:** When the extract step ends normally, the system shall catalog the root extract file and the child extract file.

#### Acceptance criteria

1. When the extract step ends normally, the system shall catalog the root extract file and the child extract file. (rules PADBR-BR-015, PADBR-BR-016)
2. GIVEN The extract runs against the pending authorization database WHEN The extract step ends normally THEN Both the root extract file AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO and the child extract file AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO are catalogued and kept (PADBR-C03-AC-16; PADBR-BR-015, PADBR-BR-016)

### Requirement 5: PADBR-REQ-F-017 (error handling)

**Business need (PADBR-C03-N-03):** The system shall replace the previous extracts on each run, keep the new extracts when the run ends normally, and remove them when it fails.

**As built today:** If the extract step fails, then the system shall delete the root extract file and the child extract file.

#### Acceptance criteria

1. If the extract step fails, then the system shall delete the root extract file and the child extract file. (rules PADBR-BR-015, PADBR-BR-016)
2. GIVEN extract step result: abends WHEN the job processes these inputs THEN AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO is deleted. (PADBR-C03-AC-04; PADBR-BR-015)
3. GIVEN extract step result: abends WHEN the job processes these inputs THEN AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO is deleted. (PADBR-C03-AC-05; PADBR-BR-016)

### Requirement 6: PADBR-REQ-F-018 (design note)

**Business need (PADBR-C03-N-01):** The system shall extract all pending authorization summaries and their details, reading the database read-only from start to end, into a summary extract and a detail extract.

**As built today:** The system shall open both unload files once, then read pending authorization summaries one after another until the database reports the end of the database (status 'GB'), then close both files and end.

#### Acceptance criteria

1. The system shall open both unload files once, then read pending authorization summaries one after another until the database reports the end of the database (status 'GB'), then close both files and end. (rules PADBR-BR-017)
2. GIVEN Summaries in database: 2 WHEN the authorization database unload processes these inputs THEN Both summaries are processed; the third read returns 'GB', both files are closed with message 'CLOSING THE FILE' and the job ends normally. (PADBR-C03-AC-06; PADBR-BR-017)

### Requirement 7: PADBR-REQ-F-019 (historical artifact)

**Business need (PADBR-C03-N-04):** The system shall extract every pending authorization whatever its age, with no expiry filter and no restart checkpoints.

**As built today:** The system shall unload every pending authorization regardless of its age, applying no expiry filter and taking no checkpoints, leaving the expiry-days, checkpoint-frequency and debug parameters, the day-of-year date and the 'RMAD' checkpoint ID unused.

#### Acceptance criteria

1. The system shall unload every pending authorization regardless of its age, applying no expiry filter and taking no checkpoints, leaving the expiry-days, checkpoint-frequency and debug parameters, the day-of-year date and the 'RMAD' checkpoint ID unused. (rules PADBR-BR-018)
2. GIVEN Authorization age: 30 days WHEN the authorization database unload processes these inputs THEN The authorization is unloaded like any other; no expiry check is made. (PADBR-C03-AC-07; PADBR-BR-018)

### Requirement 8: PADBR-REQ-F-020 (business rule)

**Business need (PADBR-C03-N-05):** The system shall extract only summaries whose account ID is a valid number, each followed by all of its authorization details.

**As built today:** When the next pending authorization summary is read successfully and its account number is a valid number (PA-ACCT-ID IS NUMERIC), the system shall write the summary as a 100-byte record to the summary unload file (OUTFIL1) and then read every authorization detail under that summary, one after another, until the database reports no more details for it (status 'GE').

#### Acceptance criteria

1. When the next pending authorization summary is read successfully and its account number is a valid number (PA-ACCT-ID IS NUMERIC), the system shall write the summary as a 100-byte record to the summary unload file (OUTFIL1) and then read every authorization detail under that summary, one after another, until the database reports no more details for it (status 'GE'). (rules PADBR-BR-019, PADBR-BR-020)
2. GIVEN Summary account number: 12345 WHEN the authorization database unload processes these inputs THEN The summary is written to the summary unload file and its details are then read and unloaded. (PADBR-C03-AC-08; PADBR-BR-019)
3. GIVEN Summary account number: not a valid packed number WHEN the authorization database unload processes these inputs THEN Nothing is written for this summary and the next summary is read. (PADBR-C03-AC-09; PADBR-BR-019)
4. GIVEN Summary account number: 12345; Details under the summary: 3 WHEN the authorization database unload processes these inputs THEN All 3 details are read; the 4th read returns 'GE' and detail reading for this account stops. (PADBR-C03-AC-10; PADBR-BR-020)
5. GIVEN Summary account number: not a valid packed number; Details under the summary: 2 WHEN the authorization database unload processes these inputs THEN None of the details are read or unloaded for this summary. (PADBR-C03-AC-11; PADBR-BR-020)

### Requirement 9: PADBR-REQ-F-021 (design note)

**Business need (PADBR-C03-N-02):** The system shall hold one authorization summary per record in the summary extract, and in the detail extract each authorization detail together with its parent summary's account number, so that every detail can be put back under its summary on restore.

**As built today:** When an authorization detail is read successfully, the system shall write one 206-byte record to the detail unload file (OUTFIL2) made of the parent summary's account number (6-byte packed key) followed by the 200-byte detail image.

#### Acceptance criteria

1. When an authorization detail is read successfully, the system shall write one 206-byte record to the detail unload file (OUTFIL2) made of the parent summary's account number (6-byte packed key) followed by the 200-byte detail image. (rules PADBR-BR-021)
2. GIVEN Summary account number: 12345; Details read: 3 WHEN the authorization database unload processes these inputs THEN 3 records are written to the detail unload file, each starting with account key 12345 followed by the detail data. (PADBR-C03-AC-12; PADBR-BR-021)

### Requirement 10: PADBR-REQ-F-022 (error handling)

**Business need (PADBR-C03-N-06):** The system shall stop the extract with return code 16 and report the failure, with the status and key involved, when an extract file cannot be opened or the database returns an unexpected status while reading summaries or details.

**As built today:** If reading the next summary returns any status other than blank or 'GB', then the system shall display 'AUTH SUM GN FAILED :' with the status and 'KEY FEEDBACK AREA :' with the key, display 'IMSUNLOD ABENDING ...', set return code 16 and stop.

#### Acceptance criteria

1. If reading the next summary returns any status other than blank or 'GB', then the system shall display 'AUTH SUM GN FAILED :' with the status and 'KEY FEEDBACK AREA :' with the key, display 'IMSUNLOD ABENDING ...', set return code 16 and stop. (rules PADBR-BR-022)
2. GIVEN The extract is reading pending authorization summaries WHEN Reading the next summary returns a status other than blank or 'GB' (for example 'AI') THEN 'AUTH SUM GN FAILED :' is displayed with the status, 'KEY FEEDBACK AREA :' is displayed with the key, 'IMSUNLOD ABENDING ...' is displayed, the return code is set to 16 and the extract stops (PADBR-C03-AC-13; PADBR-BR-022)

### Requirement 11: PADBR-REQ-F-023 (error handling)

**Business need (PADBR-C03-N-06):** The system shall stop the extract with return code 16 and report the failure, with the status and key involved, when an extract file cannot be opened or the database returns an unexpected status while reading summaries or details.

**As built today:** If reading the next detail under a summary returns any status other than blank or 'GE', then the system shall display 'GNP CALL FAILED :' with the status and 'KFB AREA IN CHILD:' with the key, display 'IMSUNLOD ABENDING ...', set return code 16 and stop.

#### Acceptance criteria

1. If reading the next detail under a summary returns any status other than blank or 'GE', then the system shall display 'GNP CALL FAILED :' with the status and 'KFB AREA IN CHILD:' with the key, display 'IMSUNLOD ABENDING ...', set return code 16 and stop. (rules PADBR-BR-023)
2. GIVEN The extract is reading the details under a summary with a numeric account ID WHEN Reading the next detail returns a status other than blank or 'GE' (for example 'AI') THEN 'GNP CALL FAILED :' is displayed with the status, 'KFB AREA IN CHILD:' is displayed with the key, 'IMSUNLOD ABENDING ...' is displayed, the return code is set to 16 and the extract stops (PADBR-C03-AC-14; PADBR-BR-023)

### Requirement 12: PADBR-REQ-F-024 (error handling)

**Business need (PADBR-C03-N-06):** The system shall stop the extract with return code 16 and report the failure, with the status and key involved, when an extract file cannot be opened or the database returns an unexpected status while reading summaries or details.

**As built today:** If opening either unload file returns a status other than blank or '00', then the system shall display 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:' with the status, set return code 16 and stop.

#### Acceptance criteria

1. If opening either unload file returns a status other than blank or '00', then the system shall display 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:' with the status, set return code 16 and stop. (rules PADBR-BR-024)
2. GIVEN The extract is starting WHEN Opening the summary extract file returns status '35' (or opening the detail extract file returns a status other than blank or '00') THEN 'ERROR IN OPENING OPFILE1:' (or 'ERROR IN OPENING OPFILE2:' for the detail file) is displayed with the status, the return code is set to 16 and the extract stops (PADBR-C03-AC-15; PADBR-BR-024)

## Screens and components

No screens: it runs as scheduled job.

## Data models

- CIPAUDTY (working storage of PAUDBUNL): see data-contracts.md.
- CIPAUSMY (working storage of PAUDBUNL): see data-contracts.md.
- IMSFUNCS (working storage of PAUDBUNL): see data-contracts.md.
- PAUTBPCB (working storage of PAUDBUNL): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| PADBR-BR-012 | Run pending authorization database extract program | design note | THE pending authorization database extract job SHALL run the extract program (PAUDBUNL) as an IMS batch job with program specification PAUTBUNL, reading the pending authorization database and its index read-only (summaries and their details), and writing the root and child extract files. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:38-46, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-59, app/app-authorization-ims-db2-mq/ims/PAUTBUNL.PSB:18-21, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:158-166 |
| PADBR-BR-013 | Create the pending authorization root extract | design note | THE pending authorization database extract job SHALL first delete the previous root extract file (AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO) and then create it again as fixed-length 100-byte records holding one authorization summary per record. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-34, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-51, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:26-29, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:43-44 |
| PADBR-BR-014 | Create the pending authorization child extract | design note | THE pending authorization database extract job SHALL first delete the previous child extract file (AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO) and then create it again as fixed-length 206-byte records, each holding the parent account number (6 bytes packed) followed by a 200-byte authorization detail. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-36, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:53-56, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:32-35, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:45-48 |
| PADBR-BR-015 | Create the pending authorization root extract | error handling | WHEN the extract step ends normally, THE job SHALL catalog the root extract file; WHEN the step fails, THE job SHALL delete it. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-34, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-51, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:26-29, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:43-44 |
| PADBR-BR-016 | Create the pending authorization child extract | error handling | WHEN the extract step ends normally, THE job SHALL catalog the child extract file; WHEN the step fails, THE job SHALL delete it. | medium | app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:25-36, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:53-56, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:32-35, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:45-48 |
| PADBR-BR-017 | Drive summary unload until exhausted | design note | THE authorization database unload SHALL open both unload files once, then read pending authorization summaries one after another from the database until it reports the end of the database (status 'GB'), then close both files and end. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:186-200, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:273-283 |
| PADBR-BR-018 | Expiry-days and checkpoint parameters are declared but not applied in the unload | historical artifact | THE authorization database unload SHALL unload every pending authorization regardless of its age, applying no expiry filter and taking no checkpoints; the expiry-days, checkpoint-frequency and debug parameters, the day-of-year date and the 'RMAD' checkpoint ID are declared but never used because reading the parameters is commented out. | medium | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:55-59, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:88-90, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:119-130, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:176-179 |
| PADBR-BR-019 | Unload summary with numeric account | design note | WHEN the next pending authorization summary is read successfully and its account number is a valid number (PA-ACCT-ID IS NUMERIC), THE authorization database unload SHALL write the summary as a 100-byte record to the summary unload file (OUTFIL1) and then unload all of that summary's details. | medium | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:43-44, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:212-237, app/app-authorization-ims-db2-mq/jcl/UNLDPADB.JCL:48-50 |
| PADBR-BR-020 | Process details for valid summary | business rule | WHEN a pending authorization summary is read successfully and its account number is a valid number (PA-ACCT-ID IS NUMERIC), THE authorization database unload SHALL read every authorization detail under that summary, one after another, until the database reports no more details for it (status 'GE'). | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:45-48, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:223-238, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy:19 |
| PADBR-BR-021 | Write authorization detail extract record | design note | WHEN an authorization detail is read successfully, THE authorization database unload SHALL write one 206-byte record to the detail unload file (OUTFIL2) made of the parent summary's account number (6-byte packed key) followed by the 200-byte detail image. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:45-48, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:223-238, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:253-284, app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy:19 |
| PADBR-BR-022 | Unload terminates with return code 16 on any unexpected database status | error handling | WHEN reading the next summary returns any status other than blank or 'GB', THE authorization database unload SHALL display 'AUTH SUM GN FAILED :' with the status and 'KEY FEEDBACK AREA :' with the key, display 'IMSUNLOD ABENDING ...', set return code 16 and stop. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:186-200, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:273-283 |
| PADBR-BR-023 | Unload terminates with return code 16 on any unexpected database status | error handling | WHEN reading the next detail under a summary returns any status other than blank or 'GE', THE authorization database unload SHALL display 'GNP CALL FAILED :' with the status and 'KFB AREA IN CHILD:' with the key, display 'IMSUNLOD ABENDING ...', set return code 16 and stop. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:186-200, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:273-283 |
| PADBR-BR-024 | Unload terminates with return code 16 on any unexpected database status | error handling | WHEN opening either unload file returns a status other than blank or '00', THE authorization database unload SHALL display 'ERROR IN OPENING OPFILE1:' or 'ERROR IN OPENING OPFILE2:' with the status, set return code 16 and stop. | high | app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:157-170, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:186-200, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:207-247, app/app-authorization-ims-db2-mq/cbl/PAUDBUNL.CBL:273-283 |

### Worked examples

- PADBR-BR-012: job parameter = 'DLI,PAUDBUNL,PAUTBUNL,,,,,,,,,,,N' → IMS runs PAUDBUNL in batch, reading summary (PAUTSUM0) and detail (PAUTDTL1) segments without updating the database.
- PADBR-BR-013: previous root extract = exists from last run → It is deleted by the first step and a new empty 100-byte-record file is allocated for the extract.
- PADBR-BR-014: authorization detail = belongs to account 00000012345 → A 206-byte record is written: account 12345 packed in 6 bytes, then the 200-byte detail.
- PADBR-BR-015: extract step result = abends → AWS.M2.CARDDEMO.PAUTDB.ROOT.FILEO is deleted.
- PADBR-BR-016: extract step result = abends → AWS.M2.CARDDEMO.PAUTDB.CHILD.FILEO is deleted.
- PADBR-BR-017: Summaries in database = 2 → Both summaries are processed; the third read returns 'GB', both files are closed with message 'CLOSING THE FILE' and the job ends normally.
- PADBR-BR-018: Authorization age = 30 days → The authorization is unloaded like any other; no expiry check is made.
- PADBR-BR-019: Summary account number = 12345 → The summary is written to the summary unload file and its details are then read and unloaded.
- PADBR-BR-019: Summary account number = not a valid packed number → Nothing is written for this summary and the next summary is read.
- PADBR-BR-020: Summary account number = 12345; Details under the summary = 3 → All 3 details are read; the 4th read returns 'GE' and detail reading for this account stops.
- PADBR-BR-020: Summary account number = not a valid packed number; Details under the summary = 2 → None of the details are read or unloaded for this summary.
- PADBR-BR-021: Summary account number = 12345; Details read = 3 → 3 records are written to the detail unload file, each starting with account key 12345 followed by the detail data.

## Decision tables

#### Extract unload: summary read (PAUDBUNL)

| Summary read status | Account number (PA-ACCT-ID) is numeric | Unload action | Rule |
|---|---|---|---|
| blank | yes | Write 100-byte summary to OUTFIL1 and unload its details | PADBR-BR-019 |
| 'GB' | - | End of database: close both files and end | PADBR-BR-017 |
| other than blank or 'GB' | - | Display 'AUTH SUM GN FAILED :' and key, 'IMSUNLOD ABENDING ...', return code 16, stop | PADBR-BR-022 |
| blank | no | **Gap:** No rule says what the extract does with a summary read successfully whose account number is not numeric. | |

#### Extract unload: detail read (PAUDBUNL)

| Detail read status | Unload action | Rule |
|---|---|---|
| blank | Write 206-byte record (packed account key + 200-byte detail) to OUTFIL2 | PADBR-BR-021 |
| 'GE' | No more details for this summary; go on to next summary | PADBR-BR-020 |
| other than blank or 'GE' | Display 'GNP CALL FAILED :' and 'KFB AREA IN CHILD:', 'IMSUNLOD ABENDING ...', return code 16, stop | PADBR-BR-023 |


## Design notes

- PADBR-BR-012: A scheduled extract job with read-only access to pending authorization summaries and their details that writes two output files, the summary extract and the detail extract.
- PADBR-BR-013: The summary extract is recreated from scratch on every run (previous one removed first) and holds one fixed-format record per authorization summary, in the format the reload expects.
- PADBR-BR-014: The detail extract is recreated from scratch on every run and holds one fixed-format record per authorization detail, each prefixed with its parent account number as the key the reload uses to find the summary.
- PADBR-BR-017: Open both outputs once, stream every summary in database order until the end of the data, then close both outputs; a single sequential pass, no random access needed.
- PADBR-BR-019: For each summary whose account ID is a valid number, write the summary record and then iterate that summary's child details; summaries without a numeric account ID are skipped with their details.
- PADBR-BR-021: Each detail record written carries the parent summary's account number followed by the full authorization detail, so the reload can reattach it to its summary by a keyed lookup on account ID.

## Open questions

- SME-263: What exactly does the pending-authorization unload write to each output file? Is the root extract one record per summary, and is it the same file as the 'summary unload file'? Is the 'authorization extract file' that receives the detail records the same file as the child extract? (Authorization application / architecture team) On PADBR-BR-015, PADBR-BR-016, PADBR-BR-012, PADBR-BR-019, PADBR-BR-020, PADBR-BR-021, PADBR-BR-017.
- SME-264: During the pending-authorization unload, summaries with a non-numeric account number are skipped silently and none of their details are extracted. Should the new system report or count these skipped summaries? (Business operations) On PADBR-BR-015, PADBR-BR-016, PADBR-BR-012, PADBR-BR-020, PADBR-BR-021, PADBR-BR-017.
- SME-265: Should the pending-authorization unload be a full, unfiltered copy of the database, or should it apply the expiry-days cutoff and the checkpointing that its declared parameters suggest? (Batch operations lead) On PADBR-BR-018.
- SME-266: Beyond what is already documented, does the pending-authorization unload transform, filter or remap any summary or detail fields before writing them? Please confirm the full record-handling logic. (Authorization application team) On PADBR-BR-015, PADBR-BR-016, PADBR-BR-012, PADBR-BR-019, PADBR-BR-017.
- SME-267: When the pending-authorization unload cannot prepare its output files or gets an unexpected database status, how should it fail, and what completion code should it signal? (Batch operations team) On PADBR-BR-015, PADBR-BR-016, PADBR-BR-012, PADBR-BR-019, PADBR-BR-017.
- SME-268: Please confirm this unload rule: after a summary with a numeric account number has been written, all of that summary's detail records are read from the authorization detail store until there are none left. (Authorization application team) On PADBR-BR-015, PADBR-BR-016, PADBR-BR-012, PADBR-BR-019, PADBR-BR-017.
- DEF-012: Confirm this is deliberate: A summary whose account number is not a valid number is silently skipped: neither the summary nor any of its details are written to the unload files, and no message or count records the omission, so the backup can lose data unnoticed. (Subject-matter expert) On PADBR-BR-020, PADBR-BR-021.
- DEF-090: Is this intended? Errors when closing the unload files are only displayed ('ERROR IN CLOSING 1ST FILE:' / '2ND FILE:') and the job still ends with return code 0, unlike open errors, which abend with 16; also an IMS warning status 'FW', which the program defines as OK, would be treated as a failure. (Subject-matter expert) On PADBR-BR-017, PADBR-BR-024.
- DEF-139: Is this intended? The clean-up step deletes the previous extract with DISP=(OLD,DELETE,DELETE), so if the file does not exist (first run, or after a failed run deleted it) the job fails at allocation instead of skipping the delete. (Subject-matter expert) On PADBR-BR-015.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (16 in all).
