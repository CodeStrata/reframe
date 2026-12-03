# Feature specification: Protect the save against concurrent changes

**Feature:** ABTP-C11 · Account Balance and Transaction Processing · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ABTP-C11)

As an account maintenance operator, I want the save stopped when someone else has changed the account or customer since I fetched it, so that I do not overwrite their changes.

When the operator saves changes to an account and customer, the save is stopped if anyone else has changed either record since it was fetched. It serves account maintenance operators. It must never overwrite someone else's change before the operator has reviewed it.

**Acceptance scenarios:**

1. **Given** Current balance when fetched: 1500.00; Current balance on file at save (PF5): 1650.00, **when** the Account Update Concurrency Check processes these inputs, **then** Save stopped; message 'Record changed by some one else. Please review'; details shown again (ABTP-C11-AC-01)
2. **Given** Customer last name when fetched: SMITH; Customer last name on file at save (PF5): Smyth, **when** the Account Update Concurrency Check processes these inputs, **then** Save stopped; message 'Record changed by some one else. Please review' (ABTP-C11-AC-02)
3. **Given** All account and customer values on file at save (PF5): same as when fetched, **when** the Account Update Concurrency Check processes these inputs, **then** Update is prepared and the save continues (ABTP-C11-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ABTP-C11-N-01**: The system shall stop a save and tell the operator 'Record changed by some one else. Please review' when the account or customer has changed since it was fetched, and otherwise go ahead with the save. (restates ABTP-REQ-F-096, ABTP-REQ-F-097)

## Requirements

### Functional requirements

- **ABTP-REQ-F-096** (error handling): The system shall stop a save and tell the operator 'Record changed by some one else. Please review' when the account or customer has changed since it was fetched, and otherwise go ahead with the save. *As built today:* If any locked account or customer value differs from the value originally fetched for editing, then the system shall record 'Record changed by some one else. Please review' and stop the save. Rules: ABTP-BR-120.
- **ABTP-REQ-F-097** (error handling): The system shall stop a save and tell the operator 'Record changed by some one else. Please review' when the account or customer has changed since it was fetched, and otherwise go ahead with the save. *As built today:* When all locked account and customer values match the values originally fetched for editing, the system shall continue to prepare the update. Rules: ABTP-BR-120.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-120 | Reject save when records changed concurrently | error handling | IF any locked account or customer value differs from the value originally fetched for editing, THEN THE Account Update Concurrency Check SHALL record 'Record changed by some one else. Please review' and stop the save; continue to prepare the update when all values match | medium | app/cbl/COACTUPC.cbl:3947-3948,3950-3952,4109,4115,4117,4119,4121,4123,4125,4127-4129,4131-4133,4135-4137,4139-4145,4152-4179,4181-4191, app/cbl/COACTUPC.cbl:4109-4195 |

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

- SME-067: When an account update is saved, must the account and customer changes succeed or fail together? Today the account change can be saved even if the customer change then fails. (Architecture team) On ABTP-BR-120.
- SME-068: How should the account and customer records be locked while an update is saved, and when should the operator see 'Could not lock account record for update'? (Architecture team) On ABTP-BR-120.

### Decision table gaps

None.
