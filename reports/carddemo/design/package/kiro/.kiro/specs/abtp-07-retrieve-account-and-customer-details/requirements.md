# Requirements: Retrieve account and customer details (ABTP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

Once a valid account number is entered, the system fetches the account and its linked customer through the card cross-reference, so the operator can review and update them. The same fetch reloads the stored values when the operator cancels their changes. It serves account maintenance operators. It must never show details for the wrong account or customer, and must tell the operator exactly which lookup failed.

**User story:** As an account maintenance operator, I want the system to fetch the account and its linked customer for the account I entered, so that I can see and update their current details.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C07-N-01**: The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against. (restates ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-065, ABTP-REQ-F-066)
- **ABTP-C07-N-02**: The system shall tell the operator when the account is not in the card cross-reference ('Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>') or the cross-reference cannot be read ('File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'), and then look up neither the account nor the customer. (restates ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064)
- **ABTP-C07-N-03**: The system shall tell the operator when the account is not found ('Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>') or cannot be read. (restates ABTP-REQ-F-067, ABTP-REQ-F-068)
- **ABTP-C07-N-04**: The system shall tell the operator when the customer is not found ('CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>') or cannot be read ('File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>'). (restates ABTP-REQ-F-069, ABTP-REQ-F-070)
- **ABTP-C07-N-05**: The system shall still complete the remaining lookups and keep what was found when the account or the customer is not found. (restates ABTP-REQ-F-071)

## Requirements

### Requirement 1: ABTP-REQ-F-060 (business rule)

**Business need (ABTP-C07-N-01):** The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against.

**As built today:** When a valid account number has been entered and no details are fetched yet, or the operator presses PF12 to cancel changes, the system shall look up the card cross-reference, then the account master, then the customer master for the linked customer, and store the fetched details as the original values.

#### Acceptance criteria

1. When a valid account number has been entered and no details are fetched yet, or the operator presses PF12 to cancel changes, the system shall look up the card cross-reference, then the account master, then the customer master for the linked customer, and store the fetched details as the original values. (rules ABTP-BR-074)
2. GIVEN Account number: 00000000001; Cross-reference, account and customer: all found WHEN the Account Detail Retrieval processes these inputs THEN The account and customer details are stored as the original values and shown for update. (ABTP-C07-AC-01; ABTP-BR-074) *Legacy interaction: PF12. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-061 (business rule)

**Business need (ABTP-C07-N-01):** The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against.

**As built today:** When the card cross-reference (read by account id) holds the entered account, the system shall take the linked customer id and card number from it for the rest of the lookup.

#### Acceptance criteria

1. When the card cross-reference (read by account id) holds the entered account, the system shall take the linked customer id and card number from it for the rest of the lookup. (rules ABTP-BR-075)
2. GIVEN Account id: 00000000001; Cross-reference: found, customer 000000001, card 4111111111111111 WHEN the Account Detail Retrieval processes these inputs THEN Customer 000000001 and card 4111111111111111 are used for the customer lookup and kept in the session. (ABTP-C07-AC-02; ABTP-BR-075)

### Requirement 3: ABTP-REQ-F-062 (business rule)

**Business need (ABTP-C07-N-02):** The system shall tell the operator when the account is not in the card cross-reference ('Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>') or the cross-reference cannot be read ('File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'), and then look up neither the account nor the customer.

**As built today:** If the entered account is not in the card cross-reference, then the system shall flag an input error, mark the account filter invalid and, if no message is already set, show 'Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>'.

#### Acceptance criteria

1. If the entered account is not in the card cross-reference, then the system shall flag an input error, mark the account filter invalid and, if no message is already set, show 'Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>'. (rules ABTP-BR-076)
2. GIVEN Account 00000012345 has no card cross-reference record and no message is set WHEN The operator searches for account 00000012345 THEN An input error is flagged, the account number is marked invalid and the screen shows 'Account:00000012345 not found in Cross ref file. Resp:<response> Reas:<reason>' with the lookup's response and reason codes (ABTP-C07-AC-07; ABTP-BR-076)

### Requirement 4: ABTP-REQ-F-063 (error handling)

**Business need (ABTP-C07-N-02):** The system shall tell the operator when the account is not in the card cross-reference ('Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>') or the cross-reference cannot be read ('File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'), and then look up neither the account nor the customer.

**As built today:** If reading the card cross-reference fails for any other reason, then the system shall flag an input error, mark the account filter invalid and show 'File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'.

#### Acceptance criteria

1. If reading the card cross-reference fails for any other reason, then the system shall flag an input error, mark the account filter invalid and show 'File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'. (rules ABTP-BR-077)
2. GIVEN Reading the card cross-reference fails for a reason other than not found WHEN The operator searches for account 00000012345 THEN An input error is flagged, the account number is marked invalid and the screen shows 'File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>' with the lookup's codes (ABTP-C07-AC-08; ABTP-BR-077)

### Requirement 5: ABTP-REQ-F-064 (error handling)

**Business need (ABTP-C07-N-02):** The system shall tell the operator when the account is not in the card cross-reference ('Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>') or the cross-reference cannot be read ('File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'), and then look up neither the account nor the customer.

**As built today:** If the card cross-reference lookup fails, then the system shall stop without reading the account or customer master.

#### Acceptance criteria

1. If the card cross-reference lookup fails, then the system shall stop without reading the account or customer master. (rules ABTP-BR-078)
2. GIVEN Account number: 00000000099; Cross-reference: not found WHEN the Account Detail Retrieval processes these inputs THEN The lookup stops; the account and customer masters are not read. (ABTP-C07-AC-03; ABTP-BR-078)

### Requirement 6: ABTP-REQ-F-065 (design note)

**Business need (ABTP-C07-N-01):** The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against.

**As built today:** When the account lookup gets past the card cross-reference, the system shall keep the account id, customer id, customer names, account status and card number for the session and store the account and customer values as the original values, splitting each date (YYYY-MM-DD) into year, month and day.

#### Acceptance criteria

1. When the account lookup gets past the card cross-reference, the system shall keep the account id, customer id, customer names, account status and card number for the session and store the account and customer values as the original values, splitting each date (YYYY-MM-DD) into year, month and day. (rules ABTP-BR-079)
2. GIVEN Account open date: 2015-06-01; Customer date of birth: 1980-12-24 WHEN the Account Detail Retrieval processes these inputs THEN The original open date is stored as 2015 / 06 / 01 and the date of birth as 1980 / 12 / 24. (ABTP-C07-AC-04; ABTP-BR-079)

### Requirement 7: ABTP-REQ-F-066 (design note)

**Business need (ABTP-C07-N-01):** The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against.

**As built today:** When the account master file is read for the requested account and the record is found, the system shall mark the account as found in the master file.

#### Acceptance criteria

1. When the account master file is read for the requested account and the record is found, the system shall mark the account as found in the master file. (rules ABTP-BR-080)
2. GIVEN account id: 00000000001; account master: record exists WHEN the account update retrieval processes these inputs THEN The account is marked as found and its details are loaded (ABTP-C07-AC-05; ABTP-BR-080)

### Requirement 8: ABTP-REQ-F-067 (business rule)

**Business need (ABTP-C07-N-03):** The system shall tell the operator when the account is not found ('Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>') or cannot be read.

**As built today:** If the requested account is not in the account master file, then the system shall reject the search and, if no other message is pending, show 'Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>'.

#### Acceptance criteria

1. If the requested account is not in the account master file, then the system shall reject the search and, if no other message is pending, show 'Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>'. (rules ABTP-BR-081)
2. GIVEN Account 00000012345 is in the card cross-reference but not in the account master, and no other message is pending WHEN The operator searches for account 00000012345 THEN The search is rejected and the screen shows 'Account:00000012345 not found in Acct Master file.Resp:<code> Reas:<code>' with the lookup's codes (ABTP-C07-AC-09; ABTP-BR-081)

### Requirement 9: ABTP-REQ-F-068 (error handling)

**Business need (ABTP-C07-N-03):** The system shall tell the operator when the account is not found ('Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>') or cannot be read.

**As built today:** If reading the account master file fails for any reason other than not found, then the system shall reject the search and show the file error message naming operation 'READ', the account file and the response codes.

#### Acceptance criteria

1. If reading the account master file fails for any reason other than not found, then the system shall reject the search and show the file error message naming operation 'READ', the account file and the response codes. (rules ABTP-BR-082)
2. GIVEN account master read: file not open WHEN the account update retrieval processes these inputs THEN Search rejected; the screen shows the file error for 'READ' on the account file with its response codes (ABTP-C07-AC-06; ABTP-BR-082)

### Requirement 10: ABTP-REQ-F-069 (error handling)

**Business need (ABTP-C07-N-04):** The system shall tell the operator when the customer is not found ('CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>') or cannot be read ('File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>').

**As built today:** When the system reads the customer linked to the account, the system shall mark the customer found on success, or, if the customer does not exist and no other message is pending, show 'CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>'.

#### Acceptance criteria

1. When the system reads the customer linked to the account, the system shall mark the customer found on success, or, if the customer does not exist and no other message is pending, show 'CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>'. (rules ABTP-BR-083)
2. GIVEN The cross-reference links account 00000012345 to customer 000000777, which is not in the customer master, and no other message is pending WHEN The account update reads the linked customer THEN The screen shows 'CustId:000000777 not found in customer master.Resp: <resp> REAS:<resp2>' with the lookup's codes (ABTP-C07-AC-10; ABTP-BR-083)
3. GIVEN The cross-reference links account 00000012345 to customer 000000777, which exists WHEN The account update reads the linked customer THEN The customer is marked as found and no customer error message is shown (ABTP-C07-AC-11; ABTP-BR-083)

### Requirement 11: ABTP-REQ-F-070 (error handling)

**Business need (ABTP-C07-N-04):** The system shall tell the operator when the customer is not found ('CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>') or cannot be read ('File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>').

**As built today:** If the customer read fails for any other reason, then the system shall show 'File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>'.

#### Acceptance criteria

1. If the customer read fails for any other reason, then the system shall show 'File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>'. (rules ABTP-BR-084)
2. GIVEN Reading the customer master fails for a reason other than not found WHEN The account update reads the linked customer THEN The screen shows 'File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>' with the lookup's codes (ABTP-C07-AC-12; ABTP-BR-084)

### Requirement 12: ABTP-REQ-F-071 (error handling)

**Business need (ABTP-C07-N-05):** The system shall still complete the remaining lookups and keep what was found when the account or the customer is not found.

**As built today:** If the account or customer is not found in its master file, then the system shall flag an input error and set the not-found message, but continue with the remaining reads and still store the details as the original values.

#### Acceptance criteria

1. If the account or customer is not found in its master file, then the system shall flag an input error and set the not-found message, but continue with the remaining reads and still store the details as the original values. (rules ABTP-BR-085)
2. GIVEN Account 00000012345 is in the card cross-reference but not in the account master, and its linked customer exists WHEN The operator searches for account 00000012345 THEN An input error is flagged with the account not-found message, the customer is still read, and the fetched details are still stored as the original values (ABTP-C07-AC-13; ABTP-BR-085)
