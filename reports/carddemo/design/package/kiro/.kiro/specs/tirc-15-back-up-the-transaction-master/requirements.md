# Requirements: Back up the transaction master (TIRC-C15)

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
