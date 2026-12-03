# Look up an account to view (ABTP-C23)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk medium

## Introduction

Validates the account number a customer service user enters and resolves it, through the card cross-reference, to the account and its customer. It serves customer service users answering account enquiries. It must never show the wrong account and must always say clearly why an account could not be shown.

**User story:** As a customer service user, I want to enter an account number and have it validated and resolved to its account and customer, so that I see the right account or a clear reason why it could not be shown.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C23-N-01**: The system shall reject a blank or '*' account number with 'No input received', mark the account field in red and clear the account in context. (restates ABTP-REQ-F-188, ABTP-REQ-F-189)
- **ABTP-C23-N-02**: The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field in red and clearing the account in context. (restates ABTP-REQ-F-190, ABTP-REQ-F-191)
- **ABTP-C23-N-03**: The system shall find the account's customer and card through the card cross-reference, then show the account and that customer. (restates ABTP-REQ-F-192, ABTP-REQ-F-193)
- **ABTP-C23-N-04**: The system shall tell the user when the account is not in the cross-reference ('Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>', without looking further), not in the account master ('Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>') or its customer is not in the customer master ('CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'). (restates ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196)
- **ABTP-C23-N-05**: The system shall report any other lookup failure as 'File Error: READ on <file> returned RESP <code>,RESP2 <code>', naming the cross-reference, account or customer store, in place of any earlier message. (restates ABTP-REQ-F-197)
- **ABTP-C23-N-06**: The system shall show only the first not-found or validation message raised in a request. (restates ABTP-REQ-F-198)

## Requirements

### Requirement 1: ABTP-REQ-F-188 (business rule)

**Business need (ABTP-C23-N-01):** The system shall reject a blank or '*' account number with 'No input received', mark the account field in red and clear the account in context.

**As built today:** If the account number entered on the Account View screen is blank or '*', then the system shall reject it with the message 'No input received', show '*' in red in the account field, and reset the account in context to 0.

#### Acceptance criteria

1. If the account number entered on the Account View screen is blank or '*', then the system shall reject it with the message 'No input received', show '*' in red in the account field, and reset the account in context to 0. (rules ABTP-BR-214, ABTP-BR-215, ABTP-BR-216)
2. GIVEN Account number entered: (blank) WHEN the Account View processes these inputs THEN Screen redisplays with 'No input received', the account field shows '*' in red, account in context is 0 (ABTP-C23-AC-01; ABTP-BR-214)
3. GIVEN Account number entered: * WHEN the Account View processes these inputs THEN Screen redisplays with 'No input received', the account field shows '*' in red (ABTP-C23-AC-02; ABTP-BR-214)
4. GIVEN account number entered: (blank) WHEN the Account View Screen processes these inputs THEN Field redisplayed as '*' in red with message 'No input received' (ABTP-C23-AC-03; ABTP-BR-215)
5. GIVEN account number: (blank) WHEN the Account View program processes these inputs THEN Message 'No input received' (ABTP-C23-AC-04; ABTP-BR-216)

### Requirement 2: ABTP-REQ-F-189 (historical artifact)

**Business need (ABTP-C23-N-01):** The system shall reject a blank or '*' account number with 'No input received', mark the account field in red and clear the account in context.

**As built today:** If the account number is blank or '*', then the system shall set 'Account number not provided' only as an interim message that is always replaced by 'No input received' before the screen is sent.

#### Acceptance criteria

1. If the account number is blank or '*', then the system shall set 'Account number not provided' only as an interim message that is always replaced by 'No input received' before the screen is sent. (rules ABTP-BR-217)
2. GIVEN Account number entered: (blank) WHEN the Account View processes these inputs THEN The user sees 'No input received', never 'Account number not provided' (ABTP-C23-AC-05; ABTP-BR-217)

### Requirement 3: ABTP-REQ-F-190 (business rule)

**Business need (ABTP-C23-N-02):** The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field in red and clearing the account in context.

**As built today:** If the account number entered is not 11 digits or is all zeros, then the system shall reject it with 'Account Filter must be a non-zero 11 digit number', show the account field in red, and reset the account in context to 0.

#### Acceptance criteria

1. If the account number entered is not 11 digits or is all zeros, then the system shall reject it with 'Account Filter must be a non-zero 11 digit number', show the account field in red, and reset the account in context to 0. (rules ABTP-BR-218)
2. GIVEN Account number entered: 12345 WHEN the Account View processes these inputs THEN Rejected with 'Account Filter must be a non-zero 11 digit number', field in red (ABTP-C23-AC-06; ABTP-BR-218)
3. GIVEN Account number entered: 00000000000 WHEN the Account View processes these inputs THEN Rejected with 'Account Filter must be a non-zero 11 digit number', account in context is 0 (ABTP-C23-AC-07; ABTP-BR-218)

### Requirement 4: ABTP-REQ-F-191 (business rule)

**Business need (ABTP-C23-N-02):** The system shall accept only a non-zero 11-digit account number, rejecting others with 'Account Filter must be a non-zero 11 digit number', marking the field in red and clearing the account in context.

**As built today:** When the account number entered is 11 digits and not all zeros, the system shall accept it as the account in context and go on to look the account up.

#### Acceptance criteria

1. When the account number entered is 11 digits and not all zeros, the system shall accept it as the account in context and go on to look the account up. (rules ABTP-BR-219)
2. GIVEN Account number entered: 00000012345 WHEN the Account View processes these inputs THEN Accepted; account 00000012345 becomes the account in context and is looked up (ABTP-C23-AC-08; ABTP-BR-219)

### Requirement 5: ABTP-REQ-F-192 (business rule)

**Business need (ABTP-C23-N-03):** The system shall find the account's customer and card through the card cross-reference, then show the account and that customer.

**As built today:** When the user submits a valid account number, the system shall look up the card cross-reference by account number (CXACAIX), then the account master (ACCTDAT) by account number, then the customer master (CUSTDAT) by the customer id taken from the cross-reference, and show what it found.

#### Acceptance criteria

1. When the user submits a valid account number, the system shall look up the card cross-reference by account number (CXACAIX), then the account master (ACCTDAT) by account number, then the customer master (CUSTDAT) by the customer id taken from the cross-reference, and show what it found. (rules ABTP-BR-220)
2. GIVEN Account 00000012345 is in the card cross-reference with customer id 000000123, in the account master, and customer 000000123 is in the customer master WHEN The user submits account number 00000012345 on the Account View screen THEN The cross-reference is read by account number, then the account master by account number, then the customer master by customer id 000000123, and the screen shows the account and customer details (ABTP-C23-AC-10; ABTP-BR-220)

### Requirement 6: ABTP-REQ-F-193 (design note)

**Business need (ABTP-C23-N-03):** The system shall find the account's customer and card through the card cross-reference, then show the account and that customer.

**As built today:** When the cross-reference record for the account is found, the system shall take the customer id and card number for the account from it.

#### Acceptance criteria

1. When the cross-reference record for the account is found, the system shall take the customer id and card number for the account from it. (rules ABTP-BR-221)
2. GIVEN Account number: 00000012345; Cross-reference: customer 000000042, card 4111111111111111 WHEN the account view processes these inputs THEN Customer 000000042 is the one read from the customer master; card 4111111111111111 is kept for the session. (ABTP-C23-AC-09; ABTP-BR-221)

### Requirement 7: ABTP-REQ-F-194 (business rule)

**Business need (ABTP-C23-N-04):** The system shall tell the user when the account is not in the cross-reference ('Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>', without looking further), not in the account master ('Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>') or its customer is not in the customer master ('CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>').

**As built today:** If the account number is not in the card cross-reference, then the system shall mark the account entry in error, show 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' and stop without reading the account or customer master.

#### Acceptance criteria

1. If the account number is not in the card cross-reference, then the system shall mark the account entry in error, show 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' and stop without reading the account or customer master. (rules ABTP-BR-222)
2. GIVEN Account 00000099999 is not in the card cross-reference WHEN The user submits account number 00000099999 THEN The account entry is in error, 'Account:00000099999 not found in Cross ref file. Resp:<code> Reas:<code>' is shown with the returned codes, and neither the account master nor the customer master is read (ABTP-C23-AC-11; ABTP-BR-222)

### Requirement 8: ABTP-REQ-F-195 (business rule)

**Business need (ABTP-C23-N-04):** The system shall tell the user when the account is not in the cross-reference ('Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>', without looking further), not in the account master ('Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>') or its customer is not in the customer master ('CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>').

**As built today:** If the account number is not in the account master, then the system shall mark the account entry in error and show 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>'.

#### Acceptance criteria

1. If the account number is not in the account master, then the system shall mark the account entry in error and show 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>'. (rules ABTP-BR-223)
2. GIVEN Account 00000012345 is in the card cross-reference but not in the account master WHEN The user submits account number 00000012345 THEN The account entry is in error and 'Account:00000012345 not found in Acct Master file.Resp:<code> Reas:<code>' is shown with the returned codes (ABTP-C23-AC-12; ABTP-BR-223)

### Requirement 9: ABTP-REQ-F-196 (business rule)

**Business need (ABTP-C23-N-04):** The system shall tell the user when the account is not in the cross-reference ('Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>', without looking further), not in the account master ('Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>') or its customer is not in the customer master ('CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>').

**As built today:** If the customer id from the cross-reference is not in the customer master and no earlier message has been set, then the system shall show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'.

#### Acceptance criteria

1. If the customer id from the cross-reference is not in the customer master and no earlier message has been set, then the system shall show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'. (rules ABTP-BR-224)
2. GIVEN Account 00000012345 is in the cross-reference with customer id 000000123 and in the account master, customer 000000123 is not in the customer master, and no earlier message is set WHEN The user submits account number 00000012345 THEN 'CustId:000000123 not found in customer master.Resp: <code> REAS:<code>' is shown with the returned codes (ABTP-C23-AC-13; ABTP-BR-224)

### Requirement 10: ABTP-REQ-F-197 (error handling)

**Business need (ABTP-C23-N-05):** The system shall report any other lookup failure as 'File Error: READ on <file> returned RESP <code>,RESP2 <code>', naming the cross-reference, account or customer store, in place of any earlier message.

**As built today:** If a read of the cross-reference, account master or customer master fails for any reason other than record not found, then the system shall mark the entry in error and show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' naming CXACAIX, ACCTDAT or CUSTDAT, replacing any earlier message.

#### Acceptance criteria

1. If a read of the cross-reference, account master or customer master fails for any reason other than record not found, then the system shall mark the entry in error and show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' naming CXACAIX, ACCTDAT or CUSTDAT, replacing any earlier message. (rules ABTP-BR-225, ABTP-BR-226)
2. GIVEN Reading the account master for a valid account fails with a response other than record not found, after an earlier message was set WHEN The user submits the account number THEN The entry is in error and 'File Error: READ on ACCTDAT returned RESP <code>,RESP2 <code>' is shown with the returned codes, replacing the earlier message (ABTP-C23-AC-14; ABTP-BR-225, ABTP-BR-226)

### Requirement 11: ABTP-REQ-F-198 (error handling)

**Business need (ABTP-C23-N-06):** The system shall show only the first not-found or validation message raised in a request.

**As built today:** If a not-found or validation check fails after another check in the same request has already set an error message, then the system shall keep the earlier message and not show the later one.

#### Acceptance criteria

1. If a not-found or validation check fails after another check in the same request has already set an error message, then the system shall keep the earlier message and not show the later one. (rules ABTP-BR-227)
2. GIVEN Account 00000012345 is in the cross-reference but not in the account master, and its customer is not in the customer master WHEN The user submits account number 00000012345 THEN Only 'Account:00000012345 not found in Acct Master file.Resp:<code> Reas:<code>' is shown; the customer-not-found message is not (ABTP-C23-AC-15; ABTP-BR-227)

## Screens and components

### Account (S-ACCOUNT-VIEW)

Find an account by number and see its status, dates, limits and balances together with the linked customer's details, with direct actions to update the account or pay its bill.

Prototype: `ui-reference/index.html#/S-ACCOUNT-VIEW`. Replaces the legacy screens CACTVWA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Account number | text | 11-digit account number (prefilled when opened from another screen) | Required: 'No input received' (the field is marked in error). Must be an 11-digit number that is not all zeros: 'Account Filter must be a non-zero 11 digit number'. |  | ABTP-REQ-F-188, ABTP-REQ-F-189, ABTP-REQ-F-190 |
| Find account | button | Looks up the card cross-reference, account and customer and shows them below |  |  | ABTP-REQ-F-192, ABTP-REQ-F-193 |
| Lookup result | message | Prompt 'Enter or update id of account to display' or the first error found: 'Account:<n> not found in Cross ref file', 'Account:<n> not found in Acct Master file', 'CustId:<id> not found in customer master', or a file read error; linked to the account number field |  |  | ABTP-REQ-F-194, ABTP-REQ-F-195, ABTP-REQ-F-196 |


## Data models

#### CSMSG02Y

File record of COACTVWC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT01Y

File record of COACTVWC. Source: `app/cpy/CVACT01Y.cpy`.

Record `ACCOUNT-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| ACCT-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| ACCT-CURR-BAL |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CASH-CREDIT-LIMIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-OPEN-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-REISSUE-DATE |  | X(10) | text, 10 characters |  |  |  |
| ACCT-CURR-CYC-CREDIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-CURR-CYC-DEBIT |  | S9(10)V99 | signed decimal, 10 integer and 2 fraction digits (zoned decimal) |  |  |  |
| ACCT-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| ACCT-GROUP-ID |  | X(10) | text, 10 characters |  |  |  |
| FILLER |  | X(178) | text, 178 characters |  |  |  |

#### CVACT03Y

File record of COACTVWC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COACTVWC. Source: `app/cpy/CVCUS01Y.cpy`.

Record `CUSTOMER-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-FIRST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-MIDDLE-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-LAST-NAME |  | X(25) | text, 25 characters |  |  |  |
| CUST-ADDR-LINE-1 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-2 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-LINE-3 |  | X(50) | text, 50 characters |  |  |  |
| CUST-ADDR-STATE-CD |  | X(02) | text, 2 characters |  |  |  |
| CUST-ADDR-COUNTRY-CD |  | X(03) | text, 3 characters |  |  |  |
| CUST-ADDR-ZIP |  | X(10) | text, 10 characters |  |  |  |
| CUST-PHONE-NUM-1 |  | X(15) | text, 15 characters |  |  |  |
| CUST-PHONE-NUM-2 |  | X(15) | text, 15 characters |  |  |  |
| CUST-SSN |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| CUST-GOVT-ISSUED-ID |  | X(20) | text, 20 characters |  |  |  |
| CUST-DOB-YYYY-MM-DD |  | X(10) | text, 10 characters |  |  |  |
| CUST-EFT-ACCOUNT-ID |  | X(10) | text, 10 characters |  |  |  |
| CUST-PRI-CARD-HOLDER-IND |  | X(01) | text, 1 character |  |  |  |
| CUST-FICO-CREDIT-SCORE |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| FILLER |  | X(168) | text, 168 characters |  |  |  |

- COCOM01Y (working storage of COACTVWC): see data-contracts.md.
- COTTL01Y (working storage of COACTVWC): see data-contracts.md.
- CSDAT01Y (working storage of COACTVWC): see data-contracts.md.
- CSMSG01Y (working storage of COACTVWC): see data-contracts.md.
- CSSTRPFY (working storage of COACTVWC): see data-contracts.md.
- CSUSR01Y (working storage of COACTVWC): see data-contracts.md.
- CVACT02Y (working storage of COACTVWC): see data-contracts.md.
- CVCRD01Y (working storage of COACTVWC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-214 | Treat asterisk or blank as no account | business rule | WHEN the account number entered on the Account View screen is blank or '*', THE Account View SHALL reject it with the message 'No input received', show '*' in red in the account field, and reset the account in context to 0. | high | app/cbl/COACTVWC.cbl:622-681, app/cbl/COACTVWC.cbl:116-124, app/cbl/COACTVWC.cbl:361-367, app/cbl/COACTVWC.cbl:527-532 |
| ABTP-BR-215 | Prompt or echo entered account number | business rule | WHEN the user submits the account view screen with no account number (blank or '*'), THE Account View Screen SHALL redisplay the account number field as '*' in red. | medium | app/cbl/COACTVWC.cbl:460-469, app/cbl/COACTVWC.cbl:528-534, app/cbl/COACTVWC.cbl:432, app/cbl/COACTVWC.cbl:561-565 |
| ABTP-BR-216 | Only the first error message is reported per interaction | business rule | WHEN the account number is left blank, THE Account View program SHALL show 'No input received', replacing 'Account number not provided'. | medium | app/cbl/COACTVWC.cbl:278, app/cbl/COACTVWC.cbl:649-676, app/cbl/COACTVWC.cbl:640-642, app/cbl/COACTVWC.cbl:121-124 |
| ABTP-BR-217 | Reject missing account number | historical artifact | WHEN the account number is blank or '*', THE Account View SHALL first set the message 'Account number not provided', but it is always replaced by 'No input received' before the screen is sent, so it is never shown. | high | app/cbl/COACTVWC.cbl:622-681, app/cbl/COACTVWC.cbl:116-124, app/cbl/COACTVWC.cbl:361-367, app/cbl/COACTVWC.cbl:527-532 |
| ABTP-BR-218 | Reject non-numeric or zero account number | business rule | WHEN the account number entered is not 11 digits (for example '12345' followed by spaces, or containing letters) or is all zeros, THE Account View SHALL reject it with 'Account Filter must be a non-zero 11 digit number', show the account field in red, and reset the account in context to 0. | high | app/cbl/COACTVWC.cbl:622-681, app/cbl/COACTVWC.cbl:116-124, app/cbl/COACTVWC.cbl:361-367, app/cbl/COACTVWC.cbl:527-532 |
| ABTP-BR-219 | Accept valid account number | business rule | WHEN the account number entered is 11 digits and not all zeros, THE Account View SHALL accept it as the account in context and go on to look the account up. | high | app/cbl/COACTVWC.cbl:622-681, app/cbl/COACTVWC.cbl:116-124, app/cbl/COACTVWC.cbl:361-367, app/cbl/COACTVWC.cbl:527-532 |
| ABTP-BR-220 | Orchestrate account and customer retrieval | business rule | WHEN the user submits a valid account number on the Account View screen, THE account view SHALL look up the card cross-reference by account number (CXACAIX), then the account master (ACCTDAT) by account number, then the customer master (CUSTDAT) by the customer id taken from the cross-reference, and show what it found. | high | app/cbl/COACTVWC.cbl:687-722, app/cbl/COACTVWC.cbl:723-773, app/cbl/COACTVWC.cbl:774-823, app/cbl/COACTVWC.cbl:825-872 |
| ABTP-BR-221 | Resolve customer from card cross-reference | design note | WHEN the cross-reference record for the account is found, THE account view SHALL take the customer id and card number for the account from it. | high | app/cbl/COACTVWC.cbl:687-722, app/cbl/COACTVWC.cbl:723-773, app/cbl/COACTVWC.cbl:774-823, app/cbl/COACTVWC.cbl:825-872 |
| ABTP-BR-222 | Report account missing from cross-reference | business rule | WHEN the account number is not in the card cross-reference, THE account view SHALL mark the account entry in error, show 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' and stop without reading the account or customer master. | high | app/cbl/COACTVWC.cbl:687-722, app/cbl/COACTVWC.cbl:723-773, app/cbl/COACTVWC.cbl:774-823, app/cbl/COACTVWC.cbl:825-872 |
| ABTP-BR-223 | Report account missing from account master | business rule | WHEN the account number is not in the account master, THE account view SHALL mark the account entry in error and show 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>'. | high | app/cbl/COACTVWC.cbl:687-722, app/cbl/COACTVWC.cbl:723-773, app/cbl/COACTVWC.cbl:774-823, app/cbl/COACTVWC.cbl:825-872 |
| ABTP-BR-224 | Report customer missing from customer master | business rule | WHEN the customer id from the cross-reference is not in the customer master and no earlier message has been set, THE account view SHALL show 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>'. | high | app/cbl/COACTVWC.cbl:687-722, app/cbl/COACTVWC.cbl:723-773, app/cbl/COACTVWC.cbl:774-823, app/cbl/COACTVWC.cbl:825-872 |
| ABTP-BR-225 | Account view lookup chain: card cross-reference, then account master, then customer master | error handling | WHEN a read of the cross-reference, account master or customer master fails for any reason other than record not found, THE account view SHALL mark the entry in error and show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' naming CXACAIX, ACCTDAT or CUSTDAT. | high | app/cbl/COACTVWC.cbl:687-722, app/cbl/COACTVWC.cbl:723-773, app/cbl/COACTVWC.cbl:774-823, app/cbl/COACTVWC.cbl:825-872 |
| ABTP-BR-226 | Only the first error message is reported per interaction | error handling | WHEN a file read fails with an unexpected response, THE Account View program SHALL show 'File Error: READ on <file> returned RESP <code>,RESP2 <code>', replacing any earlier message. | medium | app/cbl/COACTVWC.cbl:278, app/cbl/COACTVWC.cbl:649-676, app/cbl/COACTVWC.cbl:640-642, app/cbl/COACTVWC.cbl:121-124 |
| ABTP-BR-227 | Only the first error message is reported per interaction | error handling | WHEN a not-found or validation check fails after another check in the same request has already set an error message, THE Account View program SHALL keep the earlier message and not show the later one. | medium | app/cbl/COACTVWC.cbl:278, app/cbl/COACTVWC.cbl:649-676, app/cbl/COACTVWC.cbl:640-642, app/cbl/COACTVWC.cbl:121-124 |

### Worked examples

- ABTP-BR-214: Account number entered = (blank) → Screen redisplays with 'No input received', the account field shows '*' in red, account in context is 0
- ABTP-BR-214: Account number entered = * → Screen redisplays with 'No input received', the account field shows '*' in red
- ABTP-BR-215: account number entered = (blank) → Field redisplayed as '*' in red with message 'No input received'
- ABTP-BR-216: account number = (blank) → Message 'No input received'
- ABTP-BR-217: Account number entered = (blank) → The user sees 'No input received', never 'Account number not provided'
- ABTP-BR-218: Account number entered = 12345 → Rejected with 'Account Filter must be a non-zero 11 digit number', field in red
- ABTP-BR-218: Account number entered = 00000000000 → Rejected with 'Account Filter must be a non-zero 11 digit number', account in context is 0
- ABTP-BR-219: Account number entered = 00000012345 → Accepted; account 00000012345 becomes the account in context and is looked up
- ABTP-BR-221: Account number = 00000012345; Cross-reference = customer 000000042, card 4111111111111111 → Customer 000000042 is the one read from the customer master; card 4111111111111111 is kept for the session.

## Decision tables

#### Account number entry check

| Account number entered | Result | Rule |
|---|---|---|
| Blank or '*' | Reject 'No input received'; '*' in red; account in context 0 | ABTP-BR-214 |
| Not 11 digits, or all zeros | Reject 'Account Filter must be a non-zero 11 digit number'; field in red; account in context 0 | ABTP-BR-218 |
| 11 digits, not all zeros | Accept and look the account up | ABTP-BR-219 |

#### Account lookup chain

| Cross-reference read | Account master read | Customer master read | Result | Rule |
|---|---|---|---|---|
| Not found | Not read | Not read | Entry in error; 'Account:<account> not found in Cross ref file. Resp:<code> Reas:<code>' | ABTP-BR-222 |
| Found | Not found | - | Entry in error; 'Account:<account> not found in Acct Master file.Resp:<code> Reas:<code>' | ABTP-BR-223 |
| Found | - | Not found (no earlier message) | 'CustId:<customer id> not found in customer master.Resp: <code> REAS:<code>' | ABTP-BR-224 |
| Other error on any read | - | - | Entry in error; 'File Error: READ on <file> returned RESP <code>,RESP2 <code>' | ABTP-BR-225 |
| Found | Found | Found | Show account and customer details | ABTP-BR-220 |
| Found | Not found | Found | **Gap:** Rules do not say whether the customer master is still read, and the customer shown, when the account master record is missing; R57 suggests account details may show when only the customer was found. | |


## Design notes

- ABTP-BR-221: A keyed lookup of the card cross-reference by account number (a secondary index on account) that returns the customer id and card number used for the customer lookup.

## Open questions

- SME-072: On the account view screen, if the account is missing from the account master file, should the lookup stop and show no customer details, even when the cross-reference and customer records exist? (Account servicing business owner) On ABTP-BR-215, ABTP-BR-214, ABTP-BR-217, ABTP-BR-218, ABTP-BR-219, ABTP-BR-220, ABTP-BR-221, ABTP-BR-222, ABTP-BR-223, ABTP-BR-224, ABTP-BR-225.
- SME-073: On the account view screen, should account details be shown when only the customer was found and the account was not? (Business analyst) On ABTP-BR-215, ABTP-BR-214, ABTP-BR-217, ABTP-BR-218, ABTP-BR-219, ABTP-BR-220, ABTP-BR-221, ABTP-BR-222, ABTP-BR-223, ABTP-BR-224.
- SME-074: When no account number is entered on the account view screen, which message should the operator see: 'No input received' or 'Account number not provided'? (Business analyst) On ABTP-BR-215, ABTP-BR-214, ABTP-BR-217, ABTP-BR-218, ABTP-BR-219, ABTP-BR-220, ABTP-BR-221, ABTP-BR-222, ABTP-BR-223, ABTP-BR-224.
- SME-075: On the account view screen, should an unexpected file error replace a validation message that is already showing? Should a successful lookup show 'Displaying details of given Account'? (Customer-service operations lead) On ABTP-BR-227.
- DEF-047: Is this intended? The specific message 'Account number not provided' is always overwritten by the generic 'No input received' for a blank account number, so the first-message-wins guard has no effect here. (Subject-matter expert) On ABTP-BR-214, ABTP-BR-217, ABTP-BR-218, ABTP-BR-219.
- DEF-048: Is this intended? After an account-master miss or read error the chain does not stop: the check at line 704 tests a message value ('Did not find this account in account master file') that is never set, because the SET at line 792 is commented out and the message actually built is different. The program therefore still reads the customer master and, if the customer is found, shows the customer details together with account fields from an account record that was not read. The check at line 713 is likewise never true. (Subject-matter expert) On ABTP-BR-220, ABTP-BR-221, ABTP-BR-222, ABTP-BR-223, ABTP-BR-224, ABTP-BR-225.
- DEF-197: Is this intended? The checks that should stop the lookup after an account-master or customer-master miss compare the message text with values that are never set (the SETs are commented out), so after the account is not found the customer lookup still runs, and the screen may show customer details next to an account not-found error. (Subject-matter expert) On ABTP-BR-227.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (15 in all).
