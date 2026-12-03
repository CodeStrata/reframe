# Purge expired pending authorizations (CADFM-C05)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Card Authorization Control · Card Authorization Decision and Fraud Management · runs as scheduled job · risk high

## Introduction

A scheduled clean-up that deletes pending authorizations older than the expiry threshold (5 days unless the run says otherwise) and removes an account's pending totals once no approved authorization remains. It serves the operations team, and must never delete an authorization younger than the threshold nor carry on after a failed deletion.

**User story:** As an operations team, I want pending authorization details older than the expiry threshold deleted and exhausted account summaries removed, so that the pending authorization database holds only current authorizations.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C05-N-01**: The system shall expire pending authorizations after the number of days given for the run, or after 5 days when no valid number is given. (restates CADFM-REQ-F-026)
- **CADFM-C05-N-02**: The system shall remove each pending authorization whose age in days is at least the expiry threshold, keep younger ones, and report the number removed as '# DETAILS REC DELETED :'. (restates CADFM-REQ-F-027, CADFM-REQ-F-028)
- **CADFM-C05-N-03**: The system shall stop the purge with return code 16, showing 'AUTH DETAIL DELETE FAILED :' with the status and account ID and 'CBPAUP0C ABENDING ...', when an expired authorization cannot be removed. (restates CADFM-REQ-F-029)
- **CADFM-C05-N-04**: The system shall take each expired authorization out of its account's approved count and amount when it was approved (response '00'), or out of its declined count and amount otherwise, when deciding whether the account still has pending authorizations. (restates CADFM-REQ-F-030, CADFM-REQ-F-031)
- **CADFM-C05-N-05**: The system shall remove an account's pending-authorization totals once no approved pending authorization remains for it. (restates CADFM-REQ-F-032)
- **CADFM-C05-N-06**: The system shall stop the purge abnormally when an account's pending totals cannot be removed. (restates CADFM-REQ-F-033)

## Requirements

### Requirement 1: CADFM-REQ-F-026 (business rule)

**Business need (CADFM-C05-N-01):** The system shall expire pending authorizations after the number of days given for the run, or after 5 days when no valid number is given.

**As built today:** When the purge run reads its control card, the system shall use the supplied expiry-days value as the expiry threshold if it is numeric, and otherwise use 5 days.

#### Acceptance criteria

1. When the purge run reads its control card, the system shall use the supplied expiry-days value as the expiry threshold if it is numeric, and otherwise use 5 days. (rules CADFM-BR-025)
2. GIVEN Expiry days on control card: 10 WHEN the Pending Authorization Purge processes these inputs THEN Threshold is 10 days. (CADFM-C05-AC-01; CADFM-BR-025)
3. GIVEN Expiry days on control card: blank WHEN the Pending Authorization Purge processes these inputs THEN Threshold defaults to 5 days. (CADFM-C05-AC-02; CADFM-BR-025)
4. GIVEN Expiry days on control card: 00 (as in job CBPAUP0J) WHEN the Pending Authorization Purge processes these inputs THEN Threshold is 0 days, so every pending authorization detail qualifies for purge. (CADFM-C05-AC-03; CADFM-BR-025)

### Requirement 2: CADFM-REQ-F-027 (business rule)

**Business need (CADFM-C05-N-02):** The system shall remove each pending authorization whose age in days is at least the expiry threshold, keep younger ones, and report the number removed as '# DETAILS REC DELETED :'.

**As built today:** When a pending authorization detail is evaluated, the system shall take its authorization date as 99999 minus the stored key date, compute its age as today's date (YYDDD) minus that date, and mark it for deletion when the age is at least the threshold, otherwise keep it.

#### Acceptance criteria

1. When a pending authorization detail is evaluated, the system shall take its authorization date as 99999 minus the stored key date, compute its age as today's date (YYDDD) minus that date, and mark it for deletion when the age is at least the threshold, otherwise keep it. (rules CADFM-BR-026)
2. GIVEN Threshold: 5; Today (YYDDD): 26150; Stored key date: 73854 (authorization date 26145) WHEN the Pending Authorization Purge processes these inputs THEN Age is 5 days; the detail is marked for deletion. (CADFM-C05-AC-04; CADFM-BR-026)
3. GIVEN Threshold: 5; Today (YYDDD): 26150; Stored key date: 73853 (authorization date 26146) WHEN the Pending Authorization Purge processes these inputs THEN Age is 4 days; the detail is kept. (CADFM-C05-AC-05; CADFM-BR-026)

### Requirement 3: CADFM-REQ-F-028 (business rule)

**Business need (CADFM-C05-N-02):** The system shall remove each pending authorization whose age in days is at least the expiry threshold, keep younger ones, and report the number removed as '# DETAILS REC DELETED :'.

**As built today:** When a pending authorization detail is marked for deletion, the system shall delete that detail from the authorization database and add one to the count of details deleted, shown at the end of the run as '# DETAILS REC DELETED :'.

#### Acceptance criteria

1. When a pending authorization detail is marked for deletion, the system shall delete that detail from the authorization database and add one to the count of details deleted, shown at the end of the run as '# DETAILS REC DELETED :'. (rules CADFM-BR-027)
2. GIVEN Detail marked for deletion: yes; Delete result: successful WHEN the Pending Authorization Purge processes these inputs THEN The detail is removed and the details-deleted count goes up by 1. (CADFM-C05-AC-06; CADFM-BR-027)

### Requirement 4: CADFM-REQ-F-029 (error handling)

**Business need (CADFM-C05-N-03):** The system shall stop the purge with return code 16, showing 'AUTH DETAIL DELETE FAILED :' with the status and account ID and 'CBPAUP0C ABENDING ...', when an expired authorization cannot be removed.

**As built today:** If deleting an expired authorization detail fails, then the system shall display 'AUTH DETAIL DELETE FAILED :' with the database status and the account ID, display 'CBPAUP0C ABENDING ...', and end the run with return code 16.

#### Acceptance criteria

1. If deleting an expired authorization detail fails, then the system shall display 'AUTH DETAIL DELETE FAILED :' with the database status and the account ID, display 'CBPAUP0C ABENDING ...', and end the run with return code 16. (rules CADFM-BR-028)
2. GIVEN Detail marked for deletion: yes; Delete status: any non-blank status WHEN the Pending Authorization Purge processes these inputs THEN Messages 'AUTH DETAIL DELETE FAILED :' and 'CBPAUP0C ABENDING ...' are shown and the job ends with return code 16. (CADFM-C05-AC-07; CADFM-BR-028)

### Requirement 5: CADFM-REQ-F-030 (business rule)

**Business need (CADFM-C05-N-04):** The system shall take each expired authorization out of its account's approved count and amount when it was approved (response '00'), or out of its declined count and amount otherwise, when deciding whether the account still has pending authorizations.

**As built today:** When an expired detail with response code '00' is marked for deletion, the system shall reduce the account summary's approved count by 1 and its approved amount by the detail's approved amount, in the run's working copy only, without rewriting the stored summary.

#### Acceptance criteria

1. When an expired detail with response code '00' is marked for deletion, the system shall reduce the account summary's approved count by 1 and its approved amount by the detail's approved amount, in the run's working copy only, without rewriting the stored summary. (rules CADFM-BR-029)
2. GIVEN Summary approved count / amount: 3 / $450.00; Detail response code: '00'; Detail approved amount: $120.00 WHEN the Pending Authorization Purge processes these inputs THEN Working copy shows approved count 2 and approved amount $330.00; the stored summary is unchanged. (CADFM-C05-AC-08; CADFM-BR-029)

### Requirement 6: CADFM-REQ-F-031 (business rule)

**Business need (CADFM-C05-N-04):** The system shall take each expired authorization out of its account's approved count and amount when it was approved (response '00'), or out of its declined count and amount otherwise, when deciding whether the account still has pending authorizations.

**As built today:** When an expired detail with a response code other than '00' is marked for deletion, the system shall reduce the account summary's declined count by 1 and its declined amount by the detail's transaction amount, in the run's working copy only.

#### Acceptance criteria

1. When an expired detail with a response code other than '00' is marked for deletion, the system shall reduce the account summary's declined count by 1 and its declined amount by the detail's transaction amount, in the run's working copy only. (rules CADFM-BR-030)
2. GIVEN Summary declined count / amount: 1 / $80.00; Detail response code: '05'; Detail transaction amount: $80.00 WHEN the Pending Authorization Purge processes these inputs THEN Working copy shows declined count 0 and declined amount $0.00. (CADFM-C05-AC-09; CADFM-BR-030)

### Requirement 7: CADFM-REQ-F-032 (business rule)

**Business need (CADFM-C05-N-05):** The system shall remove an account's pending-authorization totals once no approved pending authorization remains for it.

**As built today:** When all of an account's details have been evaluated and the reduced approved count is zero or less, the system shall delete the account's authorization summary, using the reduced counts for nothing else.

#### Acceptance criteria

1. When all of an account's details have been evaluated and the reduced approved count is zero or less, the system shall delete the account's authorization summary, using the reduced counts for nothing else. (rules CADFM-BR-031, CADFM-BR-032)
2. GIVEN Approved count after reductions: 0; Declined count after reductions: 2 WHEN the Pending Authorization Purge processes these inputs THEN The summary is deleted even though declined authorizations remained. (CADFM-C05-AC-10; CADFM-BR-031)
3. GIVEN Approved count after reductions: 1 WHEN the Pending Authorization Purge processes these inputs THEN The summary is kept and the stored totals are not updated. (CADFM-C05-AC-11; CADFM-BR-031)
4. GIVEN PA-APPROVED-AUTH-CNT before purge: 1; Approved detail (PA-AUTH-RESP-CODE): '00', 10 days old; Expiry days: 5 WHEN the Authorization Summary Purge processes these inputs THEN The detail is expired and deleted, the approved count drops to 0, and the authorization summary is deleted (CADFM-C05-AC-12; CADFM-BR-032)
5. GIVEN PA-APPROVED-AUTH-CNT before purge: 2; Approved details: one 10 days old, one 1 day old; Expiry days: 5 WHEN the Authorization Summary Purge processes these inputs THEN Only the old detail is deleted; the approved count is 1, so the summary is kept (CADFM-C05-AC-13; CADFM-BR-032)

### Requirement 8: CADFM-REQ-F-033 (business rule)

**Business need (CADFM-C05-N-06):** The system shall stop the purge abnormally when an account's pending totals cannot be removed.

**As built today:** If deleting an exhausted authorization summary fails, then the system shall end the program abnormally.

#### Acceptance criteria

1. If deleting an exhausted authorization summary fails, then the system shall end the program abnormally. (rules CADFM-BR-032)
2. GIVEN PA-APPROVED-AUTH-CNT after details: 0; DIBSTAT after summary delete: not spaces WHEN the Authorization Summary Purge processes these inputs THEN 'AUTH SUMMARY DELETE FAILED :' and the account id are displayed, 'CBPAUP0C ABENDING ...' is displayed and the program ends with return code 16 (CADFM-C05-AC-14; CADFM-BR-032)

## Screens and components

No screens: it runs as scheduled job.

## Data models

#### CIPAUSMY

File record of CBPAUP0C. Source: `app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy`.

Record `PA-ACCT-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-ACCT-ID |  | S9(11) COMP-3 | signed integer, 11 digits (packed decimal) |  |  |  |

Record `PA-CUST-ID`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CUST-ID |  | 9(09) | unsigned integer, 9 digits (zoned decimal) |  |  |  |

Record `PA-AUTH-STATUS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-AUTH-STATUS |  | X(01) | text, 1 character |  |  |  |

Record `PA-ACCOUNT-STATUS`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-ACCOUNT-STATUS |  | X(02) | text, 2 characters |  |  | occurs 5 |

Record `PA-CREDIT-LIMIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CREDIT-LIMIT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-CASH-LIMIT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CASH-LIMIT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-CREDIT-BALANCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CREDIT-BALANCE |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-CASH-BALANCE`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-CASH-BALANCE |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-APPROVED-AUTH-CNT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-APPROVED-AUTH-CNT |  | S9(04) COMP | signed integer, 4 digits (binary) |  |  |  |

Record `PA-DECLINED-AUTH-CNT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-DECLINED-AUTH-CNT |  | S9(04) COMP | signed integer, 4 digits (binary) |  |  |  |

Record `PA-APPROVED-AUTH-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-APPROVED-AUTH-AMT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `PA-DECLINED-AUTH-AMT`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| PA-DECLINED-AUTH-AMT |  | S9(09)V99 COMP-3 | signed decimal, 9 integer and 2 fraction digits (packed decimal) |  |  |  |

Record `FILLER`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| FILLER |  | X(34) | text, 34 characters |  |  |  |

- CIPAUDTY (working storage of CBPAUP0C): see data-contracts.md.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-025 | Establish authorization expiry threshold | business rule | WHEN the purge run reads its control card, THE Pending Authorization Purge SHALL use the supplied expiry-days value (P-EXPIRY-DAYS) as the expiry threshold if it is numeric, and otherwise use 5 days. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:186-200, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-296, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:146-151, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:303-321 |
| CADFM-BR-026 | Determine authorization detail expiry | business rule | WHEN a pending authorization detail is evaluated, THE Pending Authorization Purge SHALL take its authorization date as 99999 minus the stored key date, compute its age as today's date (YYDDD) minus that date, and mark it for deletion when the age is at least the threshold, otherwise keep it. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:186-200, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-296, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:146-151, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:303-321 |
| CADFM-BR-027 | Delete expired authorization detail | business rule | WHEN a pending authorization detail is marked for deletion, THE Pending Authorization Purge SHALL delete that detail from the authorization database and add one to the count of details deleted, shown at the end of the run as '# DETAILS REC DELETED :'. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:186-200, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-296, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:146-151, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:303-321 |
| CADFM-BR-028 | Delete expired authorization detail | error handling | WHEN deleting an expired authorization detail fails, THE Pending Authorization Purge SHALL display 'AUTH DETAIL DELETE FAILED :' with the database status and the account ID, display 'CBPAUP0C ABENDING ...', and end the run with return code 16. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:186-200, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:277-296, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:146-151, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:303-321 |
| CADFM-BR-029 | Reduce approved totals for expired authorization | business rule | WHEN an expired detail with response code '00' is marked for deletion, THE Pending Authorization Purge SHALL reduce the account summary's approved count by 1 and its approved amount by the detail's approved amount, in the run's working copy only; the stored summary is never rewritten. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:284-293, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:156-158, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-346, app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy:27-30 |
| CADFM-BR-030 | Reduce declined totals for expired authorization | business rule | WHEN an expired detail with a response code other than '00' is marked for deletion, THE Pending Authorization Purge SHALL reduce the account summary's declined count by 1 and its declined amount by the detail's transaction amount, in the run's working copy only. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:284-293, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:156-158, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-346, app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy:27-30 |
| CADFM-BR-031 | Reduce approved totals for expired authorization | business rule | WHEN all of an account's details have been evaluated and the reduced approved count (PA-APPROVED-AUTH-CNT) is zero or less, THE Pending Authorization Purge SHALL delete the account's authorization summary; the reduced counts are used for nothing else. | high | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:284-293, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:156-158, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:328-346, app/app-authorization-ims-db2-mq/cpy/CIPAUSMY.cpy:27-30 |
| CADFM-BR-032 | Delete exhausted authorization summary | business rule | WHEN the summary's approved count (`PA-APPROVED-AUTH-CNT`) is zero or below after its details are processed, THE Authorization Summary Purge SHALL delete the authorization summary, and end the program abnormally if the deletion fails (physical store: `DLI:PAUTSUM0`) | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:156-158,328,335-338,340,342,345-346, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:156-158 |

### Worked examples

- CADFM-BR-025: Expiry days on control card = 10 → Threshold is 10 days.
- CADFM-BR-025: Expiry days on control card = blank → Threshold defaults to 5 days.
- CADFM-BR-025: Expiry days on control card = 00 (as in job CBPAUP0J) → Threshold is 0 days, so every pending authorization detail qualifies for purge.
- CADFM-BR-026: Threshold = 5; Today (YYDDD) = 26150; Stored key date = 73854 (authorization date 26145) → Age is 5 days; the detail is marked for deletion.
- CADFM-BR-026: Threshold = 5; Today (YYDDD) = 26150; Stored key date = 73853 (authorization date 26146) → Age is 4 days; the detail is kept.
- CADFM-BR-027: Detail marked for deletion = yes; Delete result = successful → The detail is removed and the details-deleted count goes up by 1.
- CADFM-BR-028: Detail marked for deletion = yes; Delete status = any non-blank status → Messages 'AUTH DETAIL DELETE FAILED :' and 'CBPAUP0C ABENDING ...' are shown and the job ends with return code 16.
- CADFM-BR-029: Summary approved count / amount = 3 / $450.00; Detail response code = '00'; Detail approved amount = $120.00 → Working copy shows approved count 2 and approved amount $330.00; the stored summary is unchanged.
- CADFM-BR-030: Summary declined count / amount = 1 / $80.00; Detail response code = '05'; Detail transaction amount = $80.00 → Working copy shows declined count 0 and declined amount $0.00.
- CADFM-BR-031: Approved count after reductions = 0; Declined count after reductions = 2 → The summary is deleted even though declined authorizations remained.
- CADFM-BR-031: Approved count after reductions = 1 → The summary is kept and the stored totals are not updated.
- CADFM-BR-032: PA-APPROVED-AUTH-CNT before purge = 1; Approved detail (PA-AUTH-RESP-CODE) = '00', 10 days old; Expiry days = 5 → The detail is expired and deleted, the approved count drops to 0, and the authorization summary is deleted
- CADFM-BR-032: PA-APPROVED-AUTH-CNT before purge = 2; Approved details = one 10 days old, one 1 day old; Expiry days = 5 → Only the old detail is deleted; the approved count is 1, so the summary is kept
- CADFM-BR-032: PA-APPROVED-AUTH-CNT after details = 0; DIBSTAT after summary delete = not spaces → 'AUTH SUMMARY DELETE FAILED :' and the account id are displayed, 'CBPAUP0C ABENDING ...' is displayed and the program ends with return code 16

## Decision tables

#### Expired authorization detail handling

| Age at least expiry threshold | Detail response code | Detail and working summary totals | Rule |
|---|---|---|---|
| Yes | '00' | Delete detail; reduce working approved count by 1 and approved amount by the detail's approved amount | CADFM-BR-029 |
| Yes | Other than '00' | Delete detail; reduce working declined count by 1 and declined amount by the detail's transaction amount | CADFM-BR-030 |
| No | Any | Keep detail | CADFM-BR-026 |


## Design notes

None.

## Open questions

- SME-026: The authorization purge run receives a control record '00,00001,00001,Y'. What does each value mean? For example, does one of them set the number of days before an authorization expires, how often the run checkpoints, or a debug switch? (Authorization business analyst) On CADFM-BR-032, CADFM-BR-031, CADFM-BR-025, CADFM-BR-026, CADFM-BR-028.
- SME-027: When should the purge delete an account's authorization summary: only when no approved and no declined authorizations remain, or as soon as no approved ones remain, as the code does today? If a summary is deleted, should authorizations under it that have not expired be deleted with it? (Authorization business owner) On CADFM-BR-032, CADFM-BR-031, CADFM-BR-025, CADFM-BR-026, CADFM-BR-028.
- SME-028: The purge works out an authorization's age by subtracting dates held as year plus day of year, which gives the wrong number of days when the dates fall in different years. Should the new system count real calendar days, or keep the old arithmetic? (Authorization business owner) On CADFM-BR-032, CADFM-BR-031, CADFM-BR-025, CADFM-BR-026, CADFM-BR-028.
- SME-029: When the purge removes expired authorizations but keeps the account summary, should the summary be saved with its approved and declined totals reduced? Today the reduced totals are never written back. (Card operations data owner) On CADFM-BR-032, CADFM-BR-031, CADFM-BR-025, CADFM-BR-026, CADFM-BR-028.
- SME-030: What checkpoint and restart behaviour does the authorization purge need? How often should it checkpoint, must checkpoint IDs be unique, are deletions made before an abnormal end kept or undone, and can the run safely be started again? (Batch operations) On CADFM-BR-032, CADFM-BR-031, CADFM-BR-025, CADFM-BR-026, CADFM-BR-028.
- SME-031: Please confirm that the purge should go through each authorization summary in turn, check every authorization under it for expiry, and then move to the next summary, stopping if an error occurs. (Authorization business analyst) On CADFM-BR-032, CADFM-BR-031, CADFM-BR-025, CADFM-BR-026, CADFM-BR-028.
- DEF-010: Is this intended? The summary-delete test checks the approved count twice and never the declined count, so a summary is deleted once its approved count reaches zero even if unexpired declined details remain (deleting the root also removes them); and the reduced totals are never written back, so kept summaries keep stale totals for the purged details. (Subject-matter expert) On CADFM-BR-031.
- DEF-084: Is this intended? Age is today's YYDDD minus the authorization YYDDD as plain numbers, so across a year end the age jumps by about 636 (e.g. 27001 - 26364 = 637) and authorizations only a few days old are purged early; across a century wrap the age is negative and they are never purged. (Subject-matter expert) On CADFM-BR-025, CADFM-BR-026, CADFM-BR-027, CADFM-BR-028.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (14 in all).
