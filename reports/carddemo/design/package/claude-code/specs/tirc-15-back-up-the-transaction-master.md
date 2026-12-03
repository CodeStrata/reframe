# Back up the transaction master (TIRC-C15)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as scheduled job · risk high

## Introduction

For operations, a scheduled job copies every transaction into a new point-in-time backup. Online use of the transactions continues while the copy runs. The backup must hold every transaction, and a failed copy must never be kept as a backup.

**User story:** As an operations user, I want every transaction master record copied into a new backup generation, so that a point-in-time copy of transactions is available.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C15-N-01**: The system shall take a complete point-in-time backup of every transaction, without blocking other use of the transactions, and keep it as a new backup version. (restates TIRC-REQ-F-151)
- **TIRC-C15-N-02**: The system shall keep a new transaction backup only when the copy completes normally, and shall discard it when the copy fails. (restates TIRC-REQ-F-152, TIRC-REQ-F-153)

## Requirements

### Requirement 1: TIRC-REQ-F-151 (design note)

**Business need (TIRC-C15-N-01):** The system shall take a complete point-in-time backup of every transaction, without blocking other use of the transactions, and keep it as a new backup version.

**As built today:** The system shall copy every record of the transaction master file, read in shared mode, into a new generation of the transaction backup of fixed-length 350-byte records, using the copy instruction REPROCT from the control library.

#### Acceptance criteria

1. The system shall copy every record of the transaction master file, read in shared mode, into a new generation of the transaction backup of fixed-length 350-byte records, using the copy instruction REPROCT from the control library. (rules TIRC-BR-149)
2. GIVEN Transaction master records: 1,200; Latest backup generation: G0004V00 WHEN the Transaction Backup test job processes these inputs THEN A new backup generation G0005V00 is created holding the same 1,200 records, each 350 bytes long. (TIRC-C15-AC-01; TIRC-BR-149)

### Requirement 2: TIRC-REQ-F-152 (error handling)

**Business need (TIRC-C15-N-02):** The system shall keep a new transaction backup only when the copy completes normally, and shall discard it when the copy fails.

**As built today:** When the backup copy step ends normally, the system shall catalog the new backup generation.

#### Acceptance criteria

1. When the backup copy step ends normally, the system shall catalog the new backup generation. (rules TIRC-BR-150)
2. GIVEN Copy step outcome: ends normally WHEN the Transaction Backup test job processes these inputs THEN The new generation of AWS.M2.CARDDEMO.TRANSACT.BKUP is cataloged and kept. (TIRC-C15-AC-02; TIRC-BR-150)

### Requirement 3: TIRC-REQ-F-153 (error handling)

**Business need (TIRC-C15-N-02):** The system shall keep a new transaction backup only when the copy completes normally, and shall discard it when the copy fails.

**As built today:** If the backup copy step fails, then the system shall delete the new backup generation.

#### Acceptance criteria

1. If the backup copy step fails, then the system shall delete the new backup generation. (rules TIRC-BR-150)
2. GIVEN Copy step outcome: abends WHEN the Transaction Backup test job processes these inputs THEN The new generation is deleted and no new backup is kept. (TIRC-C15-AC-03; TIRC-BR-150)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-149 | Back up transaction master to new generation | design note | THE Transaction Backup test job SHALL copy every record of the transaction master file (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS), read in shared mode, into a new generation of the transaction backup (AWS.M2.CARDDEMO.TRANSACT.BKUP) of fixed-length 350-byte records, using the copy instruction (REPROCT) from the control library AWS.M2.CARDDEMO.CNTL. | medium | samples/jcl/REPRTEST.jcl:22-33, app/proc/REPROC.prc:21-28, app/ctl/REPROCT.ctl:15, app/app-transaction-type-db2/ctl/REPROCT.ctl:15 |
| TIRC-BR-150 | Back up transaction master to new generation | error handling | WHEN the copy step ends normally, THE Transaction Backup test job SHALL catalog the new backup generation, and WHEN the step fails, THE job SHALL delete the new generation. | medium | samples/jcl/REPRTEST.jcl:22-33, app/proc/REPROC.prc:21-28, app/ctl/REPROCT.ctl:15, app/app-transaction-type-db2/ctl/REPROCT.ctl:15 |

### Worked examples

- TIRC-BR-149: Transaction master records = 1,200; Latest backup generation = G0004V00 → A new backup generation G0005V00 is created holding the same 1,200 records, each 350 bytes long.
- TIRC-BR-150: Copy step outcome = ends normally → The new generation of AWS.M2.CARDDEMO.TRANSACT.BKUP is cataloged and kept.
- TIRC-BR-150: Copy step outcome = abends → The new generation is deleted and no new backup is kept.

## Decision tables

None.

## Design notes

- TIRC-BR-149: A scheduled full export of the transaction store. It reads every transaction while other readers and writers keep working, and writes them in the full transaction record layout to a new, versioned backup that sits beside the earlier versions.

## Open questions

- SME-272: Must the new transaction backup keep the fixed-length 350-byte record layout (for example, for restore processes), or may it use a format native to the new platform? (Data architecture team) On TIRC-BR-150.
- SME-273: How many versions of the transaction backup file should be kept, and when should older versions be removed? (Batch operations team) On TIRC-BR-150.
- SME-274: If the target platform provides managed backups of the transaction master data, should those replace this backup job instead of migrating it? (Platform engineering team) On TIRC-BR-150.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).
