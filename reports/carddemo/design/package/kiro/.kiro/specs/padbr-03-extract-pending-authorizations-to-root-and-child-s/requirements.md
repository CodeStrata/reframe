# Requirements: Extract pending authorizations to root and child sequential files (PADBR-C03)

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
