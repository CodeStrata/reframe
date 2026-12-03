# Grant card transaction to its security group (SSOU-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · System Setup and Operational Utilities · runs as scheduled job · risk high

## Introduction

Puts the card transaction CT02 under the same access control as the other card transactions, so that only users entitled to card functions can run it. It serves the security administrator. It must never leave CT02 outside the card access group, and every change must leave a readable record of the outcome.

**User story:** As a security administrator, I want to add transaction CT02 to the card transaction-group profile, so that access to it is controlled with the other card transactions.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SSOU-C06-N-01**: The system shall include transaction CT02 in the CARD transaction access group, so that access to it is granted and revoked with the other card transactions, and shall record the outcome of the change for the administrator. (restates SSOU-REQ-F-012)

## Requirements

### Requirement 1: SSOU-REQ-F-012 (business rule)

**Business need (SSOU-C06-N-01):** The system shall include transaction CT02 in the CARD transaction access group, so that access to it is granted and revoked with the other card transactions, and shall record the outcome of the change for the administrator.

**As built today:** The system shall add transaction CT02 as a member of the card transaction-group profile CARD in the grouped online-transaction security class (GCICSTRN) and print the command responses to the job output.

#### Acceptance criteria

1. The system shall add transaction CT02 as a member of the card transaction-group profile CARD in the grouped online-transaction security class (GCICSTRN) and print the command responses to the job output. (rules SSOU-BR-013)
2. GIVEN Security class: GCICSTRN; Profile: CARD; Transaction: CT02 WHEN the Online Transaction Security Administration processes these inputs THEN CT02 is protected by the CARD profile, and the command's response appears in the job output. (SSOU-C06-AC-01; SSOU-BR-013)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SSOU-BR-013 | Add transaction to card transaction profile | business rule | THE Online Transaction Security Administration SHALL add transaction CT02 as a member of the card transaction-group profile CARD in the grouped online-transaction security class (GCICSTRN), and print the command responses to the job output. | medium | samples/jcl/RACFCMDS.jcl:19-25 |

### Worked examples

- SSOU-BR-013: Security class = GCICSTRN; Profile = CARD; Transaction = CT02 → CT02 is protected by the CARD profile, and the command's response appears in the job output.

## Decision tables

None.

## Design notes

None.

## Open questions

- SME-271: The instruction that adds user AWSCODR to group M2APPDEV may never run in the legacy job. Should the new process make this group connection, and if so, in the same administration run or separately? (Security team) On SSOU-BR-013.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (1 in all).
