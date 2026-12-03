# Feature specification: Run the expired authorization purge batch with checkpoints

**Feature:** CADFM-C06 · Card Authorization Decision and Fraud Management · Card Authorization Control

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CADFM-C06)

As an operations team, I want the purge to run as a scheduled batch job that walks every account summary with regular checkpoints, so that the purge can be controlled, monitored and restarted safely.

Runs the expired-authorization purge as a scheduled job that walks every account's pending authorizations and records its progress at regular checkpoints. It serves the operations team, who must be able to monitor and safely restart it; a read or checkpoint failure must stop the job with return code 16 rather than leave it half-done unnoticed.

**Acceptance scenarios:**

1. **Given** scheduled job: CBPAUP0J, **when** the Expired Authorization Purge job (CBPAUP0J) processes these inputs, **then** Step STEP01 starts CBPAUP0C under IMS as a BMP using PSBPAUTB (CADFM-C06-AC-01)
2. **Given** run control: '00,00001,00001,Y'; authorization age: 0 days (today), **when** the Expired Authorization Purge job processes these inputs, **then** The authorization qualifies for deletion because its age is at least the 00-day expiry (CADFM-C06-AC-02)
3. **Given** Summaries in database: 2; Details under first summary: 3, **when** the Pending Authorization Purge processes these inputs, **then** All 3 details of the first summary are evaluated before the second summary is read. (CADFM-C06-AC-03)
4. **Given** Checkpoint frequency: blank; Display frequency: blank, **when** the Pending Authorization Purge processes these inputs, **then** Checkpoint frequency 5 and display frequency 10 are used. (CADFM-C06-AC-04)
5. **Given** Checkpoint status: non-blank, **when** the Pending Authorization Purge processes these inputs, **then** 'CHKP FAILED: DIBSTAT - ' is shown and the job ends with return code 16. (CADFM-C06-AC-05)
6. **Given** the purge is reading account summaries and the next summary read returns a status that is neither normal nor end of database, **when** the purge processes the read result, **then** 'AUTH SUMMARY READ FAILED :' is displayed with the status and the run ends with return code 16 (CADFM-C06-AC-06)
7. **Given** the purge is reading the authorization details under a summary and a detail read returns a status that is not normal, end of database or not found, **when** the purge processes the read result, **then** 'AUTH DETAIL READ FAILED :' is displayed with the status and the run ends with return code 16 (CADFM-C06-AC-07)
8. **Given** the purge is reading the authorization details under a summary and the detail read returns not found, **when** the purge processes the read result, **then** no read-failure message is displayed and the run does not end with return code 16 (CADFM-C06-AC-08)
9. **Given** the checkpoint frequency is 5 and 6 summaries have been processed since the last checkpoint, **when** the purge considers a checkpoint after the 6th summary, **then** a checkpoint with ID 'RMAD0000' is taken and the count of summaries since the last checkpoint is reset (CADFM-C06-AC-09)
10. **Given** the checkpoint frequency is 5 and 5 summaries have been processed since the last checkpoint, **when** the purge considers a checkpoint after the 5th summary, **then** no checkpoint is taken (CADFM-C06-AC-10)
11. **Given** the purge has read the last summary in the database, **when** the run ends, **then** a final checkpoint is taken (CADFM-C06-AC-11)
12. **Given** the checkpoint display frequency is 1 and a checkpoint succeeds while the current account ID is 00000000011, **when** the successful checkpoint count reaches the display frequency, **then** 'CHKP SUCCESS: AUTH COUNT - ' is displayed with the number of summaries read and account ID 00000000011, and the successful checkpoint count restarts (CADFM-C06-AC-12)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CADFM-C06-N-01**: The system shall run the expired-authorization purge as a scheduled job with access to the pending authorization store. (restates CADFM-REQ-F-034)
- **CADFM-C06-N-02**: The system shall run the scheduled purge with expiry after 00 days, a checkpoint after every account and a progress message at every checkpoint, with debug output on. (restates CADFM-REQ-F-035)
- **CADFM-C06-N-03**: The system shall purge account by account, assessing every pending authorization of an account before deciding on its totals and moving to the next account. (restates CADFM-REQ-F-036)
- **CADFM-C06-N-04**: The system shall stop the purge with return code 16, showing 'AUTH SUMMARY READ FAILED :' or 'AUTH DETAIL READ FAILED :' with the status, when pending authorizations cannot be read. (restates CADFM-REQ-F-037)
- **CADFM-C06-N-05**: The system shall record the purge's progress at a checkpoint whenever more accounts than the checkpoint frequency (5 unless the run sets one) have been processed since the last, and at the end of the run, so it can be restarted safely. (restates CADFM-REQ-F-038, CADFM-REQ-F-039)
- **CADFM-C06-N-06**: The system shall report progress as 'CHKP SUCCESS: AUTH COUNT - ' with the accounts read and the current account ID every time the display frequency of checkpoints (10 unless the run sets one) is reached. (restates CADFM-REQ-F-038, CADFM-REQ-F-040)
- **CADFM-C06-N-07**: The system shall stop the purge with return code 16, showing 'CHKP FAILED: DIBSTAT - ', when a checkpoint cannot be recorded. (restates CADFM-REQ-F-041)

## Requirements

### Functional requirements

- **CADFM-REQ-F-034** (design note): The system shall run the expired-authorization purge as a scheduled job with access to the pending authorization store. *As built today:* The Expired Authorization Purge job shall run the purge program CBPAUP0C as an IMS batch message processing region with the authorization database view PSBPAUTB (parameter 'BMP,CBPAUP0C,PSBPAUTB'). Rules: CADFM-BR-033.
- **CADFM-REQ-F-035** (business rule): The system shall run the scheduled purge with expiry after 00 days, a checkpoint after every account and a progress message at every checkpoint, with debug output on. *As built today:* The Expired Authorization Purge job shall pass the run control '00,00001,00001,Y', meaning expiry after 00 days, a checkpoint every 1 summary record, a checkpoint message every 1 checkpoint, and debug output on. Rules: CADFM-BR-034.
- **CADFM-REQ-F-036** (design note): The system shall purge account by account, assessing every pending authorization of an account before deciding on its totals and moving to the next account. *As built today:* The system shall read each account's authorization summary in turn until the database ends, evaluate every authorization detail under that summary for expiry, and then consider the summary for deletion and a checkpoint before moving to the next summary. Rules: CADFM-BR-035.
- **CADFM-REQ-F-037** (error handling): The system shall stop the purge with return code 16, showing 'AUTH SUMMARY READ FAILED :' or 'AUTH DETAIL READ FAILED :' with the status, when pending authorizations cannot be read. *As built today:* If reading a summary or detail returns a status other than normal, end of database or (for details) not found, then the system shall display 'AUTH SUMMARY READ FAILED :' or 'AUTH DETAIL READ FAILED :' with the status and end the run with return code 16. Rules: CADFM-BR-036.
- **CADFM-REQ-F-038** (design note): The system shall record the purge's progress at a checkpoint whenever more accounts than the checkpoint frequency (5 unless the run sets one) have been processed since the last, and at the end of the run, so it can be restarted safely. The system shall report progress as 'CHKP SUCCESS: AUTH COUNT - ' with the accounts read and the current account ID every time the display frequency of checkpoints (10 unless the run sets one) is reached. *As built today:* When the checkpoint frequency or checkpoint display frequency on the control card is blank, zero or low-values, the system shall use 5 and 10 respectively. Rules: CADFM-BR-037.
- **CADFM-REQ-F-039** (design note): The system shall record the purge's progress at a checkpoint whenever more accounts than the checkpoint frequency (5 unless the run sets one) have been processed since the last, and at the end of the run, so it can be restarted safely. *As built today:* When the number of summaries processed since the last checkpoint is greater than the checkpoint frequency, the system shall take an IMS checkpoint with ID 'RMAD0000' and reset that count, and shall always take a final checkpoint at the end of the run. Rules: CADFM-BR-038.
- **CADFM-REQ-F-040** (side effect): The system shall report progress as 'CHKP SUCCESS: AUTH COUNT - ' with the accounts read and the current account ID every time the display frequency of checkpoints (10 unless the run sets one) is reached. *As built today:* When the number of successful checkpoints reaches the display frequency, the system shall display 'CHKP SUCCESS: AUTH COUNT - ' with the summaries read and the current account ID and restart that count. Rules: CADFM-BR-039.
- **CADFM-REQ-F-041** (side effect): The system shall stop the purge with return code 16, showing 'CHKP FAILED: DIBSTAT - ', when a checkpoint cannot be recorded. *As built today:* If a checkpoint fails, then the system shall display 'CHKP FAILED: DIBSTAT - ' and end with return code 16. Rules: CADFM-BR-039.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CADFM-BR-033 | Purge expired authorizations in batch | design note | THE Expired Authorization Purge job (CBPAUP0J) SHALL run the purge program CBPAUP0C as an IMS batch message processing region with the authorization database view PSBPAUTB (parameter 'BMP,CBPAUP0C,PSBPAUTB'). | medium | app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:21-37, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:189-209, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:282-284 |
| CADFM-BR-034 | Purge expired authorizations in batch | business rule | THE Expired Authorization Purge job SHALL pass the run control '00,00001,00001,Y', meaning expiry after 00 days, a checkpoint every 1 summary record, a checkpoint message every 1 checkpoint, and debug output on. | medium | app/app-authorization-ims-db2-mq/jcl/CBPAUP0J.jcl:21-37, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-108, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:189-209, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:282-284 |
| CADFM-BR-035 | Drive summary and detail purge cycle | design note | THE Pending Authorization Purge SHALL read each account's authorization summary in turn until the database ends, evaluate every authorization detail under that summary for expiry, then consider the summary for deletion and a checkpoint before moving to the next summary. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-167, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-271, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:377-383 |
| CADFM-BR-036 | Drive summary and detail purge cycle | error handling | WHEN reading a summary or detail returns a status other than normal, end of database or (for details) not found, THE Pending Authorization Purge SHALL display 'AUTH SUMMARY READ FAILED :' or 'AUTH DETAIL READ FAILED :' with the status and end the run with return code 16. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:136-167, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:216-271, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:377-383 |
| CADFM-BR-037 | Purge batch checkpoint and restart policy | design note | WHEN the checkpoint frequency or checkpoint display frequency on the control card is blank, zero or low-values, THE Pending Authorization Purge SHALL use 5 and 10 respectively. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-105, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:201-206 |
| CADFM-BR-038 | Purge batch checkpoint and restart policy | design note | WHEN the number of summaries processed since the last checkpoint is greater than the checkpoint frequency (P-CHKP-FREQ), THE Pending Authorization Purge SHALL take an IMS checkpoint with ID 'RMAD0000' and reset that count, and SHALL always take a final checkpoint at the end of the run. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-105, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:201-206 |
| CADFM-BR-039 | Purge batch checkpoint and restart policy | side effect | WHEN the number of successful checkpoints reaches the display frequency, THE Pending Authorization Purge SHALL display 'CHKP SUCCESS: AUTH COUNT - ' with the summaries read and the current account ID and restart that count; WHEN a checkpoint fails it SHALL display 'CHKP FAILED: DIBSTAT - ' and end with return code 16. | medium | app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:75-77, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:98-105, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:160-169, app/app-authorization-ims-db2-mq/cbl/CBPAUP0C.cbl:201-206 |

### Key entities

- CIPAUSMY (file record)
- CIPAUDTY (working storage)

### Needs clarification

- SME-026: The authorization purge run receives a control record '00,00001,00001,Y'. What does each value mean? For example, does one of them set the number of days before an authorization expires, how often the run checkpoints, or a debug switch? (Authorization business analyst) On CADFM-BR-034, CADFM-BR-036.
- SME-027: When should the purge delete an account's authorization summary: only when no approved and no declined authorizations remain, or as soon as no approved ones remain, as the code does today? If a summary is deleted, should authorizations under it that have not expired be deleted with it? (Authorization business owner) On CADFM-BR-034, CADFM-BR-036.
- SME-028: The purge works out an authorization's age by subtracting dates held as year plus day of year, which gives the wrong number of days when the dates fall in different years. Should the new system count real calendar days, or keep the old arithmetic? (Authorization business owner) On CADFM-BR-034, CADFM-BR-036.
- SME-029: When the purge removes expired authorizations but keeps the account summary, should the summary be saved with its approved and declined totals reduced? Today the reduced totals are never written back. (Card operations data owner) On CADFM-BR-034, CADFM-BR-036.
- SME-030: What checkpoint and restart behaviour does the authorization purge need? How often should it checkpoint, must checkpoint IDs be unique, are deletions made before an abnormal end kept or undone, and can the run safely be started again? (Batch operations) On CADFM-BR-034, CADFM-BR-036, CADFM-BR-039.
- SME-031: Please confirm that the purge should go through each authorization summary in turn, check every authorization under it for expiry, and then move to the next summary, stopping if an error occurs. (Authorization business analyst) On CADFM-BR-034, CADFM-BR-036.
- DEF-136: Is this intended? The job passes an expiry of 00 days, so every authorization dated today or earlier is purged; when the value is not numeric the program defaults to 5 days. (Subject-matter expert) On CADFM-BR-034.
- DEF-138: Confirm this is deliberate: The loop also tests an error flag (ERR-FLG-ON) that nothing ever sets; failures leave through 9999-ABEND instead. (Subject-matter expert) On CADFM-BR-036.
- DEF-193: Is this intended? The frequencies are text fields (PIC X(05)) compared with 8-digit numeric counters, so the comparison is made as text: with the default '5' a mid-run checkpoint is never taken, and with the job's '00001' one is taken only after about 1000 summaries; the same applies to the display frequency. (Subject-matter expert) On CADFM-BR-039.

### Decision table gaps

None.
