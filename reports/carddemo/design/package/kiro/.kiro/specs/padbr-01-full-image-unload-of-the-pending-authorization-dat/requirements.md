# Requirements: Full image unload of the pending authorization database (PADBR-C01)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Pending Authorization Database Backup and Restore · runs as scheduled job · risk medium

## Introduction

Operations staff run this scheduled job to take a full backup of the pending authorization database, with its index, into one backup file before maintenance or migration. Each run replaces the previous backup. It must never leave a partial backup in place: a backup is kept only when the run finishes normally, and is removed if the run fails.

**User story:** As an operations team member, I want to unload the whole pending authorization database and its index to one unload file, so that I have a backup of all pending authorization records before maintenance or migration.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **PADBR-C01-N-01**: The system shall produce a complete backup of every pending authorization record, while the database stays available to other work. (restates PADBR-REQ-F-001)
- **PADBR-C01-N-02**: The system shall replace the previous backup with each new one, keep the new backup only when the backup run ends normally, and discard it if the run fails, so that a partial backup is never kept. (restates PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004)

## Requirements

### Requirement 1: PADBR-REQ-F-001 (design note)

**Business need (PADBR-C01-N-01):** The system shall produce a complete backup of every pending authorization record, while the database stays available to other work.

**As built today:** The system shall run the IMS database unload utility (DFSURGU0, parameters 'ULU,DFSURGU0,DBPAUTP0') to read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode and write every record to the unload file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0.

#### Acceptance criteria

1. The system shall run the IMS database unload utility (DFSURGU0, parameters 'ULU,DFSURGU0,DBPAUTP0') to read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode and write every record to the unload file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0. (rules PADBR-BR-001)
2. GIVEN pending authorization database: 200 account summaries with their authorization details WHEN the Pending Authorization Database Unload job processes these inputs THEN The unload file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0 holds an unloaded copy of all 200 summaries and their details. (PADBR-C01-AC-01; PADBR-BR-001)

### Requirement 2: PADBR-REQ-F-002 (error handling)

**Business need (PADBR-C01-N-02):** The system shall replace the previous backup with each new one, keep the new backup only when the backup run ends normally, and discard it if the run fails, so that a partial backup is never kept.

**As built today:** The system shall first delete any earlier unload file and then create the new unload file with variable-length records of up to 27990 bytes.

#### Acceptance criteria

1. The system shall first delete any earlier unload file and then create the new unload file with variable-length records of up to 27990 bytes. (rules PADBR-BR-002)
2. GIVEN unload step outcome: ends normally; earlier unload file: exists from last run WHEN the Pending Authorization Database Unload job processes these inputs THEN The earlier file was removed by the first step and the new unload file is catalogued. (PADBR-C01-AC-03; PADBR-BR-002)

### Requirement 3: PADBR-REQ-F-003 (error handling)

**Business need (PADBR-C01-N-02):** The system shall replace the previous backup with each new one, keep the new backup only when the backup run ends normally, and discard it if the run fails, so that a partial backup is never kept.

**As built today:** When the unload step ends normally, the system shall keep and catalogue the unload file.

#### Acceptance criteria

1. When the unload step ends normally, the system shall keep and catalogue the unload file. (rules PADBR-BR-002)
2. GIVEN unload step outcome: ends normally; earlier unload file: exists from last run WHEN the Pending Authorization Database Unload job processes these inputs THEN The earlier file was removed by the first step and the new unload file is catalogued. (PADBR-C01-AC-03; PADBR-BR-002)

### Requirement 4: PADBR-REQ-F-004 (error handling)

**Business need (PADBR-C01-N-02):** The system shall replace the previous backup with each new one, keep the new backup only when the backup run ends normally, and discard it if the run fails, so that a partial backup is never kept.

**As built today:** If the unload step fails, then the system shall delete the unload file.

#### Acceptance criteria

1. If the unload step fails, then the system shall delete the unload file. (rules PADBR-BR-002)
2. GIVEN unload step outcome: abends WHEN the Pending Authorization Database Unload job processes these inputs THEN The partly written unload file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0 is deleted, not catalogued. (PADBR-C01-AC-02; PADBR-BR-002)
