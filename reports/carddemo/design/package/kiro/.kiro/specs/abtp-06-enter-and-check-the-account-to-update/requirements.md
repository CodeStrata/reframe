# Requirements: Enter and check the account to update (ABTP-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

On the account update screen the operator first enters the number of the account to update, and only that number is checked before the account is looked up. It serves account maintenance operators. It must never look up an account from a missing, non-numeric or all-zero number, and must always tell the operator what to enter next.

**User story:** As an account maintenance operator, I want to enter the number of the account I want to update and have it checked, so that only a valid account is looked up for update.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C06-N-01**: The system shall start each account update by asking only for the account number, ignore any other entries until the account has been fetched, and treat a blank or '*' number as not entered. (restates ABTP-REQ-F-051, ABTP-REQ-F-052)
- **ABTP-C06-N-02**: The system shall refuse to search without an account number, showing 'No input received'. (restates ABTP-REQ-F-053)
- **ABTP-C06-N-03**: The system shall accept only a numeric, non-zero account number as the account to look up, and otherwise show 'Account Number if supplied must be a 11 digit Non-Zero Number'. (restates ABTP-REQ-F-054, ABTP-REQ-F-055)
- **ABTP-C06-N-04**: The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies. (restates ABTP-REQ-F-056, ABTP-REQ-F-057, ABTP-REQ-F-058)
- **ABTP-C06-N-05**: The system shall always show the operator the current information message and the current error message. (restates ABTP-REQ-F-059)

## Requirements

### Requirement 1: ABTP-REQ-F-051 (design note)

**Business need (ABTP-C06-N-01):** The system shall start each account update by asking only for the account number, ignore any other entries until the account has been fetched, and treat a blank or '*' number as not entered.

**As built today:** When the operator submits the account update screen, the system shall clear the previously entered new values, treat an account number entered as '*' or left blank as not supplied, and otherwise take the entered number as the search key for the account to update.

#### Acceptance criteria

1. When the operator submits the account update screen, the system shall clear the previously entered new values, treat an account number entered as '*' or left blank as not supplied, and otherwise take the entered number as the search key for the account to update. (rules ABTP-BR-061, ABTP-BR-062)
2. GIVEN account number: 00000012345; state: details not fetched WHEN the account update processes these inputs THEN Only the account number is taken; other screen fields are ignored (ABTP-C06-AC-01; ABTP-BR-061) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN account number: * WHEN the account update processes these inputs THEN Account number treated as not supplied (ABTP-C06-AC-02; ABTP-BR-061) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account number entered: '*' WHEN the Account Update Input Capture processes these inputs THEN The account is treated as not supplied, and the later check reports 'Account number not provided'. (ABTP-C06-AC-03; ABTP-BR-062)
5. GIVEN Account number entered: 00000000001 WHEN the Account Update Input Capture processes these inputs THEN Account 00000000001 is the selected account. (ABTP-C06-AC-04; ABTP-BR-062)

### Requirement 2: ABTP-REQ-F-052 (design note)

**Business need (ABTP-C06-N-01):** The system shall start each account update by asking only for the account number, ignore any other entries until the account has been fetched, and treat a blank or '*' number as not entered.

**As built today:** While no account details have been fetched yet, the system shall capture and validate only the account number, ignore the other fields on the screen, clear any previously held account data and apply no other field checks.

#### Acceptance criteria

1. While no account details have been fetched yet, the system shall capture and validate only the account number, ignore the other fields on the screen, clear any previously held account data and apply no other field checks. (rules ABTP-BR-061, ABTP-BR-063, ABTP-BR-064, ABTP-BR-065)
2. GIVEN account number: 00000012345; state: details not fetched WHEN the account update processes these inputs THEN Only the account number is taken; other screen fields are ignored (ABTP-C06-AC-01; ABTP-BR-061) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account details fetched: No; Credit limit entered: 9000.00 WHEN the Account Update Input Capture processes these inputs THEN Only the account number is taken; the credit limit entry is ignored. (ABTP-C06-AC-05; ABTP-BR-063)
4. GIVEN Details fetched: no; Account number: 00000000011; First name: JOHN WHEN the Account Update screen processes these inputs THEN Only the account number is checked; the name entry is ignored (ABTP-C06-AC-06; ABTP-BR-064) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
5. GIVEN Details fetched: no; Account number: 00000000011; State: ZZ WHEN the Account Update screen processes these inputs THEN No state check is made; only the account number is checked (ABTP-C06-AC-07; ABTP-BR-065)

### Requirement 3: ABTP-REQ-F-053 (business rule)

**Business need (ABTP-C06-N-02):** The system shall refuse to search without an account number, showing 'No input received'.

**As built today:** If no account has been fetched yet and the account number is left blank or entered as '*', then the system shall reject the search, flag an input error, mark the search key as blank, clear the account number to zeros and show 'No input received'.

#### Acceptance criteria

1. If no account has been fetched yet and the account number is left blank or entered as '*', then the system shall reject the search, flag an input error, mark the search key as blank, clear the account number to zeros and show 'No input received'. (rules ABTP-BR-066, ABTP-BR-067)
2. GIVEN account number: blank WHEN the account update validation processes these inputs THEN Search rejected; the screen shows 'No input received' and the account number is set to 00000000000 (ABTP-C06-AC-08; ABTP-BR-066) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Details fetched: no; Account number: (blank) WHEN the Account Update screen processes these inputs THEN Error message 'No input received' (ABTP-C06-AC-09; ABTP-BR-067)
4. GIVEN Details fetched: no; Account number: '*' WHEN the Account Update screen processes these inputs THEN Error message 'No input received' (ABTP-C06-AC-10; ABTP-BR-067)

### Requirement 4: ABTP-REQ-F-054 (business rule)

**Business need (ABTP-C06-N-03):** The system shall accept only a numeric, non-zero account number as the account to look up, and otherwise show 'Account Number if supplied must be a 11 digit Non-Zero Number'.

**As built today:** If the account number entered for the search is not numeric or is all zeros, then the system shall reject the search and, if no other message is pending, show 'Account Number if supplied must be a 11 digit Non-Zero Number'.

#### Acceptance criteria

1. If the account number entered for the search is not numeric or is all zeros, then the system shall reject the search and, if no other message is pending, show 'Account Number if supplied must be a 11 digit Non-Zero Number'. (rules ABTP-BR-068)
2. GIVEN No account has been fetched and no other message is pending WHEN The operator submits account number '12AB5678901' THEN The search is rejected and the screen shows 'Account Number if supplied must be a 11 digit Non-Zero Number' (ABTP-C06-AC-15; ABTP-BR-068)
3. GIVEN No account has been fetched and no other message is pending WHEN The operator submits account number '00000000000' THEN The search is rejected and the screen shows 'Account Number if supplied must be a 11 digit Non-Zero Number' (ABTP-C06-AC-16; ABTP-BR-068)

### Requirement 5: ABTP-REQ-F-055 (business rule)

**Business need (ABTP-C06-N-03):** The system shall accept only a numeric, non-zero account number as the account to look up, and otherwise show 'Account Number if supplied must be a 11 digit Non-Zero Number'.

**As built today:** When the account number entered for the search is numeric and not zero, the system shall accept it as a valid search key and carry it forward as the account to look up.

#### Acceptance criteria

1. When the account number entered for the search is numeric and not zero, the system shall accept it as a valid search key and carry it forward as the account to look up. (rules ABTP-BR-069)
2. GIVEN No account has been fetched WHEN The operator submits account number '00000012345' THEN The number is accepted as the search key and 00000012345 is carried forward as the account to look up (ABTP-C06-AC-17; ABTP-BR-069)

### Requirement 6: ABTP-REQ-F-056 (formatting)

**Business need (ABTP-C06-N-04):** The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies.

**As built today:** When the account update screen is shown on first entry or reset after a save, the system shall show the information message 'Enter or update id of account to update'.

#### Acceptance criteria

1. When the account update screen is shown on first entry or reset after a save, the system shall show the information message 'Enter or update id of account to update'. (rules ABTP-BR-070)
2. GIVEN Entry: first entry from the main menu WHEN the Account Update screen processes these inputs THEN Information message 'Enter or update id of account to update' (ABTP-C06-AC-11; ABTP-BR-070) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 7: ABTP-REQ-F-057 (formatting)

**Business need (ABTP-C06-N-04):** The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies.

**As built today:** When the account update screen is sent and it is not the first entry and no account details have been fetched yet, the system shall show the information message 'Enter or update id of account to update'.

#### Acceptance criteria

1. When the account update screen is sent and it is not the first entry and no account details have been fetched yet, the system shall show the information message 'Enter or update id of account to update'. (rules ABTP-BR-071)
2. GIVEN First entry: No; Account details fetched: No WHEN the Account Update Screen processes these inputs THEN The information line shows 'Enter or update id of account to update'. (ABTP-C06-AC-12; ABTP-BR-071) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 8: ABTP-REQ-F-058 (formatting)

**Business need (ABTP-C06-N-04):** The system shall prompt 'Enter or update id of account to update' whenever no account has been fetched and no other information message applies.

**As built today:** While the screen is in none of the states that set their own information message and no information message is set yet, the system shall show the information message 'Enter or update id of account to update'.

#### Acceptance criteria

1. While the screen is in none of the states that set their own information message and no information message is set yet, the system shall show the information message 'Enter or update id of account to update'. (rules ABTP-BR-072)
2. GIVEN screen state: none of the listed states; information message: blank WHEN the account update screen processes these inputs THEN The screen shows 'Enter or update id of account to update' (ABTP-C06-AC-13; ABTP-BR-072) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 9: ABTP-REQ-F-059 (formatting)

**Business need (ABTP-C06-N-05):** The system shall always show the operator the current information message and the current error message.

**As built today:** The system shall always show the current information message and the current error or return message in their own message lines when the account update screen is sent.

#### Acceptance criteria

1. The system shall always show the current information message and the current error or return message in their own message lines when the account update screen is sent. (rules ABTP-BR-073)
2. GIVEN information message: 'Changes validated.Press F5 to save'; return message: blank WHEN the account update screen processes these inputs THEN The info line shows 'Changes validated.Press F5 to save' and the error line is blank (ABTP-C06-AC-14; ABTP-BR-073)
