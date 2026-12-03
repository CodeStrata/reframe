# Requirements: Add a new transaction type (TTRDM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk medium

## Introduction

Lets an administrator add a transaction type that is not yet in the reference data, starting from a search that found nothing. The new type and its description are saved only on confirmation. A failed insert must never be reported as saved.

**User story:** As an administrator, I want to add a transaction type that is not yet in the reference table, so that new transaction types can be used throughout the system.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C14-N-01**: The system shall offer to add a transaction type when the code the administrator searched for does not exist, prompting 'Enter new transaction type details.'. (restates TTRDM-REQ-F-116)
- **TTRDM-C14-N-02**: The system shall add the new transaction type with its code and description when the administrator confirms it, and report 'Changes committed to database'. (restates TTRDM-REQ-F-117)
- **TTRDM-C14-N-03**: The system shall tell the administrator, with the database's own error code and text, when a new transaction type could not be added, and shall not report it as saved. (restates TTRDM-REQ-F-118)

## Requirements

### Requirement 1: TTRDM-REQ-F-116 (business rule)

**Business need (TTRDM-C14-N-01):** The system shall offer to add a transaction type when the code the administrator searched for does not exist, prompting 'Enter new transaction type details.'.

**As built today:** While the searched transaction type was not found (state 'X'), when the administrator presses F5, the system shall switch to adding a new record (state 'R') and show the screen with the prompt 'Enter new transaction type details.'.

#### Acceptance criteria

1. While the searched transaction type was not found (state 'X'), when the administrator presses F5, the system shall switch to adding a new record (state 'R') and show the screen with the prompt 'Enter new transaction type details.'. (rules TTRDM-BR-143, TTRDM-BR-144)
2. GIVEN Screen state: type 42 not found; Key pressed: F5 WHEN the transaction type maintenance processes these inputs THEN Screen switches to add mode with 'Enter new transaction type details.' (TTRDM-C14-AC-01; TTRDM-BR-143) *Legacy interaction: F5, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN screen state: record not found ('X'); key pressed: F5 WHEN the transaction type maintenance screen processes these inputs THEN Screen asks 'Enter new transaction type details.' (TTRDM-C14-AC-02; TTRDM-BR-144) *Legacy interaction: F5, Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: TTRDM-REQ-F-117 (business rule)

**Business need (TTRDM-C14-N-02):** The system shall add the new transaction type with its code and description when the administrator confirms it, and report 'Changes committed to database'.

**As built today:** When the confirmed update finds no row for the type code, the system shall insert a new row with the type code and description, commit it, set state 'C' and show 'Changes committed to database'.

#### Acceptance criteria

1. When the confirmed update finds no row for the type code, the system shall insert a new row with the type code and description, commit it, set state 'C' and show 'Changes committed to database'. (rules TTRDM-BR-145)
2. GIVEN No transaction type with code '09' exists, and the administrator has entered code '09' with description 'Fee reversal' and the entry awaits confirmation WHEN The administrator confirms the save with F5 THEN A transaction type '09' with description 'Fee reversal' is stored and committed, the state is 'C' and 'Changes committed to database' is shown (TTRDM-C14-AC-03; TTRDM-BR-145)

### Requirement 3: TTRDM-REQ-F-118 (error handling)

**Business need (TTRDM-C14-N-03):** The system shall tell the administrator, with the database's own error code and text, when a new transaction type could not be added, and shall not report it as saved.

**As built today:** If inserting a new transaction type fails, then the system shall show the error 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>', where the code shown is the update's 100 rather than the insert's, and shall still set state 'C' and show 'Changes committed to database' (known defect).

#### Acceptance criteria

1. If inserting a new transaction type fails, then the system shall show the error 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>', where the code shown is the update's 100 rather than the insert's, and shall still set state 'C' and show 'Changes committed to database' (known defect). (rules TTRDM-BR-146)
2. GIVEN No transaction type with code '09' exists, a new type '09' awaits confirmation, and the database rejects the insert WHEN The administrator confirms the save with F5 THEN No type '09' is stored, and the error 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>' is shown with the insert's own code, not the update's 100. The outcome is not reported as 'Changes committed to database', so the legacy defect is not carried over (TTRDM-C14-AC-04; TTRDM-BR-146)
