# Requirements: View an authorization's details (CADFM-C13)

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
