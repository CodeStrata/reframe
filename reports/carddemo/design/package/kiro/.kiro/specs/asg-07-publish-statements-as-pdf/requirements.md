# Requirements: Publish statements as PDF (ASG-C07)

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
