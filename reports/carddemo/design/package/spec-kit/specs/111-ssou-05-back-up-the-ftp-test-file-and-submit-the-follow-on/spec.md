# Feature specification: Back up the FTP test file and submit the follow-on job

**Feature:** SSOU-C05 · System Setup and Operational Utilities · System Configuration Migration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (SSOU-C05)

As a system operator, I want to back up the FTP test file and automatically submit a follow-on job that replicates the backup, so that chained job submission through the internal reader can be exercised.

Backs up the FTP test file and then starts a follow-on job that copies the backup again, so that operators can show that one job can start another. It serves system operators. The follow-on job must always be started, even when the backup step fails, and every record of the backup must reach the second copy.

**Acceptance scenarios:**

1. **Given** FTP test file: AWS.M2.CARDEMO.FTP.TEST with 10 records, **when** the FTP Test File Backup processes these inputs, **then** The 10 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP. (SSOU-C05-AC-01)
2. **Given** Library member: AWS.M2.CARDDEMO.JCL(INTRDRJ2), **when** the Chained Job Submission processes these inputs, **then** The INTRDRJ2 job definition is sent to the internal reader and runs as a separate job. (SSOU-C05-AC-02)
3. **Given** Backup step return code: 12, **when** the Chained Job Submission processes these inputs, **then** INTRDRJ2 is still submitted. (SSOU-C05-AC-03)
4. **Given** AWS.M2.CARDEMO.FTP.TEST.BKUP: 120 records; AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR: already catalogued, **when** the FTP test backup replication processes these inputs, **then** The 120 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR. (SSOU-C05-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SSOU-C05-N-01**: The system shall keep a backup copy of every record of the FTP test file. (restates SSOU-REQ-F-008)
- **SSOU-C05-N-02**: The system shall start the stored follow-on job (INTRDRJ2) automatically as a new job when the backup job runs, whatever the outcome of the backup step. (restates SSOU-REQ-F-009, SSOU-REQ-F-010)
- **SSOU-C05-N-03**: The system shall, when the follow-on job runs, make a second copy of every record of the FTP test backup. (restates SSOU-REQ-F-011)

## Requirements

### Functional requirements

- **SSOU-REQ-F-008** (design note): The system shall keep a backup copy of every record of the FTP test file. *As built today:* The system shall copy the records of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) into the existing FTP test backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP), with both files opened in shared mode. Rules: SSOU-BR-009.
- **SSOU-REQ-F-009** (design note): The system shall start the stored follow-on job (INTRDRJ2) automatically as a new job when the backup job runs, whatever the outcome of the backup step. *As built today:* The system shall copy the stored job definition INTRDRJ2 from the card-demo job library (AWS.M2.CARDDEMO.JCL), read in shared mode, to the internal reader as 80-byte records under output class A, so that the definition is submitted as a new job. Rules: SSOU-BR-010.
- **SSOU-REQ-F-010** (design note): The system shall start the stored follow-on job (INTRDRJ2) automatically as a new job when the backup job runs, whatever the outcome of the backup step. *As built today:* The system shall submit the follow-on job whatever the outcome of the earlier FTP test file backup step. Rules: SSOU-BR-011.
- **SSOU-REQ-F-011** (design note): The system shall, when the follow-on job runs, make a second copy of every record of the FTP test backup. *As built today:* When the internal-reader test job runs, the system shall copy every record of the FTP test backup (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the existing internal-reader copy (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR), opening both datasets for shared access. Rules: SSOU-BR-012.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SSOU-BR-009 | Back up the FTP test file | design note | THE FTP Test File Backup SHALL copy the records of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) into the existing FTP test backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP), with both files opened in shared mode. | medium | app/jcl/INTRDRJ1.JCL:6-11 |
| SSOU-BR-010 | Submit the follow-on job definition | design note | THE Chained Job Submission SHALL copy the stored job definition INTRDRJ2 from the card-demo job library (AWS.M2.CARDDEMO.JCL), read in shared mode, to the internal reader as 80-byte records under output class A, so that the definition is submitted as a new job. | medium | app/jcl/INTRDRJ1.JCL:14-18, app/jcl/INTRDRJ1.JCL:4, app/jcl/INTRDRJ2.JCL:1 |
| SSOU-BR-011 | Submit the follow-on job definition | design note | THE Chained Job Submission SHALL submit the follow-on job whatever the outcome of the earlier FTP test file backup step, because the submission step has no condition on earlier return codes. | medium | app/jcl/INTRDRJ1.JCL:14-18, app/jcl/INTRDRJ1.JCL:4, app/jcl/INTRDRJ2.JCL:1 |
| SSOU-BR-012 | Copy FTP test backup to internal-reader dataset | design note | WHEN the internal-reader test job runs, THE FTP test backup replication SHALL copy every record of the FTP test backup (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the existing internal-reader copy (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR), opening both datasets for shared access. | medium | app/jcl/INTRDRJ2.JCL:7-13, app/jcl/INTRDRJ1.JCL:14-18 |

### Key entities

None found in the source.

### Needs clarification

- SME-252: The backup of the FTP test file is described as starting another job, but its backup step does not start one. Should the new backup start a follow-on job, and if so, which one? (Batch operations team) On SSOU-BR-009.
- SME-253: When the FTP test file is backed up into the existing backup file, should it replace what the backup already holds or add to it? (Batch operations team) On SSOU-BR-009.
- SME-254: While the FTP test file is being backed up, other jobs can still update the file or its backup. Is that acceptable, given that it could produce an inconsistent backup? (Batch operations team) On SSOU-BR-009.
- SME-255: The follow-on job is submitted with output class A. What does class A mean for scheduling or for handling the job's output, and must the new scheduler keep an equivalent setting? (Batch operations team) On SSOU-BR-011.
- SME-256: What business result does the follow-on job INTRDRJ2 deliver? Should the new system run it as a scheduler dependency instead of submitting it from a stored job definition? (Batch operations team) On SSOU-BR-011.
- SME-257: The INTRDRJ2 job's description says it creates files for the IMS DEMODB database and its DEMODX index, but all it does is copy the FTP test backup file. Which is its real purpose, and should the new system keep only the copy? (Batch operations team) On SSOU-BR-012.
- SME-258: Other jobs can use both files while the FTP test backup is copied to the FTP backup reader file. Is that acceptable, or must readers be kept from seeing a half-finished copy? (Batch operations team) On SSOU-BR-012.
- DEF-150: Is this intended? The job's header comment says it creates the physical VSAM file for IMS DEMODB and index DEMODX, but the only step copies the FTP test backup; the comment looks copied from another job. (Subject-matter expert) On SSOU-BR-012.

### Decision table gaps

None.
