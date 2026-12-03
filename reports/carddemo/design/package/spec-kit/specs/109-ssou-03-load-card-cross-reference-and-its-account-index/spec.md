# Feature specification: Load card cross-reference and its account index

**Feature:** SSOU-C03 · System Setup and Operational Utilities · System Configuration Migration

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (SSOU-C03)

As a system operator, I want to load the card cross-reference into a keyed store and index it by account ID, so that cards and accounts can be linked in both directions.

Loads the card-to-account cross-reference from its source file, so that the account of any card can be found by card number and all the cards of an account can be found by account ID. It serves the system operator who sets up or refreshes an environment. It must never leave a card unlinked or linked to the wrong account, and the account lookup must always match the loaded links.

**Acceptance scenarios:**

1. **Given** cross-reference flat file: 50 card-to-account records; keyed store before the job: older records, **when** the Card Cross-Reference Load job processes these inputs, **then** After the job the keyed store holds exactly the 50 records, retrievable by card number. (SSOU-C03-AC-01)
2. **Given** cross-reference records: two cards linked to account 00000000001, **when** the Card Cross-Reference Load job processes these inputs, **then** Looking up account 00000000001 through the alternate index path returns both cards. (SSOU-C03-AC-02)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **SSOU-C03-N-01**: The system shall replace the whole card cross-reference with every link in the cross-reference source file, each findable by its 16-character card number, and no link from before the load. (restates SSOU-REQ-F-005)
- **SSOU-C03-N-02**: The system shall let users and processes find every card linked to an 11-character account ID, with several cards allowed per account, and this lookup shall stay current as links change. (restates SSOU-REQ-F-006)

## Requirements

### Functional requirements

- **SSOU-REQ-F-005** (design note): The system shall replace the whole card cross-reference with every link in the cross-reference source file, each findable by its 16-character card number, and no link from before the load. *As built today:* The system shall delete and redefine the keyed cross-reference store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS) empty and then copy every record of the card cross-reference flat file (AWS.M2.CARDDEMO.CARDXREF.PS) into it, keyed on the 16-character card number in each 50-character record. Rules: SSOU-BR-005.
- **SSOU-REQ-F-006** (design note): The system shall let users and processes find every card linked to an 11-character account ID, with several cards allowed per account, and this lookup shall stay current as links change. *As built today:* When the card cross-reference store is loaded, the system shall build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) on the 11-character account ID at position 26, allowing several cards per account, reachable through the path AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH and kept up to date on later changes. Rules: SSOU-BR-006.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| SSOU-BR-005 | Load card cross-reference into keyed store | design note | THE Card Cross-Reference Load job SHALL copy every record of the card cross-reference flat file (AWS.M2.CARDDEMO.CARDXREF.PS) into the keyed cross-reference store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), which the same job has just deleted and redefined empty, keyed on the 16-character card number in each 50-character record. | medium | app/jcl/XREFFILE.jcl:22-30, app/jcl/XREFFILE.jcl:36-52, app/jcl/XREFFILE.jcl:57-64 |
| SSOU-BR-006 | Build alternate index over cross-reference store | design note | AFTER the card cross-reference store is loaded, THE Card Cross-Reference Load job SHALL build the alternate index (AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX) on the 11-character account ID at position 26, allowing several cards per account, reachable through the path AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH and kept up to date on later changes. | medium | app/jcl/XREFFILE.jcl:66-82, app/jcl/XREFFILE.jcl:87-92, app/jcl/XREFFILE.jcl:97-102 |

### Key entities

None found in the source.

### Needs clarification

- SME-294: When loading the card cross-reference, should the load replace or add to the existing store, and what should happen to records whose keys already exist? (Data migration team) On SSOU-BR-006, SSOU-BR-005.
- SME-295: If the card cross-reference load fails or is interrupted, should the alternate index still be built, and can the job be safely rerun? What restart and recovery behavior is required? (Batch operations team) On SSOU-BR-006, SSOU-BR-005.

### Decision table gaps

None.
