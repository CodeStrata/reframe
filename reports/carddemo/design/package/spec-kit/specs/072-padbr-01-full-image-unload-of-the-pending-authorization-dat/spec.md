# Feature specification: Full image unload of the pending authorization database

**Feature:** PADBR-C01 · Pending Authorization Database Backup and Restore · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (PADBR-C01)

As an operations team member, I want to unload the whole pending authorization database and its index to one unload file, so that I have a backup of all pending authorization records before maintenance or migration.

Operations staff run this scheduled job to take a full backup of the pending authorization database, with its index, into one backup file before maintenance or migration. Each run replaces the previous backup. It must never leave a partial backup in place: a backup is kept only when the run finishes normally, and is removed if the run fails.

**Acceptance scenarios:**

1. **Given** pending authorization database: 200 account summaries with their authorization details, **when** the Pending Authorization Database Unload job processes these inputs, **then** The unload file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0 holds an unloaded copy of all 200 summaries and their details. (PADBR-C01-AC-01)
2. **Given** unload step outcome: abends, **when** the Pending Authorization Database Unload job processes these inputs, **then** The partly written unload file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0 is deleted, not catalogued. (PADBR-C01-AC-02)
3. **Given** unload step outcome: ends normally; earlier unload file: exists from last run, **when** the Pending Authorization Database Unload job processes these inputs, **then** The earlier file was removed by the first step and the new unload file is catalogued. (PADBR-C01-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **PADBR-C01-N-01**: The system shall produce a complete backup of every pending authorization record, while the database stays available to other work. (restates PADBR-REQ-F-001)
- **PADBR-C01-N-02**: The system shall replace the previous backup with each new one, keep the new backup only when the backup run ends normally, and discard it if the run fails, so that a partial backup is never kept. (restates PADBR-REQ-F-002, PADBR-REQ-F-003, PADBR-REQ-F-004)

## Requirements

### Functional requirements

- **PADBR-REQ-F-001** (design note): The system shall produce a complete backup of every pending authorization record, while the database stays available to other work. *As built today:* The system shall run the IMS database unload utility (DFSURGU0, parameters 'ULU,DFSURGU0,DBPAUTP0') to read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode and write every record to the unload file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0. Rules: PADBR-BR-001.
- **PADBR-REQ-F-002** (error handling): The system shall replace the previous backup with each new one, keep the new backup only when the backup run ends normally, and discard it if the run fails, so that a partial backup is never kept. *As built today:* The system shall first delete any earlier unload file and then create the new unload file with variable-length records of up to 27990 bytes. Rules: PADBR-BR-002.
- **PADBR-REQ-F-003** (error handling): The system shall replace the previous backup with each new one, keep the new backup only when the backup run ends normally, and discard it if the run fails, so that a partial backup is never kept. *As built today:* When the unload step ends normally, the system shall keep and catalogue the unload file. Rules: PADBR-BR-002.
- **PADBR-REQ-F-004** (error handling): The system shall replace the previous backup with each new one, keep the new backup only when the backup run ends normally, and discard it if the run fails, so that a partial backup is never kept. *As built today:* If the unload step fails, then the system shall delete the unload file. Rules: PADBR-BR-002.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| PADBR-BR-001 | Unload the pending authorization database | design note | THE Pending Authorization Database Unload job SHALL run the IMS database unload utility (DFSURGU0, parameters 'ULU,DFSURGU0,DBPAUTP0') to read the pending authorization database (OEM.IMS.IMSP.PAUTHDB) and its index (OEM.IMS.IMSP.PAUTHDBX) in shared mode and write every record to the unload file AWS.M2.CARDDEMO.IMSDATA.DBPAUTP0. | medium | app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:7-10, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:15-16, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:25-32, app/app-authorization-ims-db2-mq/ims/DBPAUTP0.dbd:18-20 |
| PADBR-BR-002 | Unload the pending authorization database | error handling | THE Pending Authorization Database Unload job SHALL first delete any earlier unload file, then create the new unload file with variable-length records of up to 27990 bytes, keep and catalogue it when the unload step ends normally, and delete it when the step fails. | medium | app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:7-10, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:15-16, app/app-authorization-ims-db2-mq/jcl/DBPAUTP0.jcl:25-32, app/app-authorization-ims-db2-mq/ims/DBPAUTP0.dbd:18-20 |

### Key entities

None found in the source.

### Needs clarification

- SME-229: The unload file for the authorization database allows records of up to 27,990 bytes. Is that a business limit the new unload output must keep, or only a side effect of how the old system stored data? (Data migration team) On PADBR-BR-002.
- SME-230: Other users can keep updating the pending authorization database while it is being unloaded. Must the unload be a consistent copy from a single point in time, or is a copy taken while updates continue acceptable? (Authorization application owner) On PADBR-BR-002.

### Decision table gaps

None.
