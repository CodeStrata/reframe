# Requirements: Protect the save against concurrent changes (ABTP-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Balance and Transaction Processing · runs as online · risk high

## Introduction

When the operator saves changes to an account and customer, the save is stopped if anyone else has changed either record since it was fetched. It serves account maintenance operators. It must never overwrite someone else's change before the operator has reviewed it.

**User story:** As an account maintenance operator, I want the save stopped when someone else has changed the account or customer since I fetched it, so that I do not overwrite their changes.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C11-N-01**: The system shall stop a save and tell the operator 'Record changed by some one else. Please review' when the account or customer has changed since it was fetched, and otherwise go ahead with the save. (restates ABTP-REQ-F-096, ABTP-REQ-F-097)

## Requirements

### Requirement 1: ABTP-REQ-F-096 (error handling)

**Business need (ABTP-C11-N-01):** The system shall stop a save and tell the operator 'Record changed by some one else. Please review' when the account or customer has changed since it was fetched, and otherwise go ahead with the save.

**As built today:** If any locked account or customer value differs from the value originally fetched for editing, then the system shall record 'Record changed by some one else. Please review' and stop the save.

#### Acceptance criteria

1. If any locked account or customer value differs from the value originally fetched for editing, then the system shall record 'Record changed by some one else. Please review' and stop the save. (rules ABTP-BR-120)
2. GIVEN Current balance when fetched: 1500.00; Current balance on file at save (PF5): 1650.00 WHEN the Account Update Concurrency Check processes these inputs THEN Save stopped; message 'Record changed by some one else. Please review'; details shown again (ABTP-C11-AC-01; ABTP-BR-120)
3. GIVEN Customer last name when fetched: SMITH; Customer last name on file at save (PF5): Smyth WHEN the Account Update Concurrency Check processes these inputs THEN Save stopped; message 'Record changed by some one else. Please review' (ABTP-C11-AC-02; ABTP-BR-120)

### Requirement 2: ABTP-REQ-F-097 (error handling)

**Business need (ABTP-C11-N-01):** The system shall stop a save and tell the operator 'Record changed by some one else. Please review' when the account or customer has changed since it was fetched, and otherwise go ahead with the save.

**As built today:** When all locked account and customer values match the values originally fetched for editing, the system shall continue to prepare the update.

#### Acceptance criteria

1. When all locked account and customer values match the values originally fetched for editing, the system shall continue to prepare the update. (rules ABTP-BR-120)
2. GIVEN All account and customer values on file at save (PF5): same as when fetched WHEN the Account Update Concurrency Check processes these inputs THEN Update is prepared and the save continues (ABTP-C11-AC-03; ABTP-BR-120)
