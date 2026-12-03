# Retain generations of transaction files and reports (UP-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Programs not in a business function · Unassigned-Programs · runs as scheduled job · risk low

## Introduction

Keeps a limited number of recent versions of the daily, system and combined transaction files, the transaction and category balance backups, and the transaction reports, and removes older versions automatically. It must never keep more versions than the limit, or delete any version other than the oldest. The two setup jobs disagree on the report limit (5 versus 10), so the owner must confirm which one applies.

**User story:** As a system administrator, I want transaction files, backups and reports kept as a limited number of generations, so that recent versions are available and older ones are removed automatically.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **UP-C11-N-01**: The system shall keep the 5 most recent versions each of the daily transaction file, the transaction backup, the transaction category balance backup, the system transaction file and the combined transaction file, and permanently remove the oldest version when a sixth is added. (restates UP-REQ-F-047, UP-REQ-F-048, UP-REQ-F-049, UP-REQ-F-050, UP-REQ-F-051)
- **UP-C11-N-02**: The system shall keep each transaction report as a separate version and permanently remove the oldest once the retention limit is passed. The limit is 5 reports under the CardDemo setup and 10 under the Transaction Report setup. (restates UP-REQ-F-052, UP-REQ-F-053)

## Requirements

### Requirement 1: UP-REQ-F-047 (business rule)

**Business need (UP-C11-N-01):** The system shall keep the 5 most recent versions each of the daily transaction file, the transaction backup, the transaction category balance backup, the system transaction file and the combined transaction file, and permanently remove the oldest version when a sixth is added.

**As built today:** The system shall define the daily transaction generation group (AWS.M2.CARDDEMO.TRANSACT.DALY) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation.

#### Acceptance criteria

1. The system shall define the daily transaction generation group (AWS.M2.CARDDEMO.TRANSACT.DALY) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation. (rules UP-BR-047)
2. GIVEN Existing AWS.M2.CARDDEMO.TRANSACT.DALY generations: 5; New generation cataloged: TRANSACT.DALY(+1) written by the TRANREPT job WHEN the CardDemo setup job processes these inputs THEN The oldest daily transaction generation is removed and its data deleted; 5 generations remain. (UP-C11-AC-01; UP-BR-047)
3. GIVEN Existing AWS.M2.CARDDEMO.TRANSACT.DALY generations: 3; New generation cataloged: TRANSACT.DALY(+1) WHEN the CardDemo setup job processes these inputs THEN No generation is removed; 4 generations are kept. (UP-C11-AC-02; UP-BR-047)

### Requirement 2: UP-REQ-F-048 (business rule)

**Business need (UP-C11-N-01):** The system shall keep the 5 most recent versions each of the daily transaction file, the transaction backup, the transaction category balance backup, the system transaction file and the combined transaction file, and permanently remove the oldest version when a sixth is added.

**As built today:** The system shall define the transaction category balance backup generation group (AWS.M2.CARDDEMO.TCATBALF.BKUP) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation.

#### Acceptance criteria

1. The system shall define the transaction category balance backup generation group (AWS.M2.CARDDEMO.TCATBALF.BKUP) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation. (rules UP-BR-048)
2. GIVEN Existing AWS.M2.CARDDEMO.TCATBALF.BKUP generations: 5; New generation cataloged: TCATBALF.BKUP(+1) written by the PRTCATBL job WHEN the CardDemo setup job processes these inputs THEN The oldest category balance backup is removed and its data deleted; 5 backups remain. (UP-C11-AC-03; UP-BR-048)

### Requirement 3: UP-REQ-F-049 (business rule)

**Business need (UP-C11-N-01):** The system shall keep the 5 most recent versions each of the daily transaction file, the transaction backup, the transaction category balance backup, the system transaction file and the combined transaction file, and permanently remove the oldest version when a sixth is added.

**As built today:** The system shall define the transaction backup generation group (AWS.M2.CARDDEMO.TRANSACT.BKUP) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation.

#### Acceptance criteria

1. The system shall define the transaction backup generation group (AWS.M2.CARDDEMO.TRANSACT.BKUP) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation. (rules UP-BR-049)
2. GIVEN Existing AWS.M2.CARDDEMO.TRANSACT.BKUP generations: 5; New generation cataloged: TRANSACT.BKUP(+1) written by the TRANBKP job WHEN the CardDemo setup job processes these inputs THEN The oldest transaction backup is removed and its data deleted; 5 backups remain. (UP-C11-AC-04; UP-BR-049)

### Requirement 4: UP-REQ-F-050 (business rule)

**Business need (UP-C11-N-01):** The system shall keep the 5 most recent versions each of the daily transaction file, the transaction backup, the transaction category balance backup, the system transaction file and the combined transaction file, and permanently remove the oldest version when a sixth is added.

**As built today:** The system shall define the system transaction generation group (AWS.M2.CARDDEMO.SYSTRAN) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation.

#### Acceptance criteria

1. The system shall define the system transaction generation group (AWS.M2.CARDDEMO.SYSTRAN) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation. (rules UP-BR-050)
2. GIVEN Existing AWS.M2.CARDDEMO.SYSTRAN generations: 5; New generation cataloged: SYSTRAN(+1) written by the INTCALC job WHEN the CardDemo setup job processes these inputs THEN The oldest system transaction generation is removed and its data deleted; 5 generations remain. (UP-C11-AC-05; UP-BR-050)

### Requirement 5: UP-REQ-F-051 (business rule)

**Business need (UP-C11-N-01):** The system shall keep the 5 most recent versions each of the daily transaction file, the transaction backup, the transaction category balance backup, the system transaction file and the combined transaction file, and permanently remove the oldest version when a sixth is added.

**As built today:** The system shall define the combined transaction generation group (AWS.M2.CARDDEMO.TRANSACT.COMBINED) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation.

#### Acceptance criteria

1. The system shall define the combined transaction generation group (AWS.M2.CARDDEMO.TRANSACT.COMBINED) to keep at most 5 generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest generation. (rules UP-BR-051)
2. GIVEN Existing AWS.M2.CARDDEMO.TRANSACT.COMBINED generations: 5; New generation cataloged: TRANSACT.COMBINED(+1) written by the COMBTRAN job WHEN the CardDemo setup job processes these inputs THEN The oldest combined transaction generation is removed and its data deleted; 5 generations remain. (UP-C11-AC-06; UP-BR-051)

### Requirement 6: UP-REQ-F-052 (business rule)

**Business need (UP-C11-N-02):** The system shall keep each transaction report as a separate version and permanently remove the oldest once the retention limit is passed. The limit is 5 reports under the CardDemo setup and 10 under the Transaction Report setup.

**As built today:** Where the CardDemo setup job defines it, the system shall define the transaction report generation group (AWS.M2.CARDDEMO.TRANREPT) to keep at most 5 report generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest report.

#### Acceptance criteria

1. Where the CardDemo setup job defines it, the system shall define the transaction report generation group (AWS.M2.CARDDEMO.TRANREPT) to keep at most 5 report generations and, when a new generation would exceed 5, uncatalog and physically delete (SCRATCH) the oldest report. (rules UP-BR-052)
2. GIVEN Existing AWS.M2.CARDDEMO.TRANREPT generations: 5; New generation cataloged: TRANREPT(+1) written by the TRANREPT job WHEN the CardDemo setup job processes these inputs THEN The oldest transaction report is removed and its data deleted; 5 reports remain. (UP-C11-AC-07; UP-BR-052)

### Requirement 7: UP-REQ-F-053 (design note)

**Business need (UP-C11-N-02):** The system shall keep each transaction report as a separate version and permanently remove the oldest once the retention limit is passed. The limit is 5 reports under the CardDemo setup and 10 under the Transaction Report setup.

**As built today:** Where the Transaction Report setup job defines it, the system shall define the transaction report generation group (AWS.M2.CARDDEMO.TRANREPT) so that successive transaction reports are kept as generations, retaining at most the 10 most recent.

#### Acceptance criteria

1. Where the Transaction Report setup job defines it, the system shall define the transaction report generation group (AWS.M2.CARDDEMO.TRANREPT) so that successive transaction reports are kept as generations, retaining at most the 10 most recent. (rules UP-BR-053)
2. GIVEN Existing report generations: 10; Action: a new transaction report is written WHEN the Transaction Report setup job processes these inputs THEN The new report becomes the newest generation and the oldest of the 10 drops out of the group. (UP-C11-AC-08; UP-BR-053)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-047 | Retain five system transaction generations | business rule | THE CardDemo setup job SHALL define the daily transaction generation group (AWS.M2.CARDDEMO.TRANSACT.DALY) to keep at most 5 generations, and WHEN a new generation would exceed 5, THE system SHALL uncatalog and physically delete (SCRATCH) the oldest generation. | medium | app/jcl/DEFGDGB.jcl:30-35, app/jcl/TRANREPT.jcl:55 |
| UP-BR-048 | Retain five system transaction generations | business rule | THE CardDemo setup job SHALL define the transaction category balance backup generation group (AWS.M2.CARDDEMO.TCATBALF.BKUP) to keep at most 5 generations, and WHEN a new generation would exceed 5, THE system SHALL uncatalog and physically delete (SCRATCH) the oldest generation. | medium | app/jcl/DEFGDGB.jcl:42-47, app/jcl/PRTCATBL.jcl:39 |
| UP-BR-049 | Retain five system transaction generations | business rule | THE CardDemo setup job SHALL define the transaction backup generation group (AWS.M2.CARDDEMO.TRANSACT.BKUP) to keep at most 5 generations, and WHEN a new generation would exceed 5, THE system SHALL uncatalog and physically delete (SCRATCH) the oldest generation. | medium | app/jcl/DEFGDGB.jcl:24-29, app/jcl/TRANBKP.jcl:33 |
| UP-BR-050 | Retain five system transaction generations | business rule | THE CardDemo setup job SHALL define the system transaction generation group (AWS.M2.CARDDEMO.SYSTRAN) to keep at most 5 generations, and WHEN a new generation would exceed 5, THE system SHALL uncatalog and physically delete (SCRATCH) the oldest generation. | medium | app/jcl/DEFGDGB.jcl:48-53, app/jcl/INTCALC.jcl:41 |
| UP-BR-051 | Retain five system transaction generations | business rule | THE CardDemo setup job SHALL define the combined transaction generation group (AWS.M2.CARDDEMO.TRANSACT.COMBINED) to keep at most 5 generations, and WHEN a new generation would exceed 5, THE system SHALL uncatalog and physically delete (SCRATCH) the oldest generation. | medium | app/jcl/DEFGDGB.jcl:54-59, app/jcl/COMBTRAN.jcl:37 |
| UP-BR-052 | Retain five system transaction generations | business rule | THE CardDemo setup job SHALL define the transaction report generation group (AWS.M2.CARDDEMO.TRANREPT) to keep at most 5 report generations, and WHEN a new generation would exceed 5, THE system SHALL uncatalog and physically delete (SCRATCH) the oldest report. | medium | app/jcl/DEFGDGB.jcl:36-41, app/jcl/TRANREPT.jcl:80 |
| UP-BR-053 | Retain ten generations of transaction reports | design note | THE Transaction Report setup job SHALL define the transaction report generation group (AWS.M2.CARDDEMO.TRANREPT) so that successive transaction reports are kept as generations, retaining at most the 10 most recent. | medium | app/jcl/REPTFILE.jcl:22-29 |

### Worked examples

- UP-BR-047: Existing AWS.M2.CARDDEMO.TRANSACT.DALY generations = 5; New generation cataloged = TRANSACT.DALY(+1) written by the TRANREPT job → The oldest daily transaction generation is removed and its data deleted; 5 generations remain.
- UP-BR-047: Existing AWS.M2.CARDDEMO.TRANSACT.DALY generations = 3; New generation cataloged = TRANSACT.DALY(+1) → No generation is removed; 4 generations are kept.
- UP-BR-048: Existing AWS.M2.CARDDEMO.TCATBALF.BKUP generations = 5; New generation cataloged = TCATBALF.BKUP(+1) written by the PRTCATBL job → The oldest category balance backup is removed and its data deleted; 5 backups remain.
- UP-BR-049: Existing AWS.M2.CARDDEMO.TRANSACT.BKUP generations = 5; New generation cataloged = TRANSACT.BKUP(+1) written by the TRANBKP job → The oldest transaction backup is removed and its data deleted; 5 backups remain.
- UP-BR-050: Existing AWS.M2.CARDDEMO.SYSTRAN generations = 5; New generation cataloged = SYSTRAN(+1) written by the INTCALC job → The oldest system transaction generation is removed and its data deleted; 5 generations remain.
- UP-BR-051: Existing AWS.M2.CARDDEMO.TRANSACT.COMBINED generations = 5; New generation cataloged = TRANSACT.COMBINED(+1) written by the COMBTRAN job → The oldest combined transaction generation is removed and its data deleted; 5 generations remain.
- UP-BR-052: Existing AWS.M2.CARDDEMO.TRANREPT generations = 5; New generation cataloged = TRANREPT(+1) written by the TRANREPT job → The oldest transaction report is removed and its data deleted; 5 reports remain.
- UP-BR-053: Existing report generations = 10; Action = a new transaction report is written → The new report becomes the newest generation and the oldest of the 10 drops out of the group.

## Decision tables

None.

## Design notes

- UP-BR-053: Store transaction reports as versioned objects (for example, dated files in object storage) under a retention policy that keeps the 10 most recent and removes older ones automatically. This conflicts with the 5-report limit of the CardDemo setup, so the retention count must be confirmed with the owner.

## Open questions

- SME-275: Two rules give conflicting retention limits for the transaction report file: 10 versions, or 5 versions with erasure. Which limit applies, and should reports that roll off be erased? (Operations team) On UP-BR-053, UP-BR-052.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (8 in all).
