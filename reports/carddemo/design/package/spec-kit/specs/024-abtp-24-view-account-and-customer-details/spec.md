# Feature specification: View account and customer details

**Feature:** ABTP-C24 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C24)

As a customer service user, I want the account view screen to prompt me, show the account's balances, limits and dates with its customer's profile, and return me to where I came from, so that I can answer account enquiries.

The Account View screen prompts a customer service user for an account number and shows the account's status, balances, limits and dates with its customer's profile, then returns the user to where they came from. It serves customer service users answering account enquiries. It must never show stale data from an earlier session, and it shows the customer's full, unmasked SSN, which the business must deliberately allow.

**Acceptance scenarios:**

1. **Given** Arriving from: COMEN01C; Context: ENTER, **when** the Account View processes these inputs, **then** Shared data is cleared and the empty account view screen follows (ABTP-C24-AC-01)
2. **Given** Account number entered: 00000012345, **when** the Account View screen processes these inputs, **then** Account field shows 00000012345 and info line shows 'Enter or update id of account to display' (ABTP-C24-AC-02)
3. **Given** account number entered: 00000000011; account lookup: found, **when** the Account View Screen processes these inputs, **then** Information line still shows 'Enter or update id of account to display' (ABTP-C24-AC-03)
4. **Given** account number entered: ABC, **when** the Account View Screen processes these inputs, **then** Message line shows 'Account Filter must be a non-zero 11 digit number' (ABTP-C24-AC-04)
5. **Given** account number entered: 00000000011; account lookup: found, **when** the Account View Screen processes these inputs, **then** Message line is blank (ABTP-C24-AC-05)
6. **Given** Account found: yes; Status: Y; Current balance: 1250.00, **when** the Account View screen processes these inputs, **then** Screen shows status Y, balance 1250.00 and the limits, cycle amounts, dates and group id (ABTP-C24-AC-06)
7. **Given** Customer found: yes; FICO: 720, **when** the Account View screen processes these inputs, **then** Screen shows FICO 720 with the name, address, phones and other customer details (ABTP-C24-AC-07)
8. **Given** Account 00000012345 whose customer is found with SSN 123456789, **when** The user views account 00000012345, **then** The SSN field shows '123-45-6789' in full, with no digits masked (ABTP-C24-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C24-N-01**: The system shall open Account View with a clean session and an empty account field, prompting 'Enter or update id of account to display'. (restates ABTP-REQ-F-199, ABTP-REQ-F-200, ABTP-REQ-F-205)
- **ABTP-C24-N-02**: The system shall validate each submitted account number and show either the error or the account and customer details, treating any key other than Enter or PF3 as Enter. (restates ABTP-REQ-F-201, ABTP-REQ-F-202)
- **ABTP-C24-N-03**: The system shall return the user to the screen they came from, or to the main menu, when they press PF3. (restates ABTP-REQ-F-203)
- **ABTP-C24-N-04**: The system shall keep showing the account number the user entered and show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, blank when there is no error. (restates ABTP-REQ-F-204, ABTP-REQ-F-206)
- **ABTP-C24-N-05**: The system shall show the account's status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiration and reissue dates and group id. (restates ABTP-REQ-F-207)
- **ABTP-C24-N-06**: The system shall show the customer's id, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag. (restates ABTP-REQ-F-208)
- **ABTP-C24-N-07**: The system shall show the customer's full Social Security number, unmasked, formatted as NNN-NN-NNNN. (restates ABTP-REQ-N-001)

## Requirements

### Functional requirements

- **ABTP-REQ-F-199** (design note): The system shall open Account View with a clean session and an empty account field, prompting 'Enter or update id of account to display'. *As built today:* When the Account View starts with no shared data, or arrives from the main menu (COMEN01C) other than as a re-entry, the system shall clear the shared data passed between screens and its own working data before going on. Rules: ABTP-BR-228.
- **ABTP-REQ-F-200** (legacy interaction): The system shall open Account View with a clean session and an empty account field, prompting 'Enter or update id of account to display'. *As built today:* When the Account View is entered fresh (context ENTER) and PF3 was not pressed, the system shall show the empty account view screen with 'Enter or update id of account to display', mark the conversation as a re-entry, and wait for input under transaction CAVW. Rules: ABTP-BR-229, ABTP-BR-230.
- **ABTP-REQ-F-201** (legacy interaction): The system shall validate each submitted account number and show either the error or the account and customer details, treating any key other than Enter or PF3 as Enter. *As built today:* When the user submits the screen on a re-entry and PF3 was not pressed, the system shall validate the account number, redisplay the screen with the error if it is invalid, and otherwise look up the account and customer and redisplay the screen with their details. Rules: ABTP-BR-231.
- **ABTP-REQ-F-202** (legacy interaction): The system shall validate each submitted account number and show either the error or the account and customer details, treating any key other than Enter or PF3 as Enter. *As built today:* When the user presses any key other than Enter or PF3, the system shall treat it as Enter. Rules: ABTP-BR-232.
- **ABTP-REQ-F-203** (legacy interaction): The system shall return the user to the screen they came from, or to the main menu, when they press PF3. *As built today:* When the user presses PF3, the system shall transfer control to the calling program and transaction, or to the main menu COMEN01C / CM00 when none is recorded, passing shared data marked as coming from COACTVWC / CAVW, context ENTER and user type 'U'. Rules: ABTP-BR-233.
- **ABTP-REQ-F-204** (formatting): The system shall keep showing the account number the user entered and show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, blank when there is no error. *As built today:* When the account view screen is shown with caller data, the system shall show the account number the user entered, or leave the account number field empty when none was entered. Rules: ABTP-BR-234, ABTP-BR-235.
- **ABTP-REQ-F-205** (formatting): The system shall open Account View with a clean session and an empty account field, prompting 'Enter or update id of account to display'. *As built today:* When the account view screen is prepared and no information message has been set, the system shall show the information message 'Enter or update id of account to display', which in practice shows every time. Rules: ABTP-BR-236, ABTP-BR-235.
- **ABTP-REQ-F-206** (formatting): The system shall keep showing the account number the user entered and show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, blank when there is no error. *As built today:* The system shall show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, which is blank when there is no error. Rules: ABTP-BR-237.
- **ABTP-REQ-F-207** (formatting): The system shall show the account's status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiration and reissue dates and group id. *As built today:* When the account (or its customer) was found, the system shall show the account status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiration and reissue dates, and group id. Rules: ABTP-BR-238.
- **ABTP-REQ-F-208** (formatting): The system shall show the customer's id, FICO score, date of birth, names, address, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag. *As built today:* When the customer was found, the system shall show the customer id, FICO score, date of birth, first, middle and last names, address lines, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag. Rules: ABTP-BR-239.
- **ABTP-REQ-N-001** (business rule): The system shall show the customer's full Social Security number, unmasked, formatted as NNN-NN-NNNN. *As built today:* When the customer was found, the system shall show the customer's full, unmasked Social Security number formatted as NNN-NN-NNNN. Rules: ABTP-BR-240.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-228 | Account view screen conversation lifecycle (enter / re-enter / exit) | design note | WHEN the Account View starts with no shared data, or arrives from the main menu (COMEN01C) other than as a re-entry, THE Account View SHALL clear the shared data passed between screens and its own working data before going on. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-229 | Show account search on first entry | legacy interaction | WHEN the Account View is entered fresh (context ENTER) and PF3 was not pressed, THE Account View SHALL show the empty account view screen with 'Enter or update id of account to display', mark the conversation as a re-entry, and wait for input under transaction CAVW. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-230 | Prompt or echo entered account number | legacy interaction | WHEN the account view screen is opened without any caller data, THE Account View Screen SHALL show the information message 'Enter or update id of account to display' and an empty account number field. | medium | app/cbl/COACTVWC.cbl:460-469, app/cbl/COACTVWC.cbl:528-534, app/cbl/COACTVWC.cbl:432, app/cbl/COACTVWC.cbl:561-565 |
| ABTP-BR-231 | Process re-entered account inquiry | legacy interaction | WHEN the user submits the screen on a re-entry and PF3 was not pressed, THE Account View SHALL validate the account number, redisplay the screen with the error if it is invalid, and otherwise look up the account and customer and redisplay the screen with their details. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-232 | Account view screen conversation lifecycle (enter / re-enter / exit) | legacy interaction | WHEN the user presses any key other than Enter or PF3 (for example PF7), THE Account View SHALL treat it as Enter. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-233 | Exit to destination program on PF3 | legacy interaction | WHEN the user presses PF3, THE Account View SHALL transfer control to the calling program and transaction, or to the main menu COMEN01C / CM00 when none is recorded, passing shared data marked as coming from COACTVWC / CAVW, context ENTER and user type 'U'. | high | app/cbl/COACTVWC.cbl:282-314, app/cbl/COACTVWC.cbl:323-374, app/cbl/COACTVWC.cbl:394-406, app/cbl/COACTVWC.cbl:113-114 |
| ABTP-BR-234 | Prompt or echo entered account number | legacy interaction | WHEN the account view screen is shown with caller data, THE Account View Screen SHALL show the account number the user entered, or leave the account number field empty when none was entered. | medium | app/cbl/COACTVWC.cbl:460-469, app/cbl/COACTVWC.cbl:528-534, app/cbl/COACTVWC.cbl:432, app/cbl/COACTVWC.cbl:561-565 |
| ABTP-BR-235 | Account and customer data shown on account view, including full SSN | formatting | THE Account View screen SHALL show the account number entered (blank when none was given) and, when there is no other information message, the prompt 'Enter or update id of account to display'. | high | app/cbl/COACTVWC.cbl:460-535, app/cbl/COACTVWC.cbl:110-114, app/cbl/COACTVWC.cbl:81-85, app/cpy/CVCUS01Y.cpy:17 |
| ABTP-BR-236 | Set default info and error messages | formatting | WHEN the account view screen is prepared and no information message has been set, THE Account View Screen SHALL show the information message 'Enter or update id of account to display'; because no other information message is ever set, this prompt shows every time. | medium | app/cbl/COACTVWC.cbl:110-118, app/cbl/COACTVWC.cbl:527-534, app/cbl/COACTVWC.cbl:689, app/cbl/COACTVWC.cbl:278 |
| ABTP-BR-237 | Set default info and error messages | formatting | THE Account View Screen SHALL show the current error message (for example 'No input received' or 'Account Filter must be a non-zero 11 digit number') in the message line, which is blank when there is no error. | medium | app/cbl/COACTVWC.cbl:110-118, app/cbl/COACTVWC.cbl:527-534, app/cbl/COACTVWC.cbl:689, app/cbl/COACTVWC.cbl:278 |
| ABTP-BR-238 | Display account master details | formatting | WHEN the account (or its customer) was found, THE Account View screen SHALL show the account status, current balance, credit limit, cash credit limit, current-cycle credit and debit, open, expiration and reissue dates, and group id. | high | app/cbl/COACTVWC.cbl:460-535, app/cbl/COACTVWC.cbl:110-114, app/cbl/COACTVWC.cbl:81-85, app/cpy/CVCUS01Y.cpy:17 |
| ABTP-BR-239 | Display customer details with formatted SSN | formatting | WHEN the customer was found, THE Account View screen SHALL show the customer id, FICO score, date of birth, first, middle and last names, address lines, state, ZIP, country, both phone numbers, government id, EFT account and primary-cardholder flag. | high | app/cbl/COACTVWC.cbl:460-535, app/cbl/COACTVWC.cbl:110-114, app/cbl/COACTVWC.cbl:81-85, app/cpy/CVCUS01Y.cpy:17 |
| ABTP-BR-240 | Display customer details with formatted SSN | business rule | WHEN the customer was found, THE Account View screen SHALL show the customer's full, unmasked Social Security number formatted as NNN-NN-NNNN. | high | app/cbl/COACTVWC.cbl:460-535, app/cbl/COACTVWC.cbl:110-114, app/cbl/COACTVWC.cbl:81-85, app/cpy/CVCUS01Y.cpy:17 |

### Key entities

- CSMSG02Y (file record)
- CVACT01Y (file record)
- CVACT03Y (file record)
- CVCUS01Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVACT02Y (working storage)
- CVCRD01Y (working storage)

### Needs clarification

- SME-072: On the account view screen, if the account is missing from the account master file, should the lookup stop and show no customer details, even when the cross-reference and customer records exist? (Account servicing business owner) On ABTP-BR-234, ABTP-BR-237, ABTP-BR-229, ABTP-BR-231, ABTP-BR-233, ABTP-BR-238, ABTP-BR-240.
- SME-073: On the account view screen, should account details be shown when only the customer was found and the account was not? (Business analyst) On ABTP-BR-234, ABTP-BR-237, ABTP-BR-229, ABTP-BR-231, ABTP-BR-233, ABTP-BR-238, ABTP-BR-240.
- SME-074: When no account number is entered on the account view screen, which message should the operator see: 'No input received' or 'Account number not provided'? (Business analyst) On ABTP-BR-234, ABTP-BR-237, ABTP-BR-229, ABTP-BR-231, ABTP-BR-233, ABTP-BR-238, ABTP-BR-240.
- DEF-077: Is this intended? Arriving from the main menu clears the whole shared data area, including the signed-on user id and user type, and PF3 then hard-sets user type 'U' on the way back. (Subject-matter expert) On ABTP-BR-229, ABTP-BR-231, ABTP-BR-233.
- DEF-094: Confirm this is deliberate: The full Social Security number is shown unmasked on the screen to any user of the account view. (Subject-matter expert) On ABTP-BR-238, ABTP-BR-240.
- DEF-115: Is this intended? The success message 'Displaying details of given Account' is defined but never set; after a successful lookup the screen still shows the prompt 'Enter or update id of account to display', and the dark-colour branch for an empty info message can never run. (Subject-matter expert) On ABTP-BR-237.

### Decision table gaps

None.
