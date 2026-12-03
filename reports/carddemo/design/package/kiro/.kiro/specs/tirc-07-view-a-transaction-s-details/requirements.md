# Requirements: View a transaction's details (TIRC-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Transaction Inquiry Reporting and Consolidation · runs as online · risk high

## Introduction

Signed-on users look up a single transaction by its ID and see its full details, including amount, card and merchant. A transaction picked on the list opens directly. The screen must show exactly the transaction asked for, with its amount signed and to two decimals, and must say clearly when the ID is empty or not found.

**User story:** As a signed-on user, I want to look up a transaction by its ID, so that I can see its full details including amount, card and merchant.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TIRC-C07-N-01**: The system shall let only signed-on users view transactions, sending anyone else to sign on. (restates TIRC-REQ-F-075)
- **TIRC-C07-N-02**: The system shall open the view empty and ready for a Tran ID, or already showing the transaction the user picked on the list. (restates TIRC-REQ-F-076, TIRC-REQ-F-077)
- **TIRC-C07-N-03**: The system shall look up and show the transaction with exactly the Tran ID entered, never leaving an earlier transaction's details on screen. (restates TIRC-REQ-F-078, TIRC-REQ-F-080)
- **TIRC-C07-N-04**: The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails. (restates TIRC-REQ-F-079, TIRC-REQ-F-081, TIRC-REQ-F-082)
- **TIRC-C07-N-05**: The system shall show the transaction's ID, card number, type and category codes, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP, with the amount signed, 8 digits before the decimal point and 2 decimals. (restates TIRC-REQ-F-083, TIRC-REQ-F-084)
- **TIRC-C07-N-06**: The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'. (restates TIRC-REQ-F-085, TIRC-REQ-F-086, TIRC-REQ-F-087, TIRC-REQ-F-088)
- **TIRC-C07-N-07**: The system shall look up transactions for viewing without changing them, and keep the user's session between interactions. (restates TIRC-REQ-N-002, TIRC-REQ-N-003)

## Requirements

### Requirement 1: TIRC-REQ-F-075 (business rule)

**Business need (TIRC-C07-N-01):** The system shall let only signed-on users view transactions, sending anyone else to sign on.

**As built today:** When the View Transaction program starts without any session data, the system shall transfer to the sign-on program (COSGN00C).

#### Acceptance criteria

1. When the View Transaction program starts without any session data, the system shall transfer to the sign-on program (COSGN00C). (rules TIRC-BR-072)
2. GIVEN Session data: none (transaction CT01 typed directly) WHEN the system processes these inputs THEN The sign-on screen COSGN00C is shown (TIRC-C07-AC-01; TIRC-BR-072)

### Requirement 2: TIRC-REQ-F-076 (legacy interaction)

**Business need (TIRC-C07-N-02):** The system shall open the view empty and ready for a Tran ID, or already showing the transaction the user picked on the list.

**As built today:** When the View Transaction screen is opened for the first time in a visit, the system shall clear the message and all fields, place the cursor on the Tran ID field and show the screen.

#### Acceptance criteria

1. When the View Transaction screen is opened for the first time in a visit, the system shall clear the message and all fields, place the cursor on the Tran ID field and show the screen. (rules TIRC-BR-073)

### Requirement 3: TIRC-REQ-F-077 (business rule)

**Business need (TIRC-C07-N-02):** The system shall open the view empty and ready for a Tran ID, or already showing the transaction the user picked on the list.

**As built today:** When the View Transaction screen is opened for the first time with a transaction already selected (for example with 'S' on the transaction list), the system shall put that ID in the Tran ID field and look it up and show it automatically.

#### Acceptance criteria

1. When the View Transaction screen is opened for the first time with a transaction already selected (for example with 'S' on the transaction list), the system shall put that ID in the Tran ID field and look it up and show it automatically. (rules TIRC-BR-074)
2. GIVEN Selected transaction: 0000000000000123 WHEN the screen processes these inputs THEN Transaction 0000000000000123 is shown without the user pressing Enter (TIRC-C07-AC-02; TIRC-BR-074)
3. GIVEN Selected transaction: 0000000000009999 (not on file) WHEN the screen processes these inputs THEN Message 'Transaction ID NOT found...' is shown (TIRC-C07-AC-03; TIRC-BR-074)

### Requirement 4: TIRC-REQ-F-078 (business rule)

**Business need (TIRC-C07-N-03):** The system shall look up and show the transaction with exactly the Tran ID entered, never leaving an earlier transaction's details on screen.

**As built today:** When the user presses Enter on the View Transaction screen, the system shall look up and show the transaction whose ID is entered.

#### Acceptance criteria

1. When the user presses Enter on the View Transaction screen, the system shall look up and show the transaction whose ID is entered. (rules TIRC-BR-075)
2. GIVEN Key: Enter; Tran ID: 0000000000000123 WHEN the screen processes these inputs THEN Transaction 0000000000000123 is looked up and shown (TIRC-C07-AC-04; TIRC-BR-075) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: TIRC-REQ-F-079 (business rule)

**Business need (TIRC-C07-N-04):** The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails.

**As built today:** If the user asks to view a transaction with the Tran ID left blank, then the system shall show 'Tran ID can NOT be empty...', put the cursor on the Tran ID field and not look anything up.

#### Acceptance criteria

1. If the user asks to view a transaction with the Tran ID left blank, then the system shall show 'Tran ID can NOT be empty...', put the cursor on the Tran ID field and not look anything up. (rules TIRC-BR-076)
2. GIVEN Tran ID: (blank); Key: Enter WHEN the View Transaction screen processes these inputs THEN Message 'Tran ID can NOT be empty...' is shown; no transaction is read (TIRC-C07-AC-05; TIRC-BR-076) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: TIRC-REQ-F-080 (design note)

**Business need (TIRC-C07-N-03):** The system shall look up and show the transaction with exactly the Tran ID entered, never leaving an earlier transaction's details on screen.

**As built today:** When a Tran ID is entered, the system shall clear the previously shown transaction details and read the transaction file (TRANSACT) for that exact ID.

#### Acceptance criteria

1. When a Tran ID is entered, the system shall clear the previously shown transaction details and read the transaction file (TRANSACT) for that exact ID. (rules TIRC-BR-077)
2. GIVEN Tran ID: 0000000000000123 WHEN the View Transaction screen processes these inputs THEN Old details are blanked and transaction 0000000000000123 is read from TRANSACT (TIRC-C07-AC-06; TIRC-BR-077) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: TIRC-REQ-F-081 (business rule)

**Business need (TIRC-C07-N-04):** The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails.

**As built today:** If no transaction exists with the entered Tran ID, then the system shall show 'Transaction ID NOT found...' with the cursor on the Tran ID field and no details.

#### Acceptance criteria

1. If no transaction exists with the entered Tran ID, then the system shall show 'Transaction ID NOT found...' with the cursor on the Tran ID field and no details. (rules TIRC-BR-078)
2. GIVEN Tran ID: 0000000000009999; On file: no WHEN the View Transaction screen processes these inputs THEN Message 'Transaction ID NOT found...' is shown (TIRC-C07-AC-07; TIRC-BR-078) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: TIRC-REQ-F-082 (error handling)

**Business need (TIRC-C07-N-04):** The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails.

**As built today:** If reading the transaction fails for any reason other than not found, then the system shall show 'Unable to lookup Transaction...' with the cursor on the Tran ID field and write the response and reason codes to the system log.

#### Acceptance criteria

1. If reading the transaction fails for any reason other than not found, then the system shall show 'Unable to lookup Transaction...' with the cursor on the Tran ID field and write the response and reason codes to the system log. (rules TIRC-BR-079)
2. GIVEN Tran ID: 0000000000000123; File read result: file not open WHEN the View Transaction screen processes these inputs THEN Message 'Unable to lookup Transaction...' is shown and 'RESP:… REAS:…' is logged (TIRC-C07-AC-08; TIRC-BR-079) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: TIRC-REQ-F-083 (formatting)

**Business need (TIRC-C07-N-05):** The system shall show the transaction's ID, card number, type and category codes, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP, with the amount signed, 8 digits before the decimal point and 2 decimals.

**As built today:** When the transaction is found, the system shall show its transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP.

#### Acceptance criteria

1. When the transaction is found, the system shall show its transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP. (rules TIRC-BR-080)
2. GIVEN transaction 0000000000000042 exists with card 4111111111111111, type 01, category 0001, source POS TERM, description, original and processed timestamps, and merchant ID, name, city and ZIP WHEN the user enters Tran ID 0000000000000042 and presses Enter THEN the screen shows that transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP (TIRC-C07-AC-12; TIRC-BR-080)

### Requirement 10: TIRC-REQ-F-084 (formatting)

**Business need (TIRC-C07-N-05):** The system shall show the transaction's ID, card number, type and category codes, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP, with the amount signed, 8 digits before the decimal point and 2 decimals.

**As built today:** The system shall show the transaction amount on the View Transaction screen with a leading sign, 8 digits before the decimal point (leading zeros kept) and 2 decimals.

#### Acceptance criteria

1. The system shall show the transaction amount on the View Transaction screen with a leading sign, 8 digits before the decimal point (leading zeros kept) and 2 decimals. (rules TIRC-BR-081)
2. GIVEN a transaction with amount 125.5 WHEN it is shown on the View Transaction screen THEN the amount is shown as +00000125.50 (TIRC-C07-AC-13; TIRC-BR-081)

### Requirement 11: TIRC-REQ-F-085 (legacy interaction)

**Business need (TIRC-C07-N-06):** The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF3 on the View Transaction screen, the system shall return to the program that opened the screen, or to the main menu (COMEN01C) if no calling program is recorded.

#### Acceptance criteria

1. When the user presses PF3 on the View Transaction screen, the system shall return to the program that opened the screen, or to the main menu (COMEN01C) if no calling program is recorded. (rules TIRC-BR-082)

### Requirement 12: TIRC-REQ-F-086 (formatting)

**Business need (TIRC-C07-N-06):** The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF4 on the View Transaction screen, the system shall blank the Tran ID, all transaction details and the message, and show the empty screen with the cursor on the Tran ID field.

#### Acceptance criteria

1. When the user presses PF4 on the View Transaction screen, the system shall blank the Tran ID, all transaction details and the message, and show the empty screen with the cursor on the Tran ID field. (rules TIRC-BR-083)
2. GIVEN Key: PF4; Screen: showing transaction 0000000000000123 WHEN the screen processes these inputs THEN An empty View Transaction screen is shown (TIRC-C07-AC-09; TIRC-BR-083) *Legacy interaction: PF4, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 13: TIRC-REQ-F-087 (legacy interaction)

**Business need (TIRC-C07-N-06):** The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** When the user presses PF5 on the View Transaction screen, the system shall go to the transaction list (COTRN00C).

#### Acceptance criteria

1. When the user presses PF5 on the View Transaction screen, the system shall go to the transaction list (COTRN00C). (rules TIRC-BR-084)

### Requirement 14: TIRC-REQ-F-088 (legacy interaction)

**Business need (TIRC-C07-N-06):** The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'.

**As built today:** If the user presses any key other than Enter, PF3, PF4 or PF5 on the View Transaction screen, then the system shall show the screen again with the message 'Invalid key pressed. Please see below...'.

#### Acceptance criteria

1. If the user presses any key other than Enter, PF3, PF4 or PF5 on the View Transaction screen, then the system shall show the screen again with the message 'Invalid key pressed. Please see below...'. (rules TIRC-BR-085)

### Requirement 15: TIRC-REQ-N-002 (design note)

**Business need (TIRC-C07-N-07):** The system shall look up transactions for viewing without changing them, and keep the user's session between interactions.

**As built today:** When a transaction is looked up on the View Transaction screen, the system shall read it from the transaction file with an update lock that it never uses to change the record, holding the lock until the interaction ends.

#### Acceptance criteria

1. When a transaction is looked up on the View Transaction screen, the system shall read it from the transaction file with an update lock that it never uses to change the record, holding the lock until the interaction ends. (rules TIRC-BR-086)
2. GIVEN Tran ID: 0000000000000123 WHEN the system processes these inputs THEN The record is read for update, nothing is rewritten, and the lock is released when the screen is sent and the task ends (TIRC-C07-AC-10; TIRC-BR-086)

### Requirement 16: TIRC-REQ-N-003 (design note)

**Business need (TIRC-C07-N-07):** The system shall look up transactions for viewing without changing them, and keep the user's session between interactions.

**As built today:** The system shall end each View Transaction interaction by keeping the session data and waiting for the user's next key under transaction CT01.

#### Acceptance criteria

1. The system shall end each View Transaction interaction by keeping the session data and waiting for the user's next key under transaction CT01. (rules TIRC-BR-087)
2. GIVEN Screen: shown WHEN the View Transaction program processes these inputs THEN The next key press restarts the program under CT01 with the same session data (TIRC-C07-AC-11; TIRC-BR-087)
