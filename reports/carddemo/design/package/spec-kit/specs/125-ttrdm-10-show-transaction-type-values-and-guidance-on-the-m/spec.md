# Feature specification: Show transaction type values and guidance on the maintenance screen

**Feature:** TTRDM-C10 · Transaction Type Reference Data Maintenance · Transaction Type Reference Maintenance

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TTRDM-C10)

As an administrator, I want the maintenance screen to show the right values and guidance for where I am, so that I know what to enter next.

Decides what the maintenance screen shows: blank fields at the start, the administrator's own entries while they are editing or adding, the stored values when a record is shown, a delete is being confirmed or an edit was cancelled, and the guidance line that fits the step. It must never show unsaved entries as if they were the stored record.

**Acceptance scenarios:**

1. **Given** arrived from: admin menu option 6, **when** the transaction type maintenance screen processes these inputs, **then** Code and description fields are blank; prompt 'Enter transaction type to be maintained' (TTRDM-C10-AC-01)
2. **Given** key: Enter; type code entered: (blank), **when** the Transaction Type Maintenance screen processes these inputs, **then** The screen comes back with an empty type code field and the message 'No input received'. (TTRDM-C10-AC-02)
3. **Given** screen state: 'X'; entered type code: 09, **when** the Transaction Type Maintenance screen processes these inputs, **then** The screen keeps '09' in the type code field with 'Press F05 to add. F12 to cancel'. (TTRDM-C10-AC-03)
4. **Given** screen state: record not found ('X'); key pressed: F5, **when** the transaction type maintenance screen processes these inputs, **then** Guidance line reads 'Enter new transaction type details.' (TTRDM-C10-AC-04)
5. **Given** screen state: input errors ('E'), **when** the transaction type maintenance screen processes these inputs, **then** Guidance 'Update transaction type details shown.' (TTRDM-C10-AC-05)
6. **Given** screen state: update cancelled ('B'); stored code: 01, **when** the transaction type maintenance screen processes these inputs, **then** Guidance 'Update transaction type details shown.' (TTRDM-C10-AC-06)
7. **Given** screen state: 'S' (details shown); transaction type code: 01, **when** the Transaction Type Maintenance screen processes these inputs, **then** The information line reads 'Enter transaction type to be maintained'. (TTRDM-C10-AC-07)
8. **Given** screen state: 'B' (changes backed out); stored type code: blank, **when** the Transaction Type Maintenance screen processes these inputs, **then** The information line reads 'Enter transaction type to be maintained'. (TTRDM-C10-AC-08)
9. **Given** screen state: 'B' (changes backed out); stored type code: 05, **when** the Transaction Type Maintenance screen processes these inputs, **then** This rule does not apply; the information line reads 'Update transaction type details shown.' (TTRDM-C10-AC-09)
10. **Given** key pressed: F4 to confirm delete; delete result: child records exist (SQLCODE -532), **when** the transaction type maintenance screen processes these inputs, **then** Error 'Please delete associated child records first:...' with guidance 'Enter transaction type to be maintained' (TTRDM-C10-AC-10)
11. **Given** Type '01' is stored with description 'Purchase', a delete awaits confirmation (state '9'), and the administrator has typed 'Refund' in the description, **when** The screen is redisplayed, **then** The screen shows code '01' and description 'Purchase' (TTRDM-C10-AC-11)
12. **Given** Type '01' is stored with description 'Purchase' and an update has just been cancelled (state 'B'), **when** The screen is redisplayed, **then** The screen shows code '01' and description 'Purchase', discarding the entered values (TTRDM-C10-AC-12)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C10-N-01**: The system shall show an empty transaction type code (and description) when the administrator starts or has not yet fetched a type, ready for a new search. (restates TTRDM-REQ-F-085, TTRDM-REQ-F-086)
- **TTRDM-C10-N-02**: The system shall show the administrator's own entries while they are editing, confirming, saving or adding a type, or after a code was not found. (restates TTRDM-REQ-F-087)
- **TTRDM-C10-N-03**: The system shall show the stored code and description when a type is shown, a delete is pending, failed or done, or an edit was cancelled. (restates TTRDM-REQ-F-088)
- **TTRDM-C10-N-04**: The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise. (restates TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092)

## Requirements

### Functional requirements

- **TTRDM-REQ-F-085** (formatting): The system shall show an empty transaction type code (and description) when the administrator starts or has not yet fetched a type, ready for a new search. *As built today:* When the screen is first entered or reset to start, the system shall show the transaction type code and description blank. Rules: TTRDM-BR-108.
- **TTRDM-REQ-F-086** (formatting): The system shall show an empty transaction type code (and description) when the administrator starts or has not yet fetched a type, ready for a new search. *As built today:* When the screen is redisplayed during a session and no transaction type has been fetched, the system shall show an empty transaction type code so the user can enter a new search key. Rules: TTRDM-BR-109.
- **TTRDM-REQ-F-087** (formatting): The system shall show the administrator's own entries while they are editing, confirming, saving or adding a type, or after a code was not found. *As built today:* When the screen is redisplayed in states 'E', 'N', 'L', 'F' (changes made), 'X' (not found), 'R' (creating a new record) or 'C' (changes saved), the system shall show the type code and description as the user last entered them. Rules: TTRDM-BR-110, TTRDM-BR-111.
- **TTRDM-REQ-F-088** (formatting): The system shall show the stored code and description when a type is shown, a delete is pending, failed or done, or an edit was cancelled. *As built today:* When the screen is redisplayed in states 'S' (details shown), '9' (confirm delete), '6' (delete failed), '7' (delete done), 'B' (changes backed out) or any state not otherwise listed, the system shall discard entered values and show the type code and description as fetched from the table. Rules: TTRDM-BR-112, TTRDM-BR-113.
- **TTRDM-REQ-F-089** (formatting): The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise. *As built today:* While a new transaction type is being created (state 'R'), the system shall show the guidance message 'Enter new transaction type details.' Rules: TTRDM-BR-114.
- **TTRDM-REQ-F-090** (formatting): The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise. *As built today:* When entered changes have errors (state 'E'), or an update was cancelled for a record that had been fetched (state 'B' with a stored code), the system shall show the guidance 'Update transaction type details shown.' Rules: TTRDM-BR-115.
- **TTRDM-REQ-F-091** (formatting): The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise. *As built today:* When the screen is redisplayed while a transaction type's details are shown (state 'S'), or an update has just been cancelled (state 'B') with no stored transaction type fetched, the system shall show the information message 'Enter transaction type to be maintained'. Rules: TTRDM-BR-116, TTRDM-BR-117.
- **TTRDM-REQ-F-092** (formatting): The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise. *As built today:* When the screen state has no guidance message of its own (for example a delete blocked because child records exist), the system shall show the guidance 'Enter transaction type to be maintained'. Rules: TTRDM-BR-118.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-108 | Show no values on first entry | formatting | WHEN the screen is first entered or reset to start, THE transaction type maintenance screen SHALL show the transaction type code and description blank. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1110-1111, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1140-1170, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1176-1200 |
| TTRDM-BR-109 | Blank search key when details not fetched | formatting | WHEN the screen is redisplayed during a session and no transaction type has been fetched, THE Transaction Type Maintenance screen SHALL show an empty transaction type code so the user can enter a new search key. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1140-1148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1176-1179, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1110-1111 |
| TTRDM-BR-110 | Show no values on first entry | formatting | WHEN changes are being edited, validated or saved, the code was not found, or a new record is being entered, THE transaction type maintenance screen SHALL show the values the user entered. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1110-1111, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1140-1170, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1176-1200 |
| TTRDM-BR-111 | Show user-entered transaction values | formatting | WHEN the screen is redisplayed during a session in states 'E', 'N', 'L', 'F' (changes made), 'X' (not found), 'R' (creating a new record) or 'C' (changes saved), THE Transaction Type Maintenance screen SHALL show the type code and description as the user last entered them. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1157-1164, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1197-1201, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:315-326 |
| TTRDM-BR-112 | Show no values on first entry | formatting | WHEN a record is shown, a delete awaits confirmation or has finished, or an update was cancelled, THE transaction type maintenance screen SHALL show the code and description as fetched from the table. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1110-1111, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1140-1170, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1176-1200 |
| TTRDM-BR-113 | Show originally fetched transaction values | formatting | WHEN the screen is redisplayed during a session in states 'S' (details shown), '9' (confirm delete), '6' (delete failed), '7' (delete done), 'B' (changes backed out) or any state not otherwise listed, THE Transaction Type Maintenance screen SHALL discard entered values and show the type code and description as fetched from the table. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1149-1156, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1165-1168, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1185-1192 |
| TTRDM-BR-114 | Prompt for new transaction type details | formatting | WHEN a new transaction type is being created (state 'R'), THE transaction type maintenance screen SHALL show the guidance message 'Enter new transaction type details.' | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1235-1236, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:157-158, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:503-508 |
| TTRDM-BR-115 | Prompt operator to edit details | formatting | WHEN entered changes have errors (state 'E'), or an update was cancelled for a record that had been fetched (state 'B' with a stored code), THE transaction type maintenance screen SHALL show the guidance 'Update transaction type details shown.' | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1221-1228, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:155-156 |
| TTRDM-BR-116 | Prompt for key after show or empty backout | formatting | WHEN the maintenance screen is redisplayed during a session and a transaction type's details are being shown (state 'S'), THE Transaction Type Maintenance screen SHALL show the information message 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1210-1228, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:147-148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1089-1095 |
| TTRDM-BR-117 | Prompt for key after show or empty backout | formatting | WHEN an update has just been cancelled (state 'B') and no stored transaction type had been fetched (stored type code blank, as when adding a new type), THE Transaction Type Maintenance screen SHALL show the information message 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1210-1228, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:147-148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1089-1095 |
| TTRDM-BR-118 | Default key prompt when no message | formatting | WHEN the screen state has no guidance message of its own (for example a delete blocked because child records exist), THE transaction type maintenance screen SHALL show the guidance 'Enter transaction type to be maintained'. | medium | app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1213-1247, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:142-148, app/app-transaction-type-db2/cbl/COTRTUPC.cbl:1634-1649 |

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

- DEF-154: Is this intended? When a found record is displayed for editing (state 'S') the screen prompts the user to enter a transaction type instead of inviting changes; the message 'Selected transaction type shown above' is defined but never used, and the sibling account update program shows its 'update details' prompt in the same state. (Subject-matter expert) On TTRDM-BR-117.
- DEF-156: Is this intended? The blanking paragraph clears the type code output field twice and never names the description field; it is harmless only because the whole screen was already cleared, and was probably meant to clear the description too. (Subject-matter expert) On TTRDM-BR-109.

### Decision table gaps

None.
