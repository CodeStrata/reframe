# Requirements: Show transaction type values and guidance on the maintenance screen (TTRDM-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as online · risk low

## Introduction

Decides what the maintenance screen shows: blank fields at the start, the administrator's own entries while they are editing or adding, the stored values when a record is shown, a delete is being confirmed or an edit was cancelled, and the guidance line that fits the step. It must never show unsaved entries as if they were the stored record.

**User story:** As an administrator, I want the maintenance screen to show the right values and guidance for where I am, so that I know what to enter next.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C10-N-01**: The system shall show an empty transaction type code (and description) when the administrator starts or has not yet fetched a type, ready for a new search. (restates TTRDM-REQ-F-085, TTRDM-REQ-F-086)
- **TTRDM-C10-N-02**: The system shall show the administrator's own entries while they are editing, confirming, saving or adding a type, or after a code was not found. (restates TTRDM-REQ-F-087)
- **TTRDM-C10-N-03**: The system shall show the stored code and description when a type is shown, a delete is pending, failed or done, or an edit was cancelled. (restates TTRDM-REQ-F-088)
- **TTRDM-C10-N-04**: The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise. (restates TTRDM-REQ-F-089, TTRDM-REQ-F-090, TTRDM-REQ-F-091, TTRDM-REQ-F-092)

## Requirements

### Requirement 1: TTRDM-REQ-F-085 (formatting)

**Business need (TTRDM-C10-N-01):** The system shall show an empty transaction type code (and description) when the administrator starts or has not yet fetched a type, ready for a new search.

**As built today:** When the screen is first entered or reset to start, the system shall show the transaction type code and description blank.

#### Acceptance criteria

1. When the screen is first entered or reset to start, the system shall show the transaction type code and description blank. (rules TTRDM-BR-108)
2. GIVEN arrived from: admin menu option 6 WHEN the transaction type maintenance screen processes these inputs THEN Code and description fields are blank; prompt 'Enter transaction type to be maintained' (TTRDM-C10-AC-01; TTRDM-BR-108)

### Requirement 2: TTRDM-REQ-F-086 (formatting)

**Business need (TTRDM-C10-N-01):** The system shall show an empty transaction type code (and description) when the administrator starts or has not yet fetched a type, ready for a new search.

**As built today:** When the screen is redisplayed during a session and no transaction type has been fetched, the system shall show an empty transaction type code so the user can enter a new search key.

#### Acceptance criteria

1. When the screen is redisplayed during a session and no transaction type has been fetched, the system shall show an empty transaction type code so the user can enter a new search key. (rules TTRDM-BR-109)
2. GIVEN key: Enter; type code entered: (blank) WHEN the Transaction Type Maintenance screen processes these inputs THEN The screen comes back with an empty type code field and the message 'No input received'. (TTRDM-C10-AC-02; TTRDM-BR-109) *Legacy interaction: enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: TTRDM-REQ-F-087 (formatting)

**Business need (TTRDM-C10-N-02):** The system shall show the administrator's own entries while they are editing, confirming, saving or adding a type, or after a code was not found.

**As built today:** When the screen is redisplayed in states 'E', 'N', 'L', 'F' (changes made), 'X' (not found), 'R' (creating a new record) or 'C' (changes saved), the system shall show the type code and description as the user last entered them.

#### Acceptance criteria

1. When the screen is redisplayed in states 'E', 'N', 'L', 'F' (changes made), 'X' (not found), 'R' (creating a new record) or 'C' (changes saved), the system shall show the type code and description as the user last entered them. (rules TTRDM-BR-110, TTRDM-BR-111)
2. GIVEN screen state: 'X'; entered type code: 09 WHEN the Transaction Type Maintenance screen processes these inputs THEN The screen keeps '09' in the type code field with 'Press F05 to add. F12 to cancel'. (TTRDM-C10-AC-03; TTRDM-BR-111)

### Requirement 4: TTRDM-REQ-F-088 (formatting)

**Business need (TTRDM-C10-N-03):** The system shall show the stored code and description when a type is shown, a delete is pending, failed or done, or an edit was cancelled.

**As built today:** When the screen is redisplayed in states 'S' (details shown), '9' (confirm delete), '6' (delete failed), '7' (delete done), 'B' (changes backed out) or any state not otherwise listed, the system shall discard entered values and show the type code and description as fetched from the table.

#### Acceptance criteria

1. When the screen is redisplayed in states 'S' (details shown), '9' (confirm delete), '6' (delete failed), '7' (delete done), 'B' (changes backed out) or any state not otherwise listed, the system shall discard entered values and show the type code and description as fetched from the table. (rules TTRDM-BR-112, TTRDM-BR-113)
2. GIVEN Type '01' is stored with description 'Purchase', a delete awaits confirmation (state '9'), and the administrator has typed 'Refund' in the description WHEN The screen is redisplayed THEN The screen shows code '01' and description 'Purchase' (TTRDM-C10-AC-11; TTRDM-BR-112, TTRDM-BR-113)
3. GIVEN Type '01' is stored with description 'Purchase' and an update has just been cancelled (state 'B') WHEN The screen is redisplayed THEN The screen shows code '01' and description 'Purchase', discarding the entered values (TTRDM-C10-AC-12; TTRDM-BR-113)

### Requirement 5: TTRDM-REQ-F-089 (formatting)

**Business need (TTRDM-C10-N-04):** The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise.

**As built today:** While a new transaction type is being created (state 'R'), the system shall show the guidance message 'Enter new transaction type details.'

#### Acceptance criteria

1. While a new transaction type is being created (state 'R'), the system shall show the guidance message 'Enter new transaction type details.' (rules TTRDM-BR-114)
2. GIVEN screen state: record not found ('X'); key pressed: F5 WHEN the transaction type maintenance screen processes these inputs THEN Guidance line reads 'Enter new transaction type details.' (TTRDM-C10-AC-04; TTRDM-BR-114) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: TTRDM-REQ-F-090 (formatting)

**Business need (TTRDM-C10-N-04):** The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise.

**As built today:** When entered changes have errors (state 'E'), or an update was cancelled for a record that had been fetched (state 'B' with a stored code), the system shall show the guidance 'Update transaction type details shown.'

#### Acceptance criteria

1. When entered changes have errors (state 'E'), or an update was cancelled for a record that had been fetched (state 'B' with a stored code), the system shall show the guidance 'Update transaction type details shown.' (rules TTRDM-BR-115)
2. GIVEN screen state: input errors ('E') WHEN the transaction type maintenance screen processes these inputs THEN Guidance 'Update transaction type details shown.' (TTRDM-C10-AC-05; TTRDM-BR-115)
3. GIVEN screen state: update cancelled ('B'); stored code: 01 WHEN the transaction type maintenance screen processes these inputs THEN Guidance 'Update transaction type details shown.' (TTRDM-C10-AC-06; TTRDM-BR-115)

### Requirement 7: TTRDM-REQ-F-091 (formatting)

**Business need (TTRDM-C10-N-04):** The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise.

**As built today:** When the screen is redisplayed while a transaction type's details are shown (state 'S'), or an update has just been cancelled (state 'B') with no stored transaction type fetched, the system shall show the information message 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When the screen is redisplayed while a transaction type's details are shown (state 'S'), or an update has just been cancelled (state 'B') with no stored transaction type fetched, the system shall show the information message 'Enter transaction type to be maintained'. (rules TTRDM-BR-116, TTRDM-BR-117)
2. GIVEN screen state: 'S' (details shown); transaction type code: 01 WHEN the Transaction Type Maintenance screen processes these inputs THEN The information line reads 'Enter transaction type to be maintained'. (TTRDM-C10-AC-07; TTRDM-BR-116) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN screen state: 'B' (changes backed out); stored type code: blank WHEN the Transaction Type Maintenance screen processes these inputs THEN The information line reads 'Enter transaction type to be maintained'. (TTRDM-C10-AC-08; TTRDM-BR-117) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN screen state: 'B' (changes backed out); stored type code: 05 WHEN the Transaction Type Maintenance screen processes these inputs THEN This rule does not apply; the information line reads 'Update transaction type details shown.' (TTRDM-C10-AC-09; TTRDM-BR-117) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TTRDM-REQ-F-092 (formatting)

**Business need (TTRDM-C10-N-04):** The system shall guide the administrator with 'Enter new transaction type details.' when adding, 'Update transaction type details shown.' when correcting or after cancelling an edit of a fetched type, and 'Enter transaction type to be maintained' otherwise.

**As built today:** When the screen state has no guidance message of its own (for example a delete blocked because child records exist), the system shall show the guidance 'Enter transaction type to be maintained'.

#### Acceptance criteria

1. When the screen state has no guidance message of its own (for example a delete blocked because child records exist), the system shall show the guidance 'Enter transaction type to be maintained'. (rules TTRDM-BR-118)
2. GIVEN key pressed: F4 to confirm delete; delete result: child records exist (SQLCODE -532) WHEN the transaction type maintenance screen processes these inputs THEN Error 'Please delete associated child records first:...' with guidance 'Enter transaction type to be maintained' (TTRDM-C10-AC-10; TTRDM-BR-118) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
