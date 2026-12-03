# Feature specification: Validate account changes before saving

**Feature:** ABTP-C20 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C20)

As an account maintenance operator, I want my changes to an account and its customer validated before I can save them, so that only checked, intended changes reach the account and customer records.

Validates every account and customer field once the operator has really changed something, including that the ZIP code fits the state, and decides whether the change can go forward to confirmation. It serves account maintenance operators. It must never offer to save a change that failed any check, nor treat an unchanged screen as a change.

**Acceptance scenarios:**

1. **Given** account status typed: X, **when** the account update processes these inputs, **then** State 'E'; error 'Account Active Status must be Y or N' shown; nothing saved (ABTP-C20-AC-01)
2. **Given** fields changed: none, **when** the account update processes these inputs, **then** 'No change detected with respect to values fetched.'; no save (ABTP-C20-AC-02)
3. **Given** credit limit typed: 7500.00; other fields: valid, **when** the account update processes these inputs, **then** 'Changes validated.Press F5 to save'; nothing saved yet (ABTP-C20-AC-03)
4. **Given** Errors found: none, **when** the account update screen processes these inputs, **then** Change marked 'N': valid, waiting for the user to confirm (ABTP-C20-AC-04)
5. **Given** FICO Score: 200, **when** the account update screen processes these inputs, **then** Change stays marked 'E' (in error) (ABTP-C20-AC-05)
6. **Given** State: TX; Zip: 75001, **when** the account update screen processes these inputs, **then** 'TX75' is in the list; accepted (ABTP-C20-AC-06)
7. **Given** A changed account with State 'XX' (letters, but not a listed state code) and ZIP 10001, **when** The change is validated, **then** 'State: is not a valid state code' is the state error, the state/ZIP combination check is not made and 'Invalid zip code for state' is not raised (ABTP-C20-AC-07)
8. **Given** A changed account with State 'NY' and ZIP 00000, **when** The change is validated, **then** The ZIP fails its own check with 'Zip must not be zero.', the state/ZIP combination check is not made and 'Invalid zip code for state' is not raised (ABTP-C20-AC-08)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C20-N-01**: The system shall validate every account and customer field of a changed account and keep it in error with 'Update account details presented above.' and the error message if any check fails. (restates ABTP-REQ-F-166, ABTP-REQ-F-169)
- **ABTP-C20-N-02**: The system shall tell the operator 'No change detected with respect to values fetched.' and keep showing the details when Enter is pressed without changes. (restates ABTP-REQ-F-167)
- **ABTP-C20-N-03**: The system shall mark a change that passes every check as validated but not confirmed and show 'Changes validated.Press F5 to save'. (restates ABTP-REQ-F-168, ABTP-REQ-F-169)
- **ABTP-C20-N-04**: The system shall accept a valid state and ZIP only if the state code with the first two ZIP digits is in the valid state/ZIP-prefix list, otherwise reject both with 'Invalid zip code for state', and make this check only when both passed their own checks. (restates ABTP-REQ-F-170, ABTP-REQ-F-171)

## Requirements

### Functional requirements

- **ABTP-REQ-F-166** (business rule): The system shall validate every account and customer field of a changed account and keep it in error with 'Update account details presented above.' and the error message if any check fails. *As built today:* When account details are shown and the operator's entries differ from the stored values, the system shall validate every account and customer field and, if any check fails, keep the screen in error state ('E') with 'Update account details presented above.' and the error message. Rules: ABTP-BR-189.
- **ABTP-REQ-F-167** (business rule): The system shall tell the operator 'No change detected with respect to values fetched.' and keep showing the details when Enter is pressed without changes. *As built today:* When account details are shown and the operator presses Enter without changing any value, the system shall stay in show-details state ('S') and show 'No change detected with respect to values fetched.'. Rules: ABTP-BR-190.
- **ABTP-REQ-F-168** (business rule): The system shall mark a change that passes every check as validated but not confirmed and show 'Changes validated.Press F5 to save'. *As built today:* When the changed entries pass every check, the system shall mark the changes as validated but not confirmed (state 'N') and show 'Changes validated.Press F5 to save'. Rules: ABTP-BR-191.
- **ABTP-REQ-F-169** (business rule): The system shall validate every account and customer field of a changed account and keep it in error with 'Update account details presented above.' and the error message if any check fails. The system shall mark a change that passes every check as validated but not confirmed and show 'Changes validated.Press F5 to save'. *As built today:* When all checks on a changed account have finished, the system shall leave the change marked in error ('E') if any check failed, or mark it as valid and awaiting the user's confirmation ('N') if none failed. Rules: ABTP-BR-192.
- **ABTP-REQ-F-170** (business rule): The system shall accept a valid state and ZIP only if the state code with the first two ZIP digits is in the valid state/ZIP-prefix list, otherwise reject both with 'Invalid zip code for state', and make this check only when both passed their own checks. *As built today:* When the state code and ZIP code have each passed their own checks, the system shall accept them only if the state code plus the first two ZIP digits is in the valid state/ZIP-prefix list, and otherwise reject both fields with 'Invalid zip code for state'. Rules: ABTP-BR-193.
- **ABTP-REQ-F-171** (business rule): The system shall accept a valid state and ZIP only if the state code with the first two ZIP digits is in the valid state/ZIP-prefix list, otherwise reject both with 'Invalid zip code for state', and make this check only when both passed their own checks. *As built today:* When either the state code or the ZIP code has failed its own check, the system shall skip the state/ZIP combination check. Rules: ABTP-BR-194.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-189 | Validate each changed field | business rule | WHEN account details are shown and the operator's entries differ from the stored values, THE account update SHALL validate every account and customer field and, if any check fails, keep the screen in error state ('E') with 'Update account details presented above.' and the error message. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-190 | Request confirmation for valid changes | business rule | WHEN account details are shown and the operator presses Enter without changing any value, THE account update SHALL stay in show-details state ('S') and show 'No change detected with respect to values fetched.'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-191 | Request confirmation for valid changes | business rule | WHEN the changed entries pass every check, THE account update SHALL mark the changes as validated but not confirmed (state 'N') and show 'Changes validated.Press F5 to save'. | high | app/cbl/COACTUPC.cbl:880-918, app/cbl/COACTUPC.cbl:964-1002, app/cbl/COACTUPC.cbl:1060-1062, app/cbl/COACTUPC.cbl:1428-1476 |
| ABTP-BR-192 | Cross-check state and zip, set verdict | business rule | WHEN all checks on a changed account have finished, THE account update screen SHALL leave the change marked in error ('E') if any check failed, or mark it as valid and awaiting the user's confirmation ('N') if none failed. | high | app/cbl/COACTUPC.cbl:1470, app/cbl/COACTUPC.cbl:1594-1612, app/cbl/COACTUPC.cbl:1664-1676, app/cbl/COACTUPC.cbl:2534-2561 |
| ABTP-BR-193 | Validate state and zip prefix combination | business rule | WHEN the state code and ZIP code have each passed their own checks, THE account update screen SHALL accept them only if the state code plus the first two ZIP digits is in the valid state/ZIP-prefix list; otherwise it SHALL reject both fields with 'Invalid zip code for state'. | high | app/cbl/COACTUPC.cbl:1470, app/cbl/COACTUPC.cbl:1594-1612, app/cbl/COACTUPC.cbl:1664-1676, app/cbl/COACTUPC.cbl:2534-2561 |
| ABTP-BR-194 | Cross-check state and zip, set verdict | business rule | WHEN either the state code or the ZIP code has failed its own check, THE account update screen SHALL skip the state/ZIP combination check. | high | app/cbl/COACTUPC.cbl:1470, app/cbl/COACTUPC.cbl:1594-1612, app/cbl/COACTUPC.cbl:1664-1676, app/cbl/COACTUPC.cbl:2534-2561 |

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

- SME-061: Where is the complete official list of valid state and ZIP-code-prefix pairs? The old system's check is described as rough and gives only examples. Should the new system keep this check, or use a stricter ZIP-code check instead? (Data governance) On ABTP-BR-193, ABTP-BR-194, ABTP-BR-191.
- SME-062: Are customer phone numbers optional? Should a phone number count as 'not supplied' only when all three parts (area code, prefix and line number) are blank? Today, a number with a blank area code and prefix but a filled-in line number is accepted as empty. (Customer data owner) On ABTP-BR-193.
- SME-063: Where is the complete official list of valid North American area codes (about 400 codes, from 201 to 989) that phone numbers must be checked against? (Data governance) On ABTP-BR-193.
- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-189, ABTP-BR-191.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-189, ABTP-BR-191.
- SME-069: Should the second and third parts of a social security number be checked only when the first part passes its check, or always? (Business analyst) On ABTP-BR-193.
- DEF-046: Confirm this is deliberate: The state/ZIP check looks only at the first two ZIP digits, so it will accept a ZIP that does not belong to the state if its first two digits match. (Subject-matter expert) On ABTP-BR-193, ABTP-BR-194.
- DEF-076: Is this intended? There are three possible defects. (1) If the customer record cannot be locked at save time (only the message 'Could not lock customer record for update' is set), none of the failure outcomes match, so the state becomes 'C' and 'Changes committed to database' is shown although nothing was saved. (2) In state 'N' the field checks are skipped, so values the operator types after validation are saved by F5 without being checked. (3) The decision step's branch for state 'C' can never run, because the main dispatch handles 'C' before that step is reached. (Subject-matter expert) On ABTP-BR-189, ABTP-BR-191.

### Decision table gaps

None.
