# Feature specification: Save confirmed account and customer changes

**Feature:** ABTP-C21 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C21)

As an account maintenance operator, I want validated changes saved to the account and customer records together only when I confirm with F5, so that both records stay consistent and other users' changes are not overwritten.

Saves validated account and customer changes together, only when the operator confirms with F5, and only if nobody else changed either record in the meantime. It serves account maintenance operators and keeps the account and customer master data consistent. It must never save one record without the other or overwrite another user's change.

**Acceptance scenarios:**

1. **Given** account: 00000012345; customer: 000000100; key: F5, **when** the account update processes these inputs, **then** Both records are rewritten and the update is reported as done (state 'C') (ABTP-C21-AC-01)
2. **Given** account lock: fails, **when** the account update processes these inputs, **then** Message 'Could not lock account record for update'; nothing is written (ABTP-C21-AC-02)
3. **Given** account lock: succeeds; customer lock: fails, **when** the account update processes these inputs, **then** Message 'Could not lock customer record for update'; nothing is written; the screen is treated as a completed update (ABTP-C21-AC-03)
4. **Given** credit limit on file at save: changed by another user since fetch, **when** the account update processes these inputs, **then** Message 'Record changed by some one else. Please review'; no rewrite (ABTP-C21-AC-04)
5. **Given** account rewrite: fails, **when** the account update processes these inputs, **then** Message 'Update of record failed'; the customer is not rewritten (ABTP-C21-AC-05)
6. **Given** account rewrite: succeeds; customer rewrite: fails, **when** the account update processes these inputs, **then** Message 'Update of record failed'; the account change is rolled back (ABTP-C21-AC-06)
7. **Given** state: N; key: F5; account record: held by another user, **when** the account update processes these inputs, **then** 'Changes unsuccessful. Please try again'; error 'Could not lock account record for update' (ABTP-C21-AC-07)
8. **Given** state: N; key: F5; save: succeeds, **when** the account update processes these inputs, **then** 'Changes committed to database' (ABTP-C21-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C21-N-01**: The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. (restates ABTP-REQ-F-172, ABTP-REQ-F-176, ABTP-REQ-F-177)
- **ABTP-C21-N-02**: The system shall not save, and shall show 'Record changed by some one else. Please review' and the current details, when the account or customer changed since it was shown. (restates ABTP-REQ-F-175)
- **ABTP-C21-N-03**: The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails. (restates ABTP-REQ-F-173, ABTP-REQ-F-176, ABTP-REQ-F-177, ABTP-REQ-F-178)
- **ABTP-C21-N-04**: The system shall show 'Could not lock customer record for update', and save nothing, when the customer cannot be locked, marking the update as done rather than failed. (restates ABTP-REQ-F-174)
- **ABTP-C21-N-05**: The system shall confirm a successful save with 'Changes committed to database'. (restates ABTP-REQ-F-179)

## Requirements

### Functional requirements

- **ABTP-REQ-F-172** (business rule): The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. *As built today:* When the operator presses F5 while validated changes await confirmation, the system shall lock the account record and then the customer record, and rewrite the account and then the customer as one unit of work. Rules: ABTP-BR-195.
- **ABTP-REQ-F-173** (error handling): The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails. *As built today:* If the account record cannot be locked for update, then the system shall show 'Could not lock account record for update', write nothing and mark the update failed (state 'L'). Rules: ABTP-BR-196.
- **ABTP-REQ-F-174** (error handling): The system shall show 'Could not lock customer record for update', and save nothing, when the customer cannot be locked, marking the update as done rather than failed. *As built today:* If the customer record cannot be locked for update, then the system shall show 'Could not lock customer record for update' and write nothing, but mark the update as done (state 'C') instead of failed. Rules: ABTP-BR-197.
- **ABTP-REQ-F-175** (error handling): The system shall not save, and shall show 'Record changed by some one else. Please review' and the current details, when the account or customer changed since it was shown. *As built today:* If the locked account or customer record differs from the values first fetched, then the system shall not save, show 'Record changed by some one else. Please review' and return to show-details ('S'). Rules: ABTP-BR-198, ABTP-BR-199.
- **ABTP-REQ-F-176** (error handling): The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails. *As built today:* If the account rewrite fails, then the system shall show 'Update of record failed', skip the customer rewrite and mark the update failed (state 'F'). Rules: ABTP-BR-200.
- **ABTP-REQ-F-177** (error handling): The system shall save the account and its customer together as one unit of work when the operator confirms with F5, so either both are updated or neither is. The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails. *As built today:* If the customer rewrite fails after the account was rewritten, then the system shall show 'Update of record failed', roll back the account rewrite and mark the update failed (state 'F'). Rules: ABTP-BR-201.
- **ABTP-REQ-F-178** (error handling): The system shall tell the operator 'Changes unsuccessful. Please try again' with the reason ('Could not lock account record for update' or 'Update of record failed') when the account cannot be locked or the save fails. *As built today:* If the account record cannot be locked (state 'L') or the update fails (state 'F') after the operator presses F5, then the system shall show 'Changes unsuccessful. Please try again' with the reason, such as 'Could not lock account record for update' or 'Update of record failed'. Rules: ABTP-BR-202.
- **ABTP-REQ-F-179** (business rule): The system shall confirm a successful save with 'Changes committed to database'. *As built today:* When the operator presses F5 to confirm and the save hits none of the lock, changed-record or rewrite failures, the system shall mark the change done (state 'C') and show 'Changes committed to database'. Rules: ABTP-BR-203.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-195 | Rewrite account and customer records | business rule | WHEN the operator presses F5 while validated changes await confirmation, THE account update SHALL lock the account record and then the customer record, and rewrite the account and then the customer as one unit of work. | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-196 | Account and customer are locked and updated together as one unit | error handling | WHEN the account record cannot be locked for update, THE account update SHALL show 'Could not lock account record for update', write nothing and mark the update failed (state 'L'). | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-197 | Account and customer are locked and updated together as one unit | error handling | WHEN the customer record cannot be locked for update, THE account update SHALL show 'Could not lock customer record for update' and write nothing, but mark the update as done (state 'C') instead of failed. | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-198 | Account and customer are locked and updated together as one unit | error handling | WHEN the locked account or customer record differs from the values first fetched, THE account update SHALL show 'Record changed by some one else. Please review', write nothing and return to showing details. | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-199 | Save confirmed changes and map outcome | legacy interaction | WHEN the operator presses F5 to confirm and the account or customer was changed by someone else since it was shown, THE account update SHALL not save, return to show-details ('S') and show 'Record changed by some one else. Please review'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-200 | Rewrite account and customer records | error handling | WHEN the account rewrite fails, THE account update SHALL show 'Update of record failed', skip the customer rewrite and mark the update failed (state 'F'). | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-201 | Rewrite account and customer records | error handling | WHEN the customer rewrite fails after the account was rewritten, THE account update SHALL show 'Update of record failed', roll back the account rewrite and mark the update failed (state 'F'). | high | app/cbl/COACTUPC.cbl:3888-3946, app/cbl/COACTUPC.cbl:4065-4103, app/cbl/COACTUPC.cbl:2602-2615, app/cbl/COACTUPC.cbl:517-524 |
| ABTP-BR-202 | Save confirmed changes and map outcome | error handling | WHEN the operator presses F5 to confirm and the account record cannot be locked (state 'L') or the update fails (state 'F'), THE account update SHALL show 'Changes unsuccessful. Please try again' with the reason, such as 'Could not lock account record for update' or 'Update of record failed'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-203 | Save confirmed changes and map outcome | business rule | WHEN the operator presses F5 to confirm and the save hits none of the failures above, THE account update SHALL mark the change done (state 'C') and show 'Changes committed to database'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |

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

- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-201, ABTP-BR-203.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-201, ABTP-BR-203.
- SME-071: Is this rule correct: 'when account changes are saved, the account and customer records are locked and updated together as one unit, with a check for changes made by someone else and a rollback on failure'? (Account servicing business owner) On ABTP-BR-201.
- DEF-064: Is this intended? A customer-lock failure is not tested in 2000-DECIDE-ACTION, so it falls into WHEN OTHER and the update is marked done ('C') with the success info message, though nothing was written. Lock messages are also set only when no other message is pending. (Subject-matter expert) On ABTP-BR-201.
- DEF-076: Is this intended? There are three possible defects. (1) If the customer record cannot be locked at save time (only the message 'Could not lock customer record for update' is set), none of the failure outcomes match, so the state becomes 'C' and 'Changes committed to database' is shown although nothing was saved. (2) In state 'N' the field checks are skipped, so values the operator types after validation are saved by F5 without being checked. (3) The decision step's branch for state 'C' can never run, because the main dispatch handles 'C' before that step is reached. (Subject-matter expert) On ABTP-BR-203, ABTP-BR-202.

### Decision table gaps

None.
