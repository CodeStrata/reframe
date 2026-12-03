# Requirements: Purge expired pending authorizations (CADFM-C05)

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
