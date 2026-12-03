# Design: Publish statements as PDF (ASG-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

After each statement run, the plain-text statements are converted into a PDF document so the statement operations team can view and distribute them. The PDF must always match the plain-text statements of the run it was produced from. Conversion must run every time statement creation finishes.

Runs as scheduled job.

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