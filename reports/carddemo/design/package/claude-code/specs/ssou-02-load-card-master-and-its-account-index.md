# Load card master and its account index (SSOU-C02)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · System Setup and Operational Utilities · runs as scheduled job · risk medium

## Introduction

Reloads the card master from the card source file and indexes it by account number, so that a card can be found by its card number and all the cards of an account can be listed. It serves the system operator who refreshes an environment. It must never leave the online application reading a half-loaded card store. The account index must always match the cards that are loaded.

**User story:** As a system operator, I want to reload the card master from the card data file and index it by account number, so that cards can be found by card number and by account.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SSOU-C02-N-01**: The system shall replace the whole card master with every card in the card source file, each findable by its 16-character card number, and online card access shall be suspended during the reload and restored when it ends. (restates SSOU-REQ-F-003)
- **SSOU-C02-N-02**: The system shall let users and processes find all the cards that belong to an 11-digit account number, with several cards allowed per account, and this lookup shall stay current as cards are added or changed. (restates SSOU-REQ-F-004)

## Requirements

### Requirement 1: SSOU-REQ-F-003 (design note)

**Business need (SSOU-C02-N-01):** The system shall replace the whole card master with every card in the card source file, each findable by its 16-character card number, and online card access shall be suspended during the reload and restored when it ends.

**As built today:** The system shall close the card files in the online region, delete and redefine the card master with a 16-character card number key and 150-byte records, copy every record of the card data flat file (AWS.M2.CARDDEMO.CARDDATA.PS) into it, and reopen the card files in the online region at the end.

#### Acceptance criteria

1. The system shall close the card files in the online region, delete and redefine the card master with a 16-character card number key and 150-byte records, copy every record of the card data flat file (AWS.M2.CARDDEMO.CARDDATA.PS) into it, and reopen the card files in the online region at the end. (rules SSOU-BR-003)
2. GIVEN Card data flat file (AWS.M2.CARDDEMO.CARDDATA.PS): 50 card records; Existing card master: 40 older records WHEN the Card Master Load job processes these inputs THEN The card master AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS is recreated and holds exactly the 50 records from the flat file; online files CARDDAT and CARDAIX are reopened (SSOU-C02-AC-01; SSOU-BR-003)

### Requirement 2: SSOU-REQ-F-004 (design note)

**Business need (SSOU-C02-N-02):** The system shall let users and processes find all the cards that belong to an 11-digit account number, with several cards allowed per account, and this lookup shall stay current as cards are added or changed.

**As built today:** When the card master has been reloaded from the card data flat file, the system shall define an alternate index over the card master keyed on the 11-digit account number, allowing many cards per account and kept up to date on change, define its access path, and build it from the card master records.

#### Acceptance criteria

1. When the card master has been reloaded from the card data flat file, the system shall define an alternate index over the card master keyed on the 11-digit account number, allowing many cards per account and kept up to date on change, define its access path, and build it from the card master records. (rules SSOU-BR-004)
2. GIVEN Card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS): 3 cards, two of them on account 00000000001 WHEN the Card Master Indexing job processes these inputs THEN The alternate index AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX is built and lists both cards under account 00000000001, reachable through path AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX.PATH (SSOU-C02-AC-02; SSOU-BR-004)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SSOU-BR-003 | Load card master from card data file | design note | THE Card Master Load job SHALL close the card files in the online region, delete and redefine the card master (16-character card number key, 150-byte records), copy every record of the card data flat file (AWS.M2.CARDDEMO.CARDDATA.PS) into it, and reopen the card files in the online region at the end. | medium | app/jcl/CARDFILE.jcl:22-27, app/jcl/CARDFILE.jcl:33-41, app/jcl/CARDFILE.jcl:47-64, app/jcl/CARDFILE.jcl:68-75 |
| SSOU-BR-004 | Build card alternate index | design note | WHEN the card master has been reloaded from the card data flat file, THE Card Master Indexing job SHALL define an alternate index over the card master keyed on the 11-digit account number (allowing many cards per account and kept up to date on change), define its access path, and build it from the card master records. | medium | app/jcl/CARDFILE.jcl:78-92, app/jcl/CARDFILE.jcl:94-103, app/jcl/CARDFILE.jcl:104-112 |

### Worked examples

- SSOU-BR-003: Card data flat file (AWS.M2.CARDDEMO.CARDDATA.PS) = 50 card records; Existing card master = 40 older records → The card master AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS is recreated and holds exactly the 50 records from the flat file; online files CARDDAT and CARDAIX are reopened
- SSOU-BR-004: Card master (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS) = 3 cards, two of them on account 00000000001 → The alternate index AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX is built and lists both cards under account 00000000001, reachable through path AWS.M2.CARDDEMO.CARDDATA.VSAM.AIX.PATH

## Decision tables

None.

## Design notes

- SSOU-BR-003: A maintenance job that puts card access in the online services into a maintenance state, or uses a swap-in table, then replaces the cards table with every 150-byte source record keyed on the 16-character card number, and restores access at the end, including when the load fails. One transaction, or a shadow table that is renamed into place, keeps readers from ever seeing a partial load.
- SSOU-BR-004: A non-unique secondary index on the account number column of the cards table, which the database maintains on every insert and update. It is created with the table, or rebuilt after the bulk load, so no separate index-build step is needed.

## Open questions

- SME-004: If the card master load fails or only partly completes, should the build of the card alternate index be skipped or the job stopped? (Batch operations) On SSOU-BR-004, SSOU-BR-003.
- SME-005: The card master file already exists before the card load runs. Should the load replace the card records already in it, merge with them, or reject duplicate card keys? (Data migration team) On SSOU-BR-004, SSOU-BR-003.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
