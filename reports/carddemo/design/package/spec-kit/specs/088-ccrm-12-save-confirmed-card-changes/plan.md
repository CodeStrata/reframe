# Implementation plan: Save confirmed card changes (CCRM-C12)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as online.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

### Update card (S-CARD-UPDATE)

Change a card's name on card, status or expiry month/year and save it safely: find the card (or arrive with it from the list or details), edit, review the checked changes, then save; a change by someone else since loading is caught. Tab order: account number, card number, Find card, name, status, expiry month, expiry year, Review changes, Save changes, Discard changes.

Prototype: `ui-reference/index.html#/S-CARD-UPDATE`. Replaces the legacy screens CCRDUPA.

| Component | Type | Shows | Checks | Goes to | Requirements |
|---|---|---|---|---|---|
| Save changes | button | Primary action, enabled only after Review changes passes and nothing has been edited since; any other action saves nothing and keeps the changes waiting. Locks and re-reads the card: if anyone else changed it since it was loaded, nothing is saved and the fresh values show with 'Record changed by some one else. Please review'. Success: 'Changes committed to database'. Lock failure: 'Could not lock record for update'; rewrite failure: 'Update of record failed'; both with 'Changes unsuccessful. Please try again'. |  |  | CCRM-REQ-F-114, CCRM-REQ-F-115, CCRM-REQ-F-116, CCRM-REQ-F-117, CCRM-REQ-N-004 |

Also in its journeys, with nothing of this capability: Credit cards (S-CARD-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CCRM-BR-136 Save confirmed changes and map outcome: an unsupported key.
- CCRM-BR-139 Save confirmed changes and map outcome: an exit key.

## Data model

#### CSMSG02Y

File record of COCRDUPC. Source: `app/cpy/CSMSG02Y.cpy`.

Record `ABEND-DATA`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| ABEND-CODE |  | X(4) | text, 4 characters |  |  |  |
| ABEND-CULPRIT |  | X(8) | text, 8 characters |  |  |  |
| ABEND-REASON |  | X(50) | text, 50 characters |  |  |  |
| ABEND-MSG |  | X(72) | text, 72 characters |  |  |  |

#### CVACT02Y

File record of COCRDUPC. Source: `app/cpy/CVACT02Y.cpy`.

Record `CARD-RECORD`:

| Field | In | PIC | Type | Code type | Column type | Values |
|---|---|---|---|---|---|---|
| CARD-NUM |  | X(16) | text, 16 characters |  |  |  |
| CARD-ACCT-ID |  | 9(11) | unsigned integer, 11 digits (zoned decimal) |  |  |  |
| CARD-CVV-CD |  | 9(03) | unsigned integer, 3 digits (zoned decimal) |  |  |  |
| CARD-EMBOSSED-NAME |  | X(50) | text, 50 characters |  |  |  |
| CARD-EXPIRAION-DATE |  | X(10) | text, 10 characters |  |  |  |
| CARD-ACTIVE-STATUS |  | X(01) | text, 1 character |  |  |  |
| FILLER |  | X(59) | text, 59 characters |  |  |  |

- COCOM01Y (working storage of COCRDUPC): see data-contracts.md.
- COTTL01Y (working storage of COCRDUPC): see data-contracts.md.
- CSDAT01Y (working storage of COCRDUPC): see data-contracts.md.
- CSMSG01Y (working storage of COCRDUPC): see data-contracts.md.
- CSSTRPFY (working storage of COCRDUPC): see data-contracts.md.
- CSUSR01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCRD01Y (working storage of COCRDUPC): see data-contracts.md.
- CVCUS01Y (working storage of COCRDUPC): see data-contracts.md.

## Design notes

None.

## Decision tables

#### Outcome of confirming changes (state 'N')

| Key pressed | Record locked | Stored card changed by someone else since shown | Rewrite succeeds | Save outcome | Rule |
|---|---|---|---|---|---|
| Enter or other key | - | - | - | Do not save; keep waiting for confirmation | CCRM-BR-136 |
| F5 | No | - | - | State 'L'; show 'Could not lock record for update' and 'Changes unsuccessful. Please try again' | CCRM-BR-137 |
| F5 | - | Yes | - | Do not save; state 'S'; show 'Record changed by some one else. Please review' | CCRM-BR-139 |
| F5 | Yes | No | Yes | State 'C'; show 'Changes committed to database' | CCRM-BR-135 |
| F5 | Yes | No | No | State 'F'; show 'Update of record failed' and 'Changes unsuccessful. Please try again' | CCRM-BR-138 |
| F5 | No | Yes | - | **Gap:** Both R19 (could not lock) and R21 (changed by someone else) apply; the rules do not say which outcome takes precedence. | |

