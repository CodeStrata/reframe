# Tasks: Apply batch maintenance and extract transaction reference data (TTRDM-C17)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 72 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C17-T1 [business-rules] Implement error handling and messages. Requirements: TTRDM-REQ-N-005. Rules: TTRDM-BR-164, TTRDM-BR-165.
  - Show every message word for word; formatting rules may be restyled to the design system.
- [ ] TTRDM-C17-T2 [api] Build the scheduled job. Requirements: TTRDM-REQ-F-131, TTRDM-REQ-F-132, TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135. Rules: TTRDM-BR-159, TTRDM-BR-160, TTRDM-BR-161, TTRDM-BR-162, TTRDM-BR-163. After: TTRDM-C17-T1.
  - TTRDM-BR-159: A weekly scheduled job reads a file of add, update and delete requests, applies them to the transaction type table without locking other readers out of the request file, and writes a per-request processing log the operations team can read.
  - TTRDM-BR-160: A full extract of the transaction type table, sorted by type code, written to a new output that replaces the previous one. It runs only if every earlier step of the job succeeded.
  - TTRDM-BR-161: A fixed-width output formatter for transaction types: a 2-character code, the description padded to 50 characters, and an 8-character '0' filler, 60 characters in all. This keeps the extract compatible with its existing consumers.
  - TTRDM-BR-162: A full extract of the transaction category table, sorted by type code then category code, written to a new output. It runs unless an earlier step ended worse than a warning (return code above 4).
  - TTRDM-BR-163: A fixed-width output formatter for transaction categories: a 2-character type code, a 4-character category code, the description padded to 50 characters, and a 4-character '0' filler, 60 characters in all.
- [ ] TTRDM-C17-T3 [test-generation] Write a test for every acceptance criterion, and run the golden dataset. Requirements: TTRDM-REQ-F-131, TTRDM-REQ-F-132, TTRDM-REQ-F-133, TTRDM-REQ-F-134, TTRDM-REQ-F-135, TTRDM-REQ-N-005. Criteria: TTRDM-C17-AC-01, TTRDM-C17-AC-02, TTRDM-C17-AC-03, TTRDM-C17-AC-04, TTRDM-C17-AC-05, TTRDM-C17-AC-06, TTRDM-C17-AC-07, TTRDM-C17-AC-08, TTRDM-C17-AC-09. Golden cases: TTRDM-C17-GD-01, TTRDM-C17-GD-02. After: TTRDM-C17-T1, TTRDM-C17-T2.
  - 9 acceptance criteria, each a test named by its ID.
  - Golden dataset golden/TTRDM-C17.json: 2 cases, 2 of them edge cases, compared with golden/compare.py. The expected outputs come from the rules until legacy outputs are captured.
