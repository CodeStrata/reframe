# Design: Retain generations of transaction files and reports (UP-C11)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Keeps a limited number of recent versions of the daily, system and combined transaction files, the transaction and category balance backups, and the transaction reports, and removes older versions automatically. It must never keep more versions than the limit, or delete any version other than the oldest. The two setup jobs disagree on the report limit (5 versus 10), so the owner must confirm which one applies.

Runs as scheduled job.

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