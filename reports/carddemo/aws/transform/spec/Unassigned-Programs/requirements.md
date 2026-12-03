# Unassigned-Programs — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Batch Program Build
As a build engineer, I want a selected source member compiled and linked into the load library so that an executable module exists under the member's name.

### Requirements

REQ-F-001: [Ubiquitous] The system shall compile the selected source member from the COBOL member source file (AWS.M2.CARDDEMO.CBL(&MEM)) with the options APOST, LIST, MAP, NUMBER and NOSEQ, resolving copy members from the copybook library and the LE sample library file (CEE.SCEESAMP), writing the compile listing to the Compile member listing file (AWS.M2.CARDDEMO.LISTING(&MEM)) and writing the object output to the Batch object load file (BATCMP.jcl-&&LOADSET), which is created or extended and passed to the link step.

REQ-F-002: [Event-driven] When the compile step ended with a return code of 8 or lower, the system shall link the temporary object dataset (&&LOADSET) with parameters LIST,XREF, resolving references from the system link library (SYS1.LINKLIB); the cryptographic services library (CSF.SCSFMOD0); the runtime link libraries (CEE.SCEELKED, CEE.SCEELKEX); and the target load library (&LOADLIB), and store the resulting module as the member of the load library (&LOADLIB(&MEM)).

REQ-F-003: [Unwanted] If the compile step returned a return code above 8, then the system shall skip the link step.

REQ-F-004: [Event-driven] When the link step completes, the system shall delete the Batch object load file so that no intermediate object output survives the build.


---


## 2. Date Format Conversion
As a calling program, I want a date converted between the undashed layout (YYYYMMDD) and the dashed layout (YYYY-MM-DD) so that I receive the date in the requested layout or an error message.

### Requirements

REQ-F-005: [Event-driven] When a date conversion request arrives, the system shall route an input format type of '1' (undashed, YYYYMMDD) to undashed-input conversion, route an input format type of '2' (dashed, YYYY-MM-DD) to dashed-input conversion, and reject every other input format type as invalid input.

REQ-F-006: [Complex] While the input format type is '1', when the input date has a dash ('-') at offset +4, the system shall reject the request as invalid input.

REQ-F-007: [Complex] While the input format type is '1', when the output format type is '2', the system shall reject the request as invalid input.

REQ-F-008: [Event-driven] When an undashed date conversion request has passed validation, the system shall build the output date as the first 4 input characters (year), a dash, 2 characters from input offset +4 (month), a dash and 2 characters from input offset +6 (day), producing YYYY-MM-DD, and return to the caller.

REQ-F-009: [Complex] While the input format type is '2', when the output format type is '1', the system shall reject the request as invalid input.

REQ-F-010: [Complex] While the input format type is '2', when the output format type is not '1', the system shall proceed to build the undashed output date without verifying the dash positions of the input date.

REQ-F-011: [Event-driven] When a dashed date conversion request has passed validation, the system shall build the output date from the first 4 input characters (year), 2 characters from input offset +5 (month) and 2 characters from input offset +8 (day) without separators, producing YYYYMMDD, and return to the caller.

REQ-F-012: [Unwanted] If a date conversion request fails input-type, date-layout or output-type validation, then the system shall set the request's error message to 'INVALID INPUT' and return to the caller.


### Open Questions

OQ-001: The dash-position check for dashed input dates exists in the legacy source but is disabled, so malformed dashed input is converted without verification. Should the modernized service validate the dashed input layout? — Owner: application owner


---


## 3. Caller-Requested Timed Delay
As a calling program, I want processing suspended for an interval I supply so that I can pause before continuing.

### Requirements

REQ-F-013: [Event-driven] When a calling program requests a delay and passes a delay value, the system shall take the caller-supplied delay value as the timer interval and suspend the caller's processing until that interval expires.


### Open Questions

OQ-002: The units of the caller-supplied delay value are not stated. What unit (for example, hundredths of a second or seconds) must the modernized delay service accept? — Owner: application owner


---


## 4. Card Cross-Reference Record Listing
As a batch operations team, I want every card cross-reference record listed so that the cross-reference contents can be reviewed.

### Requirements

REQ-F-014: [State-driven] While the end-of-file flag is not 'Y', the system shall retrieve the next card cross-reference record and, if the end-of-file flag is still 'N' after the retrieval, display that record.


### Open Questions

OQ-003: The legacy listing displays each card cross-reference record twice (once in the read step and once in the loop). Should the modernized listing display each record once? — Owner: application owner


---


## 5. Card Cross-Reference Master Read Run
As a batch operations team, I want the card cross-reference master read in a batch run so that its contents appear in the run's print output.

### Requirements

REQ-F-015: [Ubiquitous] The system shall run the card cross-reference reader against the Card xref data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS) with read access, directing its messages and printed output to the run's print output, and shall not create, replace or delete any data.


### Non-Functional Requirements

REQ-N-001: [Ubiquitous] The system shall open the Card xref data store with shared read access so that other runs can read it at the same time.


---


## 6. Card File Sequential Listing
As a batch operations team, I want every card record listed in file order so that the card file contents can be reviewed.

### Requirements

REQ-F-016: [State-driven] While the end-of-file flag is 'N', the system shall retrieve the next record from the Card file (CARDFILE-FILE) and display the card record whenever the retrieval did not reach end of file.

REQ-F-017: [Event-driven] When the end-of-file flag becomes 'Y', the system shall stop the listing without displaying a record for the retrieval that reached end of file.


---


## 7. Card Master Review Run
As a batch operations team, I want the card master read in a batch run so that its output is available for review in the run's output listing.

### Requirements

REQ-F-018: [Ubiquitous] The system shall run the card master reader against the Card master data store (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS) with read access and send its runtime and print output to the run's output listing.


### Non-Functional Requirements

REQ-N-002: [Ubiquitous] The system shall open the Card master data store in shared mode so that the run does not take exclusive use of the card data.


---


## 8. DB2 Package and Plan Binding
As a build engineer, I want the program's database request module bound as a package and the plan rebound over all CARDDEMO packages so that the program is ready for use against the CARDDEMO schema.

### Requirements

REQ-F-019: [Event-driven] When every earlier step ended with return code 0, the system shall bind the member's database request module from the DBRM member file (AWS.M2.CARDDEMO.DBRMLIB(&MEMNAME)) as a package in collection CARDDEMO on subsystem &SSID, with qualifier CARDDEMO, action REPLACE, isolation CS, current data YES, explain NO and encoding EBCDIC.

REQ-F-020: [Unwanted] If any earlier step ended with a non-zero return code, then the system shall skip the package bind.

REQ-F-021: [Event-driven] When the package bind ended with a return code of 4 or less, or did not run, the system shall bind plan &PLAN on subsystem &SSID with package list CARDDEMO.*, qualifier CARDDEMO, action REPLACE retaining existing authorizations (RETAIN), isolation CS, current data YES and encoding EBCDIC.

REQ-F-022: [Unwanted] If the package bind ended with a return code above 4, then the system shall skip the plan bind.


---


## 9. Category Balance Backup Retention
As a batch operations team, I want a bounded history of category balance backups so that expired backups do not linger in storage.

### Requirements

REQ-F-023: [Ubiquitous] The system shall define the version history for the Category balance backup file (AWS.M2.CARDDEMO.TCATBALF.BKUP) so that it keeps at most 5 versions and erases each version that expires beyond that limit.


---


## 10. Customer Record Listing
As a batch operations team, I want every customer record listed so that the customer file contents can be reviewed.

### Requirements

REQ-F-024: [State-driven] While the end-of-file flag is not 'Y', the system shall retrieve the next record from the Customer file (CUSTFILE-FILE) and, while the end-of-file flag is still 'N', display the customer record.


### Open Questions

OQ-004: The legacy listing displays each customer record twice (once in the retrieval step and once in the loop). Should the modernized listing display each record once? — Owner: application owner


---


## 11. Customer Master Read Run
As a batch operations team, I want the customer master read in a batch run so that its results appear in the run's print output.

### Requirements

REQ-F-025: [Ubiquitous] The system shall run the customer master reader against the Customer master data store (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS) with read-only access, sending its messages and printed output to the run's print output.


### Non-Functional Requirements

REQ-N-003: [Ubiquitous] The system shall open the Customer master data store with shared, read-only access so that other users can keep using it during the run.


---


## 12. Daily Transaction Account Verification
As a batch operations team, I want each daily transaction's card resolved to its linked account so that transactions whose account cannot be found are reported.

### Requirements

REQ-F-026: [Event-driven] When the run starts, the system shall open its input sources in the order daily transactions, customers, card cross-references, cards, accounts and transactions.

REQ-F-027: [State-driven] While the end-of-daily-transactions indicator is 'N', the system shall obtain the next daily transaction from the Daily transaction input file (DALYTRAN-FILE), reset the cross-reference read status to 0, and look up the transaction's card number in the card cross-reference records.

REQ-F-028: [Event-driven] When a transaction's card number must be resolved to an account, the system shall retrieve the card cross-reference record keyed by that card number, including its linked account identifier.

REQ-F-029: [Unwanted] If no card cross-reference record matches the card number, then the system shall set the cross-reference read status to 4 (card not found).

REQ-F-030: [Event-driven] When the linked account of a transaction's card must be retrieved, the system shall retrieve the record from the Account master file (ACCOUNT-FILE) keyed by the account identifier.

REQ-F-031: [Unwanted] If no account record matches the account identifier, then the system shall set the account read status to 4 (account not found).

REQ-F-032: [Complex] While the card cross-reference lookup succeeded (cross-reference read status 0), when the account lookup for the linked account returns a status other than 0, the system shall report 'ACCOUNT <id> NOT FOUND' naming the account identifier.


### Open Questions

OQ-005: No rule states the handling of a daily transaction whose card is not found in the card cross-reference records for this run. What must happen in that case? — Owner: application owner


---


## 13. Daily Transaction Card Cross-Reference Display
As a batch operations team, I want the card cross-reference details shown for each daily transaction so that the linked account and customer can be reviewed.

### Requirements

REQ-F-033: [State-driven] While the end-of-daily-transactions indicator is 'N', the system shall read the next daily transaction, take its card number as the cross-reference card number, and look up the card cross-reference records.

REQ-F-034: [Event-driven] When a matching card cross-reference entry is found for the transaction's card number, the system shall display the card number labelled 'CARD NUMBER: ', the account identifier labelled 'ACCOUNT ID : ' and the customer identifier labelled 'CUSTOMER ID: '.


### Open Questions

OQ-006: No rule states the handling of a card not found in the card cross-reference records for this run. What must happen in that case? — Owner: application owner


---


## 14. Daily Transaction Card Verification
As a batch operations team, I want each daily transaction displayed and its card verified so that transactions with unverifiable cards are skipped and reported.

### Requirements

REQ-F-035: [State-driven] While the end-of-file flag is not 'Y', the system shall fetch the next daily transaction and, when one was found (flag still 'N'), display the full daily transaction record before verifying its card.

REQ-F-036: [Unwanted] If the transaction card number is not found in the card cross-reference records (read status 4, not 0), then the system shall display 'CARD NUMBER <card> COULD NOT BE VERIFIED. SKIPPING TRANSACTION ID-<transaction id>' and skip the transaction.


### Open Questions

OQ-007: No rule states the processing applied to a transaction whose card is verified (read status 0). What must happen in that case? — Owner: application owner


---


## 15. Daily Transaction Extract Retention
As a batch operations team, I want daily transaction history held to a rolling window so that expired data does not survive.

### Requirements

REQ-F-037: [Ubiquitous] The system shall define the version history for the Daily transaction extract file (AWS.M2.CARDDEMO.TRANSACT.DALY) to retain at most 5 versions, and remove and physically erase the oldest version whenever a new one would exceed that limit.


---


## 16. Physical Screen Map Build
As a build engineer, I want the physical screen map assembled and stored in the load library so that the online region can use map CICSMAP.

### Requirements

REQ-F-038: [Event-driven] When the screen map source has been staged in the Temporary map file (BMSCMP.jcl-&&TEMPM), the system shall assemble the staged source with the options 'SYSPARM(MAP),DECK,NOLOAD' (SYSPARM(MAP), DECK and NOLOAD) to generate the physical map, using the online macro library, the system macro library and the LE macro library file (CEE.SCEEMAC), and write the object records to a new Map temporary file (BMSCMP.jcl-&&MAP) passed to the link-edit step.

REQ-F-039: [Event-driven] When the assembled object records for the map are available in the Map temporary file, the system shall link-edit them with the options 'LIST,LET,XREF' (LIST, LET and XREF) to store map CICSMAP as the CICS map load file (AWS.M2.CARDDEMO.LOADLIB(CICSMAP)), opening the load library under shared access.

REQ-F-040: [Event-driven] When the map link-edit step ends, the system shall delete the Map temporary file so that no intermediate object output remains.


---


## 17. Symbolic Map Copybook Build
As a build engineer, I want the symbolic map copybook generated so that application programs can include the CICSMAP layout.

### Requirements

REQ-F-041: [Ubiquitous] The system shall assemble the staged map source in the Temporary map file with the options 'SYSPARM(DSECT),DECK,NOLOAD' (SYSPARM(DSECT), DECK and NOLOAD), using the online macro library, the system macro library and the LE macro library file, write the punched output to the CICS map copybook file (AWS.M2.CARDDEMO.CPY(CICSMAP)) opened for exclusive use, write the listing to the CICS map listing file (AWS.M2.CARDDEMO.LST(CICSMAP)), and keep no object module. A disabled alternative configuration of this step uses the options 'SYSPARM(DSECT),DECK'.


---


## 18. System Transaction Retention
As a batch operations team, I want only the five most recent system transaction versions kept so that older data does not survive.

### Requirements

REQ-F-042: [Ubiquitous] The system shall establish the version history for the System transaction file (AWS.M2.CARDDEMO.SYSTRAN) retaining at most 5 versions, removing and erasing the oldest version whenever the limit is exceeded.


---


## 19. Transaction Report Retention
As a batch operations team, I want successive transaction reports kept as a bounded history so that report data does not accumulate.

### Requirements

REQ-F-043: [Ubiquitous] The system shall define the version history for the Transaction report file (AWS.M2.CARDDEMO.TRANREPT) so that each successive transaction report is kept as a new version, retaining at most 10 versions.

REQ-F-044: [Ubiquitous] The system shall define the version history for the Transaction report file so that it retains at most 5 report versions and erases each older version as it rolls off the limit.


### Open Questions

OQ-008: Two rules state conflicting retention limits for the Transaction report file: at most 10 versions and at most 5 versions with erasure. Which limit, and whether rolled-off reports are erased, must the modernized system apply? — Owner: operations team


---


## 20. Combined Transaction Retention
As a batch operations team, I want only the five most recent combined transaction files kept so that no older data survives.

### Requirements

REQ-F-045: [Ubiquitous] The system shall define the version history for the Combined transactions file (AWS.M2.CARDDEMO.TRANSACT.COMBINED), keeping up to 5 versions and erasing the oldest version's data when it rolls off.


---


## 21. Customer Cluster Data Store Creation
As a batch operations team, I want an empty keyed customer master created so that customer data can be loaded and accessed by customer key.

### Requirements

REQ-F-046: [Ubiquitous] The system shall create the Customer cluster data store (AWS.CUSTDATA.CLUSTER) as an empty keyed data store of fixed-length records keyed on their first 10 bytes, with its Aws customer data file (AWS.CUSTDATA.CLUSTER.DATA) holding the records and its Aws customer index file (AWS.CUSTDATA.CLUSTER.INDEX) providing keyed access.


### Open Questions

OQ-009: The legacy customer record is fixed at 500 bytes. Must the modernized Customer cluster data store preserve that record size constraint? — Owner: data architect


---


## 22. Transaction Alternate Index Build
As a batch operations team, I want the transaction alternate index populated so that transactions can be retrieved by their secondary key.

### Requirements

REQ-F-047: [Ubiquitous] The system shall populate the Transaction alternate index file (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) from the records of the Transaction master data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) so that transactions are accessible by their secondary key, sending the processing report to the run's printed output.


---


## 23. Transaction Backup Retention
As a batch operations team, I want the transaction backup history bounded so that it always holds the five most recent backups.

### Requirements

REQ-F-048: [Ubiquitous] The system shall establish the version history for the Transaction backup file (AWS.M2.CARDDEMO.TRANSACT.BKUP) so that it keeps at most 5 backup versions, erasing the oldest version when a newer one is added beyond that limit.


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
