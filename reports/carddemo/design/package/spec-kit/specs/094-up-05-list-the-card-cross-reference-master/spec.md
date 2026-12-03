# Feature specification: List the card cross-reference master

**Feature:** UP-C05 · Unassigned-Programs · Programs not in a business function

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (UP-C05)

As an operations user, I want every card cross-reference record listed in the job output, so that I can review which cards link to which accounts and customers.

Lists every card cross-reference record so operations staff can review which card belongs to which account and customer. The listing is read-only. Every link must appear. Note that the legacy listing shows each record twice.

**Acceptance scenarios:**

1. **Given** Job: READXREF; Input file: AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS, **when** the Card Cross-Reference Listing job processes these inputs, **then** The program CBACT03C reads the cross-reference file in shared mode (other jobs may read it at the same time) and its messages such as 'START OF EXECUTION OF PROGRAM CBACT03C' appear in the job's print output. (UP-C05-AC-01)
2. **Given** Cross-reference file records: 0, **when** the Card Cross-Reference Listing processes these inputs, **then** No records are shown; 'START OF EXECUTION OF PROGRAM CBACT03C' and 'END OF EXECUTION OF PROGRAM CBACT03C' appear (UP-C05-AC-02)
3. **Given** Cross-reference file records: 2 records (card 4111111111111111, card 4222222222222222), **when** the Card Cross-Reference Listing processes these inputs, **then** 4 lines are shown: card 4111111111111111 twice, then card 4222222222222222 twice (UP-C05-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C05-N-01**: The system shall give operations users a listing of every card cross-reference record, showing which card is linked to which account and customer, without changing the cross-reference, and end with a completion message once the last record is listed. (restates UP-REQ-F-017, UP-REQ-F-018, UP-REQ-F-019)

## Requirements

### Functional requirements

- **UP-REQ-F-017** (design note): The system shall give operations users a listing of every card cross-reference record, showing which card is linked to which account and customer, without changing the cross-reference, and end with a completion message once the last record is listed. *As built today:* The system shall run the cross-reference read program (CBACT03C) with shared read access to the card cross-reference master file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), sending its messages and printed output to the job's print output. Rules: UP-BR-016.
- **UP-REQ-F-018** (formatting): The system shall give operations users a listing of every card cross-reference record, showing which card is linked to which account and customer, without changing the cross-reference, and end with a completion message once the last record is listed. *As built today:* The system shall read every card cross-reference record in turn until the end of the file, show each record in the job output, then close the file and show 'END OF EXECUTION OF PROGRAM CBACT03C'. Rules: UP-BR-017.
- **UP-REQ-F-019** (formatting): The system shall give operations users a listing of every card cross-reference record, showing which card is linked to which account and customer, without changing the cross-reference, and end with a completion message once the last record is listed. *As built today:* When a cross-reference record is read successfully, the system shall show that record twice in a row (once when it is read and once more by the listing loop). Rules: UP-BR-018.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-016 | Read the card cross-reference master | design note | THE Card Cross-Reference Listing job SHALL run the cross-reference read program (CBACT03C) with shared read access to the card cross-reference master file (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), sending its messages and printed output to the job's print output. | medium | app/jcl/READXREF.jcl:22-28, app/cbl/CBACT03C.cbl:70-87 |
| UP-BR-017 | List all card cross-reference records | formatting | THE Card Cross-Reference Listing SHALL read every card cross-reference record in turn until the end of the file and show each record in the job output, then close the file and show 'END OF EXECUTION OF PROGRAM CBACT03C'. | high | app/cbl/CBACT03C.cbl:74-81, app/cbl/CBACT03C.cbl:92-96 |
| UP-BR-018 | List all card cross-reference records | formatting | WHEN a cross-reference record is read successfully, THE Card Cross-Reference Listing SHALL show that record twice in a row (once when it is read and once more by the listing loop). | high | app/cbl/CBACT03C.cbl:74-81, app/cbl/CBACT03C.cbl:92-96 |

### Key entities

- CVACT03Y (file record)

### Needs clarification

- SME-009: Today the card cross-reference listing and the customer listing print every record twice. Does any reconciliation or reporting process depend on that, or should the new system print each record once, as the card listing already does? (Application owner / reporting owner) On UP-BR-018.
- DEF-102: Is this intended? Each cross-reference record is printed twice because the display inside the read paragraph was left active; in the twin card listing program the same display is commented out so each card prints once. (Subject-matter expert) On UP-BR-018.

### Decision table gaps

None.
