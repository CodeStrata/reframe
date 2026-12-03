# Requirements: Cancel a pending maintenance action with F12 (TTRDM-C09)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

Lets an administrator back out of the maintenance screen with F12: leave a shown type, cancel a pending delete, or discard validated edits before saving. It must never change the stored transaction type when cancelling, and must act at once without checking what is on the screen.

**User story:** As an administrator, I want to cancel a pending delete or update with F12, so that nothing is changed when I decide not to proceed.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C09-N-01**: The system shall act on a cancel (F12) immediately, without validating what is on the screen or relying on any separate record-found marker. (restates TTRDM-REQ-F-081, TTRDM-REQ-N-004)
- **TTRDM-C09-N-02**: The system shall return the administrator to an empty search screen with 'Enter transaction type to be maintained' when they cancel out of a shown transaction type. (restates TTRDM-REQ-F-082)
- **TTRDM-C09-N-03**: The system shall cancel a pending delete on F12, keeping the transaction type, showing 'Delete was cancelled' and asking for a new code. (restates TTRDM-REQ-F-083)
- **TTRDM-C09-N-04**: The system shall discard validated but unsaved edits on F12, showing 'Update was cancelled' and the stored values again. (restates TTRDM-REQ-F-084)

## Requirements

### Requirement 1: TTRDM-REQ-F-081 (design note)

**Business need (TTRDM-C09-N-01):** The system shall act on a cancel (F12) immediately, without validating what is on the screen or relying on any separate record-found marker.

**As built today:** When F12 is pressed while changes await confirmation ('N'), a delete awaits confirmation ('9') or details are shown ('S'), the system shall go straight to deciding the cancel outcome without reading or validating the screen input.

#### Acceptance criteria

1. When F12 is pressed while changes await confirmation ('N'), a delete awaits confirmation ('9') or details are shown ('S'), the system shall go straight to deciding the cancel outcome without reading or validating the screen input. (rules TTRDM-BR-101)
2. GIVEN key: F12; screen state: 'N'; description typed: New text WHEN the Transaction Type Maintenance screen processes these inputs THEN The typed text is not read; the cancel outcome is decided and the screen redisplayed. (TTRDM-C09-AC-01; TTRDM-BR-101) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-082 (business rule)

**Business need (TTRDM-C09-N-02):** The system shall return the administrator to an empty search screen with 'Enter transaction type to be maintained' when they cancel out of a shown transaction type.

**As built today:** When F12 is pressed while a transaction type is shown ('S'), the system shall drop the record and return to an empty search screen with 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When F12 is pressed while a transaction type is shown ('S'), the system shall drop the record and return to an empty search screen with 'Enter transaction type to be maintained'. (rules TTRDM-BR-102)
2. GIVEN screen state: 'S'; key: F12 WHEN the Transaction Type Maintenance screen processes these inputs THEN Empty type code field and 'Enter transaction type to be maintained'. (TTRDM-C09-AC-02; TTRDM-BR-102) *Legacy interaction: F12, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-083 (business rule)

**Business need (TTRDM-C09-N-03):** The system shall cancel a pending delete on F12, keeping the transaction type, showing 'Delete was cancelled' and asking for a new code.

**As built today:** When F12 is pressed while a delete awaits confirmation ('9'), the system shall cancel the delete, keep the record, show 'Delete was cancelled' and return to an empty screen asking for a transaction type code.

#### Acceptance criteria

1. When F12 is pressed while a delete awaits confirmation ('9'), the system shall cancel the delete, keep the record, show 'Delete was cancelled' and return to an empty screen asking for a transaction type code. (rules TTRDM-BR-103, TTRDM-BR-104)
2. GIVEN screen state: '9'; key: F12 WHEN the Transaction Type Maintenance screen processes these inputs THEN Nothing is deleted; message 'Delete was cancelled'; empty search screen. (TTRDM-C09-AC-03; TTRDM-BR-104) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: TTRDM-REQ-F-084 (business rule)

**Business need (TTRDM-C09-N-04):** The system shall discard validated but unsaved edits on F12, showing 'Update was cancelled' and the stored values again.

**As built today:** When F12 is pressed while validated changes await saving ('N'), the system shall discard the edits, show 'Update was cancelled', set state 'B' and redisplay the record as stored.

#### Acceptance criteria

1. When F12 is pressed while validated changes await saving ('N'), the system shall discard the edits, show 'Update was cancelled', set state 'B' and redisplay the record as stored. (rules TTRDM-BR-105, TTRDM-BR-106)
2. GIVEN Type '01' is stored with description 'Purchase' and the edited description 'Purchase Return' has been validated and awaits saving (state 'N') WHEN The administrator presses F12 THEN 'Update was cancelled' is shown, the state becomes 'B', the screen shows 'Purchase', and the stored type is unchanged (TTRDM-C09-AC-05; TTRDM-BR-105, TTRDM-BR-106)

### Requirement 5: TTRDM-REQ-N-004 (historical artifact)

**Business need (TTRDM-C09-N-01):** The system shall act on a cancel (F12) immediately, without validating what is on the screen or relying on any separate record-found marker.

**As built today:** The system shall not rely on the 'type found in table' flag set by F12 cancel handling, since nothing afterwards uses it.

#### Acceptance criteria

1. The system shall not rely on the 'type found in table' flag set by F12 cancel handling, since nothing afterwards uses it. (rules TTRDM-BR-107)
2. GIVEN key: F12; screen state: 'S' WHEN the F12 cancel handling processes these inputs THEN The flag is set but the outcome is the same as without it. (TTRDM-C09-AC-04; TTRDM-BR-107) *Legacy interaction: F12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
