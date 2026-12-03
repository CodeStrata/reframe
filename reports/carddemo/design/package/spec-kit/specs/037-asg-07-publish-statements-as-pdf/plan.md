# Implementation plan: Publish statements as PDF (ASG-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

None found in the source.

## Design notes

- ASG-BR-039: Convert the plain-text statement document into a PDF, for example with a text-to-PDF library, and store it next to the text output so it can be viewed. Read the text document without locking out other readers.
- ASG-BR-040: Run PDF publication as a scheduled job that depends on the statement creation job, triggered each time that job has finished. Nothing inside the job itself may skip the conversion.

## Decision tables

None.
