# Implementation plan: Step through an account's authorizations (CADFM-C15)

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
| Status message | message | Live region for confirmations and errors on this authorization | Unsupported key (anything other than Refresh, Back, Mark/Remove fraud or Next authorization): the selected authorization is reloaded, the invalid-key message is shown and the screen redisplayed. No account or no authorization selected: details stay blank and nothing is read. Read errors: ' System error while reading Auth Summary: Code:<code>', ' System error while reading Auth Details: Code:<code>', ' System error while reading next Auth: Code:<code>'. |  | CADFM-REQ-F-123 |
| Next authorization | button | Opens the account's next authorization | When there is none: 'Already at the last Authorization...' and the current authorization stays shown |  | CADFM-REQ-F-121, CADFM-REQ-F-122 |

Also in its journeys, with nothing of this capability: Pending authorizations (S-AUTH-LIST).

**Legacy interaction to replace** (the old screen's mechanics; build the modern equivalent above, not the key):

- CADFM-BR-121 Advance to next authorization on PF8: a paging key.
- CADFM-BR-122 Navigate to next authorization or report last: a paging key.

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

#### Result of PF8 (next authorization)

| Next authorization read result | Screen behaviour | Rule |
|---|---|---|
| Next authorization found | Make it the selected authorization and show its details | CADFM-BR-121 |
| IMS status 'GE' or 'GB' (no further authorization) | Keep the selected authorization, resend the screen without erasing it, show 'Already at the last Authorization...' | CADFM-BR-122 |
| Any other IMS status | Flag an error, show ' System error while reading next Auth: Code:' with the IMS status, no authorization details shown | CADFM-BR-123 |

