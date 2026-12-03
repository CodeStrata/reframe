# Design: Load and back up transaction reference files (TTRDM-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

A scheduled job for the operations team that refreshes the lookup store of transaction types and categories read by online and batch processing. It also keeps dated backup versions of the transaction type, category and disclosure group reference data. After a refresh the lookup store must hold exactly the current reference data, and earlier versions must stay recoverable.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| TTRDM-BR-166 | Load transaction types into keyed master | design note | WHEN the transaction type reference is refreshed, THE Transaction Type Reference Load SHALL first delete any existing transaction type master and redefine it empty, keyed on the 2-character transaction type code with 60-character records, so the master holds only the records of the current flat file. | medium | app/jcl/TRANTYPE.jcl:19-28, app/jcl/TRANTYPE.jcl:30-50, app/jcl/TRANTYPE.jcl:51-62 |
| TTRDM-BR-167 | Load transaction types into keyed master | design note | THE Transaction Type Reference Load SHALL copy every record of the transaction type flat file (AWS.M2.CARDDEMO.TRANTYPE.PS), read under shared access, into the transaction type master (AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS), which it holds exclusively for the duration of the load. | medium | app/jcl/TRANTYPE.jcl:19-28, app/jcl/TRANTYPE.jcl:30-50, app/jcl/TRANTYPE.jcl:51-62 |
| TTRDM-BR-168 | Load transaction categories into keyed store | design note | THE transaction category reference load job SHALL copy every record of the flat transaction category file (AWS.M2.CARDDEMO.TRANCATG.PS) into the keyed transaction category file (AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS), reading the source with shared access and holding the target exclusively during the load. | medium | app/jcl/TRANCATG.jcl:54-61 |
| TTRDM-BR-169 | Load first transaction type backup generation | design note | WHEN the definition of the transaction type backup ended with return code 0, THE Transaction Reference Data Backup Setup SHALL copy the transaction type reference file (AWS.M2.CARDDEMO.TRANTYPE.PS) into a new cataloged generation of the transaction type backup (AWS.M2.CARDDEMO.TRANTYPE.BKUP) of 60-byte records, and otherwise skip the copy. | medium | app/jcl/DEFGDGD.jcl:24-43 |
| TTRDM-BR-170 | Load first transaction category generation | design note | WHEN every earlier step of the backup set-up job that ran ended with return code 0, THE Transaction Reference Data Backup Setup SHALL copy the transaction category reference file (AWS.M2.CARDDEMO.TRANCATG.PS) into a new cataloged generation of the transaction category backup (AWS.M2.CARDDEMO.TRANCATG.PS.BKUP) of 60-byte records. | medium | app/jcl/DEFGDGD.jcl:47-66 |
| TTRDM-BR-171 | Load first disclosure group generation | design note | WHEN every earlier step of the backup set-up job that ran ended with return code 0, THE Transaction Reference Data Backup Setup SHALL copy the disclosure group reference file (AWS.M2.CARDDEMO.DISCGRP.PS) into a new cataloged generation of the disclosure group backup (AWS.M2.CARDDEMO.DISCGRP.BKUP) of 50-byte records. | medium | app/jcl/DEFGDGD.jcl:70-89 |

### Worked examples

- TTRDM-BR-166: existing master = contains type '09' that is no longer in the flat file; flat file = types 01 to 07 → After the refresh, the master holds types 01 to 07 only; type '09' is gone.
- TTRDM-BR-166: existing master = does not exist → The failed delete is ignored (return code reset to 0) and the master is defined and loaded.
- TTRDM-BR-167: transaction type flat file = 7 records, types 01 to 07 → The transaction type master holds the same 7 records, keyed by type code.
- TTRDM-BR-168: Flat file records = 18 transaction category records → The keyed transaction category file holds the same 18 records after the load.
- TTRDM-BR-169: return code of the backup definition (STEP10) = 0 → A new generation of AWS.M2.CARDDEMO.TRANTYPE.BKUP holding the transaction type records is created.
- TTRDM-BR-169: return code of the backup definition (STEP10) = 12 → The copy is skipped.
- TTRDM-BR-170: return codes of the transaction type steps and the category backup definition = 0 → A new generation of AWS.M2.CARDDEMO.TRANCATG.PS.BKUP holding the category records is created.
- TTRDM-BR-170: return code of the category backup definition (STEP30) = 12 → The category copy is skipped.
- TTRDM-BR-171: return codes of all earlier steps = 0 → A new generation of AWS.M2.CARDDEMO.DISCGRP.BKUP holding the disclosure group records is created.
- TTRDM-BR-171: return code of the transaction type backup definition (STEP10) = 12 → The disclosure group copy is skipped, although its backup is still defined.

## Decision tables

None.

## Design notes

- TTRDM-BR-166: Before the load, clear the transaction type lookup completely, keyed by the 2-character type code, so that it ends up holding only the incoming records. A truncate-and-reload, or loading a new table and swapping it in, does this.
- TTRDM-BR-167: A bulk load of every transaction type record from the reference extract into the lookup store, run in one transaction or under an exclusive lock, so that readers never see a half-loaded table. The source stays readable by others.
- TTRDM-BR-168: A bulk load of every transaction category record from the reference extract into the keyed category lookup, under the same exclusive, all-or-nothing load as the transaction types.
- TTRDM-BR-169: A versioned backup of the transaction type reference data, kept as a new dated version in a retained backup series. Take it only when the backup location was set up successfully, and skip it otherwise.
- TTRDM-BR-170: A versioned backup of the transaction category reference data as a new version in its retained backup series. Take it only if every earlier set-up step succeeded.
- TTRDM-BR-171: A versioned backup of the disclosure group reference data as a new version in its retained backup series. Take it only if every earlier set-up step succeeded.

## Open questions

- SME-237: The backup job loads only the 'first' version of each reference data backup (transaction types, transaction categories, disclosure groups). Should the new job be able to run again to create more backup versions? If so, how many versions are kept, and how are older ones removed? (Batch operations team) On TTRDM-BR-170, TTRDM-BR-169, TTRDM-BR-171.
- SME-238: If the backup of one reference data set fails (for example, transaction types), should that stop the backups of the other reference data sets, or should each set be backed up on its own? (Business owner, reference data) On TTRDM-BR-170, TTRDM-BR-169, TTRDM-BR-171.
- SME-280: When loading transaction categories, what should happen to a record whose key already exists in the category master: replace it, skip it, or fail the load? (Reference data owner) On TTRDM-BR-168.
- SME-281: If the transaction category load fails partway through, should the category master be left partly loaded, rolled back, or reloaded on restart? (Batch operations team) On TTRDM-BR-168.
- SME-282: What details must the processing report of the transaction category load contain? (Batch operations team) On TTRDM-BR-168.
- SME-289: When loading transaction types, should records already in the type master be replaced, kept with only new records added, or should the load fail? (Reference data owner) On TTRDM-BR-167.
- SME-290: If the transaction type load fails partway through, what recovery is required: do partly loaded records stay in the type master, and must the load be restartable? (Batch operations team) On TTRDM-BR-167.
- SME-291: What must the processing report of the transaction type load contain, and must it be kept? (Batch operations team) On TTRDM-BR-167.
- DEF-160: Is this intended? The disclosure group backup definition (STEP50) has no condition while the category definition (STEP30) does, so after any earlier failure (for example a rerun where a backup already exists) the disclosure group backup is defined but its first generation is never loaded. (Subject-matter expert) On TTRDM-BR-171.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (10 in all).