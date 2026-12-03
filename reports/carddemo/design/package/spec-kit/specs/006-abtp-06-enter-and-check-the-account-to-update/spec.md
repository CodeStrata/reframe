# Feature specification: Enter and check the account to update

**Feature:** ABTP-C06 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C06)

As an account maintenance operator, I want to enter the number of the account I want to update and have it checked, so that only a valid account is looked up for update.

On the account update screen the operator first enters the number of the account to update, and only that number is checked before the account is looked up. It serves account maintenance operators. It must never look up an account from a missing, non-numeric or all-zero number, and must always tell the operator what to enter next.

**Acceptance scenarios:**

1. **Given** account number: 00000012345; state: details not fetched, **when** the account update processes these inputs, **then** Only the account number is taken; other screen fields are ignored (ABTP-C06-AC-01)
2. **Given** account number: *, **when** the account update processes these inputs, **then** Account number treated as not supplied (ABTP-C06-AC-02)
3. **Given** Account number entered: '*', **when** the Account Update Input Capture processes these inputs, **then** The account is treated as not supplied, and the later check reports 'Account number not provided'. (ABTP-C06-AC-03)
4. **Given** Account number entered: 00000000001, **when** the Account Update Input Capture processes these inputs, **then** Account 00000000001 is the selected account. (ABTP-C06-AC-04)
5. **Given** Account details fetched: No; Credit limit entered: 9000.00, **when** the Account Update Input Capture processes these inputs, **then** Only the account number is taken; the credit limit entry is ignored. (ABTP-C06-AC-05)
6. **Given** Details fetched: no; Account number: 00000000011; First name: JOHN, **when** the Account Update screen processes these inputs, **then** Only the account number is checked; the name entry is ignored (ABTP-C06-AC-06)
7. **Given** Details fetched: no; Account number: 00000000011; State: ZZ, **when** the Account Update screen processes these inputs, **then** No state check is made; only the account number is checked (ABTP-C06-AC-07)
8. **Given** account number: blank, **when** the account update validation processes these inputs, **then** Search rejected; the screen shows 'No input received' and the account number is set to 00000000000 (ABTP-C06-AC-08)
9. **Given** Details fetched: no; Account number: (blank), **when** the Account Update screen processes these inputs, **then** Error message 'No input received' (ABTP-C06-AC-09)
10. **Given** Details fetched: no; Account number: '*', **when** the Account Update screen processes these inputs, **then** Error message 'No input received' (ABTP-C06-AC-10)
11. **Given** Entry: first entry from the main menu, **when** the Account Update screen processes these inputs, **then** Information message 'Enter or update id of account to update' (ABTP-C06-AC-11)
12. **Given** First entry: No; Account details fetched: No, **when** the Account Update Screen processes these inputs, **then** The information line shows 'Enter or update id of account to update'. (ABTP-C06-AC-12)
13. **Given** screen state: none of the listed states; information message: blank, **when** the account update screen processes these inputs, **then** The screen shows 'Enter or update id of account to update' (ABTP-C06-AC-13)
14. **Given** information message: 'Changes validated.Press F5 to save'; return message: blank, **when** the account update screen processes these inputs, **then** The info line shows 'Changes validated.Press F5 to save' and the error line is blank (ABTP-C06-AC-14)
15. **Given** No account has been fetched and no other message is pending, **when** The operator submits account number '12AB5678901', **then** The search is rejected and the screen shows 'Account Number if supplied must be a 11 digit Non-Zero Number' (ABTP-C06-AC-15)
16. **Given** No account has been fetched and no other message is pending, **when** The operator submits account number '00000000000', **then** The search is rejected and the screen shows 'Account Number if supplied must be a 11 digit Non-Zero Number' (ABTP-C06-AC-16)
17. **Given** No account has been fetched, **when** The operator submits account number '00000012345', **then** The number is accepted as the search key and 00000012345 is carried forward as the account to look up (ABTP-C06-AC-17)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C06-N-01**: The system shall start each account update by asking only for the account number, ignore any other entries until the account has been fetched, and treat a blank or '*' number as not entered. (restates ABTP-REQ-F-051, ABTP-REQ-F-052)
- **ABTP-C06-N-02**: The system shall refuse to search without an account number, showing 'No input received'. (restates ABTP-REQ-F-053)
- **ABTP-C06-N-03**: The system shall accept only a numeric, non-zero account number as the account to look up, and otherwise show 'Account Number if supplied must be a 11 digit Non-Zero Number'. (restates ABTP-REQ-F-054, ABTP-REQ-F-055)
- **ABTP-C06-N-04**: The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies. (restates ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058)
- **ABTP-C06-N-05**: The system shall always show the operator the current information message and the current error message. (restates ABTP-REQ-F-059)

## Requirements

### Functional requirements

- **ABTP-REQ-F-051** (design note): The system shall start each account update by asking only for the account number, ignore any other entries until the account has been fetched, and treat a blank or '*' number as not entered. *As built today:* When the operator submits the account update screen, the system shall clear the previously entered new values, treat an account number entered as '*' or left blank as not supplied, and otherwise take the entered number as the search key for the account to update. Rules: ABTP-BR-061, ABTP-BR-062.
- **ABTP-REQ-F-052** (design note): The system shall start each account update by asking only for the account number, ignore any other entries until the account has been fetched, and treat a blank or '*' number as not entered. *As built today:* While no account details have been fetched yet, the system shall capture and validate only the account number, ignore the other fields on the screen, clear any previously held account data and apply no other field checks. Rules: ABTP-BR-061, ABTP-BR-063, ABTP-BR-064, ABTP-BR-065.
- **ABTP-REQ-F-053** (business rule): The system shall refuse to search without an account number, showing 'No input received'. *As built today:* If no account has been fetched yet and the account number is left blank or entered as '*', then the system shall reject the search, flag an input error, mark the search key as blank, clear the account number to zeros and show 'No input received'. Rules: ABTP-BR-066, ABTP-BR-067.
- **ABTP-REQ-F-054** (business rule): The system shall accept only a numeric, non-zero account number as the account to look up, and otherwise show 'Account Number if supplied must be a 11 digit Non-Zero Number'. *As built today:* If the account number entered for the search is not numeric or is all zeros, then the system shall reject the search and, if no other message is pending, show 'Account Number if supplied must be a 11 digit Non-Zero Number'. Rules: ABTP-BR-068.
- **ABTP-REQ-F-055** (business rule): The system shall accept only a numeric, non-zero account number as the account to look up, and otherwise show 'Account Number if supplied must be a 11 digit Non-Zero Number'. *As built today:* When the account number entered for the search is numeric and not zero, the system shall accept it as a valid search key and carry it forward as the account to look up. Rules: ABTP-BR-069.
- **ABTP-REQ-F-056** (formatting): The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies. *As built today:* When the account update screen is shown on first entry or reset after a save, the system shall show the information message 'Enter or update id of account to update'. Rules: ABTP-BR-070.
- **ABTP-REQ-F-057** (formatting): The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies. *As built today:* When the account update screen is sent and it is not the first entry and no account details have been fetched yet, the system shall show the information message 'Enter or update id of account to update'. Rules: ABTP-BR-071.
- **ABTP-REQ-F-058** (formatting): The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies. *As built today:* While the screen is in none of the states that set their own information message and no information message is set yet, the system shall show the information message 'Enter or update id of account to update'. Rules: ABTP-BR-072.
- **ABTP-REQ-F-059** (formatting): The system shall always show the operator the current information message and the current error message. *As built today:* The system shall always show the current information message and the current error or return message in their own message lines when the account update screen is sent. Rules: ABTP-BR-073.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-061 | Capture entered account identifier | design note | WHEN the operator submits the account update screen, THE account update SHALL clear the previously entered new values, treat an account number of '*' or blank as not supplied and otherwise take it as the search key, and read no other field while details have not yet been fetched. | medium | app/cbl/COACTUPC.cbl:1032-1062 |
| ABTP-BR-062 | Interpret entered account number | design note | WHEN the operator submits the account update screen, THE Account Update Input Capture SHALL treat an account number entered as '*' or left blank as not supplied, and otherwise take the entered number as the account to update. | medium | app/cbl/COACTUPC.cbl:1047-1062, app/cbl/COACTUPC.cbl:1783-1797 |
| ABTP-BR-063 | Interpret entered account number | design note | WHEN no account details have been fetched yet, THE Account Update Input Capture SHALL capture only the account number and ignore the other fields on the screen. | medium | app/cbl/COACTUPC.cbl:1047-1062, app/cbl/COACTUPC.cbl:1783-1797 |
| ABTP-BR-064 | Validate search key before details fetched | design note | WHEN the operator submits the screen before any account details have been fetched, THE Account Update screen SHALL validate only the account number and clear any previously held account data before deciding the next step. | medium | app/cbl/COACTUPC.cbl:1429-1449, app/cbl/COACTUPC.cbl:1036-1046, app/cbl/COACTUPC.cbl:1783-1797, app/cbl/COACTUPC.cbl:489-490 |
| ABTP-BR-065 | Skip editing when details not fetched | design note | WHEN the inputs are checked before account details have been fetched, THE Account Update screen SHALL stop after the account number check and apply no other field checks. | medium | app/cbl/COACTUPC.cbl:1429-1449 |
| ABTP-BR-066 | Reject missing account number | business rule | WHEN no account has been fetched yet and the operator leaves the account number blank, THE account update validation SHALL reject the search, mark the search key as blank, clear the account number to zeros and show 'No input received'. | medium | app/cbl/COACTUPC.cbl:1783-1797, app/cbl/COACTUPC.cbl:1433-1446, app/cbl/COACTUPC.cbl:483-490 |
| ABTP-BR-067 | Validate search key before details fetched | business rule | WHEN the operator submits the screen before details are fetched and the account number is blank or '*', THE Account Update screen SHALL flag an input error and show the message 'No input received'. | medium | app/cbl/COACTUPC.cbl:1429-1449, app/cbl/COACTUPC.cbl:1036-1046, app/cbl/COACTUPC.cbl:1783-1797, app/cbl/COACTUPC.cbl:489-490 |
| ABTP-BR-068 | Reject non-numeric or zero account number | business rule | WHEN the account number entered for the search is not numeric or is all zeros, THE account update validation SHALL reject the search and, if no other message is pending, show 'Account Number if supplied must be a 11 digit Non-Zero Number'. | medium | app/cbl/COACTUPC.cbl:1799-1817, app/cbl/COACTUPC.cbl:2568-2576 |
| ABTP-BR-069 | Reject non-numeric or zero account number | business rule | WHEN the account number entered for the search is numeric and not zero, THE account update validation SHALL accept it as a valid search key and carry it forward as the account to look up. | medium | app/cbl/COACTUPC.cbl:1799-1817, app/cbl/COACTUPC.cbl:2568-2576 |
| ABTP-BR-070 | Prompt for account on first entry | formatting | WHEN the Account Update screen is shown on first entry (or reset after a save), THE Account Update screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2961, app/cbl/COACTUPC.cbl:468-469, app/cpy/COCOM01Y.cpy:30 |
| ABTP-BR-071 | Prompt for account when details not fetched | formatting | WHEN the account update screen is sent and it is not the first entry and no account details have been fetched yet, THE Account Update Screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2961, app/cbl/COACTUPC.cbl:468-469, app/cbl/COACTUPC.cbl:2978 |
| ABTP-BR-072 | Default to account prompt and show messages | formatting | WHEN the screen is in none of the states that set their own information message and no information message is set yet, THE account update screen SHALL show the information message 'Enter or update id of account to update'. | medium | app/cbl/COACTUPC.cbl:2955-2982, app/cbl/COACTUPC.cbl:463-469 |
| ABTP-BR-073 | Default to account prompt and show messages | formatting | THE account update screen SHALL always show the current information message and the current error or return message in their own message lines when the screen is sent. | medium | app/cbl/COACTUPC.cbl:2955-2982, app/cbl/COACTUPC.cbl:463-469 |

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

- SME-059: On the account update screen, what should happen when the account is found but its customer record is missing? Should retrieval stop there, and what should the system record and show to the operator? (Product owner) On ABTP-BR-063, ABTP-BR-066, ABTP-BR-069, ABTP-BR-067.
- DEF-114: Is this intended? The message 'Account number not provided' set for a blank account number is always overwritten with 'No input received' right after, so the more specific message is never shown. (Subject-matter expert) On ABTP-BR-066.

### Decision table gaps

None.
