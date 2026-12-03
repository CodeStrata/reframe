# Tasks: Load and back up transaction reference files (TTRDM-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 73 of 144, updates. It changes data, so after the read-only capabilities: it touches record updates; medium risk.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] TTRDM-C18-T1 [api] Build the scheduled job. Requirements: TTRDM-REQ-F-136, TTRDM-REQ-F-137, TTRDM-REQ-F-138, TTRDM-REQ-F-139, TTRDM-REQ-F-140, TTRDM-REQ-F-141. Rules: TTRDM-BR-166, TTRDM-BR-167, TTRDM-BR-168, TTRDM-BR-169, TTRDM-BR-170, TTRDM-BR-171.
  - TTRDM-BR-166: Before the load, clear the transaction type lookup completely, keyed by the 2-character type code, so that it ends up holding only the incoming records. A truncate-and-reload, or loading a new table and swapping it in, does this.
  - TTRDM-BR-167: A bulk load of every transaction type record from the reference extract into the lookup store, run in one transaction or under an exclusive lock, so that readers never see a half-loaded table. The source stays readable by others.
  - TTRDM-BR-168: A bulk load of every transaction category record from the reference extract into the keyed category lookup, under the same exclusive, all-or-nothing load as the transaction types.
  - TTRDM-BR-169: A versioned backup of the transaction type reference data, kept as a new dated version in a retained backup series. Take it only when the backup location was set up successfully, and skip it otherwise.
  - TTRDM-BR-170: A versioned backup of the transaction category reference data as a new version in its retained backup series. Take it only if every earlier set-up step succeeded.
  - TTRDM-BR-171: A versioned backup of the disclosure group reference data as a new version in its retained backup series. Take it only if every earlier set-up step succeeded.
- [ ] TTRDM-C18-T2 [test-generation] Write a test for every acceptance criterion. Requirements: TTRDM-REQ-F-136, TTRDM-REQ-F-137, TTRDM-REQ-F-138, TTRDM-REQ-F-139, TTRDM-REQ-F-140, TTRDM-REQ-F-141. Criteria: TTRDM-C18-AC-01, TTRDM-C18-AC-02, TTRDM-C18-AC-03, TTRDM-C18-AC-04, TTRDM-C18-AC-05, TTRDM-C18-AC-06, TTRDM-C18-AC-07, TTRDM-C18-AC-08, TTRDM-C18-AC-09, TTRDM-C18-AC-10. After: TTRDM-C18-T1.
  - 10 acceptance criteria, each a test named by its ID.
