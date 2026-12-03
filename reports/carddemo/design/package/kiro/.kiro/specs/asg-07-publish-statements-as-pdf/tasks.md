# Implementation plan: Publish statements as PDF (ASG-C07)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 3 of 144, read-only. Read-only, so first: it touches reporting only; low risk.

- [ ] 1. ASG-C07-T1 [api] Build the scheduled job
  - ASG-BR-039: Convert the plain-text statement document into a PDF, for example with a text-to-PDF library, and store it next to the text output so it can be viewed. Read the text document without locking out other readers.
  - ASG-BR-040: Run PDF publication as a scheduled job that depends on the statement creation job, triggered each time that job has finished. Nothing inside the job itself may skip the conversion.
  - _Requirements: ASG-REQ-F-038, ASG-REQ-F-039_
  - _Rules: ASG-BR-039, ASG-BR-040_
- [ ] 2. ASG-C07-T2 [test-generation] Write a test for every acceptance criterion
  - 3 acceptance criteria, each a test named by its ID.
  - _Requirements: ASG-REQ-F-038, ASG-REQ-F-039_
  - _Criteria: ASG-C07-AC-01, ASG-C07-AC-02, ASG-C07-AC-03_
  - _After: ASG-C07-T1_
