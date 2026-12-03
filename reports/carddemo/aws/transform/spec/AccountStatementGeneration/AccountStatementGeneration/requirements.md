# Account Statement Generation — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Credit Card Account Statement Generation
As a card operations team, I want a statement produced for every card in the card cross-reference, in both text and HTML form, built from a complete by-card copy of the transactions, so that each cardholder's statement shows their name, address, basic account details, every transaction on the card and the card's total.

**Restart/Recovery:** The re-sequenced work copy and both statement outputs are kept only when their step completes successfully; on failure they are deleted, so no partial output survives a failed run. Each step after the re-sequencing runs only when every earlier step ended with return code 0.

### Requirements

REQ-F-001: [Ubiquitous] The system shall sort the transaction master data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS) ascending by the 16-character card number at byte 263 and then by the 16-character transaction ID at byte 1, move the card number to the front of each record (bytes 1-16) followed by the original first 262 bytes starting at byte 17 and the 50 bytes from original byte 279 placed at byte 279, and write the result as a new by-card transaction sequential file (AWS.M2.CARDDEMO.TRXFL.SEQ).

REQ-F-002: [Event-driven] When every earlier step of the run ended with return code 0, the system shall copy all records of the transaction sequential file into the statement transaction file (AWS.M2.CARDDEMO.TRXFL.VSAM.KSDS), keyed by card number and transaction ID.

REQ-F-003: [Unwanted] If any earlier step of the run ended with a return code other than 0, then the system shall bypass loading the statement transaction file and bypass statement production.

REQ-F-004: [Event-driven] When every earlier step of the run ended with return code 0, the system shall produce statements by reading the statement transaction file, the card xref data store (AWS.M2.CARDDEMO.CARDXREF.VSAM.KSDS), the account master data store (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) and the customer master data store (AWS.M2.CARDDEMO.CUSTDATA.VSAM.KSDS), and writing a new statement text file (AWS.M2.CARDDEMO.STATEMNT.PS) and a new statement HTML file (AWS.M2.CARDDEMO.STATEMNT.HTML).

REQ-F-005: [Complex] While transactions are being loaded into the in-memory card/transaction table, when a transaction has the same card number as the saved card number, the system shall add the transaction at the next position of the current card slot, store the card number, transaction ID and transaction details at that slot and position, and keep the card number as the saved card number.

REQ-F-006: [Complex] While transactions are being loaded into the in-memory card/transaction table, when a transaction has a card number different from the saved card number, the system shall record the finished card's transaction count in its card slot, advance to a new card slot, reset the transaction position to 1, store the card number, transaction ID and transaction details at that slot and position, and make the card number the saved card number.

REQ-F-007: [Event-driven] When the end of the statement transaction file is reached during loading, the system shall record the last loaded card's transaction count in its card slot and set the next-step indicator to the cross-reference file step ('XREFFILE'), so that the card cross-reference is read next.

REQ-F-008: [State-driven] While card cross-reference records remain (end-of-file indicator is 'N'), the system shall read the next card cross-reference record and, if the indicator is still 'N' after that read, retrieve the linked customer and account, write the statement header and details, reset the running transaction total to zero, and write the card's transactions and total.

REQ-F-009: [Event-driven] When the end-of-file indicator for the card cross-reference becomes 'Y', the system shall stop the run without producing a further statement.

REQ-F-010: [Event-driven] When a card cross-reference record has been read for a statement, the system shall perform a keyed read of the customer master data store (customer file identifier 'CUSTFILE') using the cross-reference customer ID as the key and, on success, use the returned data as the statement's customer record.

REQ-F-011: [Unwanted] If the keyed read of the customer file by the cross-reference customer id, delegated to the file service after a cross-reference record has been read for a statement, returns any outcome other than success, then the system shall abend the program instead of storing the returned data as the customer record.

REQ-F-012: [Event-driven] When the customer for the current card has been retrieved, the system shall perform a keyed read of the account master data store (account file identifier 'ACCTFILE') using the cross-reference account ID as the key and, on success, use the returned data as the statement's account record.

REQ-F-013: [Unwanted] If the keyed read of the account data store, requested from the file service by the cross-reference account id after the customer for the current card has been retrieved, returns any outcome other than success, then the system shall abend the program instead of storing the returned data as the account record.

REQ-F-014: [Event-driven] When the customer and account for a card have been retrieved, the system shall reset the statement lines and build the holder name by joining the first, middle and last names, each cut at its first space, separated by a single space.

REQ-F-015: [Event-driven] When the customer and account for a card have been retrieved, the system shall copy customer address lines 1 and 2 as-is to statement address lines 1 and 2, and build statement address line 3 by joining address line 3, the state code, the country code and the ZIP code, each cut at its first space, separated by a single space.

REQ-F-016: [Event-driven] When the customer and account for a card have been retrieved, the system shall set the statement's account ID, current balance (shown as a signed amount with two decimals) and FICO score from the account and customer records.

REQ-F-017: [Event-driven] When the statement holder details have been composed, the system shall write to the statement text file, in this order: the 'START OF STATEMENT' banner; the holder name; address lines 1-3; dashes; 'Basic Details'; dashes; account ID; current balance; FICO score; dashes; 'TRANSACTION SUMMARY'; dashes; the column headings 'Tran ID', 'Tran Details' and 'Tran Amount'; dashes.

REQ-F-018: [Event-driven] When the statement holder details have been composed, the system shall write to the statement HTML file the holder name as an enlarged paragraph trimmed at the first double space, followed by the three address lines as paragraphs.

REQ-F-019: [Event-driven] When the holder name and address have been written to the statement HTML file, the system shall write a 'Basic Details' section heading, then the 'Account ID         : ', 'Current Balance    : ' and 'FICO Score         : ' lines with their values, then a 'Transaction Summary' heading and the column headings 'Tran ID', 'Tran Details' and 'Amount'.

REQ-F-020: [State-driven] While card slots remain that are not beyond the last loaded card slot and whose card number is not greater than the statement's cross-reference card number, the system shall scan the card/transaction table in order from the first slot and stop the scan as soon as a slot's card number is greater than the statement's card number.

REQ-F-021: [Event-driven] When a card slot's card number equals the statement's cross-reference card number, the system shall restore each stored transaction of that slot, up to the slot's transaction count, as the current transaction ID and details and list it on the statement.

REQ-F-022: [Event-driven] When a stored transaction of the statement's card is listed, the system shall write a detail line to the statement text file showing the transaction ID, the transaction description (49 characters) and the transaction amount after a '$' sign in signed edited form.

REQ-F-023: [Event-driven] When a stored transaction of the statement's card is listed, the system shall write a table row to the statement HTML file with three cells: the transaction ID (left-aligned), the description (left-aligned) and the amount zero-suppressed with two decimals and a trailing sign (right-aligned).

REQ-F-024: [Event-driven] When a stored transaction of the statement's card is listed, the system shall add its transaction amount to the running transaction total, so that the statement total is the sum of all that card's transaction amounts.

REQ-F-025: [Event-driven] When all transactions of the statement's card have been listed, the system shall set the statement total from the running transaction total and write to the statement text file a dash separator, the 'Total EXP:' line and the end-of-statement banner.


### Non-Functional Requirements

REQ-N-001: [Unwanted] If the re-sequencing step fails, then the system shall delete the transaction sequential file so that no partial by-card copy survives; on success the file shall be retained.

REQ-N-002: [Unwanted] If statement production fails, then the system shall delete both the statement text file and the statement HTML file so that no partial statement output survives; on success both files shall be retained.

REQ-N-003: [Ubiquitous] The system shall read the transaction master data store under shared access when re-sequencing transactions by card number, and shall access both the sequential by-card work copy and the keyed by-card transaction file under shared access when loading the keyed by-card transaction file.


### Open Questions

OQ-001: The rules describe the 'Total EXP:' line, dash separator and end-of-statement banner only for the statement text file; it is not stated whether the statement HTML file receives an equivalent total and closing section. — Owner: card statements business owner

OQ-002: The transaction amount is formatted differently in the two outputs ('$' with signed edited form in the text file; zero-suppressed with two decimals and trailing sign in the HTML file). Should the modernized outputs preserve this difference? — Owner: card statements business owner

OQ-003: No rule states the capacity of the in-memory card/transaction table (maximum cards or transactions per card) or the behavior when it is exceeded. — Owner: application architecture team

OQ-004: No rule states what is written to the statements for a cross-reference card that has no transactions in the card/transaction table. — Owner: card statements business owner


---


## 2. Account Statement PDF Conversion
As a statement operations team, I want the account statement text converted into a PDF document only after a fully successful job run so that a statement PDF is produced only from a complete statement file.

### Requirements

REQ-F-026: [Event-driven] When every earlier step of the job has ended with return code 0, the system shall run the text-to-PDF conversion of the account statement text file (statement text file, legacy name AWS.M2.CARDDEMO.STATEMNT.PS).

REQ-F-027: [Unwanted] If any earlier step of the job ended with a return code other than 0, the system shall bypass the text-to-PDF conversion and shall not request the statement PDF document.

REQ-F-028: [Ubiquitous] The text-to-PDF conversion shall name the statement text file as its input.

REQ-F-029: [Ubiquitous] The text-to-PDF conversion shall request the PDF output document named 'AWS.M2.CARDDEMO.STATEMNT.PS.PDF' with the browse option set to Y.

REQ-F-030: [Ubiquitous] The system shall invoke the text-to-PDF conversion with an empty parameter ('').


### Non-Functional Requirements

REQ-N-004: [Ubiquitous] The text-to-PDF conversion shall read the statement text file in shared mode so that other jobs can read the statement text file at the same time.


### Open Questions

OQ-005: The rule states the browse option is set to Y on the PDF output request but does not state what behavior the browse option controls; what must the modernized PDF output provide to satisfy browse option Y? — Owner: statement operations team

OQ-006: The rule states the conversion runs after any statement-producing steps of the job but does not identify those earlier steps; which preceding processing must complete with return code 0 before the PDF conversion is permitted in the modernized flow? — Owner: batch operations team


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
