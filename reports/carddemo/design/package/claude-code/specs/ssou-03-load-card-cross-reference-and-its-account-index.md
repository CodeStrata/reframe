# Load card cross-reference and its account index (SSOU-C03)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

System Configuration Migration · System Setup and Operational Utilities · runs as scheduled job · risk medium

## Introduction

Loads the card-to-account cross-reference from its source file, so that the account of any card can be found by card number and all the cards of an account can be found by account ID. It serves the system operator who sets up or refreshes an environment. It must never leave a card unlinked or linked to the wrong account, and the account lookup must always match the loaded links.

**User story:** As a system operator, I want to load the card cross-reference into a keyed store and index it by account ID, so that cards and accounts can be linked in both directions.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SSOU-C03-N-01**: The system shall replace the whole card cross-reference with every link in the cross-reference source file, each findable by its 16-character card number, and no link from before the load. (restates SSOU-REQ-F-005)
- **SSOU-C03-N-02**: The system shall let users and processes find every card linked to an 11-character account ID, with several cards allowed per account, and this lookup shall stay current as links change. (restates SSOU-REQ-F-006)

## Requirements

### Requirement 1: SSOU-REQ-F-005 (design note)

**Business need (SSOU-C03-N-01):** The system shall replace the whole card cross-reference with every link in the cross-reference source file, each findable by its 16-character card number, and no link from before the load.

**As built today:** The system shall delete and redefine the keyed cross-reference store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS) empty and then copy every record of the card cross-reference flat file (AWS.M2.CARDDEMO.CARDXREF.PS) into it, keyed on the 16-character card number in each 50-character record.

#### Acceptance criteria

1. The system shall delete and redefine the keyed cross-reference store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS) empty and then copy every record of the card cross-reference flat file (AWS.M2.CARDDEMO.CARDXREF.PS) into it, keyed on the 16-character card number in each 50-character record. (rules SSOU-BR-005)
2. GIVEN cross-reference flat file: 50 card-to-account records; keyed store before the job: older records WHEN the Card Cross-Reference Load job processes these inputs THEN After the job the keyed store holds exactly the 50 records, retrievable by card number. (SSOU-C03-AC-01; SSOU-BR-005)

### Requirement 2: SSOU-REQ-F-006 (design note)

**Business need (SSOU-C03-N-02):** The system shall let users and processes find every card linked to an 11-character account ID, with several cards allowed per account, and this lookup shall stay current as links change.

**As built today:** When the card cross-reference store is loaded, the system shall build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) on the 11-character account ID at position 26, allowing several cards per account, reachable through the path AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH and kept up to date on later changes.

#### Acceptance criteria

1. When the card cross-reference store is loaded, the system shall build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) on the 11-character account ID at position 26, allowing several cards per account, reachable through the path AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH and kept up to date on later changes. (rules SSOU-BR-006)
2. GIVEN cross-reference records: two cards linked to account 00000000001 WHEN the Card Cross-Reference Load job processes these inputs THEN Looking up account 00000000001 through the alternate index path returns both cards. (SSOU-C03-AC-02; SSOU-BR-006)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SSOU-BR-005 | Load card cross-reference into keyed store | design note | THE Card Cross-Reference Load job SHALL copy every record of the card cross-reference flat file (AWS.M2.CARDDEMO.CARDXREF.PS) into the keyed cross-reference store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), which the same job has just deleted and redefined empty, keyed on the 16-character card number in each 50-character record. | medium | app/jcl/XREFFILE.jcl:22-30, app/jcl/XREFFILE.jcl:36-52, app/jcl/XREFFILE.jcl:57-64 |
| SSOU-BR-006 | Build alternate index over cross-reference store | design note | AFTER the card cross-reference store is loaded, THE Card Cross-Reference Load job SHALL build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) on the 11-character account ID at position 26, allowing several cards per account, reachable through the path AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH and kept up to date on later changes. | medium | app/jcl/XREFFILE.jcl:66-82, app/jcl/XREFFILE.jcl:87-92, app/jcl/XREFFILE.jcl:97-102 |

### Worked examples

- SSOU-BR-005: cross-reference flat file = 50 card-to-account records; keyed store before the job = older records → After the job the keyed store holds exactly the 50 records, retrievable by card number.
- SSOU-BR-006: cross-reference records = two cards linked to account 00000000001 → Looking up account 00000000001 through the alternate index path returns both cards.

## Decision tables

None.

## Design notes

- SSOU-BR-005: A bulk-load job that empties the card cross-reference table and inserts every 50-character source record, with the 16-character card number as the primary key and the account ID and customer ID as columns. It runs as one unit of work and reports how many records it read and loaded.
- SSOU-BR-006: A non-unique secondary index on the account ID column of the cross-reference table, which the database maintains automatically, so that finding cards by account is a plain indexed query. The fixed source position of the account ID (position 26) matters only to the parser that reads the source file.

## Open questions

- SME-294: When loading the card cross-reference, should the load replace or add to the existing store, and what should happen to records whose keys already exist? (Data migration team) On SSOU-BR-006, SSOU-BR-005.
- SME-295: If the card cross-reference load fails or is interrupted, should the alternate index still be built, and can the job be safely rerun? What restart and recovery behavior is required? (Batch operations team) On SSOU-BR-006, SSOU-BR-005.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (2 in all).
