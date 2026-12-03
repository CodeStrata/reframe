# Feature specification: View a transaction's details

**Feature:** TIRC-C07 · Transaction Inquiry Reporting and Consolidation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (TIRC-C07)

As a signed-on user, I want to look up a transaction by its ID, so that I can see its full details including amount, card and merchant.

Signed-on users look up a single transaction by its ID and see its full details, including amount, card and merchant. A transaction picked on the list opens directly. The screen must show exactly the transaction asked for, with its amount signed and to two decimals, and must say clearly when the ID is empty or not found.

**Acceptance scenarios:**

1. **Given** Session data: none (transaction CT01 typed directly), **when** the system processes these inputs, **then** The sign-on screen COSGN00C is shown (TIRC-C07-AC-01)
2. **Given** Selected transaction: 0000000000000123, **when** the screen processes these inputs, **then** Transaction 0000000000000123 is shown without the user pressing Enter (TIRC-C07-AC-02)
3. **Given** Selected transaction: 0000000000009999 (not on file), **when** the screen processes these inputs, **then** Message 'Transaction ID NOT found...' is shown (TIRC-C07-AC-03)
4. **Given** Key: Enter; Tran ID: 0000000000000123, **when** the screen processes these inputs, **then** Transaction 0000000000000123 is looked up and shown (TIRC-C07-AC-04)
5. **Given** Tran ID: (blank); Key: Enter, **when** the View Transaction screen processes these inputs, **then** Message 'Tran ID can NOT be empty...' is shown; no transaction is read (TIRC-C07-AC-05)
6. **Given** Tran ID: 0000000000000123, **when** the View Transaction screen processes these inputs, **then** Old details are blanked and transaction 0000000000000123 is read from TRANSACT (TIRC-C07-AC-06)
7. **Given** Tran ID: 0000000000009999; On file: no, **when** the View Transaction screen processes these inputs, **then** Message 'Transaction ID NOT found...' is shown (TIRC-C07-AC-07)
8. **Given** Tran ID: 0000000000000123; File read result: file not open, **when** the View Transaction screen processes these inputs, **then** Message 'Unable to lookup Transaction...' is shown and 'RESP:… REAS:…' is logged (TIRC-C07-AC-08)
9. **Given** Key: PF4; Screen: showing transaction 0000000000000123, **when** the screen processes these inputs, **then** An empty View Transaction screen is shown (TIRC-C07-AC-09)
10. **Given** Tran ID: 0000000000000123, **when** the system processes these inputs, **then** The record is read for update, nothing is rewritten, and the lock is released when the screen is sent and the task ends (TIRC-C07-AC-10)
11. **Given** Screen: shown, **when** the View Transaction program processes these inputs, **then** The next key press restarts the program under CT01 with the same session data (TIRC-C07-AC-11)
12. **Given** transaction 0000000000000042 exists with card 4111111111111111, type 01, category 0001, source POS TERM, description, original and processed timestamps, and merchant ID, name, city and ZIP, **when** the user enters Tran ID 0000000000000042 and presses Enter, **then** the screen shows that transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP (TIRC-C07-AC-12)
13. **Given** a transaction with amount 125.5, **when** it is shown on the View Transaction screen, **then** the amount is shown as +00000125.50 (TIRC-C07-AC-13)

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

### Functional requirements

- **TIRC-REQ-F-075** (business rule): The system shall let only signed-on users view transactions, sending anyone else to sign on. *As built today:* When the View Transaction program starts without any session data, the system shall transfer to the sign-on program (COSGN00C). Rules: TIRC-BR-072.
- **TIRC-REQ-F-076** (legacy interaction): The system shall open the view empty and ready for a Tran ID, or already showing the transaction the user picked on the list. *As built today:* When the View Transaction screen is opened for the first time in a visit, the system shall clear the message and all fields, place the cursor on the Tran ID field and show the screen. Rules: TIRC-BR-073.
- **TIRC-REQ-F-077** (business rule): The system shall open the view empty and ready for a Tran ID, or already showing the transaction the user picked on the list. *As built today:* When the View Transaction screen is opened for the first time with a transaction already selected (for example with 'S' on the transaction list), the system shall put that ID in the Tran ID field and look it up and show it automatically. Rules: TIRC-BR-074.
- **TIRC-REQ-F-078** (business rule): The system shall look up and show the transaction with exactly the Tran ID entered, never leaving an earlier transaction's details on screen. *As built today:* When the user presses Enter on the View Transaction screen, the system shall look up and show the transaction whose ID is entered. Rules: TIRC-BR-075.
- **TIRC-REQ-F-079** (business rule): The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails. *As built today:* If the user asks to view a transaction with the Tran ID left blank, then the system shall show 'Tran ID can NOT be empty...', put the cursor on the Tran ID field and not look anything up. Rules: TIRC-BR-076.
- **TIRC-REQ-F-080** (design note): The system shall look up and show the transaction with exactly the Tran ID entered, never leaving an earlier transaction's details on screen. *As built today:* When a Tran ID is entered, the system shall clear the previously shown transaction details and read the transaction file (TRANSACT) for that exact ID. Rules: TIRC-BR-077.
- **TIRC-REQ-F-081** (business rule): The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails. *As built today:* If no transaction exists with the entered Tran ID, then the system shall show 'Transaction ID NOT found...' with the cursor on the Tran ID field and no details. Rules: TIRC-BR-078.
- **TIRC-REQ-F-082** (error handling): The system shall reply 'Tran ID can NOT be empty...' to a blank Tran ID, 'Transaction ID NOT found...' to an unknown one, and 'Unable to lookup Transaction...' (recording the failure) when the lookup fails. *As built today:* If reading the transaction fails for any reason other than not found, then the system shall show 'Unable to lookup Transaction...' with the cursor on the Tran ID field and write the response and reason codes to the system log. Rules: TIRC-BR-079.
- **TIRC-REQ-F-083** (formatting): The system shall show the transaction's ID, card number, type and category codes, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP, with the amount signed, 8 digits before the decimal point and 2 decimals. *As built today:* When the transaction is found, the system shall show its transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP. Rules: TIRC-BR-080.
- **TIRC-REQ-F-084** (formatting): The system shall show the transaction's ID, card number, type and category codes, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP, with the amount signed, 8 digits before the decimal point and 2 decimals. *As built today:* The system shall show the transaction amount on the View Transaction screen with a leading sign, 8 digits before the decimal point (leading zeros kept) and 2 decimals. Rules: TIRC-BR-081.
- **TIRC-REQ-F-085** (legacy interaction): The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'. *As built today:* When the user presses PF3 on the View Transaction screen, the system shall return to the program that opened the screen, or to the main menu (COMEN01C) if no calling program is recorded. Rules: TIRC-BR-082.
- **TIRC-REQ-F-086** (formatting): The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'. *As built today:* When the user presses PF4 on the View Transaction screen, the system shall blank the Tran ID, all transaction details and the message, and show the empty screen with the cursor on the Tran ID field. Rules: TIRC-BR-083.
- **TIRC-REQ-F-087** (legacy interaction): The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'. *As built today:* When the user presses PF5 on the View Transaction screen, the system shall go to the transaction list (COTRN00C). Rules: TIRC-BR-084.
- **TIRC-REQ-F-088** (legacy interaction): The system shall let the user go back to where they came from (or the main menu), clear the screen, or go to the transaction list, and shall answer any other key with 'Invalid key pressed. Please see below...'. *As built today:* If the user presses any key other than Enter, PF3, PF4 or PF5 on the View Transaction screen, then the system shall show the screen again with the message 'Invalid key pressed. Please see below...'. Rules: TIRC-BR-085.
- **TIRC-REQ-N-002** (design note): The system shall look up transactions for viewing without changing them, and keep the user's session between interactions. *As built today:* When a transaction is looked up on the View Transaction screen, the system shall read it from the transaction file with an update lock that it never uses to change the record, holding the lock until the interaction ends. Rules: TIRC-BR-086.
- **TIRC-REQ-N-003** (design note): The system shall look up transactions for viewing without changing them, and keep the user's session between interactions. *As built today:* The system shall end each View Transaction interaction by keeping the session data and waiting for the user's next key under transaction CT01. Rules: TIRC-BR-087.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TIRC-BR-072 | View screen entry: sign-on guard and automatic lookup of a transaction picked from the list | business rule | WHEN the View Transaction program starts without any session data, THE system SHALL transfer to the sign-on program (COSGN00C). | high | app/cbl/COTRN01C.cbl:86-109, app/cbl/COTRN01C.cbl:136-139, app/cbl/COTRN00C.cbl:183-195 |
| TIRC-BR-073 | Show transaction view on first entry | legacy interaction | WHEN the View Transaction screen is opened for the first time in a visit, THE screen SHALL clear the message and all fields, place the cursor on the Tran ID field and show the screen. | high | app/cbl/COTRN01C.cbl:86-109, app/cbl/COTRN01C.cbl:136-139, app/cbl/COTRN00C.cbl:183-195 |
| TIRC-BR-074 | Show transaction view on first entry | business rule | WHEN the View Transaction screen is opened for the first time with a transaction already selected (for example with 'S' on the transaction list), THE screen SHALL put that ID in the Tran ID field and look it up and show it automatically. | high | app/cbl/COTRN01C.cbl:86-109, app/cbl/COTRN01C.cbl:136-139, app/cbl/COTRN00C.cbl:183-195 |
| TIRC-BR-075 | Route user action by pressed key | business rule | WHEN the user presses Enter on the View Transaction screen, THE screen SHALL look up and show the transaction whose ID is entered. | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-076 | Require non-empty transaction ID | business rule | WHEN the user asks to view a transaction with the Tran ID left blank, THE View Transaction screen SHALL show 'Tran ID can NOT be empty...', put the cursor on the Tran ID field and not look anything up. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-077 | Look up transaction by ID | design note | WHEN a Tran ID is entered, THE View Transaction screen SHALL clear the previously shown transaction details and read the transaction file (TRANSACT) for that exact ID. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-078 | Report transaction not found | business rule | WHEN no transaction exists with the entered Tran ID, THE View Transaction screen SHALL show 'Transaction ID NOT found...' with the cursor on the Tran ID field and no details. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-079 | Transaction ID is required and must exist before details are shown | error handling | WHEN reading the transaction fails for any reason other than not found, THE View Transaction screen SHALL show 'Unable to lookup Transaction...' with the cursor on the Tran ID field, and write the response and reason codes to the system log. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-080 | Display retrieved transaction details | formatting | WHEN the transaction is found, THE View Transaction screen SHALL show its transaction ID, card number, type code, category code, source, amount, description, original and processed timestamps, and merchant ID, name, city and ZIP. | high | app/cbl/COTRN01C.cbl:144-192, app/cbl/COTRN01C.cbl:267-296 |
| TIRC-BR-081 | Transaction amount display format | formatting | THE View Transaction screen SHALL show the amount with a leading sign, 8 digits before the decimal point (leading zeros kept) and 2 decimals. | medium | app/cbl/COTRN01C.cbl:49, app/cbl/COTRN01C.cbl:177, app/cbl/COTRN01C.cbl:183, app/cpy/CVTRA05Y.cpy:10 |
| TIRC-BR-082 | Route user action by pressed key | legacy interaction | WHEN the user presses PF3 on the View Transaction screen, THE system SHALL return to the program that opened the screen, or to the main menu (COMEN01C) if no calling program is recorded. | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-083 | Route user action by pressed key | formatting | WHEN the user presses PF4 on the View Transaction screen, THE screen SHALL blank the Tran ID, all transaction details and the message, and show the empty screen with the cursor on the Tran ID field. | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-084 | Route user action by pressed key | legacy interaction | WHEN the user presses PF5 on the View Transaction screen, THE system SHALL go to the transaction list (COTRN00C). | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-085 | Reject invalid key press | legacy interaction | WHEN the user presses any key other than Enter, PF3, PF4 or PF5, THE View Transaction screen SHALL be shown again with the message 'Invalid key pressed. Please see below...'. | high | app/cbl/COTRN01C.cbl:110-133, app/cbl/COTRN01C.cbl:197-208, app/cbl/COTRN01C.cbl:301-326, app/cpy/CSMSG01Y.cpy:20-21 |
| TIRC-BR-086 | View-only screen reads the transaction with an update lock | design note | WHEN a transaction is looked up on the View Transaction screen, THE system SHALL read it from the transaction file with an update lock that it never uses to change the record, holding the lock until the interaction ends. | medium | app/cbl/COTRN01C.cbl:269-278, app/cbl/COTRN01C.cbl:136-139 |
| TIRC-BR-087 | View screen entry: sign-on guard and automatic lookup of a transaction picked from the list | design note | THE View Transaction program SHALL end each interaction by keeping the session data and waiting for the user's next key under transaction CT01. | high | app/cbl/COTRN01C.cbl:86-109, app/cbl/COTRN01C.cbl:136-139, app/cbl/COTRN00C.cbl:183-195 |

### Key entities

- CVTRA05Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)

### Needs clarification

- SME-164: The view-transaction screen only displays a transaction, yet it locks the record for update while reading it. Is that lock deliberate (for example, to stop changes while someone is viewing it), or can the new system read the record without a lock? (Application architect) On TIRC-BR-086, TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-080, TIRC-BR-084, TIRC-BR-085, TIRC-BR-074.
- SME-165: On the view-transaction screen, what should happen when someone opens it directly, with no information passed in from a previous screen? (Transaction inquiry product owner) On TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-080, TIRC-BR-084, TIRC-BR-085, TIRC-BR-074.
- SME-166: On the view-transaction screen, what should happen, and what message should the user see, when looking up a transaction fails for a reason other than 'transaction not found'? (Transaction inquiry product owner) On TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-080, TIRC-BR-084, TIRC-BR-085, TIRC-BR-074.
- SME-167: The view-transaction screen reads a legacy file called TRANSACT. Is that the transaction master data store? (Data migration team) On TIRC-BR-076, TIRC-BR-077, TIRC-BR-078, TIRC-BR-080, TIRC-BR-084, TIRC-BR-085, TIRC-BR-074.
- DEF-081: Is this intended? When a selected transaction is looked up on first entry, the screen is sent twice: once inside the lookup and again right after it, with the second send repeating the same content. (Subject-matter expert) On TIRC-BR-074, TIRC-BR-087.
- DEF-173: Is this intended? The stored amount holds 9 digits before the decimal point but the display holds only 8, so an amount of 100,000,000.00 or more loses its leading digit on screen (e.g. 123,456,789.00 shows '+23456789.00'). (Subject-matter expert) On TIRC-BR-081.
- DEF-192: Is this intended? A view-only screen reads the transaction for update, taking an exclusive lock it never needs; other tasks wanting that record must wait until this interaction ends. (Subject-matter expert) On TIRC-BR-086.

### Decision table gaps

None.
