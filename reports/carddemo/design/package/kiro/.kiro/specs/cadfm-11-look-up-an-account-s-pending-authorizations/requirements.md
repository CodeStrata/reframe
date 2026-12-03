# Requirements: Look up an account's pending authorizations (CADFM-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Lets a customer service representative enter an account and see its customer details, credit and cash limits and pending-authorization totals, with the first page of its pending authorizations. It must never show details for an account id that is blank or not numeric, and must say plainly when the account, its card link or its customer cannot be found or read.

**User story:** As a customer service representative, I want to enter an account and see its customer details, limits and pending-authorization totals, so that I can review the account's authorization activity.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C11-N-01**: The system shall open the pending authorization view on the account passed by the calling screen when it is numeric, and blank otherwise. (restates CADFM-REQ-F-074)
- **CADFM-C11-N-02**: The system shall require an account id, showing 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits. (restates CADFM-REQ-F-075, CADFM-REQ-F-076)
- **CADFM-C11-N-03**: The system shall show, for an entered account, the customer id and name, two address lines, phone number, credit limit and cash limit, and keep that account as the one being viewed. (restates CADFM-REQ-F-077, CADFM-REQ-F-078, CADFM-REQ-F-079)
- **CADFM-C11-N-04**: The system shall tell the user when the account has no card link, the account does not exist or the customer does not exist, naming the account or customer and the response and reason codes. (restates CADFM-REQ-F-080, CADFM-REQ-F-081)
- **CADFM-C11-N-05**: The system shall tell the user of a system error, with the response and reason codes, and list no pending authorizations when the account's card link, account or customer cannot be read. (restates CADFM-REQ-F-082)
- **CADFM-C11-N-06**: The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some. (restates CADFM-REQ-F-077, CADFM-REQ-F-083, CADFM-REQ-F-084, CADFM-REQ-F-085)
- **CADFM-C11-N-07**: The system shall let the user return to the main menu from the pending authorization view, and show 'Invalid key pressed. Please see below...' for any action it does not offer. (restates CADFM-REQ-F-086, CADFM-REQ-F-087)

## Requirements

### Requirement 1: CADFM-REQ-F-074 (legacy interaction)

**Business need (CADFM-C11-N-01):** The system shall open the pending authorization view on the account passed by the calling screen when it is numeric, and blank otherwise.

**As built today:** When the list is opened from another screen for the first time, the system shall use the account number passed by the caller when it is numeric (otherwise leave the account blank), gather the account and authorization details, and display the screen cleared.

#### Acceptance criteria

1. When the list is opened from another screen for the first time, the system shall use the account number passed by the caller when it is numeric (otherwise leave the account blank), gather the account and authorization details, and display the screen cleared. (rules CADFM-BR-072)

### Requirement 2: CADFM-REQ-F-075 (business rule)

**Business need (CADFM-C11-N-02):** The system shall require an account id, showing 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits.

**As built today:** If the user presses Enter with the Account ID blank, then the system shall show 'Please enter Acct Id...', flag an error, clear the account being viewed and place the cursor on the Account ID field.

#### Acceptance criteria

1. If the user presses Enter with the Account ID blank, then the system shall show 'Please enter Acct Id...', flag an error, clear the account being viewed and place the cursor on the Account ID field. (rules CADFM-BR-073)
2. GIVEN Key pressed: Enter; Account ID: (blank) WHEN the Pending Authorization summary screen processes these inputs THEN Message 'Please enter Acct Id...' is shown, the Account ID field is shown blank and no account or authorization details are loaded (CADFM-C11-AC-01; CADFM-BR-073) *Legacy interaction: Enter, enter, clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CADFM-REQ-F-076 (business rule)

**Business need (CADFM-C11-N-02):** The system shall require an account id, showing 'Please enter Acct Id...' when it is blank and 'Acct Id must be Numeric ...' when it is not all digits.

**As built today:** If the user presses Enter with an Account ID that is not all digits, then the system shall show 'Acct Id must be Numeric ...', flag an error, clear the account being viewed and place the cursor on the Account ID field.

#### Acceptance criteria

1. If the user presses Enter with an Account ID that is not all digits, then the system shall show 'Acct Id must be Numeric ...', flag an error, clear the account being viewed and place the cursor on the Account ID field. (rules CADFM-BR-074)
2. GIVEN Key pressed: Enter; Account ID: 12A45678901 WHEN the Pending Authorization summary screen processes these inputs THEN Message 'Acct Id must be Numeric ...' is shown and the Account ID field is redisplayed blank (CADFM-C11-AC-02; CADFM-BR-074) *Legacy interaction: Enter, clear, cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: CADFM-REQ-F-077 (business rule)

**Business need (CADFM-C11-N-03, CADFM-C11-N-06):** The system shall show, for an entered account, the customer id and name, two address lines, phone number, credit limit and cash limit, and keep that account as the one being viewed. The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some.

**As built today:** When the user presses Enter with a numeric Account ID, the system shall keep it as the current account for the session, load that account's details and its first page of pending authorizations, and redisplay the screen showing the account number.

#### Acceptance criteria

1. When the user presses Enter with a numeric Account ID, the system shall keep it as the current account for the session, load that account's details and its first page of pending authorizations, and redisplay the screen showing the account number. (rules CADFM-BR-075, CADFM-BR-076)
2. GIVEN Key pressed: Enter; Account ID: 00000000011 WHEN the Pending Authorization summary screen processes these inputs THEN Account 00000000011 is kept for the session, its details and first five pending authorizations are shown, and the Account ID field shows 00000000011 (CADFM-C11-AC-03; CADFM-BR-075) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000011; Row 3 selection: S; Row 4 selection: S WHEN the Pending Authorization List processes these inputs THEN Row 3's selection code and authorization key are kept; row 4 is ignored (CADFM-C11-AC-04; CADFM-BR-076) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account number: 00000000011; Row selections: all blank WHEN the Pending Authorization List processes these inputs THEN No selection is kept; the list for the account is shown (CADFM-C11-AC-05; CADFM-BR-076) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CADFM-REQ-F-078 (business rule)

**Business need (CADFM-C11-N-03):** The system shall show, for an entered account, the customer id and name, two address lines, phone number, credit limit and cash limit, and keep that account as the one being viewed.

**As built today:** When an account number is present for the inquiry, the system shall find the account's card cross-reference by account number, read the account master by the cross-reference account and the customer master by the cross-reference customer, clear the five list rows and restart at page 0.

#### Acceptance criteria

1. When an account number is present for the inquiry, the system shall find the account's card cross-reference by account number, read the account master by the cross-reference account and the customer master by the cross-reference customer, clear the five list rows and restart at page 0. (rules CADFM-BR-077, CADFM-BR-078)
2. GIVEN Account ID: 00000000011; Cross-reference: exists with customer 000000011 WHEN the Pending Authorization summary screen processes these inputs THEN Account limits and customer name and address for customer 000000011 are shown (CADFM-C11-AC-06; CADFM-BR-077)
3. GIVEN Account number: 00000000011; Pending summary: exists, 12 authorizations WHEN the Pending Authorization Inquiry processes these inputs THEN Account and customer details are shown and page 1 of the authorizations is listed (CADFM-C11-AC-07; CADFM-BR-078) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account number: 00000000022; Pending summary: none WHEN the Pending Authorization Inquiry processes these inputs THEN Account details are shown with zero counts and an empty list (CADFM-C11-AC-08; CADFM-BR-078) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 6: CADFM-REQ-F-079 (formatting)

**Business need (CADFM-C11-N-03):** The system shall show, for an entered account, the customer id and name, two address lines, phone number, credit limit and cash limit, and keep that account as the one being viewed.

**As built today:** When account details are gathered, the system shall show the customer id, customer name, two address lines, phone number, credit limit and cash limit.

#### Acceptance criteria

1. When account details are gathered, the system shall show the customer id, customer name, two address lines, phone number, credit limit and cash limit. (rules CADFM-BR-079)
2. GIVEN Account id: 00000000011; Account credit limit: 5000.00; Account cash limit: 1500.00 WHEN the Pending Authorization View processes these inputs THEN The screen shows the customer id, name, address lines and phone, credit limit 5000.00 and cash limit 1500.00 (CADFM-C11-AC-09; CADFM-BR-079)

### Requirement 7: CADFM-REQ-F-080 (business rule)

**Business need (CADFM-C11-N-04):** The system shall tell the user when the account has no card link, the account does not exist or the customer does not exist, naming the account or customer and the response and reason codes.

**As built today:** If no card cross-reference exists for the entered account, then the system shall show 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>' with the cursor on the Account ID field.

#### Acceptance criteria

1. If no card cross-reference exists for the entered account, then the system shall show 'Account:<account> not found in XREF file. Resp:<code> Reas:<code>' with the cursor on the Account ID field. (rules CADFM-BR-080)
2. GIVEN the user enters Account ID 00000000099 and no card cross-reference exists for it WHEN the user presses Enter THEN 'Account:00000000099 not found in XREF file. Resp:<code> Reas:<code>' is shown with the response and reason codes, and the cursor is on the Account ID field (CADFM-C11-AC-14; CADFM-BR-080)

### Requirement 8: CADFM-REQ-F-081 (business rule)

**Business need (CADFM-C11-N-04):** The system shall tell the user when the account has no card link, the account does not exist or the customer does not exist, naming the account or customer and the response and reason codes.

**As built today:** If the account master or customer master record is not found, then the system shall show 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' or 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>' respectively.

#### Acceptance criteria

1. If the account master or customer master record is not found, then the system shall show 'Account:<account> not found in ACCT file. Resp:<code> Reas:<code>' or 'Customer:<customer> not found in CUST file. Resp:<code> Reas:<code>' respectively. (rules CADFM-BR-081)
2. GIVEN the user enters Account ID 00000000011, its card cross-reference exists but no account master record exists for it WHEN the user presses Enter THEN 'Account:00000000011 not found in ACCT file. Resp:<code> Reas:<code>' is shown with the response and reason codes (CADFM-C11-AC-15; CADFM-BR-081)
3. GIVEN the user enters Account ID 00000000011, its card cross-reference names customer 000000011 and no customer master record exists for it WHEN the user presses Enter THEN 'Customer:000000011 not found in CUST file. Resp:<code> Reas:<code>' is shown with the response and reason codes (CADFM-C11-AC-16; CADFM-BR-081)

### Requirement 9: CADFM-REQ-F-082 (error handling)

**Business need (CADFM-C11-N-05):** The system shall tell the user of a system error, with the response and reason codes, and list no pending authorizations when the account's card link, account or customer cannot be read.

**As built today:** If reading the cross-reference, account master or customer master fails for any reason other than not found, then the system shall flag an error, show 'Account:<key> System error while reading XREF file.', '... ACCT file.' or 'Customer:<key> System error while reading CUST file.' with the response and reason codes, and not list pending authorizations.

#### Acceptance criteria

1. If reading the cross-reference, account master or customer master fails for any reason other than not found, then the system shall flag an error, show 'Account:<key> System error while reading XREF file.', '... ACCT file.' or 'Customer:<key> System error while reading CUST file.' with the response and reason codes, and not list pending authorizations. (rules CADFM-BR-082)
2. GIVEN the user enters Account ID 00000000011 and reading its card cross-reference fails for a reason other than not found WHEN the user presses Enter THEN an error is flagged, 'Account:00000000011 System error while reading XREF file.' is shown with the response and reason codes, and no pending authorizations are listed (CADFM-C11-AC-17; CADFM-BR-082)
3. GIVEN the user enters Account ID 00000000011 and reading the customer master for customer 000000011 fails for a reason other than not found WHEN the user presses Enter THEN an error is flagged, 'Customer:000000011 System error while reading CUST file.' is shown with the response and reason codes, and no pending authorizations are listed (CADFM-C11-AC-18; CADFM-BR-082)

### Requirement 10: CADFM-REQ-F-083 (design note)

**Business need (CADFM-C11-N-06):** The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some.

**As built today:** When account details are gathered, the system shall read the account's pending-authorization summary by account id, treating it as found when the read succeeds and as not found when no summary exists, and load the first page of authorizations only when a summary exists.

#### Acceptance criteria

1. When account details are gathered, the system shall read the account's pending-authorization summary by account id, treating it as found when the read succeeds and as not found when no summary exists, and load the first page of authorizations only when a summary exists. (rules CADFM-BR-083, CADFM-BR-078)
2. GIVEN Account number: 00000000011; Pending summary: exists, 12 authorizations WHEN the Pending Authorization Inquiry processes these inputs THEN Account and customer details are shown and page 1 of the authorizations is listed (CADFM-C11-AC-07; CADFM-BR-078) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000022; Pending summary: none WHEN the Pending Authorization Inquiry processes these inputs THEN Account details are shown with zero counts and an empty list (CADFM-C11-AC-08; CADFM-BR-078) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
4. GIVEN Account id: 00000000011; Summary record: exists WHEN the Pending Authorization View processes these inputs THEN The summary is marked found ('Y') and its totals are used (CADFM-C11-AC-10; CADFM-BR-083)
5. GIVEN Account id: 00000000022; Summary record: none (status 'GE') WHEN the Pending Authorization View processes these inputs THEN The summary is marked not found ('N') (CADFM-C11-AC-11; CADFM-BR-083)

### Requirement 11: CADFM-REQ-F-084 (formatting)

**Business need (CADFM-C11-N-06):** The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some.

**As built today:** When the pending-authorization summary is found, the system shall show its approved count, declined count, approved amount, declined amount, credit balance and cash balance.

#### Acceptance criteria

1. When the pending-authorization summary is found, the system shall show its approved count, declined count, approved amount, declined amount, credit balance and cash balance. (rules CADFM-BR-084)
2. GIVEN Approved count / amount: 3 / 250.00; Declined count / amount: 1 / 80.00; Credit balance / cash balance: 1200.00 / 100.00 WHEN the Pending Authorization View processes these inputs THEN The screen shows approved 003 for 250.00, declined 001 for 80.00, credit balance 1200.00 and cash balance 100.00 (CADFM-C11-AC-12; CADFM-BR-084)

### Requirement 12: CADFM-REQ-F-085 (formatting)

**Business need (CADFM-C11-N-06):** The system shall show the account's pending approved and declined counts and amounts and its credit and cash balances, as zero when it has no pending authorizations, and list its first page of pending authorizations when it has some.

**As built today:** When no pending-authorization summary exists for the account, the system shall show zero for the approved and declined counts and amounts and for the credit and cash balances.

#### Acceptance criteria

1. When no pending-authorization summary exists for the account, the system shall show zero for the approved and declined counts and amounts and for the credit and cash balances. (rules CADFM-BR-085)
2. GIVEN Account id: 00000000022; Summary record: none WHEN the Pending Authorization View processes these inputs THEN All six summary fields show 0 (CADFM-C11-AC-13; CADFM-BR-085)

### Requirement 13: CADFM-REQ-F-086 (legacy interaction)

**Business need (CADFM-C11-N-07):** The system shall let the user return to the main menu from the pending authorization view, and show 'Invalid key pressed. Please see below...' for any action it does not offer.

**As built today:** When the user presses PF3 on the pending authorization list, the system shall transfer to the main menu (COMEN01C), recording that it came from program COPAUS0C, transaction CPVS.

#### Acceptance criteria

1. When the user presses PF3 on the pending authorization list, the system shall transfer to the main menu (COMEN01C), recording that it came from program COPAUS0C, transaction CPVS. (rules CADFM-BR-086)

### Requirement 14: CADFM-REQ-F-087 (legacy interaction)

**Business need (CADFM-C11-N-07):** The system shall let the user return to the main menu from the pending authorization view, and show 'Invalid key pressed. Please see below...' for any action it does not offer.

**As built today:** If the user presses a key other than Enter, PF3, PF7 or PF8, then the system shall show 'Invalid key pressed. Please see below...' with the cursor on the account number and redisplay the screen.

#### Acceptance criteria

1. If the user presses a key other than Enter, PF3, PF7 or PF8, then the system shall show 'Invalid key pressed. Please see below...' with the cursor on the account number and redisplay the screen. (rules CADFM-BR-087)
