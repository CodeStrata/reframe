# Requirements: Load and back up transaction reference files (TTRDM-C18)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

Transaction Type Reference Maintenance · Transaction Type Reference Data Maintenance · runs as scheduled job · risk medium

## Introduction

A scheduled job for the operations team that refreshes the lookup store of transaction types and categories read by online and batch processing. It also keeps dated backup versions of the transaction type, category and disclosure group reference data. After a refresh the lookup store must hold exactly the current reference data, and earlier versions must stay recoverable.

**User story:** As an operations team member, I want the transaction type and category flat files loaded into keyed files and backed up, so that online and batch processes read current reference data and earlier versions can be recovered.

## Business needs

What the business needs from this capability, in the reimagined application. Each restates the requirements it names; their legacy wording follows, as built today.

- **TTRDM-C18-N-01**: The system shall refresh the transaction type lookup, keyed by transaction type code, so that it holds exactly the current transaction type reference data and nothing left over from before. (restates TTRDM-REQ-F-136, TTRDM-REQ-F-137)
- **TTRDM-C18-N-02**: The system shall refresh the transaction category lookup so that online and batch processes read the current transaction category reference data. (restates TTRDM-REQ-F-138)
- **TTRDM-C18-N-03**: The system shall keep each saved version of the transaction type, transaction category and disclosure group reference data as a new backup version from which earlier data can be recovered, and shall not take a backup when the backup could not be set up. (restates TTRDM-REQ-F-139, TTRDM-REQ-F-140, TTRDM-REQ-F-141)

## Requirements

### Requirement 1: TTRDM-REQ-F-136 (design note)

**Business need (TTRDM-C18-N-01):** The system shall refresh the transaction type lookup, keyed by transaction type code, so that it holds exactly the current transaction type reference data and nothing left over from before.

**As built today:** When the transaction type reference is refreshed, the system shall first delete any existing transaction type master and redefine it empty, keyed on the 2-character transaction type code with 60-character records, so the master holds only the records of the current flat file.

#### Acceptance criteria

1. When the transaction type reference is refreshed, the system shall first delete any existing transaction type master and redefine it empty, keyed on the 2-character transaction type code with 60-character records, so the master holds only the records of the current flat file. (rules TTRDM-BR-166)
2. GIVEN existing master: contains type '09' that is no longer in the flat file; flat file: types 01 to 07 WHEN the Transaction Type Reference Load processes these inputs THEN After the refresh, the master holds types 01 to 07 only; type '09' is gone. (TTRDM-C18-AC-01; TTRDM-BR-166)
3. GIVEN existing master: does not exist WHEN the Transaction Type Reference Load processes these inputs THEN The failed delete is ignored (return code reset to 0) and the master is defined and loaded. (TTRDM-C18-AC-02; TTRDM-BR-166)

### Requirement 2: TTRDM-REQ-F-137 (design note)

**Business need (TTRDM-C18-N-01):** The system shall refresh the transaction type lookup, keyed by transaction type code, so that it holds exactly the current transaction type reference data and nothing left over from before.

**As built today:** The system shall copy every record of the transaction type flat file (AWS.M2.CARDDEMO.TRANTYPE.PS), read under shared access, into the transaction type master (AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS), holding the master exclusively for the duration of the load.

#### Acceptance criteria

1. The system shall copy every record of the transaction type flat file (AWS.M2.CARDDEMO.TRANTYPE.PS), read under shared access, into the transaction type master (AWS.M2.CARDDEMO.TRANTYPE.VSAM.KSDS), holding the master exclusively for the duration of the load. (rules TTRDM-BR-167)
2. GIVEN transaction type flat file: 7 records, types 01 to 07 WHEN the Transaction Type Reference Load processes these inputs THEN The transaction type master holds the same 7 records, keyed by type code. (TTRDM-C18-AC-03; TTRDM-BR-167)

### Requirement 3: TTRDM-REQ-F-138 (design note)

**Business need (TTRDM-C18-N-02):** The system shall refresh the transaction category lookup so that online and batch processes read the current transaction category reference data.

**As built today:** The system shall copy every record of the flat transaction category file (AWS.M2.CARDDEMO.TRANCATG.PS) into the keyed transaction category file (AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS), reading the source with shared access and holding the target exclusively during the load.

#### Acceptance criteria

1. The system shall copy every record of the flat transaction category file (AWS.M2.CARDDEMO.TRANCATG.PS) into the keyed transaction category file (AWS.M2.CARDDEMO.TRANCATG.VSAM.KSDS), reading the source with shared access and holding the target exclusively during the load. (rules TTRDM-BR-168)
2. GIVEN Flat file records: 18 transaction category records WHEN the transaction category reference load job processes these inputs THEN The keyed transaction category file holds the same 18 records after the load. (TTRDM-C18-AC-04; TTRDM-BR-168)

### Requirement 4: TTRDM-REQ-F-139 (design note)

**Business need (TTRDM-C18-N-03):** The system shall keep each saved version of the transaction type, transaction category and disclosure group reference data as a new backup version from which earlier data can be recovered, and shall not take a backup when the backup could not be set up.

**As built today:** When the definition of the transaction type backup ended with return code 0, the system shall copy the transaction type reference file (AWS.M2.CARDDEMO.TRANTYPE.PS) into a new cataloged generation of the transaction type backup (AWS.M2.CARDDEMO.TRANTYPE.BKUP) of 60-byte records, and otherwise skip the copy.

#### Acceptance criteria

1. When the definition of the transaction type backup ended with return code 0, the system shall copy the transaction type reference file (AWS.M2.CARDDEMO.TRANTYPE.PS) into a new cataloged generation of the transaction type backup (AWS.M2.CARDDEMO.TRANTYPE.BKUP) of 60-byte records, and otherwise skip the copy. (rules TTRDM-BR-169)
2. GIVEN return code of the backup definition (STEP10): 0 WHEN the Transaction Reference Data Backup Setup processes these inputs THEN A new generation of AWS.M2.CARDDEMO.TRANTYPE.BKUP holding the transaction type records is created. (TTRDM-C18-AC-05; TTRDM-BR-169)
3. GIVEN return code of the backup definition (STEP10): 12 WHEN the Transaction Reference Data Backup Setup processes these inputs THEN The copy is skipped. (TTRDM-C18-AC-06; TTRDM-BR-169)

### Requirement 5: TTRDM-REQ-F-140 (design note)

**Business need (TTRDM-C18-N-03):** The system shall keep each saved version of the transaction type, transaction category and disclosure group reference data as a new backup version from which earlier data can be recovered, and shall not take a backup when the backup could not be set up.

**As built today:** When every earlier step of the backup set-up job that ran ended with return code 0, the system shall copy the transaction category reference file (AWS.M2.CARDDEMO.TRANCATG.PS) into a new cataloged generation of the transaction category backup (AWS.M2.CARDDEMO.TRANCATG.PS.BKUP) of 60-byte records.

#### Acceptance criteria

1. When every earlier step of the backup set-up job that ran ended with return code 0, the system shall copy the transaction category reference file (AWS.M2.CARDDEMO.TRANCATG.PS) into a new cataloged generation of the transaction category backup (AWS.M2.CARDDEMO.TRANCATG.PS.BKUP) of 60-byte records. (rules TTRDM-BR-170)
2. GIVEN return codes of the transaction type steps and the category backup definition: 0 WHEN the Transaction Reference Data Backup Setup processes these inputs THEN A new generation of AWS.M2.CARDDEMO.TRANCATG.PS.BKUP holding the category records is created. (TTRDM-C18-AC-07; TTRDM-BR-170)
3. GIVEN return code of the category backup definition (STEP30): 12 WHEN the Transaction Reference Data Backup Setup processes these inputs THEN The category copy is skipped. (TTRDM-C18-AC-08; TTRDM-BR-170)

### Requirement 6: TTRDM-REQ-F-141 (design note)

**Business need (TTRDM-C18-N-03):** The system shall keep each saved version of the transaction type, transaction category and disclosure group reference data as a new backup version from which earlier data can be recovered, and shall not take a backup when the backup could not be set up.

**As built today:** When every earlier step of the backup set-up job that ran ended with return code 0, the system shall copy the disclosure group reference file (AWS.M2.CARDDEMO.DISCGRP.PS) into a new cataloged generation of the disclosure group backup (AWS.M2.CARDDEMO.DISCGRP.BKUP) of 50-byte records.

#### Acceptance criteria

1. When every earlier step of the backup set-up job that ran ended with return code 0, the system shall copy the disclosure group reference file (AWS.M2.CARDDEMO.DISCGRP.PS) into a new cataloged generation of the disclosure group backup (AWS.M2.CARDDEMO.DISCGRP.BKUP) of 50-byte records. (rules TTRDM-BR-171)
2. GIVEN return codes of all earlier steps: 0 WHEN the Transaction Reference Data Backup Setup processes these inputs THEN A new generation of AWS.M2.CARDDEMO.DISCGRP.BKUP holding the disclosure group records is created. (TTRDM-C18-AC-09; TTRDM-BR-171)
3. GIVEN return code of the transaction type backup definition (STEP10): 12 WHEN the Transaction Reference Data Backup Setup processes these inputs THEN The disclosure group copy is skipped, although its backup is still defined. (TTRDM-C18-AC-10; TTRDM-BR-171)
