# Feature specification: Publish statements as PDF

**Feature:** ASG-C07 · Account Statement Generation · Account Statement Generation

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## User scenarios and testing

### User story (ASG-C07)

As a statement operations team, I want the plain-text account statements converted to a PDF document after statements are created, so that statements can be viewed and distributed as PDF.

After each statement run, the plain-text statements are converted into a PDF document so the statement operations team can view and distribute them. The PDF must always match the plain-text statements of the run it was produced from. Conversion must run every time statement creation finishes.

**Acceptance scenarios:**

1. **Given** statement file: text statements for accounts 00000000001 and 00000000002, **when** the Account Statement PDF Publication processes these inputs, **then** The PDF 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF' is produced from the statement text. (ASG-C07-AC-01)
2. **Given** job TXT2PDF1: submitted, **when** the Account Statement PDF Publication processes these inputs, **then** The TXT2PDF step runs; the COND test has no earlier step in this job to check. (ASG-C07-AC-02)
3. **Given** CREASTMT: completed and triggered TXT2PDF1, **when** the Account Statement PDF Publication processes these inputs, **then** TXT2PDF1 runs and converts the statement file. (ASG-C07-AC-03)

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **ASG-C07-N-01**: The system shall publish the plain-text account statements as a PDF document that can be viewed and distributed. (restates ASG-REQ-F-038)
- **ASG-C07-N-02**: The system shall produce the PDF every time the statement creation run has finished. (restates ASG-REQ-F-039)

## Requirements

### Functional requirements

- **ASG-REQ-F-038** (design note): The system shall publish the plain-text account statements as a PDF document that can be viewed and distributed. *As built today:* The system shall convert the account statement text file (AWS.M2.CARDDEMO.STATEMNT.PS), read under shared access, into a PDF data set named 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF' using the text-to-PDF utility (TXT2PDF) with the browse option set to 'Y'. Rules: ASG-BR-039.
- **ASG-REQ-F-039** (design note): The system shall produce the PDF every time the statement creation run has finished. *As built today:* When the scheduler starts the PDF publication job after the statement creation job (CREASTMT), the system shall run the conversion every time, since no earlier step's return code can bypass it. Rules: ASG-BR-040.

### Business rules

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ASG-BR-039 | Convert account statements to a PDF document | design note | THE Account Statement PDF Publication SHALL convert the account statement text file (AWS.M2.CARDDEMO.STATEMNT.PS), read under shared access, into a PDF data set named 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF' using the text-to-PDF utility (TXT2PDF) with the browse option set to 'Y'. | medium | app/jcl/TXT2PDF1.JCL:20-40, app/scheduler/CardDemo.ca7:470-503 |
| ASG-BR-040 | Convert account statements to a PDF document | design note | THE Account Statement PDF Publication SHALL run the conversion each time the job runs, because the job's only step has no earlier step whose return code could bypass it (COND=(0,NE)); it is started by the scheduler after the statement creation job (CREASTMT). | medium | app/jcl/TXT2PDF1.JCL:20-40, app/scheduler/CardDemo.ca7:470-503 |

### Key entities

None found in the source.

### Needs clarification

- SME-292: The statement PDF conversion sets its browse option to Y. What must the new PDF output provide to meet that setting? (Statement operations team) On ASG-BR-040.
- SME-293: Which earlier statement-producing steps must finish with return code 0 before the PDF conversion may run? (Batch operations team) On ASG-BR-040.
- DEF-125: Is this intended? The step's COND=(0,NE) is meant to skip the conversion after an earlier failure. It sits on the only step of the job, so it checks nothing and the PDF is produced even if statement creation failed. Only the scheduler trigger links this job to CREASTMT. (Subject-matter expert) On ASG-BR-040.

### Decision table gaps

None.
