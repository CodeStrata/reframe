# Publish statements as PDF (ASG-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Account Statement Generation · Account Statement Generation · runs as scheduled job · risk low

## Introduction

After each statement run, the plain-text statements are converted into a PDF document so the statement operations team can view and distribute them. The PDF must always match the plain-text statements of the run it was produced from. Conversion must run every time statement creation finishes.

**User story:** As a statement operations team, I want the plain-text account statements converted to a PDF document after statements are created, so that statements can be viewed and distributed as PDF.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASG-C07-N-01**: The system shall publish the plain-text account statements as a PDF document that can be viewed and distributed. (restates ASG-REQ-F-038)
- **ASG-C07-N-02**: The system shall produce the PDF every time the statement creation run has finished. (restates ASG-REQ-F-039)

## Requirements

### Requirement 1: ASG-REQ-F-038 (design note)

**Business need (ASG-C07-N-01):** The system shall publish the plain-text account statements as a PDF document that can be viewed and distributed.

**As built today:** The system shall convert the account statement text file (AWS.M2.CARDDEMO.STATEMNT.PS), read under shared access, into a PDF data set named 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF' using the text-to-PDF utility (TXT2PDF) with the browse option set to 'Y'.

#### Acceptance criteria

1. The system shall convert the account statement text file (AWS.M2.CARDDEMO.STATEMNT.PS), read under shared access, into a PDF data set named 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF' using the text-to-PDF utility (TXT2PDF) with the browse option set to 'Y'. (rules ASG-BR-039)
2. GIVEN statement file: text statements for accounts 00000000001 and 00000000002 WHEN the Account Statement PDF Publication processes these inputs THEN The PDF 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF' is produced from the statement text. (ASG-C07-AC-01; ASG-BR-039)

### Requirement 2: ASG-REQ-F-039 (design note)

**Business need (ASG-C07-N-02):** The system shall produce the PDF every time the statement creation run has finished.

**As built today:** When the scheduler starts the PDF publication job after the statement creation job (CREASTMT), the system shall run the conversion every time, since no earlier step's return code can bypass it.

#### Acceptance criteria

1. When the scheduler starts the PDF publication job after the statement creation job (CREASTMT), the system shall run the conversion every time, since no earlier step's return code can bypass it. (rules ASG-BR-040)
2. GIVEN job TXT2PDF1: submitted WHEN the Account Statement PDF Publication processes these inputs THEN The TXT2PDF step runs; the COND test has no earlier step in this job to check. (ASG-C07-AC-02; ASG-BR-040)
3. GIVEN CREASTMT: completed and triggered TXT2PDF1 WHEN the Account Statement PDF Publication processes these inputs THEN TXT2PDF1 runs and converts the statement file. (ASG-C07-AC-03; ASG-BR-040)

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASG-BR-039 | Convert account statements to a PDF document | design note | THE Account Statement PDF Publication SHALL convert the account statement text file (AWS.M2.CARDDEMO.STATEMNT.PS), read under shared access, into a PDF data set named 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF' using the text-to-PDF utility (TXT2PDF) with the browse option set to 'Y'. | medium | app/jcl/TXT2PDF1.JCL:20-40, app/scheduler/CardDemo.ca7:470-503 |
| ASG-BR-040 | Convert account statements to a PDF document | design note | THE Account Statement PDF Publication SHALL run the conversion each time the job runs, because the job's only step has no earlier step whose return code could bypass it (COND=(0,NE)); it is started by the scheduler after the statement creation job (CREASTMT). | medium | app/jcl/TXT2PDF1.JCL:20-40, app/scheduler/CardDemo.ca7:470-503 |

### Worked examples

- ASG-BR-039: statement file = text statements for accounts 00000000001 and 00000000002 → The PDF 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF' is produced from the statement text.
- ASG-BR-040: job TXT2PDF1 = submitted → The TXT2PDF step runs; the COND test has no earlier step in this job to check.
- ASG-BR-040: CREASTMT = completed and triggered TXT2PDF1 → TXT2PDF1 runs and converts the statement file.

## Decision tables

None.

## Design notes

- ASG-BR-039: Convert the plain-text statement document into a PDF, for example with a text-to-PDF library, and store it next to the text output so it can be viewed. Read the text document without locking out other readers.
- ASG-BR-040: Run PDF publication as a scheduled job that depends on the statement creation job, triggered each time that job has finished. Nothing inside the job itself may skip the conversion.

## Open questions

- SME-292: The statement PDF conversion sets its browse option to Y. What must the new PDF output provide to meet that setting? (Statement operations team) On ASG-BR-040.
- SME-293: Which earlier statement-producing steps must finish with return code 0 before the PDF conversion may run? (Batch operations team) On ASG-BR-040.
- DEF-125: Is this intended? The step's COND=(0,NE) is meant to skip the conversion after an earlier failure. It sits on the only step of the job, so it checks nothing and the PDF is produced even if statement creation failed. Only the scheduler trigger links this job to CREASTMT. (Subject-matter expert) On ASG-BR-040.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (3 in all).
