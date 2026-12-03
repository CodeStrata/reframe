# View an authorization's details (CADFM-C13)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as online · risk high

## Introduction

Lets customer service staff pick a pending authorization from an account's list and see everything about it: when it happened, the amount, whether it was approved or declined and why, the merchant, and its fraud status. It must always show the exact authorization that was picked under the right account. It must never show details when nothing valid was picked, and it must report read failures with their status code instead of failing silently.

**User story:** As a customer service representative, I want to open a pending authorization and see its full details, so that I can understand the decision and the merchant involved.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C13-N-01**: The system shall let staff open one pending authorization from an account's list by marking it with 'S' or 's'. Only the first marked row counts and any later marks are ignored. (restates CADFM-REQ-F-098, CADFM-REQ-F-099)
- **CADFM-C13-N-02**: The system shall reject any selection code other than 'S' or 's' with 'Invalid selection. Valid value is S', put the cursor on the account number, and still refresh the account and the first page of its authorizations. (restates CADFM-REQ-F-100)
- **CADFM-C13-N-03**: The system shall show the selected authorization of the account every time the detail view is opened or refreshed. When the account number is not numeric or no authorization is selected, it shall show blank details with no message and look nothing up. (restates CADFM-REQ-F-101, CADFM-REQ-F-102)
- **CADFM-C13-N-04**: The system shall retrieve exactly the authorization with the selected key under the selected account. When the account has no pending authorizations or that authorization no longer exists, it shall show nothing and give no error message. (restates CADFM-REQ-F-103, CADFM-REQ-F-104)
- **CADFM-C13-N-05**: The system shall report a failure to read an account's pending authorizations as ' System error while reading Auth Summary: Code:' and a failure to read the authorization itself as ' System error while reading Auth Details: Code:', each followed by the status code. (restates CADFM-REQ-F-105, CADFM-REQ-F-106)
- **CADFM-C13-N-06**: The system shall show the authorization's card number, its date as MM/DD/YY and time as HH:MM:SS, the approved amount with two decimals and a leading minus sign when negative, the processing code, POS entry mode, message source, merchant category code, authorization type, transaction id, match status, the card expiry as MM/YY, and the merchant's name, ID, city, state and ZIP code. (restates CADFM-REQ-F-107, CADFM-REQ-F-108, CADFM-REQ-F-109)
- **CADFM-C13-N-07**: The system shall show response code '00' as approved ('A', in green) and any other response code as declined ('D', in red). It shall show the response reason as code-description for the known reasons '0000', '3100', '4100', '4200', '4300', '4400', '5100', '5200', '5300' and '9000', and as '9999-ERROR' for any other reason. (restates CADFM-REQ-F-110, CADFM-REQ-F-111)
- **CADFM-C13-N-08**: The system shall show an authorization's fraud status: for fraud confirmed ('F') or fraud removed ('R'), the status, a dash and the fraud report date; otherwise just '-'. (restates CADFM-REQ-F-112)
- **CADFM-C13-N-09**: The system shall answer any key other than Enter, PF3, PF5 or PF8 on the detail view with the invalid-key message, and keep showing the selected authorization, reloaded. (restates CADFM-REQ-F-113)

## Requirements

### Requirement 1: CADFM-REQ-F-098 (business rule)

**Business need (CADFM-C13-N-01):** The system shall let staff open one pending authorization from an account's list by marking it with 'S' or 's'. Only the first marked row counts and any later marks are ignored.

**As built today:** When the first marked row has selection code 'S' or 's' and that row has an authorization key, the system shall transfer to the authorization detail screen (COPAUS1C) with the selected authorization, recording that it came from program COPAUS0C, transaction CPVS, as a first entry.

#### Acceptance criteria

1. When the first marked row has selection code 'S' or 's' and that row has an authorization key, the system shall transfer to the authorization detail screen (COPAUS1C) with the selected authorization, recording that it came from program COPAUS0C, transaction CPVS, as a first entry. (rules CADFM-BR-100, CADFM-BR-101)
2. GIVEN Account ID: 00000000011; Selection on row 2: S WHEN the Pending Authorization summary screen processes these inputs THEN The authorization detail screen opens for the authorization on row 2 (CADFM-C13-AC-01; CADFM-BR-100) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000011; Row 3 selection: s WHEN the Pending Authorization List processes these inputs THEN The detail screen COPAUS1C opens for the authorization shown in row 3 (CADFM-C13-AC-03; CADFM-BR-101)

### Requirement 2: CADFM-REQ-F-099 (business rule)

**Business need (CADFM-C13-N-01):** The system shall let staff open one pending authorization from an account's list by marking it with 'S' or 's'. Only the first marked row counts and any later marks are ignored.

**As built today:** When the user presses Enter with a numeric account number, the system shall take the selection code and authorization key of the first of rows 1-5 whose selection field is not blank, ignoring any later marked rows, or clear both when no row is marked.

#### Acceptance criteria

1. When the user presses Enter with a numeric account number, the system shall take the selection code and authorization key of the first of rows 1-5 whose selection field is not blank, ignoring any later marked rows, or clear both when no row is marked. (rules CADFM-BR-076)
2. GIVEN Account number: 00000000011; Row 3 selection: S; Row 4 selection: S WHEN the Pending Authorization List processes these inputs THEN Row 3's selection code and authorization key are kept; row 4 is ignored (CADFM-C13-AC-04; CADFM-BR-076) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000011; Row selections: all blank WHEN the Pending Authorization List processes these inputs THEN No selection is kept; the list for the account is shown (CADFM-C13-AC-05; CADFM-BR-076) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 3: CADFM-REQ-F-100 (business rule)

**Business need (CADFM-C13-N-02):** The system shall reject any selection code other than 'S' or 's' with 'Invalid selection. Valid value is S', put the cursor on the account number, and still refresh the account and the first page of its authorizations.

**As built today:** If the first marked row has a selection code other than 'S' or 's', then the system shall show 'Invalid selection. Valid value is S' with the cursor on the account number, and still reload the account details and the first page of authorizations.

#### Acceptance criteria

1. If the first marked row has a selection code other than 'S' or 's', then the system shall show 'Invalid selection. Valid value is S' with the cursor on the account number, and still reload the account details and the first page of authorizations. (rules CADFM-BR-100, CADFM-BR-102)
2. GIVEN Account ID: 00000000011; Selection on row 1: X WHEN the Pending Authorization summary screen processes these inputs THEN Message 'Invalid selection. Valid value is S' is shown and the list is refreshed (CADFM-C13-AC-02; CADFM-BR-100) *Legacy interaction: Enter. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*
3. GIVEN Account number: 00000000011; Row 2 selection: X WHEN the Pending Authorization List processes these inputs THEN Message 'Invalid selection. Valid value is S'; the list is redisplayed from page 1 (CADFM-C13-AC-06; CADFM-BR-102) *Legacy interaction: cursor. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 4: CADFM-REQ-F-101 (formatting)

**Business need (CADFM-C13-N-03):** The system shall show the selected authorization of the account every time the detail view is opened or refreshed. When the account number is not numeric or no authorization is selected, it shall show blank details with no message and look nothing up.

**As built today:** When the authorization detail screen is first opened from another screen, or the user presses Enter on it, the system shall clear any message, read the selected authorization for the account and display its details.

#### Acceptance criteria

1. When the authorization detail screen is first opened from another screen, or the user presses Enter on it, the system shall clear any message, read the selected authorization for the account and display its details. (rules CADFM-BR-103)
2. GIVEN Account: 00000012345; Selected authorization: K1; Action: selected 'S' on the summary screen WHEN the Authorization Detail View processes these inputs THEN The detail screen shows authorization K1 with no message. (CADFM-C13-AC-07; CADFM-BR-103) *Legacy interaction: Enter, clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 5: CADFM-REQ-F-102 (business rule)

**Business need (CADFM-C13-N-03):** The system shall show the selected authorization of the account every time the detail view is opened or refreshed. When the account number is not numeric or no authorization is selected, it shall show blank details with no message and look nothing up.

**As built today:** If the account number is not numeric or no authorization is selected, then the system shall not read the database, flag an error and show the screen with blank detail fields and no message.

#### Acceptance criteria

1. If the account number is not numeric or no authorization is selected, then the system shall not read the database, flag an error and show the screen with blank detail fields and no message. (rules CADFM-BR-104)
2. GIVEN Account: 00000012345; Selected authorization: spaces; Key pressed: Enter WHEN the Authorization Detail View processes these inputs THEN No read is done; the detail fields are blank and no message is shown. (CADFM-C13-AC-08; CADFM-BR-104)

### Requirement 6: CADFM-REQ-F-103 (design note)

**Business need (CADFM-C13-N-04):** The system shall retrieve exactly the authorization with the selected key under the selected account. When the account has no pending authorizations or that authorization no longer exists, it shall show nothing and give no error message.

**As built today:** When an authorization is requested for an account and authorization key, the system shall read the account's pending authorization summary and, if it is found, read that account's authorization detail whose key matches.

#### Acceptance criteria

1. When an authorization is requested for an account and authorization key, the system shall read the account's pending authorization summary and, if it is found, read that account's authorization detail whose key matches. (rules CADFM-BR-105)
2. GIVEN Account 00000000011 has a pending authorization summary and, under it, an authorization with the selected authorization key WHEN The authorization is requested for account 00000000011 and that key THEN The account's pending authorization summary is read first, and then the authorization under that account whose key matches is returned (CADFM-C13-AC-17; CADFM-BR-105)
3. GIVEN The account has a pending authorization summary and several authorizations WHEN An authorization is requested with one particular authorization key THEN Only the authorization whose key matches is returned, not another authorization of the same account (CADFM-C13-AC-18; CADFM-BR-105)

### Requirement 7: CADFM-REQ-F-104 (business rule)

**Business need (CADFM-C13-N-04):** The system shall retrieve exactly the authorization with the selected key under the selected account. When the account has no pending authorizations or that authorization no longer exists, it shall show nothing and give no error message.

**As built today:** When the summary or the detail read returns not found or end of database, the system shall mark the authorizations as exhausted without an error message, and a not-found summary shall skip the detail read.

#### Acceptance criteria

1. When the summary or the detail read returns not found or end of database, the system shall mark the authorizations as exhausted without an error message, and a not-found summary shall skip the detail read. (rules CADFM-BR-106)
2. GIVEN summary read status: GE WHEN the Pending Authorization Retrieval processes these inputs THEN Authorizations are marked exhausted and the detail is not read. (CADFM-C13-AC-09; CADFM-BR-106)
3. GIVEN summary read status: ' '; detail read status: GB WHEN the Pending Authorization Retrieval processes these inputs THEN Authorizations are marked exhausted; no message is shown. (CADFM-C13-AC-10; CADFM-BR-106)

### Requirement 8: CADFM-REQ-F-105 (error handling)

**Business need (CADFM-C13-N-05):** The system shall report a failure to read an account's pending authorizations as ' System error while reading Auth Summary: Code:' and a failure to read the authorization itself as ' System error while reading Auth Details: Code:', each followed by the status code.

**As built today:** If the summary read returns any other status, then the system shall set the error flag and show ' System error while reading Auth Summary: Code:' followed by the status code.

#### Acceptance criteria

1. If the summary read returns any other status, then the system shall set the error flag and show ' System error while reading Auth Summary: Code:' followed by the status code. (rules CADFM-BR-107)
2. GIVEN Reading the account's pending authorization summary returns a status other than found, not found or end of data, for example code 'AI' WHEN The authorization detail view loads the selected authorization THEN The error flag is set and the message ' System error while reading Auth Summary: Code:AI' is shown (CADFM-C13-AC-19; CADFM-BR-107)

### Requirement 9: CADFM-REQ-F-106 (error handling)

**Business need (CADFM-C13-N-05):** The system shall report a failure to read an account's pending authorizations as ' System error while reading Auth Summary: Code:' and a failure to read the authorization itself as ' System error while reading Auth Details: Code:', each followed by the status code.

**As built today:** If the detail read returns any other status, then the system shall set the error flag and show ' System error while reading Auth Details: Code:' followed by the status code.

#### Acceptance criteria

1. If the detail read returns any other status, then the system shall set the error flag and show ' System error while reading Auth Details: Code:' followed by the status code. (rules CADFM-BR-108)
2. GIVEN The account's pending authorization summary is found, but reading the selected authorization returns a status other than found, not found or end of data, for example code 'AI' WHEN The authorization detail view loads the selected authorization THEN The error flag is set and the message ' System error while reading Auth Details: Code:AI' is shown (CADFM-C13-AC-20; CADFM-BR-108)

### Requirement 10: CADFM-REQ-F-107 (formatting)

**Business need (CADFM-C13-N-06):** The system shall show the authorization's card number, its date as MM/DD/YY and time as HH:MM:SS, the approved amount with two decimals and a leading minus sign when negative, the processing code, POS entry mode, message source, merchant category code, authorization type, transaction id, match status, the card expiry as MM/YY, and the merchant's name, ID, city, state and ZIP code.

**As built today:** When no error has been flagged for the selected authorization, the system shall show the card number, the authorization date as MM/DD/YY, the time as HH:MM:SS and the approved amount right-aligned with two decimals and a leading minus sign when negative.

#### Acceptance criteria

1. When no error has been flagged for the selected authorization, the system shall show the card number, the authorization date as MM/DD/YY, the time as HH:MM:SS and the approved amount right-aligned with two decimals and a leading minus sign when negative. (rules CADFM-BR-109)
2. GIVEN error flag: Y WHEN the Authorization Detail screen processes these inputs THEN None of the authorization detail fields are filled on the screen. (CADFM-C13-AC-11; CADFM-BR-109)

### Requirement 11: CADFM-REQ-F-108 (formatting)

**Business need (CADFM-C13-N-06):** The system shall show the authorization's card number, its date as MM/DD/YY and time as HH:MM:SS, the approved amount with two decimals and a leading minus sign when negative, the processing code, POS entry mode, message source, merchant category code, authorization type, transaction id, match status, the card expiry as MM/YY, and the merchant's name, ID, city, state and ZIP code.

**As built today:** The system shall show the processing code, POS entry mode, message source, merchant category code, authorization type, transaction id, match status, and the card expiry (stored MMYY) as MM/YY.

#### Acceptance criteria

1. The system shall show the processing code, POS entry mode, message source, merchant category code, authorization type, transaction id, match status, and the card expiry (stored MMYY) as MM/YY. (rules CADFM-BR-110)
2. GIVEN The selected authorization has a card expiry stored as '0927' and has a processing code, POS entry mode, message source, merchant category code, authorization type, transaction id and match status WHEN The authorization detail view is displayed THEN The card expiry is shown as '09/27', and the processing code, POS entry mode, message source, merchant category code, authorization type, transaction id and match status are each shown with their stored values (CADFM-C13-AC-21; CADFM-BR-110)

### Requirement 12: CADFM-REQ-F-109 (formatting)

**Business need (CADFM-C13-N-06):** The system shall show the authorization's card number, its date as MM/DD/YY and time as HH:MM:SS, the approved amount with two decimals and a leading minus sign when negative, the processing code, POS entry mode, message source, merchant category code, authorization type, transaction id, match status, the card expiry as MM/YY, and the merchant's name, ID, city, state and ZIP code.

**As built today:** When the selected authorization record has been read without error, the system shall show the merchant name, merchant ID, merchant city, merchant state and merchant ZIP code from that authorization.

#### Acceptance criteria

1. When the selected authorization record has been read without error, the system shall show the merchant name, merchant ID, merchant city, merchant state and merchant ZIP code from that authorization. (rules CADFM-BR-111, CADFM-BR-110)
2. GIVEN Merchant name: CORNER GROCERY; Merchant ID: 000123456789012; Merchant city: SEATTLE; Merchant state: WA; Merchant ZIP: 98101 WHEN the Authorization Detail screen processes these inputs THEN The detail screen shows CORNER GROCERY, 000123456789012, SEATTLE, WA and 98101 in the merchant fields. (CADFM-C13-AC-12; CADFM-BR-111)
3. GIVEN Account ID in session: not numeric (error flag set) WHEN the Authorization Detail screen processes these inputs THEN No authorization details are filled in, so the merchant fields are left blank. (CADFM-C13-AC-13; CADFM-BR-111)

### Requirement 13: CADFM-REQ-F-110 (formatting)

**Business need (CADFM-C13-N-07):** The system shall show response code '00' as approved ('A', in green) and any other response code as declined ('D', in red). It shall show the response reason as code-description for the known reasons '0000', '3100', '4100', '4200', '4300', '4400', '5100', '5200', '5300' and '9000', and as '9999-ERROR' for any other reason.

**As built today:** When an authorization's response code is '00', the system shall show the response as 'A' in green, and for any other response code it shall show 'D' in red.

#### Acceptance criteria

1. When an authorization's response code is '00', the system shall show the response as 'A' in green, and for any other response code it shall show 'D' in red. (rules CADFM-BR-112)
2. GIVEN Response code: 00 WHEN the Authorization Detail View processes these inputs THEN Response shows 'A' in green. (CADFM-C13-AC-14; CADFM-BR-112)
3. GIVEN Response code: 05 WHEN the Authorization Detail View processes these inputs THEN Response shows 'D' in red. (CADFM-C13-AC-15; CADFM-BR-112)

### Requirement 14: CADFM-REQ-F-111 (formatting)

**Business need (CADFM-C13-N-07):** The system shall show response code '00' as approved ('A', in green) and any other response code as declined ('D', in red). It shall show the response reason as code-description for the known reasons '0000', '3100', '4100', '4200', '4300', '4400', '5100', '5200', '5300' and '9000', and as '9999-ERROR' for any other reason.

**As built today:** When the response reason is one of '0000','3100','4100','4200','4300','4400','5100','5200','5300','9000', the system shall show the reason as code-description, and otherwise show '9999-ERROR'.

#### Acceptance criteria

1. When the response reason is one of '0000','3100','4100','4200','4300','4400','5100','5200','5300','9000', the system shall show the reason as code-description, and otherwise show '9999-ERROR'. (rules CADFM-BR-113)
2. GIVEN The selected authorization's response reason is '3100' WHEN The authorization detail view is displayed THEN The reason is shown as '3100-' followed by the description of reason 3100 (CADFM-C13-AC-22; CADFM-BR-113)
3. GIVEN The selected authorization's response reason is '1234', which is not one of '0000','3100','4100','4200','4300','4400','5100','5200','5300','9000' WHEN The authorization detail view is displayed THEN The reason is shown as '9999-ERROR' (CADFM-C13-AC-23; CADFM-BR-113)

### Requirement 15: CADFM-REQ-F-112 (formatting)

**Business need (CADFM-C13-N-08):** The system shall show an authorization's fraud status: for fraud confirmed ('F') or fraud removed ('R'), the status, a dash and the fraud report date; otherwise just '-'.

**As built today:** When the authorization's fraud status is 'F' (fraud confirmed) or 'R' (fraud removed), the system shall show the status, a dash and the fraud report date, and otherwise show '-'.

#### Acceptance criteria

1. When the authorization's fraud status is 'F' (fraud confirmed) or 'R' (fraud removed), the system shall show the status, a dash and the fraud report date, and otherwise show '-'. (rules CADFM-BR-114)
2. GIVEN fraud status: blank WHEN the Authorization Detail screen processes these inputs THEN The screen shows '-'. (CADFM-C13-AC-16; CADFM-BR-114)

### Requirement 16: CADFM-REQ-F-113 (legacy interaction)

**Business need (CADFM-C13-N-09):** The system shall answer any key other than Enter, PF3, PF5 or PF8 on the detail view with the invalid-key message, and keep showing the selected authorization, reloaded.

**As built today:** If, while the authorization view has been re-entered, the operator presses a key other than Enter, PF3, PF5 or PF8, then the system shall reload the selected authorization, display the invalid-key message and redisplay the screen.

#### Acceptance criteria

1. If, while the authorization view has been re-entered, the operator presses a key other than Enter, PF3, PF5 or PF8, then the system shall reload the selected authorization, display the invalid-key message and redisplay the screen. (rules CADFM-BR-115)

## Screens and components

### Pending authorizations (S-AUTH-LIST)

Look up an account and see its customer details, limits, pending-authorization totals and a paged table of its pending authorizations; open any authorization from its row.

Prototype: `ui-reference/index.html#/S-AUTH-LIST`. Replaces the legacy screens COPAU0A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| View details | link | Row action on each authorization opening its details; replaces typing 'S' in a selection column | Only a row that holds an authorization can be opened; the legacy 'Invalid selection. Valid value is S' cannot occur because there is no selection code to type. | S-AUTH-DETAIL | CADFM-REQ-F-098, CADFM-REQ-F-099, CADFM-REQ-F-100 |

### Authorization details (S-AUTH-DETAIL)

See the full decision, processing codes, fraud status and merchant of one pending authorization, step to the account's next authorization, and mark or clear fraud on it.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Status message | message | Live region for confirmations and errors on this authorization | Unsupported key (anything other than Refresh, Back, Mark/Remove fraud or Next authorization): the selected authorization is reloaded, the invalid-key message is shown and the screen redisplayed. No account or no authorization selected: details stay blank and nothing is read. Read errors: ' System error while reading Auth Summary: Code:<code>', ' System error while reading Auth Details: Code:<code>', ' System error while reading next Auth: Code:<code>'. |  | CADFM-REQ-F-102, CADFM-REQ-F-104, CADFM-REQ-F-105, CADFM-REQ-F-106, CADFM-REQ-F-113 |
| Refresh | button | Re-reads the selected authorization and clears any message |  |  | CADFM-REQ-F-101, CADFM-REQ-F-103 |
| Fraud status | display | Fraud confirmed (F) or Fraud removed (R) with the fraud report date; '-' when never reported |  |  | CADFM-REQ-F-112 |
| Card number | display | Card number |  |  | CADFM-REQ-F-107 |
| Date | display | Authorization date as MM/DD/YY |  |  | CADFM-REQ-F-107 |
| Time | display | Authorization time as HH:MM:SS |  |  | CADFM-REQ-F-107 |
| Amount | display | Approved amount, right-aligned currency |  |  | CADFM-REQ-F-107 |
| Response | display | Approved (green) when response code '00', otherwise Declined (red), always with the word as well as the colour |  |  | CADFM-REQ-F-110 |
| Reason | display | Response reason as code-description; '9999-ERROR' for an unknown code |  |  | CADFM-REQ-F-111 |
| Processing code | display | Processing code |  |  | CADFM-REQ-F-108 |
| Authorization type | display | Authorization type |  |  | CADFM-REQ-F-108 |
| Transaction ID | display | Transaction id |  |  | CADFM-REQ-F-108 |
| Match status | display | Match status |  |  | CADFM-REQ-F-108 |
| POS entry mode | display | POS entry mode |  |  | CADFM-REQ-F-108 |
| Source | display | Message source |  |  | CADFM-REQ-F-108 |
| Merchant category code | display | MCC |  |  | CADFM-REQ-F-108 |
| Card expiry | display | Card expiry as MM/YY |  |  | CADFM-REQ-F-108 |
| Merchant name | display | Merchant name |  |  | CADFM-REQ-F-109 |
| Merchant ID | display | Merchant id |  |  | CADFM-REQ-F-109 |
| Location | display | Merchant city, state and ZIP code |  |  | CADFM-REQ-F-109 |


**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CADFM-BR-115 Reject unsupported key with message: an unsupported key, a paging key.

## Data models

#### CVACT01Y

File record of COPAUS0C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of COPAUS0C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVCUS01Y

File record of COPAUS0C. Source: `app/cpy/CVCUS01Y.cpy`.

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

- CIPAUDTY (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS0C, COPAUS1C): see data-contracts.md.
- CVACT02Y (working storage of COPAUS0C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-100 | Process entered account on Enter | business rule | WHEN the user presses Enter with a numeric Account ID and has typed 'S' or 's' next to one of the listed authorizations, THE Pending Authorization summary screen SHALL open the detail view for that authorization (COPAUS1C); any other selection value SHALL show 'Invalid selection. Valid value is S'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:221-234, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:261-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:342-358, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:254-257 |
| CADFM-BR-101 | Open details for selected authorization | business rule | WHEN the first marked row has selection code 'S' or 's' and that row has an authorization key, THE Pending Authorization List SHALL transfer to the authorization detail screen (COPAUS1C) with the selected authorization, recording that it came from program COPAUS0C, transaction CPVS, as a first entry (context 0). | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |
| CADFM-BR-076 | Capture selected authorization row | business rule | WHEN the user presses Enter with a numeric account number, THE Pending Authorization List SHALL keep that account number and take the selection code and authorization key of the first of rows 1-5 whose selection field is not blank, ignoring any later marked rows, or clear both when no row is marked. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |
| CADFM-BR-102 | Reject invalid selection code | business rule | WHEN the first marked row has a selection code other than 'S' or 's', THE Pending Authorization List SHALL show 'Invalid selection. Valid value is S' with the cursor on the account number, and still reload the account details and the first page of authorizations. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:282-337, app/app-authorization-ims-db2-mq/cbl/COPAUS0C.cbl:33-36 |
| CADFM-BR-103 | Show selected authorization on entry or Enter | formatting | WHEN the authorization detail screen is first opened from another screen, or the user presses Enter on it, THE Authorization Detail View SHALL clear any message, read the selected authorization for the account and display its details. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:157-183, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:208-228, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-294 |
| CADFM-BR-104 | Validate selection before loading authorization | business rule | WHEN the account number is not numeric or no authorization is selected (blank), THE Authorization Detail View SHALL not read the database, flag an error and show the screen with blank detail fields and no message. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:157-183, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:208-228, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-294 |
| CADFM-BR-105 | Retrieve selected pending authorization | design note | WHEN an authorization is requested for an account and authorization key, THE Pending Authorization Retrieval SHALL read the account's pending authorization summary (PAUTSUM0, by ACCNTID) and, if it is found (status ' ' or 'FW'), read that account's authorization detail (PAUTDTL1) whose key matches. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-491, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:79-84 |
| CADFM-BR-106 | Retrieve selected pending authorization | business rule | WHEN the summary or the detail read returns 'GE' (not found) or 'GB' (end of database), THE Pending Authorization Retrieval SHALL mark the authorizations as exhausted, without an error message, and a not-found summary SHALL skip the detail read. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-491, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:79-84 |
| CADFM-BR-107 | Retrieve pending authorization summary | error handling | WHEN the summary read returns any other status, THE Pending Authorization Retrieval SHALL set the error flag and show ' System error while reading Auth Summary: Code:' followed by the status code. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-491, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:79-84 |
| CADFM-BR-108 | Retrieve selected authorization detail | error handling | WHEN the detail read returns any other status, THE Pending Authorization Retrieval SHALL set the error flag and show ' System error while reading Auth Details: Code:' followed by the status code. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:431-491, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:79-84 |
| CADFM-BR-109 | Format authorization date, time and amount | formatting | WHEN no error has been flagged for the selected authorization (WS-ERR-FLG = 'N'), THE Authorization Detail screen SHALL show the card number, the authorization date as MM/DD/YY, the time as HH:MM:SS and the approved amount right-aligned with two decimals and a leading minus sign when negative. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-358, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:52-54, app/cpy/CSDAT01Y.cpy:30-35, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-26 |
| CADFM-BR-110 | Show authorization codes and card expiry | formatting | THE Authorization Detail screen SHALL show the processing code, POS entry mode, message source, merchant category code, authorization type, transaction id, match status and merchant name, id, city, state and zip, and the card expiry (stored MMYY) as MM/YY. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-358, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:52-54, app/cpy/CSDAT01Y.cpy:30-35, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-26 |
| CADFM-BR-111 | Show merchant details | formatting | WHEN the selected authorization record has been read without error, THE Authorization Detail screen SHALL show the merchant name, merchant ID, merchant city, merchant state and merchant ZIP code from that authorization. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-358, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:208-228 |
| CADFM-BR-112 | Indicate approved or declined response | formatting | WHEN an authorization's response code is '00', THE Authorization Detail View SHALL show the response as 'A' in green; for any other response code it SHALL show 'D' in red. | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:311-317, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-294 |
| CADFM-BR-113 | Look up decline reason description | formatting | WHEN the response reason (`PA-AUTH-RESP-REASON`) is looked up among '0000','3100','4100','4200','4300','4400','5100','5200','5300','9000', THE Authorization Detail Presentation SHALL show the reason as code-description for a match, otherwise show '9999-ERROR' | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:319-328, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:319-328 |
| CADFM-BR-114 | Show fraud status and report date | formatting | WHEN the authorization's fraud status is 'F' (fraud confirmed) or 'R' (fraud removed), THE Authorization Detail screen SHALL show the status, a dash and the fraud report date; otherwise it SHALL show '-'. | high | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:291-358, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:52-54, app/cpy/CSDAT01Y.cpy:30-35, app/app-authorization-ims-db2-mq/cpy/CIPAUDTY.cpy:22-26 |
| CADFM-BR-115 | Reject unsupported key with message | legacy interaction | WHILE the authorization view has been re-entered, WHEN the operator presses a key other than Enter, PF3, PF5 or PF8, THE Authorization Detail View SHALL reload the selected authorization, display the invalid-key message and redisplay the screen | medium | app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:193-194,196-200, app/app-authorization-ims-db2-mq/cbl/COPAUS1C.cbl:165-200 |

### Worked examples

- CADFM-BR-100: Account ID = 00000000011; Selection on row 2 = S → The authorization detail screen opens for the authorization on row 2
- CADFM-BR-100: Account ID = 00000000011; Selection on row 1 = X → Message 'Invalid selection. Valid value is S' is shown and the list is refreshed
- CADFM-BR-101: Account number = 00000000011; Row 3 selection = s → The detail screen COPAUS1C opens for the authorization shown in row 3
- CADFM-BR-076: Account number = 00000000011; Row 3 selection = S; Row 4 selection = S → Row 3's selection code and authorization key are kept; row 4 is ignored
- CADFM-BR-076: Account number = 00000000011; Row selections = all blank → No selection is kept; the list for the account is shown
- CADFM-BR-102: Account number = 00000000011; Row 2 selection = X → Message 'Invalid selection. Valid value is S'; the list is redisplayed from page 1
- CADFM-BR-103: Account = 00000012345; Selected authorization = K1; Action = selected 'S' on the summary screen → The detail screen shows authorization K1 with no message.
- CADFM-BR-104: Account = 00000012345; Selected authorization = spaces; Key pressed = Enter → No read is done; the detail fields are blank and no message is shown.
- CADFM-BR-106: summary read status = GE → Authorizations are marked exhausted and the detail is not read.
- CADFM-BR-106: summary read status = ' '; detail read status = GB → Authorizations are marked exhausted; no message is shown.
- CADFM-BR-109: error flag = Y → None of the authorization detail fields are filled on the screen.
- CADFM-BR-111: Merchant name = CORNER GROCERY; Merchant ID = 000123456789012; Merchant city = SEATTLE; Merchant state = WA; Merchant ZIP = 98101 → The detail screen shows CORNER GROCERY, 000123456789012, SEATTLE, WA and 98101 in the merchant fields.
- CADFM-BR-111: Account ID in session = not numeric (error flag set) → No authorization details are filled in, so the merchant fields are left blank.
- CADFM-BR-112: Response code = 00 → Response shows 'A' in green.
- CADFM-BR-112: Response code = 05 → Response shows 'D' in red.
- CADFM-BR-114: fraud status = blank → The screen shows '-'.
- CADFM-BR-115: screen state = authorization detail already shown (re-entered); key pressed = Enter → The authorization is reloaded and redisplayed with no invalid-key message

## Decision tables

#### Retrieving the selected authorization

| Summary read status | Detail read status | Retrieval result | Rule |
|---|---|---|---|
| Found (' ' or 'FW') | Found | Show the authorization details | CADFM-BR-105 |
| 'GE' or 'GB' | Not read | Mark authorizations exhausted, no error message, skip detail read | CADFM-BR-106 |
| Found (' ' or 'FW') | 'GE' or 'GB' | Mark authorizations exhausted, no error message | CADFM-BR-106 |
| Any other status | Not read | Set error flag, show ' System error while reading Auth Summary: Code:' and status | CADFM-BR-107 |
| Found (' ' or 'FW') | Any other status | Set error flag, show ' System error while reading Auth Details: Code:' and status | CADFM-BR-108 |


## Design notes

- CADFM-BR-105: Pending authorizations are stored in two levels, a summary per account and the individual authorizations under it. Retrieval is a keyed lookup: first the account's summary by account id, then, only when the summary exists, the authorization under that account by its authorization key. Expose it as one 'get authorization (account id, authorization key)' query that returns not-found when either level is missing and a coded error for any other failure.

## Open questions

- SME-134: When the user leaves the pending authorization list with the exit key, where should they be taken and what information goes with them? (Business analyst) On CADFM-BR-100, CADFM-BR-076, CADFM-BR-101, CADFM-BR-102.
- SME-135: When the user selects an authorization with 'S' on the list, which screen should open (presumably the authorization detail view), and what information does it need besides the selected authorization's key? (Business analyst) On CADFM-BR-100, CADFM-BR-076, CADFM-BR-101, CADFM-BR-102.
- SME-136: On the pending authorization list, how is it decided that a next page exists, and how is each page's starting point remembered so the user can page back? Does reading one record ahead determine whether a next page is available? (Development lead) On CADFM-BR-100, CADFM-BR-076, CADFM-BR-101, CADFM-BR-102.
- SME-137: The legacy database's found / not found / end-of-data status codes (blank, 'FW', 'GE') drive the authorization list. What are the equivalent conditions in the new authorization summary store, and does any other outcome need handling? (Data architect) On CADFM-BR-100, CADFM-BR-076, CADFM-BR-101, CADFM-BR-102.
- SME-138: When an account's card cross-reference, account record or customer record cannot be found, should its pending authorizations still be listed, or should the lookup stop with a not-found message? If several messages arise in one interaction, which one should the user see? (Card operations product owner) On CADFM-BR-100, CADFM-BR-076, CADFM-BR-101, CADFM-BR-102.
- SME-141: What should the authorization detail screen do when it is opened without a selected authorization from the calling screen, and what should the exit key (PF3) do there? (Business analyst / Authorization operations) On CADFM-BR-113, CADFM-BR-115, CADFM-BR-112, CADFM-BR-111, CADFM-BR-109, CADFM-BR-110, CADFM-BR-114, CADFM-BR-103, CADFM-BR-104, CADFM-BR-106, CADFM-BR-107, CADFM-BR-108.
- SME-144: When the selected authorization or its account summary cannot be found, should the detail screen show a 'not found' message instead of whatever data happens to be left on screen? (Card operations product owner) On CADFM-BR-108.
- DEF-025: Is this intended? If the summary or detail is not found (status 'GE'/'GB'), the error flag stays off and no message is set, so the screen is filled from whatever is left in the record area (empty or a previous record) instead of saying the authorization was not found. (Subject-matter expert) On CADFM-BR-109, CADFM-BR-110, CADFM-BR-114.
- DEF-029: Is this intended? A missing selection, or a selected authorization not found in IMS (status 'GE'), gives a detail screen with no explanatory message; the not-found case does not even set the error flag, so whatever is in the record area is displayed. (Subject-matter expert) On CADFM-BR-103, CADFM-BR-104.
- DEF-030: Is this intended? After a summary read error (a status other than OK/GE/GB) the end-of-data flag is not set, so it keeps its earlier value ('N' at start) and the detail read still runs. The error screen is also sent from inside the read and then sent again by the main flow. (Subject-matter expert) On CADFM-BR-106, CADFM-BR-107, CADFM-BR-108.
- DEF-087: Is this intended? The authorization key comes from the keys remembered for the list last displayed, not the account just typed: if the user changes the account number and marks a row in the same Enter, the detail screen opens with the new account but the old account's authorization key. (Subject-matter expert) On CADFM-BR-076, CADFM-BR-101, CADFM-BR-102.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (23 in all).
