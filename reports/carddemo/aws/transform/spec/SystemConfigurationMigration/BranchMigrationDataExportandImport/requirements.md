# Branch Migration Data Export and Import — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Customer Data Branch Migration Export
As a batch operations team, I want customer, account, card cross-reference, transaction and payment card data exported in one run to a single consolidated export file so that the card portfolio can be moved to another branch with every record stamped with one run timestamp, a shared sequence number, and fixed branch and region values.

**Data flow:** Reads the customer master data store (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS), account master data store (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS), card xref data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), transaction master data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) and card master data store (AWS.M2.CARDDEMO.CARDDATA.VSAM.KSDS). Writes the export data store (AWS.M2.CARDDEMO.EXPORT.DATA).

### Requirements

REQ-F-001: [Ubiquitous] The system shall prepare the export run and then export, in this fixed order, all customers, all accounts, all card cross-references, all transactions and finally all payment cards into one export file, fully exporting each data group before the next one starts.

REQ-F-002: [Event-driven] When the export run starts, the system shall capture the current system date and time and format a single 26-character run timestamp as the date in 'YYYY-MM-DD' form, a space, the time in 'HH:MM:SS' form, and the suffix '.00', before opening the files.

REQ-F-003: [Ubiquitous] The system shall stamp the same run timestamp on every record exported in the run.

REQ-F-004: [Ubiquitous] The system shall, for every exported record, clear the export record and then set its record type code, the run timestamp, the next sequence number, the branch '0001' and the region 'NORTH'.

REQ-F-005: [Ubiquitous] The system shall maintain a single sequence counter shared across all record types, add one to it for each exported record, and store the result as that record's sequence number.

REQ-F-006: [State-driven] While customer records remain to be read from the customer input file, the system shall write one export record of type 'C' per customer containing the customer id; first, middle and last name; three address lines; state, country and zip; two phone numbers; SSN; government-issued id; date of birth; EFT account id; primary card holder indicator; and FICO score.

REQ-F-007: [State-driven] While account records remain to be read from the account input file, the system shall write one export record of type 'A' per account containing the account id; active status; current balance; credit limit and cash credit limit; open, expiration and reissue dates; current cycle credit and debit; zip; and group id.

REQ-F-008: [State-driven] While cross-reference records remain to be read from the card cross-reference file, the system shall write one export record of type 'X' per cross-reference containing the card number, customer id and account id.

REQ-F-009: [State-driven] While transaction records remain to be read from the transaction file, the system shall write one export record of type 'T' per transaction containing the transaction id; type and category codes; source; description; amount; merchant id, name, city and zip; card number; and original and processing timestamps.

REQ-F-010: [State-driven] While card records remain to be read from the card input file, the system shall write one export record of type 'D' per card containing the card number; account id; CVV code; embossed name; expiration date; and active status.

REQ-F-011: [Unwanted] If a read of the customer, account, card cross-reference, transaction or card input fails for any reason other than end of file, then the system shall abend the export run.

REQ-F-012: [Unwanted] If a write of any customer, account, card cross-reference, transaction or payment card record to the export output file fails, then the system shall abend the export run.

REQ-F-013: [Ubiquitous] The system shall direct the export output to the export data store, which must already exist, and shall neither create nor delete the export data store as part of the run.

REQ-F-014: [Ubiquitous] The system shall direct the export run's messages and printed output to the job's system output.


### Non-Functional Requirements

REQ-N-001: [Ubiquitous] The system shall open the customer master data store, account master data store, card xref data store, transaction master data store, card master data store and export data store for shared use during the run, so that the source data stores remain available to other users while the export executes.


### Open Questions

OQ-001: The run timestamp is held in a 26-character field, but the stated content (date, space, time, '.00') is 22 characters; how are the remaining 4 positions populated, and must the modern format match exactly for the import side? — Owner: data migration team

OQ-002: The starting value of the shared sequence counter is not stated; should sequence numbers begin at 1 for every run? — Owner: data migration team

OQ-003: Branch '0001' and region 'NORTH' are fixed values on every exported record; should the modernized export allow these to be supplied per run for other branch migrations? — Owner: business owner, branch migration

OQ-004: The export writes SSN, FICO score and card CVV code in the export file; should the modernized export protect or exclude these sensitive values? — Owner: security team

OQ-005: The export data store is required to already exist and is not created or deleted by the run; it is not stated whether prior contents are replaced or retained when a new run writes to it. — Owner: batch operations team


---


## 2. Branch Migration Data Import and Splitting
As a migration operations team, I want the multi-record export data split into separate normalized files by record type so that customer, account, card cross-reference, transaction and card data are ready for loading into the target system.

**Restart/Recovery:** Each run creates its normalized import files new. They are kept and cataloged when the import ends normally, and all of them are deleted if the import fails, so no partial import is left behind.

### Requirements

REQ-F-015: [Ubiquitous] The system shall run the import against the multi-record export file (AWS.M2.CARDDEMO.EXPORT.DATA), read as shared input, to produce the normalized import files for the target system: customer import file (CUSTOUT); account import file (ACCTOUT); card cross-reference import file (XREFOUT); transaction import file (TRNXOUT); import error file (ERROUT).

REQ-F-016: [Ubiquitous] The system shall create these files new on each run: a new customer import file (AWS.M2.CARDDEMO.CUSTDATA.IMPORT); an account import file (AWS.M2.CARDDEMO.ACCTDATA.IMPORT); a card cross-reference import file (AWS.M2.CARDDEMO.CARDXREF.IMPORT); a transaction import file (AWS.M2.CARDDEMO.TRANSACT.IMPORT).

REQ-F-017: [Event-driven] When the import ends normally, the system shall keep and catalog the customer import file, account import file, card xref import file and transaction import file.

REQ-F-018: [State-driven] While export records remain to be read from the export data store and its end has not been reached, the system shall process the current export record and then read the next record, beginning with the first record.

REQ-F-019: [Event-driven] When an export record is read, the system shall route it by its record type: 'C' to customer processing; 'A' to account processing; 'X' to card cross-reference processing; 'T' to transaction processing; 'D' to card processing.

REQ-F-020: [Event-driven] When a customer export record (type 'C') is processed, the system shall start from a cleared customer record, copy customer id, first name, middle name, last name, address lines 1-3, state, country, ZIP, phone number 1 as the primary phone, phone number 2 as the secondary phone, SSN, government-issued ID, date of birth, EFT account id, primary card holder indicator and FICO score into it, and write it to the customer output file (CUSTOMER-OUTPUT). The packed customer id and FICO score shall be converted to display numeric form as they are copied.

REQ-F-021: [Event-driven] When an account export record (type 'A') is processed, the system shall start from a cleared account record, copy account id, active status, current balance, credit limit, cash credit limit, open date, expiration date, reissue date, current cycle credit, current cycle debit, zip code and group id into it, and write it to the account output file (ACCOUNT-OUTPUT). Amounts held in packed or binary form in the export record shall be converted to the account record's display numeric form as they are copied.

REQ-F-022: [Event-driven] When a card cross-reference export record (type 'X') is processed, the system shall start from a cleared cross-reference record, copy the exported card number, customer identifier and account identifier into it, and write it to the cross-reference output file.

REQ-F-023: [Event-driven] When a transaction export record (type 'T') is processed, the system shall start from a cleared transaction record, copy transaction id, type code, category code, source, description, amount, merchant id, merchant name, merchant city, merchant zip, card number, origination timestamp and processing timestamp into it, and write it to the transaction output. The amount and merchant id shall be converted from packed and binary form to display form as they are copied.

REQ-F-024: [Event-driven] When a card export record (type 'D') is processed, the system shall start from a cleared payment card record, copy card number, account identifier, verification value, embossed name, expiration date and active status into it, and write it to the card output file (CARD-OUTPUT). The account identifier and verification value shall be converted from binary numbers in the export to display numbers on the card record.

REQ-F-025: [Unwanted] If the write of an imported customer, account, card cross-reference, transaction or card record does not succeed, the system shall end the run abnormally.

REQ-F-026: [Unwanted] If an export record's type is not 'C', 'A', 'X', 'T' or 'D', the system shall write an error entry to the error output file (ERROR-OUTPUT) containing the current date and time, the record type, the record's sequence number from the export record and the message 'Unknown record type encountered', with the fields separated by '|'.


### Non-Functional Requirements

REQ-N-002: [Unwanted] If the import fails, the system shall delete all of the newly created customer import file, account import file, card xref import file and transaction import file so that no partial import is left behind.


### Open Questions

OQ-006: Card records (type 'D') are written to the card output file, but the set of import files created and cataloged by the run includes no card import file; where should imported card data be retained for the target system? — Owner: migration data team

OQ-007: The error output file receives unknown-record entries, but it is not listed among the files created new, cataloged on normal end and deleted on failure; should error entries survive a failed run? — Owner: migration data team

OQ-008: Unknown record types are logged and processing continues, while write failures end the run abnormally; should a threshold of unknown records also stop the import? — Owner: business analyst


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
