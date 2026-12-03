# Requirements: Reload pending authorization summaries into the database (PADBR-C04)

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
