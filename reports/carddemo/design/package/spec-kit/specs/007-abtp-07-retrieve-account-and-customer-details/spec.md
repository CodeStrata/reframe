# Feature specification: Retrieve account and customer details

**Feature:** ABTP-C07 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C07)

As an account maintenance operator, I want the system to fetch the account and its linked customer for the account I entered, so that I can see and update their current details.

Once a valid account number is entered, the system fetches the account and its linked customer through the card cross-reference, so the operator can review and update them. The same fetch reloads the stored values when the operator cancels their changes. It serves account maintenance operators. It must never show details for the wrong account or customer, and must tell the operator exactly which lookup failed.

**Acceptance scenarios:**

1. **Given** Account number: 00000000001; Cross-reference, account and customer: all found, **when** the Account Detail Retrieval processes these inputs, **then** The account and customer details are stored as the original values and shown for update. (ABTP-C07-AC-01)
2. **Given** Account id: 00000000001; Cross-reference: found, customer 000000001, card 4111111111111111, **when** the Account Detail Retrieval processes these inputs, **then** Customer 000000001 and card 4111111111111111 are used for the customer lookup and kept in the session. (ABTP-C07-AC-02)
3. **Given** Account number: 00000000099; Cross-reference: not found, **when** the Account Detail Retrieval processes these inputs, **then** The lookup stops; the account and customer masters are not read. (ABTP-C07-AC-03)
4. **Given** Account open date: 2015-06-01; Customer date of birth: 1980-12-24, **when** the Account Detail Retrieval processes these inputs, **then** The original open date is stored as 2015 / 06 / 01 and the date of birth as 1980 / 12 / 24. (ABTP-C07-AC-04)
5. **Given** account id: 00000000001; account master: record exists, **when** the account update retrieval processes these inputs, **then** The account is marked as found and its details are loaded (ABTP-C07-AC-05)
6. **Given** account master read: file not open, **when** the account update retrieval processes these inputs, **then** Search rejected; the screen shows the file error for 'READ' on the account file with its response codes (ABTP-C07-AC-06)
7. **Given** Account 00000012345 has no card cross-reference record and no message is set, **when** The operator searches for account 00000012345, **then** An input error is flagged, the account number is marked invalid and the screen shows 'Account:00000012345 not found in Cross ref file. Resp:<response> Reas:<reason>' with the lookup's response and reason codes (ABTP-C07-AC-07)
8. **Given** Reading the card cross-reference fails for a reason other than not found, **when** The operator searches for account 00000012345, **then** An input error is flagged, the account number is marked invalid and the screen shows 'File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>' with the lookup's codes (ABTP-C07-AC-08)
9. **Given** Account 00000012345 is in the card cross-reference but not in the account master, and no other message is pending, **when** The operator searches for account 00000012345, **then** The search is rejected and the screen shows 'Account:00000012345 not found in Acct Master file.Resp:<code> Reas:<code>' with the lookup's codes (ABTP-C07-AC-09)
10. **Given** The cross-reference links account 00000012345 to customer 000000777, which is not in the customer master, and no other message is pending, **when** The account update reads the linked customer, **then** The screen shows 'CustId:000000777 not found in customer master.Resp: <resp> REAS:<resp2>' with the lookup's codes (ABTP-C07-AC-10)
11. **Given** The cross-reference links account 00000012345 to customer 000000777, which exists, **when** The account update reads the linked customer, **then** The customer is marked as found and no customer error message is shown (ABTP-C07-AC-11)
12. **Given** Reading the customer master fails for a reason other than not found, **when** The account update reads the linked customer, **then** The screen shows 'File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>' with the lookup's codes (ABTP-C07-AC-12)
13. **Given** Account 00000012345 is in the card cross-reference but not in the account master, and its linked customer exists, **when** The operator searches for account 00000012345, **then** An input error is flagged with the account not-found message, the customer is still read, and the fetched details are still stored as the original values (ABTP-C07-AC-13)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C07-N-01**: The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against. (restates ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-065, ABTP-REQ-F-066)
- **ABTP-C07-N-02**: The system shall tell the operator when the account is not in the card cross-reference ('Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>') or the cross-reference cannot be read ('File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'), and then look up neither the account nor the customer. (restates ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-064)
- **ABTP-C07-N-03**: The system shall tell the operator when the account is not found ('Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>') or cannot be read. (restates ABTP-REQ-F-067, ABTP-REQ-F-068)
- **ABTP-C07-N-04**: The system shall tell the operator when the customer is not found ('CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>') or cannot be read ('File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>'). (restates ABTP-REQ-F-069, ABTP-REQ-F-070)
- **ABTP-C07-N-05**: The system shall still complete the remaining lookups and keep what was found when the account or the customer is not found. (restates ABTP-REQ-F-071)

## Requirements

### Functional requirements

- **ABTP-REQ-F-060** (business rule): The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against. *As built today:* When a valid account number has been entered and no details are fetched yet, or the operator presses PF12 to cancel changes, the system shall look up the card cross-reference, then the account master, then the customer master for the linked customer, and store the fetched details as the original values. Rules: ABTP-BR-074.
- **ABTP-REQ-F-061** (business rule): The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against. *As built today:* When the card cross-reference (read by account id) holds the entered account, the system shall take the linked customer id and card number from it for the rest of the lookup. Rules: ABTP-BR-075.
- **ABTP-REQ-F-062** (business rule): The system shall tell the operator when the account is not in the card cross-reference ('Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>') or the cross-reference cannot be read ('File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'), and then look up neither the account nor the customer. *As built today:* If the entered account is not in the card cross-reference, then the system shall flag an input error, mark the account filter invalid and, if no message is already set, show 'Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>'. Rules: ABTP-BR-076.
- **ABTP-REQ-F-063** (error handling): The system shall tell the operator when the account is not in the card cross-reference ('Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>') or the cross-reference cannot be read ('File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'), and then look up neither the account nor the customer. *As built today:* If reading the card cross-reference fails for any other reason, then the system shall flag an input error, mark the account filter invalid and show 'File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'. Rules: ABTP-BR-077.
- **ABTP-REQ-F-064** (error handling): The system shall tell the operator when the account is not in the card cross-reference ('Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>') or the cross-reference cannot be read ('File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'), and then look up neither the account nor the customer. *As built today:* If the card cross-reference lookup fails, then the system shall stop without reading the account or customer master. Rules: ABTP-BR-078.
- **ABTP-REQ-F-065** (design note): The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against. *As built today:* When the account lookup gets past the card cross-reference, the system shall keep the account id, customer id, customer names, account status and card number for the session and store the account and customer values as the original values, splitting each date (YYYY-MM-DD) into year, month and day. Rules: ABTP-BR-079.
- **ABTP-REQ-F-066** (design note): The system shall fetch the account and its linked customer, through the card cross-reference that links them, when a valid account number is entered or the operator cancels their changes, and keep the fetched values as the originals to compare against. *As built today:* When the account master file is read for the requested account and the record is found, the system shall mark the account as found in the master file. Rules: ABTP-BR-080.
- **ABTP-REQ-F-067** (business rule): The system shall tell the operator when the account is not found ('Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>') or cannot be read. *As built today:* If the requested account is not in the account master file, then the system shall reject the search and, if no other message is pending, show 'Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>'. Rules: ABTP-BR-081.
- **ABTP-REQ-F-068** (error handling): The system shall tell the operator when the account is not found ('Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>') or cannot be read. *As built today:* If reading the account master file fails for any reason other than not found, then the system shall reject the search and show the file error message naming operation 'READ', the account file and the response codes. Rules: ABTP-BR-082.
- **ABTP-REQ-F-069** (error handling): The system shall tell the operator when the customer is not found ('CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>') or cannot be read ('File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>'). *As built today:* When the system reads the customer linked to the account, the system shall mark the customer found on success, or, if the customer does not exist and no other message is pending, show 'CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>'. Rules: ABTP-BR-083.
- **ABTP-REQ-F-070** (error handling): The system shall tell the operator when the customer is not found ('CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>') or cannot be read ('File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>'). *As built today:* If the customer read fails for any other reason, then the system shall show 'File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>'. Rules: ABTP-BR-084.
- **ABTP-REQ-F-071** (error handling): The system shall still complete the remaining lookups and keep what was found when the account or the customer is not found. *As built today:* If the account or customer is not found in its master file, then the system shall flag an input error and set the not-found message, but continue with the remaining reads and still store the details as the original values. Rules: ABTP-BR-085.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-074 | Retrieve account and customer details | business rule | WHEN a valid account number has been entered and no details are fetched yet (or the operator presses PF12 to cancel changes), THE Account Detail Retrieval SHALL look up the card cross-reference, then the account master, then the customer master for the linked customer, and store the fetched details as the original values. | medium | app/cbl/COACTUPC.cbl:3608-3644, app/cbl/COACTUPC.cbl:3712-3732, app/cbl/COACTUPC.cbl:3762-3781, app/cbl/COACTUPC.cbl:497-502 |
| ABTP-BR-075 | Look up customer via card cross-reference | business rule | WHEN the card cross-reference (CXACAIX, read by account id) holds the entered account, THE Account Detail Retrieval SHALL take the linked customer id and card number from it for the rest of the lookup. | medium | app/cbl/COACTUPC.cbl:3650-3696, app/cbl/COACTUPC.cbl:389-408, app/cbl/COACTUPC.cbl:581-582 |
| ABTP-BR-076 | Look up customer via card cross-reference | business rule | WHEN the entered account is not in the card cross-reference, THE Account Detail Retrieval SHALL flag an input error, mark the account filter invalid and, if no message is already set, show 'Account:<account id> not found in Cross ref file. Resp:<response> Reas:<reason>'. | medium | app/cbl/COACTUPC.cbl:3650-3696, app/cbl/COACTUPC.cbl:389-408, app/cbl/COACTUPC.cbl:581-582 |
| ABTP-BR-077 | Look up customer via card cross-reference | error handling | WHEN reading the card cross-reference fails for any other reason, THE Account Detail Retrieval SHALL flag an input error, mark the account filter invalid and show the message 'File Error: READ on CXACAIX returned RESP <response>,RESP2 <reason>'. | medium | app/cbl/COACTUPC.cbl:3650-3696, app/cbl/COACTUPC.cbl:389-408, app/cbl/COACTUPC.cbl:581-582 |
| ABTP-BR-078 | Retrieve account and customer details | error handling | WHEN the card cross-reference lookup fails, THE Account Detail Retrieval SHALL stop without reading the account or customer master. | medium | app/cbl/COACTUPC.cbl:3608-3644, app/cbl/COACTUPC.cbl:3712-3732, app/cbl/COACTUPC.cbl:3762-3781, app/cbl/COACTUPC.cbl:497-502 |
| ABTP-BR-079 | Capture original account and customer values | design note | WHEN the account lookup gets past the card cross-reference, THE Account Detail Retrieval SHALL keep the account id, customer id, customer names, account status and card number for the session and store the account and customer values as the original values, splitting each date (YYYY-MM-DD) into year, month and day. | medium | app/cbl/COACTUPC.cbl:3801-3884, app/cbl/COACTUPC.cbl:3620-3644, app/cbl/COACTUPC.cbl:3717-3719, app/cbl/COACTUPC.cbl:3767-3769 |
| ABTP-BR-080 | Read account master record | design note | WHEN the account master file (ACCTDAT) is read for the requested account and the record is found, THE account update retrieval SHALL mark the account as found in the master file. | medium | app/cbl/COACTUPC.cbl:3701-3746, app/cbl/COACTUPC.cbl:3608-3644, app/cbl/COACTUPC.cbl:2568-2580 |
| ABTP-BR-081 | Read account master record | business rule | WHEN the requested account is not in the account master file, THE account update retrieval SHALL reject the search and, if no other message is pending, show 'Account:<account id> not found in Acct Master file.Resp:<code> Reas:<code>'. | medium | app/cbl/COACTUPC.cbl:3701-3746, app/cbl/COACTUPC.cbl:3608-3644, app/cbl/COACTUPC.cbl:2568-2580 |
| ABTP-BR-082 | Read account master record | error handling | WHEN reading the account master file fails for any reason other than not found, THE account update retrieval SHALL reject the search and show the file error message naming operation 'READ', the account file and the response codes. | medium | app/cbl/COACTUPC.cbl:3701-3746, app/cbl/COACTUPC.cbl:3608-3644, app/cbl/COACTUPC.cbl:2568-2580 |
| ABTP-BR-083 | Read customer master record | error handling | WHEN the account update reads the customer linked to the account, THE account update SHALL mark the customer found on success, or, if no other message is pending, show 'CustId:<id> not found in customer master.Resp: <resp> REAS:<resp2>' when the customer does not exist. | medium | app/cbl/COACTUPC.cbl:3752-3797, app/cbl/COACTUPC.cbl:389-407, app/cbl/COACTUPC.cbl:575-576, app/cbl/COACTUPC.cbl:2575-2579 |
| ABTP-BR-084 | Read customer master record | error handling | WHEN the customer read fails for any other reason, THE account update SHALL show 'File Error: READ on CUSTDAT returned RESP <resp>,RESP2 <resp2>'. | medium | app/cbl/COACTUPC.cbl:3752-3797, app/cbl/COACTUPC.cbl:389-407, app/cbl/COACTUPC.cbl:575-576, app/cbl/COACTUPC.cbl:2575-2579 |
| ABTP-BR-085 | Retrieve account and customer details | error handling | WHEN the account or customer is not found in its master file, THE Account Detail Retrieval SHALL flag an input error and set the not-found message, but continue with the remaining reads and still store the details as the original values. | medium | app/cbl/COACTUPC.cbl:3608-3644, app/cbl/COACTUPC.cbl:3712-3732, app/cbl/COACTUPC.cbl:3762-3781, app/cbl/COACTUPC.cbl:497-502 |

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

- SME-059: On the account update screen, what should happen when the account is found but its customer record is missing? Should retrieval stop there, and what should the system record and show to the operator? (Product owner) On ABTP-BR-084, ABTP-BR-077, ABTP-BR-079, ABTP-BR-085, ABTP-BR-082.
- DEF-105: Is this intended? The not-found flags this program tests after each read are commented out, and its guard compares the message text. So the guard never stops the flow: after a missing account or customer it still copies the unread record into the 'original values'. Only the found flag keeps those details off the screen. (Subject-matter expert) On ABTP-BR-084.
- DEF-108: Is this intended? The original values are stored even when the account or customer was not found, because the flags that would stop the lookup are commented out. Values from a record that was not read get shown as the original values. (Subject-matter expert) On ABTP-BR-079.
- DEF-110: Is this intended? The lookup is meant to stop when the account or customer is not found, but the flags it tests are never set (their SET statements are commented out). So it carries on, stores and shows details from records that were not read. (Subject-matter expert) On ABTP-BR-085.
- DEF-111: Is this intended? When the account is not in the account master, the 'not found' flag is never set because that line is commented out, so the read routine does not stop: it goes on to read the customer, and if the customer is found the screen can switch to showing details for an account that has no master record. (Subject-matter expert) On ABTP-BR-082.

### Decision table gaps

- Outcome of each lookup read: Rules do not say whether the customer master is still read after an account master file error other than not found.
