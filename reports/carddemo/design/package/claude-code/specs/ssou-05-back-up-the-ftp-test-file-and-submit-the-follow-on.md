# Back up the FTP test file and submit the follow-on job (SSOU-C05)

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

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SSOU-BR-009 | Back up the FTP test file | design note | THE FTP Test File Backup SHALL copy the records of the FTP test file (AWS.M2.CARDEMO.FTP.TEST) into the existing FTP test backup file (AWS.M2.CARDEMO.FTP.TEST.BKUP), with both files opened in shared mode. | medium | app/jcl/INTRDRJ1.JCL:6-11 |
| SSOU-BR-010 | Submit the follow-on job definition | design note | THE Chained Job Submission SHALL copy the stored job definition INTRDRJ2 from the card-demo job library (AWS.M2.CARDDEMO.JCL), read in shared mode, to the internal reader as 80-byte records under output class A, so that the definition is submitted as a new job. | medium | app/jcl/INTRDRJ1.JCL:14-18, app/jcl/INTRDRJ1.JCL:4, app/jcl/INTRDRJ2.JCL:1 |
| SSOU-BR-011 | Submit the follow-on job definition | design note | THE Chained Job Submission SHALL submit the follow-on job whatever the outcome of the earlier FTP test file backup step, because the submission step has no condition on earlier return codes. | medium | app/jcl/INTRDRJ1.JCL:14-18, app/jcl/INTRDRJ1.JCL:4, app/jcl/INTRDRJ2.JCL:1 |
| SSOU-BR-012 | Copy FTP test backup to internal-reader dataset | design note | WHEN the internal-reader test job runs, THE FTP test backup replication SHALL copy every record of the FTP test backup (AWS.M2.CARDEMO.FTP.TEST.BKUP) into the existing internal-reader copy (AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR), opening both datasets for shared access. | medium | app/jcl/INTRDRJ2.JCL:7-13, app/jcl/INTRDRJ1.JCL:14-18 |

### Worked examples

- SSOU-BR-009: FTP test file = AWS.M2.CARDEMO.FTP.TEST with 10 records → The 10 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP.
- SSOU-BR-010: Library member = AWS.M2.CARDDEMO.JCL(INTRDRJ2) → The INTRDRJ2 job definition is sent to the internal reader and runs as a separate job.
- SSOU-BR-011: Backup step return code = 12 → INTRDRJ2 is still submitted.
- SSOU-BR-012: AWS.M2.CARDEMO.FTP.TEST.BKUP = 120 records; AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR = already catalogued → The 120 records are copied into AWS.M2.CARDEMO.FTP.TEST.BKUP.INTRDR.

## Decision tables

None.

## Design notes

- SSOU-BR-009: A file-copy step that writes every record of the FTP test file into the existing backup location, such as an object-store key or file, without blocking other readers. It reports how many records it copied.
- SSOU-BR-010: Job chaining in the scheduler or workflow engine: the backup job triggers the named follow-on job definition (INTRDRJ2) as a new, separately tracked run, instead of writing job text to a submission queue.
- SSOU-BR-011: The trigger for the follow-on job is unconditional: it fires on success or failure of the backup step, for example an 'always' or 'on completion' dependency rather than 'on success'.
- SSOU-BR-012: A file-copy step in the follow-on job that writes every record of the FTP test backup into the existing second-copy location, without blocking other readers. It reports how many records it copied.

## Open questions

- SME-252: The backup of the FTP test file is described as starting another job, but its backup step does not start one. Should the new backup start a follow-on job, and if so, which one? (Batch operations team) On SSOU-BR-009.
- SME-253: When the FTP test file is backed up into the existing backup file, should it replace what the backup already holds or add to it? (Batch operations team) On SSOU-BR-009.
- SME-254: While the FTP test file is being backed up, other jobs can still update the file or its backup. Is that acceptable, given that it could produce an inconsistent backup? (Batch operations team) On SSOU-BR-009.
- SME-255: The follow-on job is submitted with output class A. What does class A mean for scheduling or for handling the job's output, and must the new scheduler keep an equivalent setting? (Batch operations team) On SSOU-BR-011.
- SME-256: What business result does the follow-on job INTRDRJ2 deliver? Should the new system run it as a scheduler dependency instead of submitting it from a stored job definition? (Batch operations team) On SSOU-BR-011.
- SME-257: The INTRDRJ2 job's description says it creates files for the IMS DEMODB database and its DEMODX index, but all it does is copy the FTP test backup file. Which is its real purpose, and should the new system keep only the copy? (Batch operations team) On SSOU-BR-012.
- SME-258: Other jobs can use both files while the FTP test backup is copied to the FTP backup reader file. Is that acceptable, or must readers be kept from seeing a half-finished copy? (Batch operations team) On SSOU-BR-012.
- DEF-150: Is this intended? The job's header comment says it creates the physical VSAM file for IMS DEMODB and index DEMODX, but the only step copies the FTP test backup; the comment looks copied from another job. (Subject-matter expert) On SSOU-BR-012.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (4 in all).
