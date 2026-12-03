# Feature specification: Navigate the account update screen

**Feature:** ABTP-C22 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C22)

As an account maintenance operator, I want the account update screen to guide me from choosing an account, through editing and confirming, back to a fresh search, so that I always know which keys apply and what happens next.

Guides the account maintenance operator through the account update screen: choose an account, edit it, confirm with F5, discard with F12, leave with F3, and start a new search after a save. It serves account maintenance operators. It must never save without an explicit F5 on validated changes, and must always make clear which action applies next.

**Acceptance scenarios:**

1. **Given** arrived from: COMEN01C, first time, **when** the account update screen processes these inputs, **then** Empty update screen with 'Enter or update id of account to update' (ABTP-C22-AC-01)
2. **Given** account number: 00000000001; customer on file: yes, **when** the account update processes these inputs, **then** Account and customer details shown with 'Update account details presented above.' (ABTP-C22-AC-02)
3. **Given** state: S; key: Enter, **when** the account update processes these inputs, **then** Entries read, checked, and the screen is shown again with the resulting message (ABTP-C22-AC-03)
4. **Given** credit limit typed: 9000.00; stored credit limit: 5000.00; key: F12, **when** the account update processes these inputs, **then** Screen shows credit limit 5000.00 again; nothing saved (ABTP-C22-AC-04)
5. **Given** state: showing details; key: F12; credit limit typed: 9000.00, **when** the account update processes these inputs, **then** The stored credit limit is shown again; nothing is saved (ABTP-C22-AC-05)
6. **Given** state: S; key: F5, **when** the account update processes these inputs, **then** Treated as Enter; nothing saved (ABTP-C22-AC-06)
7. **Given** state: showing details ('S'); key: F5, **when** the account update processes these inputs, **then** Processed as Enter; nothing is saved (ABTP-C22-AC-07)
8. **Given** state: any; key: F7, **when** the account update processes these inputs, **then** Processed as Enter (ABTP-C22-AC-08)
9. **Given** state: changes await confirmation ('N'); key: F5, **when** the account update processes these inputs, **then** The save is attempted (ABTP-C22-AC-09)
10. **Given** key: F3; calling program: none recorded, **when** the account update processes these inputs, **then** Control passes to COMEN01C with transaction CM00 (ABTP-C22-AC-10)
11. **Given** previous state: C; key: Enter, **when** the account update processes these inputs, **then** Empty search screen with 'Enter or update id of account to update' (ABTP-C22-AC-11)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C22-N-01**: The system shall start account update with a clean screen asking 'Enter or update id of account to update'. (restates ABTP-REQ-F-180)
- **ABTP-C22-N-02**: The system shall show the account and its customer for editing with 'Update account details presented above.' once the operator enters a valid account number. (restates ABTP-REQ-F-181)
- **ABTP-C22-N-03**: The system shall check each submission, decide the next step and show the screen again. (restates ABTP-REQ-F-182)
- **ABTP-C22-N-04**: The system shall let the operator discard their edits with F12 and see the stored values again. (restates ABTP-REQ-F-183)
- **ABTP-C22-N-05**: The system shall save only on F5 while validated changes await confirmation, showing 'Changes validated.Press F5 to save' again for any other key without re-checking. (restates ABTP-REQ-F-184, ABTP-REQ-F-185)
- **ABTP-C22-N-06**: The system shall accept Enter and F3 at any time, F5 only while changes await confirmation and F12 only after details are fetched, and treat any other key as Enter. (restates ABTP-REQ-F-185)
- **ABTP-C22-N-07**: The system shall return the operator to the screen they came from, or to the main menu, when they press F3. (restates ABTP-REQ-F-186)
- **ABTP-C22-N-08**: The system shall start a fresh search with 'Enter or update id of account to update' on the next submission after a save completes or fails. (restates ABTP-REQ-F-187)

## Requirements

### Functional requirements

- **ABTP-REQ-F-180** (formatting): The system shall start account update with a clean screen asking 'Enter or update id of account to update'. *As built today:* When the operator first arrives at account update (from the main menu, or with no data carried over), the system shall clear any earlier state and ask for the account number with 'Enter or update id of account to update'. Rules: ABTP-BR-204.
- **ABTP-REQ-F-181** (business rule): The system shall show the account and its customer for editing with 'Update account details presented above.' once the operator enters a valid account number. *As built today:* When no account details are shown yet and the operator presses Enter with a valid account number, the system shall read the account and its customer and, if the customer is found, show the details for editing (state 'S') with 'Update account details presented above.'. Rules: ABTP-BR-205.
- **ABTP-REQ-F-182** (design note): The system shall check each submission, decide the next step and show the screen again. *As built today:* When the operator submits the screen and it is not a first arrival, not F3 and not after a completed or failed save, the system shall read the screen, check the entries, decide the next state and show the screen again. Rules: ABTP-BR-206.
- **ABTP-REQ-F-183** (business rule): The system shall let the operator discard their edits with F12 and see the stored values again. *As built today:* When account details are shown and the operator presses F12, the system shall discard the entered changes, re-read the account and customer and show the stored values (state 'S'). Rules: ABTP-BR-207, ABTP-BR-208.
- **ABTP-REQ-F-184** (legacy interaction): The system shall save only on F5 while validated changes await confirmation, showing 'Changes validated.Press F5 to save' again for any other key without re-checking. *As built today:* While changes are validated and awaiting confirmation ('N'), when the operator presses a key other than F5, the system shall not save and shall show the details again with 'Changes validated.Press F5 to save', without re-checking the fields. Rules: ABTP-BR-209.
- **ABTP-REQ-F-185** (business rule): The system shall save only on F5 while validated changes await confirmation, showing 'Changes validated.Press F5 to save' again for any other key without re-checking. The system shall accept Enter and F3 at any time, F5 only while changes await confirmation and F12 only after details are fetched, and treat any other key as Enter. *As built today:* The system shall accept Enter and F3 at any time, F5 only while changes await confirmation (state 'N'), and F12 only after account details have been fetched, and shall treat any other key as Enter. Rules: ABTP-BR-210, ABTP-BR-211.
- **ABTP-REQ-F-186** (design note): The system shall return the operator to the screen they came from, or to the main menu, when they press F3. *As built today:* When the operator presses F3, the system shall commit and transfer to the calling program and transaction, or to the main menu COMEN01C / CM00 when no caller is recorded. Rules: ABTP-BR-212.
- **ABTP-REQ-F-187** (business rule): The system shall start a fresh search with 'Enter or update id of account to update' on the next submission after a save completes or fails. *As built today:* When a save has completed ('C') or failed ('L' or 'F') and the operator next submits the screen, the system shall clear the selected account and screen state and ask for a new account number with 'Enter or update id of account to update'. Rules: ABTP-BR-213.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-204 | Show search screen on first entry | formatting | WHEN the operator first arrives at account update (from the main menu, or with no data carried over), THE account update screen SHALL clear any earlier state and ask for the account number with 'Enter or update id of account to update'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-205 | Fetch account details for editing | business rule | WHEN no account details are shown yet and the operator presses Enter with a valid account number, THE account update SHALL read the account and its customer and, if the customer is found, show the details for editing (state 'S') with 'Update account details presented above.'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-206 | Process operator input and respond | design note | WHEN the operator submits the screen and it is not a first arrival, not F3 and not after a completed or failed save, THE account update SHALL read the screen, check the entries, decide the next state and show the screen again. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-207 | Fetch account details for editing | business rule | WHEN account details are shown and the operator presses F12, THE account update SHALL discard the edits, read the account again and show the stored values (state 'S'). | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-208 | Function key eligibility depends on update stage | business rule | WHEN the operator presses F12 after details have been fetched, THE account update SHALL re-read the account and customer and show the stored values again, discarding the entered changes. | high | app/cbl/COACTUPC.cbl:898-916, app/cbl/COACTUPC.cbl:927-959, app/cbl/COACTUPC.cbl:2568-2580, app/cbl/COACTUPC.cbl:556-559 |
| ABTP-BR-209 | Keep state for errors or unconfirmed changes | legacy interaction | WHEN changes are validated and awaiting confirmation ('N') and the operator presses a key other than F5, THE account update SHALL not save and SHALL show the details again with 'Changes validated.Press F5 to save', without re-checking the fields. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-210 | Account update screen state machine with explicit save confirmation | business rule | THE account update SHALL accept F5 only while changes await confirmation ('N') and F12 only once details are shown; any other key except F3 SHALL be treated as Enter. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-211 | Restrict allowed keys by update state | design note | THE account update SHALL accept Enter and F3 at any time, F5 only while changes await confirmation (state 'N'), and F12 only after account details have been fetched, and SHALL treat any other key as Enter. | high | app/cbl/COACTUPC.cbl:898-916, app/cbl/COACTUPC.cbl:927-959, app/cbl/COACTUPC.cbl:2568-2580, app/cbl/COACTUPC.cbl:556-559 |
| ABTP-BR-212 | Function key eligibility depends on update stage | design note | WHEN the operator presses F3, THE account update SHALL commit and transfer to the calling program and transaction, or to the main menu COMEN01C / CM00 when no caller is recorded. | high | app/cbl/COACTUPC.cbl:898-916, app/cbl/COACTUPC.cbl:927-959, app/cbl/COACTUPC.cbl:2568-2580, app/cbl/COACTUPC.cbl:556-559 |
| ABTP-BR-213 | Restart after completed or failed save | business rule | WHEN a save has completed ('C') or failed ('L' or 'F') and the operator next submits the screen, THE account update SHALL clear the selected account and screen state and ask for a new account number with 'Enter or update id of account to update'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSLKPCDY (working storage)
- CSMSG01Y (working storage)
- CSSETATY (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CSUTLDPY (working storage)
- CSUTLDWY (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-058: After a save on the account update screen succeeds, what should happen next: should the screen start over at the search screen, or go back to showing the saved account details? (Product owner) On ABTP-BR-204, ABTP-BR-213, ABTP-BR-206, ABTP-BR-211.
- SME-059: On the account update screen, what should happen when the account is found but its customer record is missing? Should retrieval stop there, and what should the system record and show to the operator? (Product owner) On ABTP-BR-207.
- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-209.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-209.
- DEF-076: Is this intended? There are three possible defects. (1) If the customer record cannot be locked at save time (only the message 'Could not lock customer record for update' is set), none of the failure outcomes match, so the state becomes 'C' and 'Changes committed to database' is shown although nothing was saved. (2) In state 'N' the field checks are skipped, so values the operator types after validation are saved by F5 without being checked. (3) The decision step's branch for state 'C' can never run, because the main dispatch handles 'C' before that step is reached. (Subject-matter expert) On ABTP-BR-204, ABTP-BR-213, ABTP-BR-206, ABTP-BR-205, ABTP-BR-207, ABTP-BR-209.

### Decision table gaps

- Key handling on the account update screen: No rule in this function gives the message or state when the account number for update is invalid or the account/customer is not found.
