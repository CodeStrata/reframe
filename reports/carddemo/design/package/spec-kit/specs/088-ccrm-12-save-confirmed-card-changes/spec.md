# Feature specification: Save confirmed card changes

**Feature:** CCRM-C12 · Credit Card Record Management · Credit Card Record Management

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (CCRM-C12)

As a card operations user, I want to confirm validated changes with F5 and be told whether they were saved, so that the card record is updated safely without overwriting someone else's changes.

Card operations users confirm validated card changes with F5 and are told whether they were saved. The save must never happen without F5. It must never overwrite a card someone else changed since it was shown. Every failure, whether the record could not be locked or the update failed, must be reported.

**Acceptance scenarios:**

1. **Given** State: 'N'; Key pressed: F5; Rewrite result: success, **when** the Card Update screen processes these inputs, **then** Card is updated; state 'C'; message 'Changes committed to database'. (CCRM-C12-AC-01)
2. **Given** State: 'N'; Key pressed: F5; Record lock: refused, **when** the Card Update screen processes these inputs, **then** State 'L'; messages 'Could not lock record for update' and 'Changes unsuccessful. Please try again'. (CCRM-C12-AC-02)
3. **Given** State: 'N'; Key pressed: F5; Rewrite result: error, **when** the record is locked but the rewrite fails, THE Card Update screen processes these inputs, **then** State 'F'; messages 'Update of record failed' and 'Changes unsuccessful. Please try again'. (CCRM-C12-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **CCRM-C12-N-01**: When the user confirms with F5 and the save succeeds, the system shall record the changes and show 'Changes committed to database'. (restates CCRM-REQ-F-114)
- **CCRM-C12-N-02**: While changes await confirmation, the system shall not save on any action other than F5 and shall keep waiting for confirmation. (restates CCRM-REQ-F-115)
- **CCRM-C12-N-03**: If the card cannot be locked, or the update fails, the system shall show 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'. (restates CCRM-REQ-F-116, CCRM-REQ-F-117)
- **CCRM-C12-N-04**: If someone else changed the card since it was shown, the system shall not save, shall show the card details again and shall say 'Record changed by some one else. Please review'. (restates CCRM-REQ-N-004)

## Requirements

### Functional requirements

- **CCRM-REQ-F-114** (business rule): When the user confirms with F5 and the save succeeds, the system shall record the changes and show 'Changes committed to database'. *As built today:* While changes are awaiting confirmation (state 'N'), when the user presses F5, the system shall rewrite the card record and, if the rewrite succeeds, set the state to committed ('C') and show 'Changes committed to database'. Rules: CCRM-BR-135.
- **CCRM-REQ-F-115** (legacy interaction): While changes await confirmation, the system shall not save on any action other than F5 and shall keep waiting for confirmation. *As built today:* While changes are awaiting confirmation (state 'N'), when the user presses Enter or any key other than F5, the system shall not save and keep waiting for confirmation. Rules: CCRM-BR-136.
- **CCRM-REQ-F-116** (error handling): If the card cannot be locked, or the update fails, the system shall show 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'. *As built today:* If the user confirms with F5 but the card record cannot be locked, then the system shall set the state to 'L' and show 'Could not lock record for update' with the information message 'Changes unsuccessful. Please try again'. Rules: CCRM-BR-137.
- **CCRM-REQ-F-117** (error handling): If the card cannot be locked, or the update fails, the system shall show 'Could not lock record for update' or 'Update of record failed' respectively, with 'Changes unsuccessful. Please try again'. *As built today:* If the user confirms with F5 and the record is locked but the rewrite fails, then the system shall set the state to 'F' and show 'Update of record failed' with the information message 'Changes unsuccessful. Please try again'. Rules: CCRM-BR-138.
- **CCRM-REQ-N-004** (legacy interaction): If someone else changed the card since it was shown, the system shall not save, shall show the card details again and shall say 'Record changed by some one else. Please review'. *As built today:* If the user confirms with F5 but the stored card was changed by someone else since it was shown, then the system shall not save, return to showing the card details (state 'S') and show 'Record changed by some one else. Please review'. Rules: CCRM-BR-139.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| CCRM-BR-135 | Save confirmed changes and map outcome | business rule | WHEN changes are awaiting confirmation (state 'N') and the user presses F5, THE Card Update screen SHALL rewrite the card record and, if the rewrite succeeds, set the state to committed ('C') and show 'Changes committed to database'. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-136 | Save confirmed changes and map outcome | legacy interaction | WHEN changes are awaiting confirmation (state 'N') and the user presses Enter or any key other than F5, THE Card Update screen SHALL not save and keep waiting for confirmation. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-137 | Save confirmed changes and map outcome | error handling | WHEN the user confirms with F5 but the card record cannot be locked, THE Card Update screen SHALL set the state to 'L' and show 'Could not lock record for update' with the information message 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-138 | Save confirmed changes and map outcome | error handling | WHEN the user confirms with F5, the record is locked but the rewrite fails, THE Card Update screen SHALL set the state to 'F' and show 'Update of record failed' with the information message 'Changes unsuccessful. Please try again'. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |
| CCRM-BR-139 | Save confirmed changes and map outcome | legacy interaction | WHEN the user confirms with F5 but the stored card was changed by someone else since it was shown, THE Card Update screen SHALL not save, return to showing the card details (state 'S') and show 'Record changed by some one else. Please review'. | high | app/cbl/COCRDUPC.cbl:276-290, app/cbl/COCRDUPC.cbl:413-419, app/cbl/COCRDUPC.cbl:434-475, app/cbl/COCRDUPC.cbl:517-528 |

### Key entities

- CSMSG02Y (file record)
- CVACT02Y (file record)
- COCOM01Y (working storage)
- COTTL01Y (working storage)
- CSDAT01Y (working storage)
- CSMSG01Y (working storage)
- CSSTRPFY (working storage)
- CSUSR01Y (working storage)
- CVCRD01Y (working storage)
- CVCUS01Y (working storage)

### Needs clarification

- SME-109: On the card update screen, should the operator be allowed to change the card's expiry day? (Card operations business owner) On CCRM-BR-135, CCRM-BR-139.
- SME-110: When the card update process reaches a state it does not recognise, what should the operator see, what diagnostic details should be recorded, and how should the system recover? (Application architecture) On CCRM-BR-135, CCRM-BR-139.
- SME-111: When a card update finds that someone else changed the card in the meantime, should the screen show the newly stored values or the operator's own entries? Which message should take priority? (Card operations business owner) On CCRM-BR-135, CCRM-BR-139.
- DEF-080: Is this intended? The decision paragraph has a branch for the committed state ('C') that resets the screen to show details and clears the account and card when there is no calling transaction, but it can never run: the main routine always handles 'C' (and 'L'/'F') before the decision paragraph is performed. (Subject-matter expert) On CCRM-BR-135, CCRM-BR-139.

### Decision table gaps

- Outcome of confirming changes (state 'N'): Both R19 (could not lock) and R21 (changed by someone else) apply; the rules do not say which outcome takes precedence.
