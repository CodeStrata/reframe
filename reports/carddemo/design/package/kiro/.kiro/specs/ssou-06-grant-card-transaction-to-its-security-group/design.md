# Design: Grant card transaction to its security group (SSOU-C06)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Puts the card transaction CT02 under the same access control as the other card transactions, so that only users entitled to card functions can run it. It serves the security administrator. It must never leave CT02 outside the card access group, and every change must leave a readable record of the outcome.

Runs as scheduled job.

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