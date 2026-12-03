# Implementation plan: Mark or clear fraud on an authorization (CADFM-C14)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Authorization details (S-AUTH-DETAIL)

See the full decision, processing codes, fraud status and merchant of one pending authorization, step to the account's next authorization, and mark or clear fraud on it.

Prototype: `ui-reference/index.html#/S-AUTH-DETAIL`. Replaces the legacy screens COPAU1A.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Mark as fraud / Remove fraud mark | button | Label follows the current state: 'Remove fraud mark' when fraud is confirmed (F), otherwise 'Mark as fraud'; opens the confirmation dialog |  |  | CADFM-REQ-F-114, CADFM-REQ-F-115, CADFM-REQ-F-116, CADFM-REQ-F-117 |
| Confirm fraud change | dialog | New: states the authorization (card, amount, merchant) and the change about to be made; Confirm (Enter) / Cancel (Escape) |  |  | CADFM-REQ-F-118, CADFM-REQ-F-119, CADFM-REQ-F-120 |
| Fraud change result | message | Success: 'AUTH MARKED FRAUD...' or 'AUTH FRAUD REMOVED...'. Failure: the fraud service's message (e.g. ' SYSTEM ERROR DB2: CODE:...') or ' System error while FRAUD Tagging, ROLLBACK' with the status code; nothing is changed on failure |  |  | CADFM-REQ-F-118, CADFM-REQ-F-119 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-AUTH-LIST).

## Data model

- CIPAUDTY (working storage of COPAUS1C): see data-contracts.md.
- CIPAUSMY (working storage of COPAUS1C): see data-contracts.md.
- COCOM01Y (working storage of COPAUS1C): see data-contracts.md.
- COTTL01Y (working storage of COPAUS1C): see data-contracts.md.
- CSDAT01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG01Y (working storage of COPAUS1C): see data-contracts.md.
- CSMSG02Y (working storage of COPAUS1C): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Fraud mark toggle

| Current fraud status | Fraud program result | Result | Rule |
|---|---|---|---|
| 'F' | Update status 'S' | Status set to 'R', saved and committed, show 'AUTH FRAUD REMOVED...' | CADFM-BR-119 |
| Blank or 'R' | Update status 'S' | Status set to 'F', saved and committed, show 'AUTH MARKED FRAUD...' | CADFM-BR-119 |
| Any | Status other than 'S' | Roll back, show the fraud program's message | CADFM-BR-120 |
| Any | Call fails | Roll back without a message | CADFM-BR-120 |
| Any other value than blank, 'F' or 'R' | - | **Gap:** Rules treat any status other than 'F' as reporting fraud; confirm this is intended for unexpected values. | |

