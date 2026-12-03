# Design: Retrieve account and customer details (ABTP-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Once a valid account number is entered, the system fetches the account and its linked customer through the card cross-reference, so the operator can review and update them. The same fetch reloads the stored values when the operator cancels their changes. It serves account maintenance operators. It must never show details for the wrong account or customer, and must tell the operator exactly which lookup failed.

Runs as online. Journeys: J02.

## Screens and components

### Update account (S-ACCOUNT-EDIT)

Change an account's status, dates, limits and balances and its customer's personal and contact details; every field is checked, the changes are reviewed against the stored values in a dialog, and then saved as one unit.

Prototype: `ui-reference/index.html#/S-ACCOUNT-EDIT`. Replaces the legacy screens CACTUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Load account | button | Reads the card cross-reference, account and customer and fills the form with the stored values |  |  | ABTP-REQ-F-060, ABTP-REQ-F-061, ABTP-REQ-F-064 |
| Lookup result | message | 'Account:<n> not found in Cross ref file', 'Account:<n> not found in Acct Master file', 'CustId:<id> not found in customer master' or a file read error, linked to the account number field | The account must exist in the card cross-reference and the account master. |  | ABTP-REQ-F-062, ABTP-REQ-F-063, ABTP-REQ-F-067 |


## Data models

#### CSMSG02Y

File record of COACTUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT01Y

File record of COACTUPC. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COACTUPC. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COACTUPC. Source: `app/cpy/CVCUS01Y.cpy`.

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

- COCOM01Y (working storage of COACTUPC): see data-contracts.md.
- COTTL01Y (working storage of COACTUPC): see data-contracts.md.
- CSDAT01Y (working storage of COACTUPC): see data-contracts.md.
- CSLKPCDY (working storage of COACTUPC): see data-contracts.md.
- CSMSG01Y (working storage of COACTUPC): see data-contracts.md.
- CSSETATY (working storage of COACTUPC): see data-contracts.md.
- CSSTRPFY (working storage of COACTUPC): see data-contracts.md.
- CSUSR01Y (working storage of COACTUPC): see data-contracts.md.
- CSUTLDPY (working storage of COACTUPC): see data-contracts.md.
- CSUTLDWY (working storage of COACTUPC): see data-contracts.md.
- CVCRD01Y (working storage of COACTUPC): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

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

### Worked examples

- ABTP-BR-074: Account number = 00000000001; Cross-reference, account and customer = all found → The account and customer details are stored as the original values and shown for update.
- ABTP-BR-075: Account id = 00000000001; Cross-reference = found, customer 000000001, card 4111111111111111 → Customer 000000001 and card 4111111111111111 are used for the customer lookup and kept in the session.
- ABTP-BR-078: Account number = 00000000099; Cross-reference = not found → The lookup stops; the account and customer masters are not read.
- ABTP-BR-079: Account open date = 2015-06-01; Customer date of birth = 1980-12-24 → The original open date is stored as 2015 / 06 / 01 and the date of birth as 1980 / 12 / 24.
- ABTP-BR-080: account id = 00000000001; account master = record exists → The account is marked as found and its details are loaded
- ABTP-BR-082: account master read = file not open → Search rejected; the screen shows the file error for 'READ' on the account file with its response codes

## Decision tables

#### Outcome of each lookup read

| File read | Read result | Retrieval outcome | Rule |
|---|---|---|---|
| Card cross-reference | Found | Take linked customer id and card number for the rest of the lookup | ABTP-BR-075 |
| Card cross-reference | Not found | Flag input error, mark account filter invalid, show 'Account:<account id> not found in Cross ref file...' if no message set; stop without reading account or customer master | ABTP-BR-076 |
| Card cross-reference | Other failure | Flag input error, mark account filter invalid, show 'File Error: READ on CXACAIX returned RESP ...'; stop without reading account or customer master | ABTP-BR-077 |
| Account master | Found | Mark account found in the master file | ABTP-BR-080 |
| Account master | Not found | Reject search, show 'Account:<account id> not found in Acct Master file...' if no other message pending; continue remaining reads | ABTP-BR-081 |
| Account master | Other failure | Reject search and show file error naming 'READ', the account file and response codes | ABTP-BR-082 |
| Customer master | Found | Mark customer found | ABTP-BR-083 |
| Customer master | Not found | Show 'CustId:<id> not found in customer master...' if no other message pending; still store details as original values | ABTP-BR-083 |
| Customer master | Other failure | Show 'File Error: READ on CUSTDAT returned RESP ...' | ABTP-BR-084 |
| Account master | Other failure | **Gap:** Rules do not say whether the customer master is still read after an account master file error other than not found. | |


## Design notes

- ABTP-BR-079: Keep the fetched account and customer as an unchangeable snapshot in the user's session (account id, customer id, names, status, card number and all values), with dates held as real dates. The snapshot is the baseline for showing changes and for the concurrent-change check at save.
- ABTP-BR-080: A keyed lookup of the account by account id. Record whether it was found, so the screen and later steps know which details are available.

## Open questions

- SME-059: On the account update screen, what should happen when the account is found but its customer record is missing? Should retrieval stop there, and what should the system record and show to the operator? (Product owner) On ABTP-BR-084, ABTP-BR-077, ABTP-BR-079, ABTP-BR-085, ABTP-BR-082.
- DEF-105: Is this intended? The not-found flags this program tests after each read are commented out, and its guard compares the message text. So the guard never stops the flow: after a missing account or customer it still copies the unread record into the 'original values'. Only the found flag keeps those details off the screen. (Subject-matter expert) On ABTP-BR-084.
- DEF-108: Is this intended? The original values are stored even when the account or customer was not found, because the flags that would stop the lookup are commented out. Values from a record that was not read get shown as the original values. (Subject-matter expert) On ABTP-BR-079.
- DEF-110: Is this intended? The lookup is meant to stop when the account or customer is not found, but the flags it tests are never set (their SET statements are commented out). So it carries on, stores and shows details from records that were not read. (Subject-matter expert) On ABTP-BR-085.
- DEF-111: Is this intended? When the account is not in the account master, the 'not found' flag is never set because that line is commented out, so the read routine does not stop: it goes on to read the customer, and if the customer is found the screen can switch to showing details for an account that has no master record. (Subject-matter expert) On ABTP-BR-082.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (13 in all).