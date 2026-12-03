# Feature specification: Grant card transaction to its security group

**Feature:** SSOU-C06 · System Setup and Operational Utilities · System Configuration Migration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (SSOU-C06)

As a security administrator, I want to add transaction CT02 to the card transaction-group profile, so that access to it is controlled with the other card transactions.

Puts the card transaction CT02 under the same access control as the other card transactions, so that only users entitled to card functions can run it. It serves the security administrator. It must never leave CT02 outside the card access group, and every change must leave a readable record of the outcome.

**Acceptance scenarios:**

1. **Given** Security class: GCICSTRN; Profile: CARD; Transaction: CT02, **when** the Online Transaction Security Administration processes these inputs, **then** CT02 is protected by the CARD profile, and the command's response appears in the job output. (SSOU-C06-AC-01)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SSOU-C06-N-01**: The system shall include transaction CT02 in the CARD transaction access group, so that access to it is granted and revoked with the other card transactions, and shall record the outcome of the change for the administrator. (restates SSOU-REQ-F-012)

## Requirements

### Functional requirements

- **SSOU-REQ-F-012** (business rule): The system shall include transaction CT02 in the CARD transaction access group, so that access to it is granted and revoked with the other card transactions, and shall record the outcome of the change for the administrator. *As built today:* The system shall add transaction CT02 as a member of the card transaction-group profile CARD in the grouped online-transaction security class (GCICSTRN) and print the command responses to the job output. Rules: SSOU-BR-013.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SSOU-BR-013 | Add transaction to card transaction profile | business rule | THE Online Transaction Security Administration SHALL add transaction CT02 as a member of the card transaction-group profile CARD in the grouped online-transaction security class (GCICSTRN), and print the command responses to the job output. | medium | samples/jcl/RACFCMDS.jcl:19-25 |

### Key entities

None found in the source.

### Needs clarification

- SME-271: The instruction that adds user AWSCODR to group M2APPDEV may never run in the legacy job. Should the new process make this group connection, and if so, in the same administration run or separately? (Security team) On SSOU-BR-013.

### Decision table gaps

None.
