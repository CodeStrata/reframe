# Requirements: Back up the FTP test file and submit the follow-on job (SSOU-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · System Setup and Operational Utilities · runs as scheduled job · risk low

## Introduction

Backs up the FTP test file and then starts a follow-on job that copies the backup again, so that operators can show that one job can start another. It serves system operators. The follow-on job must always be started, even when the backup step fails, and every record of the backup must reach the second copy.

**User story:** As a system operator, I want to back up the FTP test file and automatically submit a follow-on job that replicates the backup, so that chained job submission through the internal reader can be exercised.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SSOU-C05-N-01**: The system shall keep a backup copy of every record of the FTP test file. (restates SSOU-REQ-F-008)
- **SSOU-C05-N-02**: The system shall start the stored follow-on job (INTRDRJ2) automatically as a new job when the backup job runs, whatever the outcome of the backup step. (restates SSOU-REQ-F-009, SSOU-REQ-F-010)
- **SSOU-C05-N-03**: The system shall, when the follow-on job runs, make a second copy of every record of the FTP test backup. (restates SSOU-REQ-F-011)

## Requirements

### Requirement 1: SSOU-REQ-F-008 (design note)

**Business need (SSOU-C05-N-01):** The system shall keep a backup copy of every record of the FTP test file.

**As built today:** The system shall copy the records of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) into the existing FTP test backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP), with both files opened in shared mode.

#### Acceptance criteria

1. The system shall copy the records of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) into the existing FTP test backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP), with both files opened in shared mode. (rules SSOU-BR-009)
2. GIVEN FTP test file: AWS.M2.CARDEMO.FTP.TEST with 10 records WHEN the FTP Test File Backup processes these inputs THEN The 10 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP. (SSOU-C05-AC-01; SSOU-BR-009)

### Requirement 2: SSOU-REQ-F-009 (design note)

**Business need (SSOU-C05-N-02):** The system shall start the stored follow-on job (INTRDRJ2) automatically as a new job when the backup job runs, whatever the outcome of the backup step.

**As built today:** The system shall copy the stored job definition INTRDRJ2 from the card-demo job library (AWS.M2.CARDDEMO.JCL), read in shared mode, to the internal reader as 80-byte records under output class A, so that the definition is submitted as a new job.

#### Acceptance criteria

1. The system shall copy the stored job definition INTRDRJ2 from the card-demo job library (AWS.M2.CARDDEMO.JCL), read in shared mode, to the internal reader as 80-byte records under output class A, so that the definition is submitted as a new job. (rules SSOU-BR-010)
2. GIVEN Library member: AWS.M2.CARDDEMO.JCL(INTRDRJ2) WHEN the Chained Job Submission processes these inputs THEN The INTRDRJ2 job definition is sent to the internal reader and runs as a separate job. (SSOU-C05-AC-02; SSOU-BR-010)

### Requirement 3: SSOU-REQ-F-010 (design note)

**Business need (SSOU-C05-N-02):** The system shall start the stored follow-on job (INTRDRJ2) automatically as a new job when the backup job runs, whatever the outcome of the backup step.

**As built today:** The system shall submit the follow-on job whatever the outcome of the earlier FTP test file backup step.

#### Acceptance criteria

1. The system shall submit the follow-on job whatever the outcome of the earlier FTP test file backup step. (rules SSOU-BR-011)
2. GIVEN Backup step return code: 12 WHEN the Chained Job Submission processes these inputs THEN INTRDRJ2 is still submitted. (SSOU-C05-AC-03; SSOU-BR-011)

### Requirement 4: SSOU-REQ-F-011 (design note)

**Business need (SSOU-C05-N-03):** The system shall, when the follow-on job runs, make a second copy of every record of the FTP test backup.

**As built today:** When the internal-reader test job runs, the system shall copy every record of the FTP test backup (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the existing internal-reader copy (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR), opening both datasets for shared access.

#### Acceptance criteria

1. When the internal-reader test job runs, the system shall copy every record of the FTP test backup (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the existing internal-reader copy (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR), opening both datasets for shared access. (rules SSOU-BR-012)
2. GIVEN AWS.M2.CARDEMO.FTP.TEST.BKUP: 120 records; AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR: already catalogued WHEN the FTP test backup replication processes these inputs THEN The 120 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR. (SSOU-C05-AC-04; SSOU-BR-012)
