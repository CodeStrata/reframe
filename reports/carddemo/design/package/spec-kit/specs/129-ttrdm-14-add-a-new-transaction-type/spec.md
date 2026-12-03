# Feature specification: Add a new transaction type

**Feature:** TTRDM-C14 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C14)

As an administrator, I want to add a transaction type that is not yet in the reference table, so that new transaction types can be used throughout the system.

Lets an administrator add a transaction type that is not yet in the reference data, starting from a search that found nothing. The new type and its description are saved only on confirmation. A failed insert must never be reported as saved.

**Acceptance scenarios:**

1. **Given** Screen state: type 42 not found; Key pressed: F5, **when** the transaction type maintenance processes these inputs, **then** Screen switches to add mode with 'Enter new transaction type details.' (TTRDM-C14-AC-01)
2. **Given** screen state: record not found ('X'); key pressed: F5, **when** the transaction type maintenance screen processes these inputs, **then** Screen asks 'Enter new transaction type details.' (TTRDM-C14-AC-02)
3. **Given** No transaction type with code '09' exists, and the administrator has entered code '09' with description 'Fee reversal' and the entry awaits confirmation, **when** The administrator confirms the save with F5, **then** A transaction type '09' with description 'Fee reversal' is stored and committed, the state is 'C' and 'Changes committed to database' is shown (TTRDM-C14-AC-03)
4. **Given** No transaction type with code '09' exists, a new type '09' awaits confirmation, and the database rejects the insert, **when** The administrator confirms the save with F5, **then** No type '09' is stored, and the error 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>' is shown with the insert's own code, not the update's 100. The outcome is not reported as 'Changes committed to database', so the legacy defect is not carried over (TTRDM-C14-AC-04)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C14-N-01**: The system shall offer to add a transaction type when the code the administrator searched for does not exist, prompting 'Enter new transaction type details.'. (restates TTRDM-REQ-F-116)
- **TTRDM-C14-N-02**: The system shall add the new transaction type with its code and description when the administrator confirms it, and report 'Changes committed to database'. (restates TTRDM-REQ-F-117)
- **TTRDM-C14-N-03**: The system shall tell the administrator, with the database's own error code and text, when a new transaction type could not be added, and shall not report it as saved. (restates TTRDM-REQ-F-118)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-116** (business rule): The system shall offer to add a transaction type when the code the administrator searched for does not exist, prompting 'Enter new transaction type details.'. *As built today:* While the searched transaction type was not found (state 'X'), when the administrator presses F5, the system shall switch to adding a new record (state 'R') and show the screen with the prompt 'Enter new transaction type details.'. Rules: TTRDM-BR-143, TTRDM-BR-144.
- **TTRDM-REQ-F-117** (business rule): The system shall add the new transaction type with its code and description when the administrator confirms it, and report 'Changes committed to database'. *As built today:* When the confirmed update finds no row for the type code, the system shall insert a new row with the type code and description, commit it, set state 'C' and show 'Changes committed to database'. Rules: TTRDM-BR-145.
- **TTRDM-REQ-F-118** (error handling): The system shall tell the administrator, with the database's own error code and text, when a new transaction type could not be added, and shall not report it as saved. *As built today:* If inserting a new transaction type fails, then the system shall show the error 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>', where the code shown is the update's 100 rather than the insert's, and shall still set state 'C' and show 'Changes committed to database' (known defect). Rules: TTRDM-BR-146.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-143 | Enter create mode for unknown type | business rule | WHEN the administrator presses F5 while the searched type was not found, THE transaction type maintenance SHALL switch to adding a new record (state 'R') and show the screen with the prompt 'Enter new transaction type details.'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1447-1530, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:978-997, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:524-533 |
| TTRDM-BR-144 | Function-key eligibility depends on the screen state | business rule | WHEN the entered transaction type code was not found and the user presses F5, THE transaction type maintenance screen SHALL switch to new-record entry and prompt 'Enter new transaction type details.' | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:398-401, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:577-608, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:539-542 |
| TTRDM-BR-145 | Insert new transaction type record | business rule | WHEN the confirmed update finds no row for the type code, THE Transaction Type Maintenance SHALL insert a new row with the type code and description, commit it, set state 'C' and show 'Changes committed to database'. | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1237-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1589 |
| TTRDM-BR-146 | Insert new transaction type record | error handling | WHEN inserting a new transaction type fails, THE Transaction Type Maintenance SHALL show the error 'Error inserting record into: TRANSACTION_TYPE Table. SQLCODE:<code>:<database text>', where the code shown is the update's 100 rather than the insert's, and SHALL still set state 'C' and show 'Changes committed to database' (see defect). | high | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1023-1030, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1237-1244, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:514-520, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1531-1589 |

### Key entities

- CSMSG02Y (file record)
- TRANSACTION_TYPE (table)
- TRANSACTION_TYPE_CATEGORY (table)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-193: How critical is the rule that a transaction type is saved (added or updated) only after the operator explicitly confirms with F5? Is it central to the system's purpose, or costly if wrong? (Product owner) On TTRDM-BR-146.
- DEF-070: Is this intended? Before the re-read on F12 from a pending save or delete, the program sets the found flag to true (line 528), and the read never clears it. If the record has since been deleted or the read fails, the screen still goes to the show-details state. Also, a database error on a normal search leaves the screen in the not-found state, so it offers 'Press F05 to add' even though the record may exist. (Subject-matter expert) On TTRDM-BR-143.
- DEF-071: Is this intended? When the update fails with a database error other than -911, or the insert of a new type fails, the code writes the SQL error text over the return message, which clears the 'Update of record failed' condition. The outcome check then falls through to 'changes done' (state 'C'), so the screen shows 'Changes committed to database' next to the error text, and the 'Changes unsuccessful' branch for state 'F' can never run. The insert error message also shows the update's SQLCODE (100) instead of the insert's, because the code is captured only before the insert. The 'record changed by someone else' outcome (state 'S') is never set on this path. (Subject-matter expert) On TTRDM-BR-145, TTRDM-BR-146.

### Decision table gaps

None.
