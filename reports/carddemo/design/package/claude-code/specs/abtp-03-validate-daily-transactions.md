# Validate daily transactions (ABTP-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as scheduled job · risk high

## Introduction

Each day's card transactions are checked before posting: the card must be known, its account must exist, the account must not have expired and the transaction must stay within the credit limit. The card issuer relies on this to post only valid transactions. It must never post a transaction that fails a check, and every rejection must carry the right reason code and description.

**User story:** As a card issuer, I want each daily transaction checked against the card cross-reference and the linked account, so that only transactions for known, unexpired accounts within their credit limit are posted.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C03-N-01**: The system shall judge each daily transaction on its own, starting with no rejection reason (code 0, blank description). (restates ABTP-REQ-F-025)
- **ABTP-C03-N-02**: The system shall reject a transaction whose card number is unknown with reason 100 'INVALID CARD NUMBER FOUND', make no account checks, post nothing, and send it to the daily rejects with its reason. (restates ABTP-REQ-F-026, ABTP-REQ-F-027)
- **ABTP-C03-N-03**: The system shall check each transaction with a known card against the account that the card belongs to. (restates ABTP-REQ-F-028)
- **ABTP-C03-N-04**: The system shall reject a transaction whose card's account does not exist with reason 101 'ACCOUNT RECORD NOT FOUND'. (restates ABTP-REQ-F-029)
- **ABTP-C03-N-05**: The system shall reject a transaction with reason 102 'OVERLIMIT TRANSACTION' when the account's current cycle credit minus current cycle debit plus the transaction amount exceeds the credit limit. (restates ABTP-REQ-F-030)
- **ABTP-C03-N-06**: The system shall reject a transaction with reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION' when the account expired before the transaction's original date. (restates ABTP-REQ-F-031)

## Requirements

### Requirement 1: ABTP-REQ-F-025 (design note)

**Business need (ABTP-C03-N-01):** The system shall judge each daily transaction on its own, starting with no rejection reason (code 0, blank description).

**As built today:** The system shall clear each transaction's rejection reason to code 0 with a blank description before checking it.

#### Acceptance criteria

1. The system shall clear each transaction's rejection reason to code 0 with a blank description before checking it. (rules ABTP-BR-026)
2. GIVEN Previous transaction rejection reason: 100 'INVALID CARD NUMBER FOUND'; Current transaction: valid card and account, within limit WHEN the Daily Transaction Posting processes these inputs THEN The current transaction starts with reason 0 and is posted. (ABTP-C03-AC-01; ABTP-BR-026) *Legacy interaction: clear. The modern screen replaces it; build and test the equivalent its screen specification gives, not the key or the typed answer.*

### Requirement 2: ABTP-REQ-F-026 (business rule)

**Business need (ABTP-C03-N-02):** The system shall reject a transaction whose card number is unknown with reason 100 'INVALID CARD NUMBER FOUND', make no account checks, post nothing, and send it to the daily rejects with its reason.

**As built today:** If the card number on a daily transaction is not found in the card cross-reference file, then the system shall fail the transaction with reason code 100 and the description 'INVALID CARD NUMBER FOUND'.

#### Acceptance criteria

1. If the card number on a daily transaction is not found in the card cross-reference file, then the system shall fail the transaction with reason code 100 and the description 'INVALID CARD NUMBER FOUND'. (rules ABTP-BR-027)
2. GIVEN Daily transaction card number: 4111111111111111; Card in cross-reference file: No WHEN the nightly posting batch processes these inputs THEN The transaction fails with reason 100 'INVALID CARD NUMBER FOUND'. (ABTP-C03-AC-02; ABTP-BR-027)

### Requirement 3: ABTP-REQ-F-027 (business rule)

**Business need (ABTP-C03-N-02):** The system shall reject a transaction whose card number is unknown with reason 100 'INVALID CARD NUMBER FOUND', make no account checks, post nothing, and send it to the daily rejects with its reason.

**As built today:** When the card number check fails, the system shall skip the account lookup and all account checks, post nothing, and write the transaction to the daily rejects file with its reason, counting it as rejected.

#### Acceptance criteria

1. When the card number check fails, the system shall skip the account lookup and all account checks, post nothing, and write the transaction to the daily rejects file with its reason, counting it as rejected. (rules ABTP-BR-028)
2. GIVEN Card in cross-reference file: No; Amount: $50.00 WHEN the nightly posting batch processes these inputs THEN No account is read or updated, no posted transaction is written, a reject record with reason 100 is written and the rejected count goes up by 1. (ABTP-C03-AC-03; ABTP-BR-028)

### Requirement 4: ABTP-REQ-F-028 (business rule)

**Business need (ABTP-C03-N-03):** The system shall check each transaction with a known card against the account that the card belongs to.

**As built today:** When the card number is found in the card cross-reference file, the system shall look up and check the account the cross-reference links the card to.

#### Acceptance criteria

1. When the card number is found in the card cross-reference file, the system shall look up and check the account the cross-reference links the card to. (rules ABTP-BR-029)
2. GIVEN Card in cross-reference file: Yes, linked to account 00000000011 WHEN the nightly posting batch processes these inputs THEN Account 00000000011 is read and its credit limit and expiration checks run. (ABTP-C03-AC-04; ABTP-BR-029)

### Requirement 5: ABTP-REQ-F-029 (business rule)

**Business need (ABTP-C03-N-04):** The system shall reject a transaction whose card's account does not exist with reason 101 'ACCOUNT RECORD NOT FOUND'.

**As built today:** If no account record exists for the card's cross-referenced account identifier, then the system shall set failure reason 101 with description 'ACCOUNT RECORD NOT FOUND'.

#### Acceptance criteria

1. If no account record exists for the card's cross-referenced account identifier, then the system shall set failure reason 101 with description 'ACCOUNT RECORD NOT FOUND'. (rules ABTP-BR-030, ABTP-BR-031, ABTP-BR-032, ABTP-BR-033)
2. GIVEN Card's account identifier (XREF-ACCT-ID): 00000000099; Account record for 00000000099: does not exist WHEN the Transaction Validation processes these inputs THEN Failure reason 101, description 'ACCOUNT RECORD NOT FOUND'; the transaction is written to the daily rejects file instead of being posted (ABTP-C03-AC-05; ABTP-BR-030)
3. GIVEN Card's account identifier (XREF-ACCT-ID): 00000000001; Account record for 00000000001: exists WHEN the Transaction Validation processes these inputs THEN No failure from this check; the transaction goes on to the credit limit and expiry checks (ABTP-C03-AC-06; ABTP-BR-030)
4. GIVEN DALYTRAN-CARD-NUM: 4111111111111111 (linked to account 00000000099); Account 00000000099 in ACCOUNT-FILE: missing WHEN the Transaction Validation processes these inputs THEN Failure reason 101 'ACCOUNT RECORD NOT FOUND'; the transaction is rejected to the daily rejects file and the job ends with return code 4 (ABTP-C03-AC-07; ABTP-BR-031)
5. GIVEN DALYTRAN-CARD-NUM: 4111111111111111 (linked to account 00000000001); Account 00000000001 in ACCOUNT-FILE: present WHEN the Transaction Validation processes these inputs THEN No 101 failure; validation continues with the credit limit and expiry checks (ABTP-C03-AC-08; ABTP-BR-031)
6. GIVEN DALYTRAN-CARD-NUM: 4111111111111111 (found in card cross-reference); XREF-ACCT-ID: 00000000099 (no record in ACCOUNT-FILE) WHEN the Transaction Validation processes these inputs THEN Failure reason 101 with description 'ACCOUNT RECORD NOT FOUND'; the transaction is not posted, it is written to the daily rejects file and the reject count goes up by 1 (ABTP-C03-AC-09; ABTP-BR-032)
7. GIVEN DALYTRAN-CARD-NUM: 4111111111111111 (found in card cross-reference); XREF-ACCT-ID: 00000000001 (record exists in ACCOUNT-FILE) WHEN the Transaction Validation processes these inputs THEN No 101 failure; the account is used for the credit limit and expiry checks (ABTP-C03-AC-10; ABTP-BR-032)
8. GIVEN DALYTRAN-CARD-NUM: 9999999999999999 (not in card cross-reference) WHEN the Transaction Validation processes these inputs THEN Failure reason 100 'INVALID CARD NUMBER FOUND'; the account lookup is not done, so 101 is never set (ABTP-C03-AC-11; ABTP-BR-032)
9. GIVEN XREF-ACCT-ID: 00000000099; ACCOUNT-FILE record 00000000099: not found WHEN the Transaction Validation processes these inputs THEN Failure reason 101 'ACCOUNT RECORD NOT FOUND'; the transaction is rejected and counted in 'TRANSACTIONS REJECTED :' (ABTP-C03-AC-12; ABTP-BR-033)
10. GIVEN XREF-ACCT-ID: 00000000001; ACCOUNT-FILE record 00000000001: found WHEN the Transaction Validation processes these inputs THEN Failure reason stays 0 for this check (ABTP-C03-AC-13; ABTP-BR-033)

### Requirement 6: ABTP-REQ-F-030 (business rule)

**Business need (ABTP-C03-N-05):** The system shall reject a transaction with reason 102 'OVERLIMIT TRANSACTION' when the account's current cycle credit minus current cycle debit plus the transaction amount exceeds the credit limit.

**As built today:** While the account is found, if the credit limit is less than the current cycle credit minus the current cycle debit plus the transaction amount, then the system shall set failure reason 102 with description 'OVERLIMIT TRANSACTION', and leave the reason unchanged when the limit covers the projected balance.

#### Acceptance criteria

1. While the account is found, if the credit limit is less than the current cycle credit minus the current cycle debit plus the transaction amount, then the system shall set failure reason 102 with description 'OVERLIMIT TRANSACTION', and leave the reason unchanged when the limit covers the projected balance. (rules ABTP-BR-034, ABTP-BR-035, ABTP-BR-036)
2. GIVEN Account record: found; ACCT-CREDIT-LIMIT: 500.00; ACCT-CURR-CYC-CREDIT: 450.00; ACCT-CURR-CYC-DEBIT: 0.00; DALYTRAN-AMT: 75.00 WHEN the Transaction Validation processes these inputs THEN Projected 525.00 exceeds 500.00: failure reason 102 'OVERLIMIT TRANSACTION' (ABTP-C03-AC-14; ABTP-BR-034)
3. GIVEN Account record: found; ACCT-CREDIT-LIMIT: 500.00; ACCT-CURR-CYC-CREDIT: 450.00; ACCT-CURR-CYC-DEBIT: 25.00; DALYTRAN-AMT: 75.00 WHEN the Transaction Validation processes these inputs THEN Projected 500.00 is covered by the limit: failure reason left unchanged (0) (ABTP-C03-AC-15; ABTP-BR-034)
4. GIVEN Account record: not found WHEN the Transaction Validation processes these inputs THEN The credit limit check is not made; failure reason is 101 'ACCOUNT RECORD NOT FOUND' (ABTP-C03-AC-16; ABTP-BR-034)
5. GIVEN ACCT-CREDIT-LIMIT: 1000.00; ACCT-CURR-CYC-CREDIT: 900.00; ACCT-CURR-CYC-DEBIT: 100.00; DALYTRAN-AMT: 300.00; ACCT-EXPIRAION-DATE: 2030-12-31 (not expired) WHEN the Transaction Validation processes these inputs THEN 900.00 - 100.00 + 300.00 = 1100.00 is above the limit 1000.00: failure reason 102 'OVERLIMIT TRANSACTION'; the transaction is rejected (ABTP-C03-AC-17; ABTP-BR-035)
6. GIVEN ACCT-CREDIT-LIMIT: 1000.00; ACCT-CURR-CYC-CREDIT: 500.00; ACCT-CURR-CYC-DEBIT: 0.00; DALYTRAN-AMT: 500.00 WHEN the Transaction Validation processes these inputs THEN 500.00 + 500.00 = 1000.00 equals the limit, so the check passes; the failure reason stays 0 (ABTP-C03-AC-18; ABTP-BR-035)
7. GIVEN ACCT-CREDIT-LIMIT: 1000.00; Projected balance: 1100.00; ACCT-EXPIRAION-DATE: 2024-01-31; DALYTRAN-ORIG-TS: 2024-03-15-10.00.00 WHEN the Transaction Validation processes these inputs THEN 102 is set, then replaced by 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the reject record shows 103 (ABTP-C03-AC-19; ABTP-BR-035)
8. GIVEN ACCT-CREDIT-LIMIT: 2000.00; ACCT-CURR-CYC-CREDIT: 1800.00; ACCT-CURR-CYC-DEBIT: 0.00; DALYTRAN-AMT: 250.00; ACCT-EXPIRAION-DATE: 2030-12-31 WHEN the Transaction Validation processes these inputs THEN Projected 2050.00 is above 2000.00: failure reason 102, description 'OVERLIMIT TRANSACTION'; written to the daily rejects file (ABTP-C03-AC-20; ABTP-BR-036)
9. GIVEN ACCT-CREDIT-LIMIT: 2000.00; ACCT-CURR-CYC-CREDIT: 1800.00; ACCT-CURR-CYC-DEBIT: 200.00; DALYTRAN-AMT: 250.00 WHEN the Transaction Validation processes these inputs THEN Projected 1850.00 is within 2000.00: no 102 failure (ABTP-C03-AC-21; ABTP-BR-036)

### Requirement 7: ABTP-REQ-F-031 (business rule)

**Business need (ABTP-C03-N-06):** The system shall reject a transaction with reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION' when the account expired before the transaction's original date.

**As built today:** If the account expiration date is earlier than the date portion of the transaction's original timestamp, then the system shall set failure reason 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'.

#### Acceptance criteria

1. If the account expiration date is earlier than the date portion of the transaction's original timestamp, then the system shall set failure reason 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'. (rules ABTP-BR-037, ABTP-BR-038, ABTP-BR-039)
2. GIVEN ACCT-EXPIRAION-DATE: 2023-12-31; DALYTRAN-ORIG-TS: 2024-01-05-14.20.00 WHEN the Transaction Validation processes these inputs THEN Failure reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the transaction is rejected, the reject count goes up and the job ends with return code 4 (ABTP-C03-AC-22; ABTP-BR-037)
3. GIVEN ACCT-EXPIRAION-DATE: 2026-12-31; DALYTRAN-ORIG-TS: 2026-11-30-10.00.00 WHEN the Transaction Validation processes these inputs THEN No 103 failure; if no other check failed the transaction is posted (ABTP-C03-AC-23; ABTP-BR-037)
4. GIVEN ACCT-EXPIRAION-DATE: 2024-01-31; DALYTRAN-ORIG-TS: 2024-02-01-09.30.00 WHEN the Transaction Validation processes these inputs THEN Failure reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the transaction is rejected (ABTP-C03-AC-24; ABTP-BR-038)
5. GIVEN ACCT-EXPIRAION-DATE: 2024-01-31; DALYTRAN-ORIG-TS: 2024-01-31-23.59.00 WHEN the Transaction Validation processes these inputs THEN Same day as the expiration date, so the check passes; no 103 failure (ABTP-C03-AC-25; ABTP-BR-038)
6. GIVEN ACCT-EXPIRAION-DATE: 2025-06-30; DALYTRAN-ORIG-TS: 2025-06-15-12.00.00 WHEN the Transaction Validation processes these inputs THEN No 103 failure (ABTP-C03-AC-26; ABTP-BR-039)
7. GIVEN Over credit limit: yes (102 set); ACCT-EXPIRAION-DATE: 2025-06-30; DALYTRAN-ORIG-TS: 2025-07-01-08.00.00 WHEN the Transaction Validation processes these inputs THEN 103 replaces 102; the reject shows 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION' (ABTP-C03-AC-27; ABTP-BR-039)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CVACT01Y

File record of CBTRN02C. Source: `app/cpy/CVACT01Y.cpy`.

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

File record of CBTRN02C. Source: `app/cpy/CVACT03Y.cpy`.

Record `CARD-XREF-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| XREF-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| XREF-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| XREF-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| FILLER |  | X(14) | text, 14 characters |  |  |  |

#### CVTRA01Y

File record of CBTRN02C. Source: `app/cpy/CVTRA01Y.cpy`.

Record `TRAN-CAT-BAL-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-CAT-KEY |  |  | group |  |  |  |
| TRANCAT-ACCT-ID | TRAN-CAT-KEY | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| TRANCAT-TYPE-CD | TRAN-CAT-KEY | X(02) | text, 2 characters |  |  |  |
| TRANCAT-CD | TRAN-CAT-KEY | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-CAT-BAL |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| FILLER |  | X(22) | text, 22 characters |  |  |  |

#### CVTRA05Y

File record of CBTRN02C. Source: `app/cpy/CVTRA05Y.cpy`.

Record `TRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| TRAN-ID |  | X(16) | text, 16 characters |  |  |  |
| TRAN-TYPE-CD |  | X(02) | text, 2 characters |  |  |  |
| TRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| TRAN-SOURCE |  | X(10) | text, 10 characters |  |  |  |
| TRAN-DESC |  | X(100) | text, 100 characters |  |  |  |
| TRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| TRAN-MERCHANT-NAME |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-CITY |  | X(50) | text, 50 characters |  |  |  |
| TRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters |  |  |  |
| TRAN-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| TRAN-ORIG-TS |  | X(26) | text, 26 characters |  |  |  |
| TRAN-PROC-TS |  | X(26) | text, 26 characters |  |  |  |
| FILLER |  | X(20) | text, 20 characters |  |  |  |

#### CVTRA06Y

File record of CBTRN02C. Source: `app/cpy/CVTRA06Y.cpy`.

Record `DALYTRAN-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| DALYTRAN-ID |  | X(16) | text, 16 characters |  |  |  |
| DALYTRAN-TYPE-CD |  | X(02) | text, 2 characters |  |  |  |
| DALYTRAN-CAT-CD |  | 9(04) | unsigned integer, 4 digits (zoned decimal) |  |  |  |
| DALYTRAN-SOURCE |  | X(10) | text, 10 characters |  |  |  |
| DALYTRAN-DESC |  | X(100) | text, 100 characters |  |  |  |
| DALYTRAN-AMT |  | S9(09)V99 | signed decimal, 9 integer and 2 fraction digits (zoned decimal) |  |  |  |
| DALYTRAN-MERCHANT-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |
| DALYTRAN-MERCHANT-NAME |  | X(50) | text, 50 characters |  |  |  |
| DALYTRAN-MERCHANT-CITY |  | X(50) | text, 50 characters |  |  |  |
| DALYTRAN-MERCHANT-ZIP |  | X(10) | text, 10 characters |  |  |  |
| DALYTRAN-CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| DALYTRAN-ORIG-TS |  | X(26) | text, 26 characters |  |  |  |
| DALYTRAN-PROC-TS |  | X(26) | text, 26 characters |  |  |  |
| FILLER |  | X(20) | text, 20 characters |  |  |  |


## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-026 | Route each daily transaction to posting or rejection | design note | THE Daily Transaction Posting SHALL clear each transaction's rejection reason to code 0 with a blank description before checking it, so a reason from an earlier transaction does not carry over. | high | app/cbl/CBTRN02C.cbl:202-231, app/cbl/CBTRN02C.cbl:176-186, app/cbl/CBTRN02C.cbl:81-84, app/cbl/CBTRN02C.cbl:446-465 |
| ABTP-BR-027 | Reject unknown card number | business rule | WHEN the card number on a daily transaction is not found in the card cross-reference file, THE nightly posting batch SHALL fail the transaction with reason code 100 and the description 'INVALID CARD NUMBER FOUND'. | high | app/cbl/CBTRN02C.cbl:370-377, app/cbl/CBTRN02C.cbl:380-392, app/cbl/CBTRN02C.cbl:207-216, app/cbl/CBTRN02C.cbl:446-450 |
| ABTP-BR-028 | Sequence card then account validation | business rule | WHEN the card number check fails, THE nightly posting batch SHALL skip the account lookup and all account checks, post nothing, and write the transaction to the daily rejects file with its reason, counting it as rejected. | high | app/cbl/CBTRN02C.cbl:370-377, app/cbl/CBTRN02C.cbl:380-392, app/cbl/CBTRN02C.cbl:207-216, app/cbl/CBTRN02C.cbl:446-450 |
| ABTP-BR-029 | Sequence card then account validation | business rule | WHEN the card number is found in the card cross-reference file, THE nightly posting batch SHALL go on to look up and check the account the cross-reference links the card to. | high | app/cbl/CBTRN02C.cbl:370-377, app/cbl/CBTRN02C.cbl:380-392, app/cbl/CBTRN02C.cbl:207-216, app/cbl/CBTRN02C.cbl:446-450 |
| ABTP-BR-030 | Reject transaction when account not found | business rule | IF no account record exists for the card's account identifier, THEN THE Transaction Validation SHALL set failure reason 101 with description 'ACCOUNT RECORD (`ACCOUNT-FILE`) NOT FOUND' | medium | app/cbl/CBTRN02C.cbl:393-399, app/cbl/CBTRN02C.cbl:393-399 |
| ABTP-BR-031 | Reject missing linked account | business rule | IF the account linked to the card is not found, THEN THE Transaction Validation SHALL set the validation failure reason (`WS-VALIDATION-FAIL-REASON`) to 101 (physical store: `ACCOUNT-FILE`) | medium | app/cbl/CBTRN02C.cbl:393-397,421, app/cbl/CBTRN02C.cbl:393-399 |
| ABTP-BR-032 | Reject transaction for unknown account | business rule | IF the cross-referenced account is not found in the account file, THEN THE Transaction Validation SHALL set the validation failure reason (`WS-VALIDATION-FAIL-REASON`) to `101` (physical store: `ACCOUNT-FILE`) | medium | app/cbl/CBTRN02C.cbl:393-397,400, app/cbl/CBTRN02C.cbl:393-399 |
| ABTP-BR-033 | Reject transaction with unknown account | business rule | IF the cross-referenced account (`XREF-ACCT-ID`) is not found in the account store, THEN THE Transaction Validation SHALL set the validation failure reason to 101 (physical store: `ACCOUNT-FILE`) | medium | app/cbl/CBTRN02C.cbl:393-397, app/cbl/CBTRN02C.cbl:393-399 |
| ABTP-BR-034 | Reject transaction exceeding credit limit | business rule | WHILE the account is found, WHEN the credit limit (`ACCT-CREDIT-LIMIT`) is less than cycle credit minus cycle debit plus the transaction amount, THE Transaction Validation SHALL set the validation failure reason to 102; leave it unchanged when the limit covers the projected balance | medium | app/cbl/CBTRN02C.cbl:400,403-405,407-410,413, app/cbl/CBTRN02C.cbl:403-413 |
| ABTP-BR-035 | Reject transaction exceeding credit limit | business rule | WHEN the credit limit is less than cycle credit minus cycle debit plus the transaction amount, THE Transaction Validation SHALL set the validation failure reason (`WS-VALIDATION-FAIL-REASON`) to `102` (over the credit limit) | medium | app/cbl/CBTRN02C.cbl:403-405,407-410,413, app/cbl/CBTRN02C.cbl:403-413 |
| ABTP-BR-036 | Reject over-limit transaction | business rule | IF the credit limit is less than the current cycle credit minus the current cycle debit plus the transaction amount, THEN THE Transaction Validation SHALL set failure reason 102 with description 'OVERLIMIT TRANSACTION' | medium | app/cbl/CBTRN02C.cbl:400,403-405,407-413, app/cbl/CBTRN02C.cbl:403-413 |
| ABTP-BR-037 | Reject transaction after account expiry | business rule | WHEN the account expiration date is earlier than the transaction date, THE Transaction Validation SHALL set the validation failure reason (`WS-VALIDATION-FAIL-REASON`) to `103` (transaction after expiry) | medium | app/cbl/CBTRN02C.cbl:414-417,420-421, app/cbl/CBTRN02C.cbl:414-420 |
| ABTP-BR-038 | Reject transaction after account expiration | business rule | IF the account expiration date is earlier than the transaction date, THEN THE Transaction Validation SHALL set the validation failure reason (`WS-VALIDATION-FAIL-REASON`) to 103 | medium | app/cbl/CBTRN02C.cbl:414-417,420, app/cbl/CBTRN02C.cbl:414-420 |
| ABTP-BR-039 | Reject transaction after account expiration | business rule | IF the account expiration date is earlier than the date portion of the transaction's original timestamp, THEN THE Transaction Validation SHALL set failure reason 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION' | medium | app/cbl/CBTRN02C.cbl:414-421, app/cbl/CBTRN02C.cbl:414-420 |

### Worked examples

- ABTP-BR-026: Previous transaction rejection reason = 100 'INVALID CARD NUMBER FOUND'; Current transaction = valid card and account, within limit → The current transaction starts with reason 0 and is posted.
- ABTP-BR-027: Daily transaction card number = 4111111111111111; Card in cross-reference file = No → The transaction fails with reason 100 'INVALID CARD NUMBER FOUND'.
- ABTP-BR-028: Card in cross-reference file = No; Amount = $50.00 → No account is read or updated, no posted transaction is written, a reject record with reason 100 is written and the rejected count goes up by 1.
- ABTP-BR-029: Card in cross-reference file = Yes, linked to account 00000000011 → Account 00000000011 is read and its credit limit and expiration checks run.
- ABTP-BR-030: Card's account identifier (XREF-ACCT-ID) = 00000000099; Account record for 00000000099 = does not exist → Failure reason 101, description 'ACCOUNT RECORD NOT FOUND'; the transaction is written to the daily rejects file instead of being posted
- ABTP-BR-030: Card's account identifier (XREF-ACCT-ID) = 00000000001; Account record for 00000000001 = exists → No failure from this check; the transaction goes on to the credit limit and expiry checks
- ABTP-BR-031: DALYTRAN-CARD-NUM = 4111111111111111 (linked to account 00000000099); Account 00000000099 in ACCOUNT-FILE = missing → Failure reason 101 'ACCOUNT RECORD NOT FOUND'; the transaction is rejected to the daily rejects file and the job ends with return code 4
- ABTP-BR-031: DALYTRAN-CARD-NUM = 4111111111111111 (linked to account 00000000001); Account 00000000001 in ACCOUNT-FILE = present → No 101 failure; validation continues with the credit limit and expiry checks
- ABTP-BR-032: DALYTRAN-CARD-NUM = 4111111111111111 (found in card cross-reference); XREF-ACCT-ID = 00000000099 (no record in ACCOUNT-FILE) → Failure reason 101 with description 'ACCOUNT RECORD NOT FOUND'; the transaction is not posted, it is written to the daily rejects file and the reject count goes up by 1
- ABTP-BR-032: DALYTRAN-CARD-NUM = 4111111111111111 (found in card cross-reference); XREF-ACCT-ID = 00000000001 (record exists in ACCOUNT-FILE) → No 101 failure; the account is used for the credit limit and expiry checks
- ABTP-BR-032: DALYTRAN-CARD-NUM = 9999999999999999 (not in card cross-reference) → Failure reason 100 'INVALID CARD NUMBER FOUND'; the account lookup is not done, so 101 is never set
- ABTP-BR-033: XREF-ACCT-ID = 00000000099; ACCOUNT-FILE record 00000000099 = not found → Failure reason 101 'ACCOUNT RECORD NOT FOUND'; the transaction is rejected and counted in 'TRANSACTIONS REJECTED :'
- ABTP-BR-033: XREF-ACCT-ID = 00000000001; ACCOUNT-FILE record 00000000001 = found → Failure reason stays 0 for this check
- ABTP-BR-034: Account record = found; ACCT-CREDIT-LIMIT = 500.00; ACCT-CURR-CYC-CREDIT = 450.00; ACCT-CURR-CYC-DEBIT = 0.00; DALYTRAN-AMT = 75.00 → Projected 525.00 exceeds 500.00: failure reason 102 'OVERLIMIT TRANSACTION'
- ABTP-BR-034: Account record = found; ACCT-CREDIT-LIMIT = 500.00; ACCT-CURR-CYC-CREDIT = 450.00; ACCT-CURR-CYC-DEBIT = 25.00; DALYTRAN-AMT = 75.00 → Projected 500.00 is covered by the limit: failure reason left unchanged (0)
- ABTP-BR-034: Account record = not found → The credit limit check is not made; failure reason is 101 'ACCOUNT RECORD NOT FOUND'
- ABTP-BR-035: ACCT-CREDIT-LIMIT = 1000.00; ACCT-CURR-CYC-CREDIT = 900.00; ACCT-CURR-CYC-DEBIT = 100.00; DALYTRAN-AMT = 300.00; ACCT-EXPIRAION-DATE = 2030-12-31 (not expired) → 900.00 - 100.00 + 300.00 = 1100.00 is above the limit 1000.00: failure reason 102 'OVERLIMIT TRANSACTION'; the transaction is rejected
- ABTP-BR-035: ACCT-CREDIT-LIMIT = 1000.00; ACCT-CURR-CYC-CREDIT = 500.00; ACCT-CURR-CYC-DEBIT = 0.00; DALYTRAN-AMT = 500.00 → 500.00 + 500.00 = 1000.00 equals the limit, so the check passes; the failure reason stays 0
- ABTP-BR-035: ACCT-CREDIT-LIMIT = 1000.00; Projected balance = 1100.00; ACCT-EXPIRAION-DATE = 2024-01-31; DALYTRAN-ORIG-TS = 2024-03-15-10.00.00 → 102 is set, then replaced by 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the reject record shows 103
- ABTP-BR-036: ACCT-CREDIT-LIMIT = 2000.00; ACCT-CURR-CYC-CREDIT = 1800.00; ACCT-CURR-CYC-DEBIT = 0.00; DALYTRAN-AMT = 250.00; ACCT-EXPIRAION-DATE = 2030-12-31 → Projected 2050.00 is above 2000.00: failure reason 102, description 'OVERLIMIT TRANSACTION'; written to the daily rejects file
- ABTP-BR-036: ACCT-CREDIT-LIMIT = 2000.00; ACCT-CURR-CYC-CREDIT = 1800.00; ACCT-CURR-CYC-DEBIT = 200.00; DALYTRAN-AMT = 250.00 → Projected 1850.00 is within 2000.00: no 102 failure
- ABTP-BR-037: ACCT-EXPIRAION-DATE = 2023-12-31; DALYTRAN-ORIG-TS = 2024-01-05-14.20.00 → Failure reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the transaction is rejected, the reject count goes up and the job ends with return code 4
- ABTP-BR-037: ACCT-EXPIRAION-DATE = 2026-12-31; DALYTRAN-ORIG-TS = 2026-11-30-10.00.00 → No 103 failure; if no other check failed the transaction is posted
- ABTP-BR-038: ACCT-EXPIRAION-DATE = 2024-01-31; DALYTRAN-ORIG-TS = 2024-02-01-09.30.00 → Failure reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'; the transaction is rejected
- ABTP-BR-038: ACCT-EXPIRAION-DATE = 2024-01-31; DALYTRAN-ORIG-TS = 2024-01-31-23.59.00 → Same day as the expiration date, so the check passes; no 103 failure
- ABTP-BR-039: ACCT-EXPIRAION-DATE = 2025-06-30; DALYTRAN-ORIG-TS = 2025-06-15-12.00.00 → No 103 failure
- ABTP-BR-039: Over credit limit = yes (102 set); ACCT-EXPIRAION-DATE = 2025-06-30; DALYTRAN-ORIG-TS = 2025-07-01-08.00.00 → 103 replaces 102; the reject shows 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION'

## Decision tables

#### Daily transaction validation outcome

| Card number in cross-reference | Linked account found | Credit limit less than cycle credit - cycle debit + amount | Account expiration date earlier than transaction date | Rejection reason | Rule |
|---|---|---|---|---|---|
| No | - | - | - | Reason 100 'INVALID CARD NUMBER FOUND'; account checks skipped; rejected | ABTP-BR-027 |
| Yes | No | - | - | Reason 101 'ACCOUNT RECORD NOT FOUND' | ABTP-BR-030 |
| Yes | Yes | Yes | No | Reason 102 'OVERLIMIT TRANSACTION' | ABTP-BR-036 |
| Yes | Yes | No | Yes | Reason 103 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION' | ABTP-BR-039 |
| Yes | Yes | No | No | Reason stays 0; transaction posted |  |
| Yes | Yes | Yes | Yes | **Gap:** Transaction is both over limit and after account expiration; the rules do not say which reason (102 or 103) is recorded. | |


## Design notes

- ABTP-BR-026: The validation result belongs to one transaction: create a fresh result (code 0, blank description) for every transaction so that no reason carries over from the one before.

## Open questions

- SME-042: During daily posting, if the account cannot be found when its balance is being updated (reject reason 109), what should happen to the transaction? Should it be rejected, counted, or still written to the transaction master? Note that the category balance has already been updated by then. (Business analyst, account posting) On ABTP-BR-030, ABTP-BR-037, ABTP-BR-031, ABTP-BR-032, ABTP-BR-034, ABTP-BR-035, ABTP-BR-038, ABTP-BR-039, ABTP-BR-033, ABTP-BR-036, ABTP-BR-027, ABTP-BR-029, ABTP-BR-026.
- SME-043: For each transaction, daily posting updates the category balance and the account and writes the posted transaction. Should these three updates succeed or fail together, and how should a restart after a failure avoid posting a transaction twice? (Batch architecture team) On ABTP-BR-030, ABTP-BR-037, ABTP-BR-031, ABTP-BR-032, ABTP-BR-034, ABTP-BR-035, ABTP-BR-038, ABTP-BR-039, ABTP-BR-033, ABTP-BR-036, ABTP-BR-027, ABTP-BR-029, ABTP-BR-026.
- SME-044: Reject reasons 101 and 109 each appear with two different descriptions, for example 'ACCOUNT RECORD (ACCOUNT-FILE) NOT FOUND' and 'ACCOUNT RECORD NOT FOUND'. Which exact text must appear on the reject record? (Business analyst, transaction rejection) On ABTP-BR-030, ABTP-BR-037, ABTP-BR-031, ABTP-BR-032, ABTP-BR-034, ABTP-BR-035, ABTP-BR-038, ABTP-BR-039, ABTP-BR-033, ABTP-BR-036, ABTP-BR-027, ABTP-BR-029, ABTP-BR-026.
- SME-045: The job documentation says daily posting loads the daily transaction file, creates category balances and updates the transaction master. Does that fully match the posting behaviour described in the rules? (Application SME) On ABTP-BR-030, ABTP-BR-037, ABTP-BR-031, ABTP-BR-032, ABTP-BR-034, ABTP-BR-035, ABTP-BR-038, ABTP-BR-039, ABTP-BR-033, ABTP-BR-036, ABTP-BR-027, ABTP-BR-029, ABTP-BR-026.
- SME-046: In the transaction amount, are purchases positive and payments negative? Should the over-credit-limit check compare the limit with cycle credits minus cycle debits, or with the current balance plus the transaction amount? (Credit risk / credit policy owner) On ABTP-BR-036.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (27 in all).
