# Account Balance and Transaction Processing — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Account Data Multi-Format Export
As a batch operations team, I want every account in the account master data store exported into three differently shaped extracts so that downstream consumers receive account identification, status, balance, limit, date and cycle data in the format each one needs.

**Restart/Recovery:** Each extract is created new on every run. It is kept only when the run ends normally and is deleted when the run fails, so no partial extract survives a failed run.

### Requirements

REQ-F-001: [Ubiquitous] The system shall read the account master data store (AWS.M2.CARDDEMO.ACCTDATA.VSAM.KSDS) and create three new extracts from it: the account output file (AWS.M2.CARDDEMO.ACCTDATA.PSCOMP); the account array file (AWS.M2.CARDDEMO.ACCTDATA.ARRYPS); the account variable-length file (AWS.M2.CARDDEMO.ACCTDATA.VBPS).

REQ-F-002: [Event-driven] When an account has been successfully retrieved from the account master data store, the system shall populate an output account record by copying these values from the account: account identifier; active status; current balance; credit limit; cash credit limit; open date; expiration date; current-cycle credit; group identifier.

REQ-F-003: [Event-driven] When an account has been successfully retrieved, the system shall reformat the account's reissue date through the date formatting routine with input format type '2' and output format type '2', and store the returned date as the output account record's reissue date.

REQ-F-004: [Event-driven] When the account's current-cycle debit is zero while the output account record is being populated, the system shall set the output current-cycle debit to 2525.00.

REQ-F-005: [Event-driven] When an account has been read successfully, the system shall build an account balance array record by setting the array account identifier from the account identifier, and setting the cycle 1 balance and the cycle 2 balance to the account's current balance.

REQ-F-006: [Event-driven] When an account balance array record is built, the system shall set the cycle 1 debit to 1005.00, the cycle 2 debit to 1525.00, the cycle 3 balance to -1025.00 and the cycle 3 debit to -2500.00, and leave cycles 4 and 5 at their cleared values.

REQ-F-007: [Event-driven] When an account record has been read successfully, the system shall fill an account status extract record with the account identifier and active status.

REQ-F-008: [Event-driven] When an account record has been read successfully, the system shall fill an account balance extract record with the account identifier, current balance, credit limit and reissue year.


### Non-Functional Requirements

REQ-N-001: [Unwanted] If the export run fails, then the system shall delete each extract created by that run, so that only extracts from a run that ends normally are kept.

REQ-N-002: [Ubiquitous] The system shall read the account master data store in shared mode during the export.


### Open Questions

OQ-001: No assignment of the output current-cycle debit is described when the account's current-cycle debit is non-zero. Should the output current-cycle debit carry the account's actual debit in that case, or is the field left unset? — Owner: business analyst, account processing

OQ-002: The array record uses the fixed amounts 1005.00, 1525.00, -1025.00 and -2500.00 for cycle debits and balances. The output account record uses the fixed default debit 2525.00. Are these fixed figures required production business values, or are they test values that should not be carried forward? — Owner: business analyst, account processing

OQ-003: The reissue year in the account balance extract record is taken from a reissue date work field. Which part of the reissue date supplies the year, and is the year taken before or after the date reformatting? — Owner: business analyst, account processing

OQ-004: Date format types '2' (input) and '2' (output) are passed to the date formatting routine. What date layout does type '2' denote? — Owner: application architecture team


---


## 2. Monthly Account Interest Calculation and Posting
As a batch operations team, I want monthly interest computed from each transaction category balance, recorded as system-generated interest transactions, and posted to each account's current balance so that account balances include the interest accrued for the cycle.

**Restart/Recovery:** The system transaction file output is kept only when the run ends normally and is discarded if the run fails. Account records are rewritten in place during the run. No rule describes rollback of account updates already made when the run fails.

### Requirements

REQ-F-009: [Ubiquitous] The system shall run the interest posting batch for processing date '2022071800'. The batch shall read the category balance data store, the card xref data store and its alternate account path (xref account path file), the account master data store, and the disclosure group data store, and shall write a new system transaction file.

REQ-F-010: [State-driven] While category balance records remain to be processed (end indicator is not 'Y'), the system shall read the next category balance and process it if one was obtained.

REQ-F-011: [Event-driven] When the end of the category balances is reached, the system shall post the final account balance update for the last account processed and end the processing loop.

REQ-F-012: [Event-driven] When a category balance belongs to a different account than the last account processed and it is not the first account of the run, the system shall post the previous account's balance update.

REQ-F-013: [Event-driven] When a category balance belongs to a different account than the last account processed and it is the first account of the run (first-time flag 'Y'), the system shall set the first-time flag to 'N' without posting an account balance update.

REQ-F-014: [Event-driven] When a category balance belongs to a different account than the last account processed, the system shall reset the accumulated interest to 0 and record the new account as the last account processed. It shall then retrieve the account record from the account master data store keyed by the account id and the card cross-reference from the card xref data store keyed by the account id.

REQ-F-015: [Event-driven] When a category balance has been read for processing, the system shall build an interest-rate lookup key from the account's group, the category code, and the transaction type code, and retrieve the interest rate for that key from the disclosure group data store.

REQ-F-016: [Unwanted] If no interest rate record exists for the account's group, transaction type, and category, then the system shall replace the account group in the lookup key with 'DEFAULT' and retrieve the interest rate again.

REQ-F-017: [Unwanted] If the interest rate lookup using the 'DEFAULT' account group fails, then the system shall abend the run.

REQ-F-018: [Unwanted] If the original interest rate lookup returns a result other than found or not found, then the system shall set the result code to 12 and abend the run.

REQ-F-019: [State-driven] While the retrieved interest rate for a category balance is 0, the system shall compute no interest and write no interest transaction for that category balance.

REQ-F-020: [Event-driven] When a category balance has a non-zero interest rate, the system shall compute monthly interest as the category balance multiplied by the annual interest rate, divided by 1200. The system shall add the monthly interest to the account's accumulated interest.

REQ-F-021: [Event-driven] When monthly interest has been computed for a category balance, the system shall write an interest transaction to the system transaction file with these values: type '01'; category '05'; source 'System'; description 'Int. for a/c ' followed by the account id; amount equal to the monthly interest; merchant id 0; blank merchant name, city and zip; card number from the card cross-reference; and origination and processing timestamps set to the current timestamp.

REQ-F-022: [Ubiquitous] The system shall assign each interest transaction an id made of the run date followed by a running suffix that is incremented by 1 for each transaction written.

REQ-F-023: [Unwanted] If writing an interest transaction fails, then the system shall abend the run.

REQ-F-024: [Event-driven] When processing of an account's category balances is complete, the system shall set the account's current balance to the current balance plus the accumulated interest. The system shall also reset the current cycle credit and current cycle debit to 0 and rewrite the account record in the account master data store.

REQ-F-025: [Unwanted] If rewriting the account record in the account master data store fails, then the system shall abend the run.


### Non-Functional Requirements

REQ-N-003: [Ubiquitous] The system shall read the category balance data store, card xref data store, xref account path file, account master data store, and disclosure group data store in shared mode so that online users keep access during the run.

REQ-N-004: [Ubiquitous] The system shall retain the new system transaction file only when the run ends normally and shall discard it if the run fails, so that no partial system transaction output survives.


### Open Questions

OQ-005: The processing date '2022071800' is fixed in the run definition. Should the modernized run derive the processing date from the business calendar or from an operator-supplied parameter? — Owner: batch operations team

OQ-006: No rule states the length or field type of the transaction id, the run date portion, or the running suffix. What format and length constraints apply to the generated interest transaction id? — Owner: data architecture team

OQ-007: Account records are rewritten in the account master data store during the run, but the system transaction file is discarded on failure. On an abend, accounts already updated would keep posted interest with no matching surviving interest transactions. Should account updates and interest transaction writes be committed together, and how should a failed run be restarted without double-posting interest? — Owner: batch operations team

OQ-008: The run's documentation describes computing interest and fees, but the rules describe only interest computation. Is fee computation expected in this run? — Owner: business analyst, account processing


---


## 3. Daily Transaction Validation and Account Posting
As a batch operations team, I want each daily card transaction validated against the card cross-reference and account data, with valid transactions posted to category balances, account balances and the transaction master, and invalid transactions captured with a failure reason, so that account balances reflect the day's valid activity and rejected transactions can be investigated.

| Execution element | Legacy identifier |
|---|---|
| Batch trigger | POSTTRAN |
| Posting program | CBTRN02C |

**Restart/Recovery:** The daily rejects output is retained only when the run completes. If the run fails, that output is discarded. No rule describes rollback of updates already applied to the category balance data store, the account master file or the transaction master data store.

### Requirements

REQ-F-026: [Ubiquitous] The system shall process the daily transaction file (DALYTRAN) against the transaction master data store (TRANFILE), the card xref data store (XREFFILE), the account master file (ACCOUNT-FILE) and the category balance data store (TCATBALF), and shall write rejected transactions to a new daily rejects file (DALYREJS); the run is not gated by any condition and takes no parameter.

REQ-F-027: [State-driven] While daily transactions remain to be processed (end-of-file indicator is not 'Y'), the system shall read the next daily transaction, reset the validation failure reason to 0 and the failure description to blanks, and validate the transaction.

REQ-F-028: [Event-driven] When a daily transaction's validation failure reason is still 0 after validation, the system shall post the transaction.

REQ-F-029: [Event-driven] When a daily transaction's validation failure reason is not 0 after validation, the system shall add one to the reject count and write a reject record containing the full daily transaction data and a validation trailer holding the failure reason code and its description to the daily rejects file.

REQ-F-030: [Unwanted] If writing a reject record to the daily rejects file is not successful, the system shall end the run abnormally.

REQ-F-031: [Event-driven] When the end-of-file indicator becomes 'Y', the system shall stop processing daily transactions and close all files.

REQ-F-032: [Event-driven] When a daily transaction is validated, the system shall first look up the transaction's card number in the card xref data store, and shall perform the account lookup and account checks only when the validation failure reason is still 0 after the card lookup.

REQ-F-033: [Unwanted] If the transaction's card number is not found in the card xref data store, the system shall set the validation failure reason to 100 with description 'INVALID CARD NUMBER FOUND' and skip the account lookup and account checks.

REQ-F-034: [Unwanted] If no account exists in the account master file for the account identifier obtained from the card cross-reference, the system shall set the validation failure reason to 101 with description 'ACCOUNT RECORD NOT FOUND'.

REQ-F-035: [Complex] While the account is found, when the credit limit is less than the projected balance (current cycle credit minus current cycle debit plus the transaction amount), the system shall set the validation failure reason to 102 with description 'OVERLIMIT TRANSACTION', and shall leave the reason unchanged when the credit limit is greater than or equal to the projected balance.

REQ-F-036: [Complex] While the account is found, when the account expiration date is earlier than the date portion (first 10 characters) of the transaction's original timestamp, the system shall set the validation failure reason to 103 with description 'TRANSACTION RECEIVED AFTER ACCT EXPIRATION', and shall leave the reason unchanged when the expiration date is on or after the transaction date.

REQ-F-037: [Ubiquitous] The system shall perform the account expiration check after the credit limit check, so that reason 103 replaces reason 102 when both checks fail.

REQ-F-038: [Event-driven] When a transaction passes validation, the system shall post it in this order: update the transaction category balance; update the account; write the posted transaction.

REQ-F-039: [Event-driven] When a transaction passes validation, the system shall build the posted transaction from the daily transaction by copying the transaction identifier, type code, category code, source, description, amount, merchant identifier, merchant name, merchant city, merchant postal code, card number and original timestamp, and setting the processed timestamp to the current date and time.

REQ-F-040: [Event-driven] When a validated transaction's category balance is to be updated, the system shall look up the category balance data store using the cross-referenced account identifier, the transaction type code and the transaction category code, defaulting the create flag to 'N' and setting it to 'Y' when no record exists.

REQ-F-041: [Unwanted] If the category balance lookup returns any result other than record found or record not found, the system shall set the application result to 12 and end the run abnormally.

REQ-F-042: [Event-driven] When the create flag is 'Y', the system shall create a new category balance record holding the account identifier, transaction type code and category code, with a category balance equal to the transaction amount added to a zero starting balance, and shall end the run abnormally if the write is not successful.

REQ-F-043: [Event-driven] When the create flag is not 'Y', the system shall add the transaction amount to the existing category balance and rewrite the record in the category balance data store, and shall end the run abnormally if the rewrite is not successful.

REQ-F-044: [Unwanted] If the operation result preceding the category balance update is not successful, the system shall end the run abnormally.

REQ-F-045: [Event-driven] When a validated transaction is posted to its account, the system shall add the transaction amount to the account's current balance.

REQ-F-046: [Event-driven] When a validated transaction is posted to its account, the system shall add the transaction amount to the current cycle credit when the amount is zero or positive, or to the current cycle debit when the amount is negative, and rewrite the updated account to the account master file.

REQ-F-047: [Unwanted] If the account is not found when rewriting the updated account to the account master file, the system shall set the validation failure reason to 109 with description 'ACCOUNT RECORD NOT FOUND'.

REQ-F-048: [Event-driven] When a valid transaction has been posted to its account, the system shall write the posted transaction to the transaction master data store keyed by the transaction identifier.

REQ-F-049: [Unwanted] If writing the posted transaction to the transaction master data store is not successful, the system shall end the run abnormally.

REQ-F-050: [Event-driven] When the reject count is greater than 0 at end of run, the system shall set the job completion code to the warning value 4.

REQ-F-051: [Event-driven] When the reject count is 0 at end of run, the system shall leave the job completion code unchanged.


### Non-Functional Requirements

REQ-N-005: [Unwanted] If the run fails, the system shall discard the daily rejects output produced by that run so that no partial reject output survives a failed run, and shall retain it only when the run completes.

REQ-N-006: [Ubiquitous] The system shall access the transaction master data store, the card xref data store, the account master file and the category balance data store in shared mode during the run.


### Open Questions

OQ-009: Reason 109 is set when the account is not found during the account rewrite, but no rule states whether the transaction is then rejected, counted, or still written to the transaction master data store, and the category balance has already been updated by that point. What is the intended outcome? — Owner: business analyst, account posting

OQ-010: No rule describes rollback when the run ends abnormally after the category balance or account has been updated but before the posted transaction is written. Should the modernized system make the three posting updates for one transaction atomic, and how should restart avoid double-posting? — Owner: batch architecture team

OQ-011: The failure description for reason 101 is stated in one rule as 'ACCOUNT RECORD (ACCOUNT-FILE) NOT FOUND' and elsewhere as 'ACCOUNT RECORD NOT FOUND'; the same applies to reason 109. Which literal text is required in the reject trailer? — Owner: business analyst, transaction rejection

OQ-012: The job documentation describes the run as loading the daily transaction file, creating category balances and updating the transaction master. It is unconfirmed whether this documented scope fully matches the posting behavior specified here. — Owner: application SME


---


## 4. Account Update Session Flow
As an account maintenance operator, I want the account update function to route each interaction according to the key I press and the current update state so that I can select an account, edit it, confirm the changes, or start over.

### Requirements

REQ-F-052: [Event-driven] When PF3 is not pressed and either the account details are not yet fetched on a first entry or the function is reached from the main menu without the re-entry indicator, the system shall clear the screen state, display the account update screen for the operator to enter an account, and end the interaction.

REQ-F-053: [Event-driven] When the previous save completed ('C') or failed ('L' lock error or 'F' update failed), the system shall clear the screen state, the work areas and the selected account, mark the context as a first entry, display the account update screen afresh so that a new account can be chosen, and end the interaction.

REQ-F-054: [Event-driven] When the operator submits the screen and the request is not a PF3 exit, a first entry without fetched details, a main menu arrival without re-entry, or a step after a completed ('C') or failed ('L', 'F') save, the system shall capture the operator's screen entries, edit them, decide the next action from the update state and the key pressed, and display the account update screen with the result.

REQ-F-055: [Ubiquitous] The system shall accept Enter and PF3 as valid keys at any time, accept PF5 as valid only while changes are validated but not yet confirmed ('N'), and accept PF12 as valid only once account details have been fetched.

REQ-F-056: [Unwanted] If the operator presses a key that is not valid for the current update state, then the system shall treat the key as invalid and process the request as if Enter had been pressed.

REQ-F-057: [Event-driven] When the decision step finds the changes already committed ('C'), the system shall set the update state back to details shown ('S').


### Open Questions

OQ-013: One rule restarts the function when the previous save completed ('C'), while another rule has the decision step reset a committed ('C') state to details shown ('S'); it is unclear whether the decision-step behavior is reachable or which behavior should govern after a successful save. — Owner: product owner


---


## 5. Account Selection and Detail Retrieval
As an account maintenance operator, I want to enter an account number and have the related account and customer details retrieved so that I can review and edit them.

### Requirements

REQ-F-058: [Event-driven] When the operator submits an account number entry of '*' or blank, the system shall treat the account as not supplied and clear both the selected account and the new account identifier; otherwise the system shall take the entered number as the selected account and the new account identifier.

REQ-F-059: [State-driven] While account details are not yet fetched, the system shall interpret only the account number entry and stop input capture after it.

REQ-F-060: [State-driven] While account details are not yet fetched, when the operator submits the screen, the system shall mark input as valid initially, validate only the account number, clear the old account data, and edit no further fields.

REQ-F-061: [Unwanted] If no account number was entered while account details are not yet fetched, then the system shall set the return message to 'No input received'.

REQ-F-062: [Unwanted] If the account number is empty or blank, then the system shall flag an input error, mark the account filter blank, record 'Account number not provided' when no message is pending, set the session account identifier and the new account identifier to zero, and stop validation of the account.

REQ-F-063: [Unwanted] If the supplied account number is not numeric or equals zero, then the system shall flag an input error and record 'Account Number if supplied must be a 11 digit Non-Zero Number' when no message is pending.

REQ-F-064: [Event-driven] When the supplied account number is numeric and non-zero, the system shall mark the account filter valid ('1').

REQ-F-065: [Event-driven] When account details are not yet fetched or the operator presses PF12 to cancel changes, and the entered account number is valid ('1'), the system shall clear the return message and retrieve the account, its card cross-reference and its customer.

REQ-F-066: [Event-driven] When the retrieval triggered by a valid account number finds the customer in the customer data file, the system shall set the update state to show details ('S') so the fetched values are displayed for editing; otherwise the system shall leave the update state unchanged.

REQ-F-067: [Event-driven] When an account lookup is requested, the system shall clear the previous original-values snapshot and the information message, use the entered account identifier as the original account identifier and lookup key, and look up the card cross-reference, then the account, then the customer using the customer identifier obtained from the cross-reference.

REQ-F-068: [Unwanted] If the account filter is marked not ok after the cross-reference lookup, or the account-not-found message is set after the account read, or the customer-not-found message is set after the customer read, then the system shall stop retrieval at that point.

REQ-F-069: [Event-driven] When the card cross-reference is read from the account xref index file (CXACAIX) by account identifier and the record is found, the system shall carry the linked customer identifier forward as the current customer.

REQ-F-070: [Unwanted] If the card cross-reference record is not found, then the system shall mark the account filter not ok and, when no message is pending, set the message 'Account:<id> not found in Cross ref file.  Resp:<resp> Reas:<reason>'.

REQ-F-071: [Unwanted] If the card cross-reference read fails for any reason other than not found, then the system shall mark the account filter not ok and set the message 'File Error: READ on <file> returned RESP <resp>,RESP2 <reason>'.

REQ-F-072: [Event-driven] When the account is read from the account record file (ACCTDAT) by account identifier and the record is found, the system shall mark the account as found.

REQ-F-073: [Unwanted] If the account record is not found in the account record file, then the system shall mark the account filter not ok and, when no message is pending, set the message 'Account:<id> not found in Acct Master file.Resp:<resp> Reas:<reason>'.

REQ-F-074: [Unwanted] If the account record file read fails for any reason other than not found, then the system shall mark the account filter not ok and set a file error message containing the operation 'READ' and the account file name.

REQ-F-075: [Event-driven] When the customer is read from the customer data file (CUSTDAT) by the linked customer identifier and the record is found, the system shall mark the customer as found.

REQ-F-076: [Unwanted] If the customer record is not found in the customer data file, then the system shall capture the response details and, when no earlier message exists, record 'CustId:<id> not found in customer master.Resp: ... REAS:...'.

REQ-F-077: [Unwanted] If the customer data file read fails for any reason other than not found, then the system shall build a file error message from the operation 'READ', the store name and the response details.

REQ-F-078: [Event-driven] When the account and customer have both been retrieved, the system shall store as original values the account status, current balance, credit limit, cash credit limit, cycle credit, cycle debit and group identifier, and the open, expiry and reissue dates split into year (positions 1 through 4), month (positions 6 through 7) and day (positions 9 through 10).

REQ-F-079: [Event-driven] When the account and customer have both been retrieved, the system shall store as original values the customer identifier, SSN, FICO score, first, middle and last names, address lines 1-3, state, country, ZIP, both phone numbers, government identifier, EFT account identifier and primary card holder indicator, and the date of birth split into year, month and day in the same way as the account dates.


### Open Questions

OQ-014: When the customer is not found in the customer data file, the setting of a not-found indicator is disabled in the legacy logic, while retrieval stops only when a 'did not find customer' message is set; the intended stop condition and indicator for a missing customer must be confirmed. — Owner: product owner


---


## 6. Update Input Capture
As an account maintenance operator, I want my entries interpreted consistently, with '*' or blank meaning "not supplied", so that only the values I actually provide are staged as proposed changes.

### Requirements

REQ-F-080: [Event-driven] When the operator submits the account active status entry or the account group entry, the system shall mark the corresponding proposed value (new active status, new group identifier) as not supplied when the entry is '*' or blank, and otherwise stage the entered value as the proposed value.

REQ-F-081: [Event-driven] When the operator submits the year, month and day parts of the open date, the expiry date or the reissue date, the system shall interpret each part independently, marking the proposed part as not supplied when its entry is '*' or blank and otherwise staging the entered part for later date validation.

REQ-F-082: [Event-driven] When the operator submits the customer identifier, each of the three social security number parts (first three digits, middle two digits, last four digits), each of the date of birth parts (year, month, day) or the credit (FICO) score, the system shall mark each proposed value as not supplied when its entry is '*' or blank, and otherwise stage the entered value.

REQ-F-083: [Event-driven] When the operator submits the customer first name, middle name or last name, the system shall mark each proposed name as not supplied when its entry is '*' or blank, and otherwise stage the entered name for later alphabetic checks.

REQ-F-084: [Event-driven] When the operator submits address line one, address line two, the state abbreviation, the country code or the ZIP code, the system shall mark each proposed value as not supplied when its entry is '*' or blank, and otherwise stage the entered text as the proposed value.

REQ-F-085: [Event-driven] When the operator submits the customer city, the system shall mark the proposed address line three as not supplied when the city entry is '*' or blank, and otherwise stage the entered city as the proposed address line three.

REQ-F-086: [Event-driven] When the operator submits the area code, exchange and line number parts of phone number 1 and phone number 2, the system shall mark each proposed phone part as not supplied when its entry is '*' or blank, and otherwise stage the entered part for later phone validation.

REQ-F-087: [Complex] While the account details have already been fetched, when the operator submits the primary holder indicator, the government-issued identifier or the electronic funds transfer account identifier, the system shall mark each proposed value as not supplied when its entry is '*' or blank, and otherwise stage the entered value.

REQ-F-088: [Complex] While the account details have already been fetched, when the operator submits the current balance, current cycle credit, current cycle debit, credit limit or cash credit limit, the system shall treat an entry of '*' or blank as not supplied and clear that amount's edit text, and otherwise keep the entered text as the amount's edit text for later validation.

REQ-F-089: [Event-driven] When the staged edit text of the current balance, current cycle credit, current cycle debit, credit limit or cash credit limit is a valid currency-formatted number, the system shall convert it and store its numeric value as the proposed new amount.

REQ-F-090: [Unwanted] If the staged edit text of the current balance, current cycle credit, current cycle debit, credit limit or cash credit limit is not a valid currency-formatted number, then the system shall store no numeric value for that amount and retain only the raw text.


### Open Questions

OQ-015: The customer identifier is documented as not actually editable, yet the entered value is captured and compared during change detection; it must be confirmed whether the modernized screen should allow the customer identifier to be changed. — Owner: product owner


---


## 7. Change Detection
As an account maintenance operator, I want the system to determine whether my entries differ from the fetched values so that validation and confirmation occur only for real changes.

### Requirements

REQ-F-091: [Event-driven] When the proposed values are compared with the fetched values, the system shall start by assuming no change ('0') and mark that a change has occurred ('1') and stop comparing when any of the following account values differs: account identifier, current balance, credit limit, cash credit limit, open, expiry and reissue dates, cycle credit and cycle debit compared exactly; active status compared ignoring case; group identifier compared trimmed and ignoring case.

REQ-F-092: [Event-driven] When all account values match, the system shall mark that a change has occurred ('1') if any customer value differs, comparing customer identifier, first, middle and last names, address lines 1-3, state, country, ZIP, government identifier and primary holder indicator trimmed and ignoring case, and comparing each phone part, SSN, date of birth, EFT account identifier and FICO score exactly.

REQ-F-093: [Event-driven] When every proposed account and customer value equals the fetched value, the system shall record the message 'No change detected with respect to values fetched.'.

REQ-F-094: [State-driven] While account details have been fetched, when the operator's inputs are edited, the system shall record 'Details of selected account shown above', mark the account and customer as found, and mark the account filter valid before comparing the proposed values with the shown values.

REQ-F-095: [Event-driven] When the comparison finds no change ('0'), or the update state is awaiting confirmation ('N') or committed ('C'), the system shall clear all field validation flags and end the edit step without performing field edits or date validation.

REQ-F-096: [Event-driven] When the inputs are edited while account details have not been fetched, the system shall end the edit step without further checks.


---


## 8. Account and Customer Field Validation
As an account maintenance operator, I want each changed field validated by its type so that only well-formed account and customer data can be saved.

### Requirements

REQ-F-097: [Event-driven] When the operator has submitted changes that differ from the fetched details, the system shall set the update state to edit errors ('E') and validate each account and customer field under its display name, keeping each field's validation result so the screen can flag it.

REQ-F-098: [Ubiquitous] The system shall require 'Account Status' and 'Primary Card Holder' to be Y or N, 'Open Date', 'Expiry Date' and 'Reissue Date' to be valid dates, and 'Credit Limit', 'Cash Credit Limit', 'Current Balance', 'Current Cycle Credit Limit' and 'Current Cycle Debit Limit' to be supplied, valid signed amounts.

REQ-F-099: [Ubiquitous] The system shall check the SSN parts, require 'Date of Birth' to be a valid date and, when valid, not in the future, and require 'FICO Score' to be a required non-zero number of length 3 and, when valid, within range.

REQ-F-100: [Ubiquitous] The system shall require 'First Name' and 'Last Name' (length 25), 'City' (length 50) and 'Country' (length 3) to be supplied and letters only, 'Middle Name' (length 25) to be letters only if supplied, and 'Address Line 1' (length 50) to be supplied.

REQ-F-101: [Ubiquitous] The system shall require 'State' (length 2) to be letters and, when valid, a recognised state code, 'Zip' (length 5) and 'EFT Account Id' (length 10) to be required non-zero numbers, and 'Phone Number 1' and 'Phone Number 2' to be valid phone numbers.

REQ-F-102: [Ubiquitous] The system shall record a validation message only when no earlier message is pending, so that the first message recorded during an edit is the one returned to the operator.

REQ-F-103: [Unwanted] If the examined portion of a required alphabetic field is empty, blank or low-values, then the system shall flag an input error, mark the field blank, and record the message '<field> must be supplied.'.

REQ-F-104: [Unwanted] If a supplied required alphabetic field contains any character other than upper-case letters, lower-case letters and spaces, then the system shall flag an input error, mark the field not ok, and record the message '<field> can have alphabets only.'; otherwise the system shall mark the field valid.

REQ-F-105: [Event-driven] When an optional alphabetic field such as the middle name is validated, the system shall accept it as valid when it is empty, blank or only spaces, and otherwise flag an input error, mark it not valid ('0') and record '<field> can have alphabets only.' when it contains any character other than letters and spaces, marking it valid in all other cases.

REQ-F-106: [Unwanted] If a mandatory field is empty, blank or has zero length after trimming over its given length, then the system shall flag an input error, mark the field blank ('B') and record '<field name> must be supplied.'; otherwise the system shall mark the field valid.

REQ-F-107: [Unwanted] If a yes/no field is empty, blank or zero, then the system shall flag an input error, mark the field blank ('B') and record '<field name> must be supplied.'.

REQ-F-108: [Unwanted] If a yes/no field holds a value other than 'Y' or 'N', then the system shall flag an input error, mark the field not ok ('0'), record '<field name> must be Y or N.' and stop checking that indicator.

REQ-F-109: [Unwanted] If the entered amount text of the credit limit, cash credit limit, current balance, current cycle credit or current cycle debit is empty or blank, then the system shall flag an input error, mark the amount blank ('B') and record '<field> must be supplied.'.

REQ-F-110: [Unwanted] If the entered amount text of the credit limit, cash credit limit, current balance, current cycle credit or current cycle debit is not a valid signed currency number, then the system shall mark the amount not valid ('0') and record '<field> is not valid'; otherwise the system shall mark the amount valid.

REQ-F-111: [Unwanted] If the significant portion of a required numeric entry (FICO score length 3, ZIP code length 5, EFT account identifier length 10, SSN segments lengths 3, 2 and 4) is empty, blank or trims to zero length, then the system shall flag an input error, set the field's numeric status to blank ('B'), record '<field label> must be supplied.', and skip the remaining checks for that field.

REQ-F-112: [Unwanted] If a supplied required numeric entry contains any non-digit character within its significant length, then the system shall flag an input error, set the field's numeric status to not ok ('0'), record '<field label> must be all numeric.', and skip the remaining checks for that field.

REQ-F-113: [Unwanted] If a supplied, all-digit required numeric entry has a numeric value of 0, then the system shall flag an input error, set the field's numeric status to not ok ('0') and record '<field label> must not be zero.'.

REQ-F-114: [Event-driven] When a supplied, all-digit required numeric entry has a non-zero value, the system shall set the field's numeric status to valid.

REQ-F-115: [Event-driven] When the social security number is validated, the system shall check the first three digits as a required, non-zero, all-numeric value of length 3 labelled 'SSN: First 3 chars' and, only when that part is valid, flag an input error, mark the part not valid ('0') and record ': should not be 000, 666, or between 900 and 999' if the first part is 0, 666, or 900 through 999.

REQ-F-116: [Event-driven] When the social security number is validated, the system shall check the middle two digits labelled 'SSN 4th & 5th chars' (length 2) and the last four digits labelled 'SSN Last 4 chars' (length 4) each as required, non-zero numeric values, recording each result in that part's status.

REQ-F-117: [Unwanted] If the FICO score is below 300 or above 850, then the system shall flag an input error, mark the score not valid ('0') and record ': should be between 300 and 850'.

REQ-F-118: [Unwanted] If the customer's state code is not one of the 50 US states or 'DC', 'AS', 'GU', 'MP', 'PR' or 'VI', then the system shall flag an input error, mark the state not ok and record ': is not a valid state code'.

REQ-F-119: [Event-driven] When all individual field validations have completed, the system shall run the state and ZIP code consistency check only when both the state and the ZIP code passed their own checks.

REQ-F-120: [Unwanted] If the state code joined with the first two digits of the ZIP code is not in the list of valid state and ZIP prefix combinations (for example 'AA34', 'CA90', 'NY10', 'TX75', 'WY83'), then the system shall flag an input error, mark both the state and the ZIP code not valid ('0') and record 'Invalid zip code for state'.

REQ-F-121: [Event-driven] When all validations have completed, the system shall keep the update state in edit errors ('E') if any validation flagged an input error, and otherwise set the update state to validated and awaiting confirmation ('N').


### Open Questions

OQ-016: The state and ZIP prefix combination check is described in the legacy source as a crude edit based on USPS data, and only examples of valid combinations are stated; the complete authoritative combination list and whether a stricter ZIP validation is required must be confirmed. — Owner: data governance


---


## 9. Customer Phone Number Validation
As an account maintenance operator, I want each customer phone number checked part by part so that stored phone numbers are well-formed North American numbers.

### Requirements

REQ-F-122: [Event-driven] When a phone number is validated, having first been assumed invalid ('000'), and its area code and prefix are both blank or empty, and either the area code is blank or the line number is empty, the system shall accept the phone number as valid without further checks; otherwise the system shall continue with the area code, prefix and line number checks.

REQ-F-123: [Unwanted] If the phone area code is spaces or low-values, then the system shall flag an input error, mark the area code blank, record '<field>: Area code must be supplied.' when no message is set, and continue with the prefix check.

REQ-F-124: [Unwanted] If a supplied phone area code is not numeric, then the system shall flag an input error, mark the area code not valid, record '<field>: Area code must be A 3 digit number.' when no message is set, and continue with the prefix check.

REQ-F-125: [Unwanted] If the numeric phone area code equals 0, then the system shall flag an input error, mark the area code not valid, record '<field>: Area code cannot be zero' when no message is set, and continue with the prefix check.

REQ-F-126: [Event-driven] When a supplied, numeric, non-zero area code is checked against the fixed list of about 400 valid three-digit North America general-purpose area codes (beginning '201', '202', '203' and ending '985', '986', '989'), the system shall mark the area code valid when it is in the list, and otherwise flag an input error, mark the area code not valid, record '<field>: Not valid North America general purpose area code' when no message is set, and continue with the prefix check.

REQ-F-127: [Unwanted] If the phone prefix is blank or empty, then the system shall flag an input error, mark the prefix not supplied ('B'), record '<field name>: Prefix code must be supplied.' when no message is pending, and continue with the line-number check.

REQ-F-128: [Unwanted] If the entered phone prefix is not all numeric, then the system shall flag an input error, mark the prefix invalid ('0'), record '<field name>: Prefix code must be A 3 digit number.' when no message is pending, and continue with the line-number check.

REQ-F-129: [Unwanted] If the numeric phone prefix equals 0, then the system shall flag an input error, mark the prefix invalid ('0'), record '<field name>: Prefix code cannot be zero' when no message is pending, and continue with the line-number check.

REQ-F-130: [Event-driven] When the phone prefix is supplied, all numeric and non-zero, the system shall mark the prefix valid and continue with the line-number check.

REQ-F-131: [Unwanted] If the phone line-number segment is blank or empty, then the system shall flag an input error, mark the line number blank ('B'), record '<field>: Line number code must be supplied.' when no message is pending, and skip the remaining line-number checks.

REQ-F-132: [Unwanted] If the supplied phone line-number segment is not numeric, then the system shall flag an input error, mark the line number not ok ('0'), record '<field>: Line number code must be A 4 digit number.' when no message is pending, and skip the remaining line-number checks.

REQ-F-133: [Unwanted] If the numeric phone line-number value equals 0, then the system shall flag an input error, mark the line number not ok ('0') and record '<field>: Line number code cannot be zero' when no message is pending.

REQ-F-134: [Event-driven] When the phone line-number segment is supplied, numeric and non-zero, the system shall mark the line number valid.


### Open Questions

OQ-017: The blank-phone acceptance condition accepts a phone number whose area code and prefix are blank even when a line number has been entered (because a blank area code alone satisfies the second condition); it must be confirmed whether a partially entered phone number should be accepted as empty. — Owner: product owner

OQ-018: Only the first and last entries of the general-purpose area code list (about 400 codes) are stated; the complete authoritative list must be sourced for the modernized system. — Owner: data governance


---


## 10. Account and Customer Date Validation
As an account maintenance operator, I want the open, expiry, reissue and birth dates validated so that only real calendar dates are saved.

### Requirements

REQ-F-135: [Event-driven] When the account or customer details contain an unvalidated change, the system shall validate the proposed open date, expiry date, reissue date and customer date of birth, in that order, each through the full date edit.

REQ-F-136: [Ubiquitous] The system shall presume each date under edit invalid ('000') before any check and mark it valid only when every year, month and day component has been marked valid.

REQ-F-137: [Unwanted] If the year of the date being edited is empty or blank, then the system shall flag an input error, mark the year blank ('B'), record '<field> : Year must be supplied.' when no other message is pending, and skip the remaining year checks.

REQ-F-138: [Unwanted] If the supplied year of the date being edited is not numeric, then the system shall flag an input error, mark the year not valid ('0'), record '<field> must be 4 digit number.' when no other message is pending, and skip the remaining year checks.

REQ-F-139: [Event-driven] When a supplied numeric year is evaluated, the system shall mark the year valid when its century is 19 or 20, and otherwise flag an input error, mark the year not valid ('0'), record '<field> : Century is not valid.' when no other message is pending, and skip the rest of the year edit.

REQ-F-140: [Unwanted] If the month of the date being edited is blank or empty, then the system shall flag an input error, mark the month blank ('B'), record '<date name> : Month must be supplied.' when no earlier message is pending, and skip the remaining month checks.

REQ-F-141: [Unwanted] If the supplied month is not within 1 through 12, then the system shall flag an input error, mark the month not valid ('0'), record '<date name>: Month must be a number between 1 and 12.' when no earlier message is pending, and skip the remaining month checks.

REQ-F-142: [Event-driven] When a supplied month within 1 through 12 is checked for being a well-formed number, the system shall store its numeric value and mark the month valid when it is well-formed, and otherwise flag an input error, mark the month not valid ('0') and record '<date name>: Month must be a number between 1 and 12.' when no earlier message is pending.

REQ-F-143: [Unwanted] If the day of the date being edited is blank or unfilled, then the system shall flag an input error, mark the day blank ('B'), record '<field name> : Day must be supplied.' when no message is pending, and stop validating the day.

REQ-F-144: [Unwanted] If the supplied day is not numeric, then the system shall flag an input error, mark the day not ok ('0'), record '<field>:day must be a number between 1 and 31.' when no earlier message is pending, and skip the remaining day checks; otherwise the system shall convert the day to its numeric value.

REQ-F-145: [Unwanted] If the numeric day is not between 1 and 31, then the system shall flag an input error, mark the day not ok ('0'), record '<field>:day must be a number between 1 and 31.' when no earlier message is pending, and stop processing the day.

REQ-F-146: [Event-driven] When the day is supplied, numeric and within 1 through 31, the system shall mark the day valid.

REQ-F-147: [Unwanted] If the day is 31 and the month is not 1, 3, 5, 7, 8, 10 or 12, then the system shall flag an input error, mark the day and month not valid, record '<field name>:Cannot have 31 days in this month.' when no message is pending, and end the date edit.

REQ-F-148: [Unwanted] If the month is February (2) and the day is 30, then the system shall flag an input error, mark the day and month not valid, record '<field name>:Cannot have 30 days in this month.' when no message is pending, and end the date edit.

REQ-F-149: [Event-driven] When the month is February (2) and the day is 29, the system shall divide the four-digit year by 400 when the year within the century is 0 and by 4 otherwise, and accept the date when the remainder is zero.

REQ-F-150: [Unwanted] If a 29 February date yields a non-zero remainder in the leap-year test, then the system shall flag an input error, mark the day, month and year not valid, record '<field name>:Not a leap year.Cannot have 29 days in this month.' when no message is pending, and end the date edit.

REQ-F-151: [Unwanted] If the combined year, month and day status of the date is not all valid, then the system shall skip the remaining verification of that date, leaving the component failures already recorded as the outcome.

REQ-F-152: [Event-driven] When a date has passed the year, month, day and combination edits, the system shall clear the validation result and submit the full date to the date validation service with the format mask 'YYYYMMDD'.

REQ-F-153: [Unwanted] If the date validation service returns a non-zero severity, then the system shall flag an input error with the message '<field> validation error Sev code: <severity> Message code: <message code>'.

REQ-F-154: [Event-driven] When the date validation service returns, whether or not the severity is zero, the system shall mark the date status valid.

REQ-F-155: [Unwanted] If the entered date of birth is not earlier than today's date, then the system shall flag an input error, mark the day, month and year not ok, and record '<field>:cannot be in the future '.


### Open Questions

OQ-019: In the legacy logic the date status is marked valid even after the date validation service returns a non-zero severity (the error path jumps to the line that sets it), although an input error is also flagged; it must be confirmed whether the modernized system should treat such a date as invalid. — Owner: product owner

OQ-020: Only centuries 19 and 20 are accepted, as acknowledged in the legacy source; it must be confirmed whether dates outside 1900-2099 should be supported. — Owner: product owner

OQ-021: The month range check (1 through 12) runs before the check that the month text is a well-formed number; it must be confirmed whether this ordering is intended or whether numeric format should be checked first. — Owner: product owner


---


## 11. Date Validation Service
As a calling function, I want a date and format mask validated and a diagnostic message returned so that I can report precisely why a date is rejected.

### Requirements

REQ-F-156: [Ubiquitous] The system shall, for each request supplying a date value, a format mask and a result area, clear the result message and its tested-date part, run the date validation, and return the completed message containing the severity, the message number, the verdict text, the tested date and the mask used.

REQ-F-157: [Ubiquitous] The system shall submit the caller's date (as a 10-character length-prefixed string) and format mask to the date conversion service with a day-number output reset to 0 and a feedback area, and record the tested date, the mask used, the feedback severity and the message number in the result message.

REQ-F-158: [Event-driven] When the date conversion feedback token is all zeros (X'0000000000000000'), the system shall set the verdict text, limited to 15 characters, to 'Date is valid'.

REQ-F-159: [Unwanted] If the date conversion feedback reports insufficient data (X'000309CB59C3C5C5'), then the system shall set the verdict text to 'Insufficient'.

REQ-F-160: [Unwanted] If the date conversion feedback reports a bad date value (X'000309CC59C3C5C5'), then the system shall set the verdict text to 'Datevalue error'.

REQ-F-161: [Unwanted] If the date conversion feedback reports an invalid era (X'000309CD59C3C5C5'), then the system shall set the verdict text to 'Invalid Era    '.

REQ-F-162: [Unwanted] If the date conversion feedback reports an unsupported range (X'000309D159C3C5C5'), then the system shall set the verdict text to 'Unsupp. Range  '.

REQ-F-163: [Unwanted] If the date conversion feedback reports an invalid month (X'000309D559C3C5C5'), then the system shall set the verdict text to 'Invalid month  '.

REQ-F-164: [Unwanted] If the date conversion feedback reports that the format mask is an invalid picture string (X'000309D659C3C5C5'), then the system shall set the verdict text to 'Bad Pic String '.

REQ-F-165: [Unwanted] If the date conversion feedback reports non-numeric data (X'000309D859C3C5C5'), then the system shall set the verdict text to 'Nonnumeric data'.

REQ-F-166: [Unwanted] If the date conversion feedback reports that the year within the era is zero (X'000309D959C3C5C5'), then the system shall set the verdict text to 'YearInEra is 0 '.

REQ-F-167: [Unwanted] If the date conversion feedback matches neither the all-zero valid token nor any of the eight recognized error conditions, then the system shall set the verdict text to 'Date is invalid'.


---


## 12. Change Confirmation and Save
As an account maintenance operator, I want to confirm validated changes with PF5 and have them saved to the account and customer records only if no one else changed them so that updates are deliberate and do not overwrite concurrent work.

### Requirements

REQ-F-168: [Complex] While account details are shown for editing ('S'), when the edited input has no input error and changes were detected, the system shall set the update state to changes validated awaiting confirmation ('N').

REQ-F-169: [Complex] While account details are shown for editing ('S'), when an input error ('1') was found or the return message is 'No change detected with respect to values fetched.', the system shall keep the show-details state and show the details again.

REQ-F-170: [Event-driven] When the update state shows input edit errors ('E'), or validated changes await confirmation ('N') and PF5 was not pressed, the system shall leave the update state unchanged so the details are redisplayed with the outstanding errors or the pending confirmation request.

REQ-F-171: [Complex] While validated changes await confirmation ('N'), when the operator presses PF5, the system shall perform the save of the account and customer changes.

REQ-F-172: [Event-driven] When the save completes, the system shall set the update state to 'L' if the return message is 'Could not lock account record for update', to 'F' if it is 'Update of record failed', to 'S' if it is 'Record changed by some one else. Please review', and to 'C' otherwise.

REQ-F-173: [Unwanted] If any freshly locked account value (active status, current balance, credit limit, cash credit limit, cycle credit, cycle debit, open, expiry and reissue date parts, group identifier ignoring case) or customer value (names, address lines, state, country and government identifier ignoring case; ZIP, both phone numbers, SSN, birth date parts, EFT account, primary card holder indicator and FICO score exactly) differs from the value originally fetched, then the system shall record 'Record changed by some one else. Please review' and stop the save without rewriting.

REQ-F-174: [Event-driven] When the locked records match the originally fetched values, the system shall build the account update record from the new account identifier, active status, current balance, credit limit, cash credit limit, cycle credit, cycle debit and group identifier, with the open, expiry and reissue dates formatted as year '-' month '-' day.

REQ-F-175: [Event-driven] When the locked records match the originally fetched values, the system shall build the customer update record from the new customer identifier, names, three address lines, state, country, ZIP, SSN, government identifier, EFT account, primary holder indicator and FICO score, with both phone numbers formatted as '(' area code ')' exchange '-' line number and the date of birth as year '-' month '-' day.

REQ-F-176: [Event-driven] When the update records are prepared, the system shall rewrite the account record in the account record file and then the customer record in the customer data file.

REQ-F-177: [Unwanted] If the account rewrite or the customer rewrite fails, then the system shall record 'Update of record failed' and end the write processing, and a failed account rewrite shall leave the customer record not rewritten.


### Non-Functional Requirements

REQ-N-007: [Unwanted] If the account or customer record was changed by another party between the time it was fetched for editing and the time it is locked for saving, the system shall detect the difference by comparing the locked values with the originally fetched values and reject the stale write.

REQ-N-008: [Ubiquitous] The system shall rewrite the account record before the customer record and shall not attempt the customer rewrite when the account rewrite fails.


### Open Questions

OQ-022: When the account rewrite succeeds but the customer rewrite fails, no rule describes reversal of the account update, leaving a possible partial update; it must be confirmed whether both rewrites must succeed or fail together. — Owner: architecture team

OQ-023: The lock-error outcome ('Could not lock account record for update') is mapped to state 'L', but no rule describes how the account and customer records are locked or when that message is produced; the locking behavior must be specified. — Owner: architecture team


---


## 13. Account Update Screen Display and Messaging
As an account maintenance operator, I want the screen to show the right values and guidance for the current update state so that I always know what to do next.

### Requirements

REQ-F-178: [Event-driven] When the screen is prepared on first entry, the system shall show no account values.

REQ-F-179: [Event-driven] When the screen is prepared on a later interaction, the system shall show the account identifier field empty when the account identifier is zero and the account filter is valid, and otherwise show the entered account identifier.

REQ-F-180: [Event-driven] When the screen is prepared on a later interaction and details have not been fetched or the account identifier is zero, the system shall show all account and customer fields empty.

REQ-F-181: [Event-driven] When the screen is prepared on a later interaction with details fetched, the system shall show the original stored values when the update state is show details ('S') or any state other than 'E', 'N', 'C', 'L' or 'F', and show the newly entered values when the update state is 'E', 'N', 'C', 'L' or 'F'.

REQ-F-182: [Event-driven] When the original account details are to be shown, the system shall clear all field validation statuses and set the information message to 'Update account details presented above.'.

REQ-F-183: [Event-driven] When the original values are shown and the account or the customer was found, the system shall show the stored account status, the current balance, credit limit, cash credit limit, cycle credit and cycle debit as formatted currency, the open, expiry and reissue dates split into year, month and day, and the account group.

REQ-F-184: [Event-driven] When the original values are shown and the customer was found, the system shall show the customer identifier, the SSN split into 3, 2 and 4 digits, FICO score, birth date parts, names, address lines, state, ZIP, country, both phone numbers split into area code, prefix and line number (character positions 2-4, 6-8 and 10-13), government identifier, EFT account identifier and primary holder indicator.

REQ-F-185: [Event-driven] When the context indicates first entry into the account update function, the system shall set the information message to 'Enter or update id of account to update', whatever the update state.

REQ-F-186: [Event-driven] When the operator is not on first entry and account details have not yet been fetched, the system shall set the information message to 'Enter or update id of account to update'.

REQ-F-187: [Event-driven] When the operator is not on first entry, details are fetched, and the update state is show details ('S') or changes not ok ('E'), the system shall set the information message to 'Update account details presented above.'.

REQ-F-188: [Event-driven] When the operator is not on first entry and the update state is validated but not confirmed ('N'), the system shall set the information message to 'Changes validated.Press F5 to save'.

REQ-F-189: [Event-driven] When the operator is not on first entry and the update state is changes okayed and done ('C'), the system shall set the information message to 'Changes committed to database'.

REQ-F-190: [Unwanted] If the operator is not on first entry and the update state is lock error ('L') or update failed ('F'), then the system shall set the information message to 'Changes unsuccessful. Please try again'.

REQ-F-191: [Event-driven] When none of the other message cases apply and no information message has been set, the system shall set the information message to 'Enter or update id of account to update', keeping any information message already set.

REQ-F-192: [Ubiquitous] The system shall show the resulting information message in the screen's information message area and the return message in the screen's error message area.


---


## 14. Account and Customer Update Request Handling
As an account maintenance operator, I want my submitted account update entries to be captured, validated and either redisplayed or held for confirmation so that only checked changes to account and customer details proceed.

### Requirements

REQ-F-193: [Event-driven] When the operator submits the account update screen and the key is not PF3, the request is not a first entry without fetched details, the request is not an arrival from the menu without re-entry, and the change action is neither 'C' (done) nor 'L' or 'F' (failed), the system shall capture the operator's entries, then validate them, and then decide the next action from the resulting update state.

REQ-F-194: [Event-driven] When details were fetched, PF12 was not pressed, and the change action is 'E' (edit errors), the system shall take no update action so that the details are shown again for correction.

REQ-F-195: [Event-driven] When details were fetched, PF12 was not pressed, the change action is 'N' (validated, awaiting confirmation), and PF5 was not pressed, the system shall take no update action so that the details are shown again for confirmation.

REQ-F-196: [Event-driven] When the operator submits the account update screen, the system shall clear the new details area before capturing any entries.

REQ-F-197: [Event-driven] When the entered account number is '*' or blank, the system shall treat the account as not supplied and clear both the selected account and the new account identifier; otherwise the system shall take the entered number as both the selected account and the new account identifier.

REQ-F-198: [State-driven] While account details have not yet been fetched, the system shall capture only the account number and stop capturing further fields.


---


## 15. Capture of Entered Account and Customer Values
As an account maintenance operator, I want '*' or blank entries treated as "not supplied" and other entries staged as proposed values so that I can indicate which values I am providing.

### Requirements

REQ-F-199: [Event-driven] When the operator submits the account active status, the system shall clear the proposed new active status to not supplied when the entry is '*' or blank, and otherwise stage the entered status as the proposed value for later checking as a Y/N answer.

REQ-F-200: [Event-driven] When the operator submits the account open date as year, month and day, the system shall clear each proposed open date part to not supplied when its entry is '*' or blank, and otherwise stage the entered part for later validation as a full date.

REQ-F-201: [Event-driven] When the operator submits the account expiry date as year, month and day, the system shall clear each proposed expiration date part to not supplied when its entry is '*' or blank, and otherwise stage the entered part for later date validation.

REQ-F-202: [Event-driven] When the operator submits the card reissue date as year, month and day, the system shall clear each proposed reissue date part to not supplied when its entry is '*' or blank, and otherwise stage the entered part for later date validation.

REQ-F-203: [Event-driven] When the operator submits the account group, the system shall clear the proposed group identifier to not supplied when the entry is '*' or blank, and otherwise stage the entered group as the proposed new account group.

REQ-F-204: [Event-driven] When the operator submits the credit limit, the system shall treat a '*' or blank entry as not supplied and leave the staged credit limit empty; otherwise the system shall stage the entered text.

REQ-F-205: [Complex] While the account details have been fetched, when the operator has entered a credit limit that is not '*' and not blank and the entry is a valid currency-formatted number, the system shall store its numeric value as the new credit limit; when the entry is not a valid currency number, the system shall leave the numeric credit limit unset so that the later signed-amount check rejects it.

REQ-F-206: [Event-driven] When the operator submits the cash credit limit, the system shall treat a '*' or blank entry as not supplied and leave the staged cash credit limit empty; otherwise the system shall stage the entered text.

REQ-F-207: [Complex] While the account details have been fetched, when the operator has entered a cash credit limit that is not '*' and not blank and the entry is a valid currency-formatted number, the system shall store its numeric value as the new cash credit limit; when the entry is not a valid currency number, the system shall leave the numeric value unset.

REQ-F-208: [Event-driven] When the operator submits the current balance, the system shall treat a '*' or blank entry as not supplied and leave the staged balance empty; otherwise the system shall stage the entered text.

REQ-F-209: [Complex] While the account details have been fetched, when the operator has entered a current balance that is not '*' and not blank and the entry is a valid currency-formatted number, the system shall store its numeric value as the new current balance; when the entry is not a valid currency number, the system shall leave the numeric balance unset.

REQ-F-210: [Event-driven] When the operator submits the current cycle credit, the system shall treat a '*' or blank entry as not supplied and leave the staged cycle credit empty; otherwise the system shall stage the entered text.

REQ-F-211: [Complex] While the account details have been fetched, when the operator has entered a current cycle credit that is not '*' and not blank and the entry is a valid currency-formatted number, the system shall store its numeric value as the new current cycle credit; when the entry is not a valid currency number, the system shall leave the numeric value unset.

REQ-F-212: [Event-driven] When the operator submits the current cycle debit, the system shall treat a '*' or blank entry as not supplied and leave the staged cycle debit empty; otherwise the system shall stage the entered text.

REQ-F-213: [Complex] While the account details have been fetched, when the operator has entered a current cycle debit that is not '*' and not blank and the entry is a valid currency-formatted number, the system shall store its numeric value as the new current cycle debit; when the entry is not a valid currency number, the system shall leave the numeric value unset.

REQ-F-214: [Event-driven] When the customer identifier entry is '*' or blank, the system shall clear the proposed customer identifier to not supplied; otherwise the system shall stage the entered identifier for use when comparing old and new customer details.

REQ-F-215: [Event-driven] When the operator submits the customer first, middle and last names, the system shall clear each proposed name to not supplied when its entry is '*' or blank, and otherwise stage the entered name for later alphabetic checks.

REQ-F-216: [Event-driven] When the operator submits the social security number as first three digits, middle two digits and last four digits, the system shall clear each proposed part to not supplied when its entry is '*' or blank, and otherwise stage the entered part for later numeric and range checks.

REQ-F-217: [Event-driven] When the operator submits the customer date of birth as year, month and day, the system shall clear each proposed part to not supplied when its entry is '*' or blank, and otherwise stage the entered part for later validation as a date that is not in the future.

REQ-F-218: [Event-driven] When the operator submits the customer credit (FICO) score, the system shall clear the proposed FICO score to not supplied when the entry is '*' or blank, and otherwise stage the entered score for later required, numeric and range checks.

REQ-F-219: [Event-driven] When the operator submits address line one, the system shall mark the proposed address line one as not supplied when the entry is '*' or blank, and otherwise stage the entered text as the proposed address line one.

REQ-F-220: [Event-driven] When the operator submits address line two, the system shall mark the proposed address line two as not supplied when the entry is '*' or blank, and otherwise stage the entered text as the proposed address line two.

REQ-F-221: [Event-driven] When the operator submits the customer city, the system shall mark the proposed address line three as not supplied when the entry is '*' or blank, and otherwise stage the entered city as the proposed address line three.

REQ-F-222: [Event-driven] When the operator submits the state abbreviation, the system shall mark the proposed state code as not supplied when the entry is '*' or blank, and otherwise stage the entered abbreviation as the proposed state code.

REQ-F-223: [Event-driven] When the operator submits the country code, the system shall mark the proposed country code as not supplied when the entry is '*' or blank, and otherwise stage the entered code as the proposed country code.

REQ-F-224: [Event-driven] When the operator submits the ZIP code, the system shall mark the proposed ZIP code as not supplied when the entry is '*' or blank, and otherwise stage the entered ZIP code as the proposed ZIP code.

REQ-F-225: [Event-driven] When the operator submits the two customer phone numbers, each as area code, exchange and line number, the system shall clear each proposed phone part to not supplied when its entry is '*' or blank, and otherwise stage the entered part for later phone validation.

REQ-F-226: [Event-driven] When the operator submits the government-issued identifier, the system shall clear the proposed government identifier to not supplied when the entry is '*' or blank, and otherwise stage the entered identifier.

REQ-F-227: [Event-driven] When the operator submits the electronic funds transfer account, the system shall clear the proposed funds transfer account to not supplied when the entry is '*' or blank, and otherwise stage the entered account for later required and numeric checks.

REQ-F-228: [Event-driven] When the operator submits the primary account holder indicator, the system shall clear the proposed indicator to not supplied when the entry is '*' or blank, and otherwise stage the entered indicator for later checking as a Y/N answer.


### Open Questions

OQ-024: The customer identifier is documented as not actually editable, yet entered values are staged and compared as changes. Should the modernized system allow the customer identifier to be changed on this function? — Owner: business analyst


---


## 16. Change Detection and Validation Gating
As an account maintenance operator, I want the system to detect whether I actually changed anything and to validate only fresh changes so that unchanged or already-confirmed data is not re-edited.

### Requirements

REQ-F-229: [Ubiquitous] The system shall start change detection assuming no changes found ('0') and mark a change as occurred ('1') when any compared value differs, stopping at the first account-data difference before comparing customer data.

REQ-F-230: [Ubiquitous] The system shall compare account identifier, current balance, credit limit, cash credit limit, open, expiry and reissue dates, current cycle credit and current cycle debit for exact equality, the active status ignoring case, and the group identifier after trimming and ignoring case.

REQ-F-231: [Ubiquitous] The system shall compare customer identifier, first, middle and last names, address lines one to three, state, country, ZIP code, government identifier and primary holder indicator trimmed and case-insensitively, and phone parts, social security number, date of birth, funds transfer account and FICO score for exact equality.

REQ-F-232: [Event-driven] When inputs are edited while account details have not been fetched, the system shall end the edit step without further checks.

REQ-F-233: [Event-driven] When the change comparison finds no changes ('0'), or the change action is 'N' (validated, awaiting confirmation) or 'C' (already applied), the system shall end the edit step without validating fields or dates.

REQ-F-234: [Event-driven] When details have been fetched, a change was found, and the change action is neither 'N' nor 'C', the system shall start validation assuming input is fine ('0') and provisionally mark the change as having edit errors ('E') before running the detailed field checks.

REQ-F-235: [State-driven] While a provisionally erroneous change ('E') is being validated, the system shall validate in this order: active status as Y/N; open, expiry and reissue dates as valid dates; credit limit, cash credit limit, current balance, cycle credit and cycle debit as signed amounts; social security number; date of birth as a valid date and, only when valid, not in the future; FICO score as numeric, required, length 3 and, only when valid, within range.

REQ-F-236: [State-driven] While a provisionally erroneous change ('E') is being validated, the system shall then validate first and last names as alphabetic, required, length 25; middle name as optional alphabetic, length 25; address line one as mandatory, length 50; state as alphabetic, required, length 2 and, only when alphabetic, a known state code; ZIP as numeric, required, length 5; city (address line three) as alphabetic, required, length 50; country as alphabetic, required, length 3; phone 1 and phone 2 as valid US phone numbers; funds transfer account as numeric, required, length 10; primary holder indicator as Y/N.

REQ-F-237: [Event-driven] When all individual field validations have completed and both the state and the ZIP code passed their own checks, the system shall run the state and ZIP prefix combination check.

REQ-F-238: [Event-driven] When all validations have completed and any validation flagged an input error ('1'), the system shall keep the change in the edit-errors state ('E').

REQ-F-239: [Event-driven] When all validations have completed and no validation flagged an input error, the system shall mark the change as validated and awaiting the operator's confirmation ('N').


---


## 17. Field-Level Validation Rules
As an account maintenance operator, I want each entered value checked against its business rule so that invalid account and customer data is rejected.

### Requirements

REQ-F-240: [Unwanted] If a mandatory value, checked over its given length, is not supplied, spaces, or empty after trimming, then the system shall flag the input as in error.

REQ-F-241: [Unwanted] If a yes/no value is not supplied, spaces or zeros, or is not one of 'Y' or 'N', then the system shall flag the input as in error; only 'Y' and 'N' pass.

REQ-F-242: [Unwanted] If a required alphabetic value is not supplied, spaces or empty, then the system shall flag the input as in error and mark the value blank ('B').

REQ-F-243: [Unwanted] If a required alphabetic value contains any character other than letters A-Z, a-z and spaces, then the system shall flag the input as in error and mark the value invalid ('0'); otherwise the system shall mark it valid.

REQ-F-244: [Unwanted] If an optional alphabetic value is supplied and contains any character other than letters A-Z, a-z and spaces, then the system shall flag the input as in error; a blank or empty value shall be accepted without further checks.

REQ-F-245: [Unwanted] If a required numeric value is blank or empty, then the system shall flag the input as in error and mark the value blank ('B').

REQ-F-246: [Unwanted] If a required numeric value is not all digits or its numeric value is zero, then the system shall flag the input as in error and mark the value invalid ('0'); otherwise the system shall mark it valid.

REQ-F-247: [Unwanted] If a monetary amount is not supplied (including amounts the operator marked as not supplied), spaces, or not a valid currency-formatted number, then the system shall flag the input as in error.

REQ-F-248: [Event-driven] When validating each of the primary and secondary phone numbers, if the area code and prefix are both blank or not supplied, and either the area code is blank or the line number is not supplied, the system shall treat the phone number as not supplied, raise no error, and skip the remaining phone checks; otherwise the system shall proceed to validate the area code.

REQ-F-249: [Unwanted] If the phone area code is blank or not supplied, not all digits, zero, or its trimmed value is not in the valid general-purpose US area code list (codes such as 201, 202, ... through 989), then the system shall flag the input as in error, skip the remaining area code checks, and continue with the phone prefix check.

REQ-F-250: [Unwanted] If the phone prefix is blank or not supplied, not all digits, or zero, then the system shall flag the input as in error, skip the remaining prefix checks, and continue with the phone line number check.

REQ-F-251: [Unwanted] If the phone line number is blank or not supplied, not all digits, or zero, then the system shall flag the input as in error and end validation of that phone number; a line number passing all three checks raises no error.

REQ-F-252: [Unwanted] If social security number part 1 is not a required non-zero numeric value of length 3, or is one of the disallowed values 0, 666, or 900 through 999, then the system shall flag the input as in error.

REQ-F-253: [Unwanted] If social security number part 2 is not a required non-zero numeric value of length 2, or part 3 is not a required non-zero numeric value of length 4, then the system shall flag the input as in error.

REQ-F-254: [Unwanted] If the state code is not one of 'AL','AK','AZ','AR','CA','CO','CT','DE','FL','GA','HI','ID','IL','IN','IA','KS','KY','LA','ME','MD','MA','MI','MN','MS','MO','MT','NE','NV','NH','NJ','NM','NY','NC','ND','OH','OK','OR','PA','RI','SC','SD','TN','TX','UT','VT','VA','WA','WV','WI','WY','DC','AS','GU','MP','PR','VI', then the system shall flag the input as in error and mark the state invalid ('0').

REQ-F-255: [Unwanted] If the four-character key formed from the state code plus the first two ZIP code digits is not in the valid state/ZIP-prefix list (e.g. AA34, CA90 ... WY83), then the system shall flag the input as in error.

REQ-F-256: [Unwanted] If the FICO score is below 300 or above 850, then the system shall flag the input as in error.

REQ-F-257: [Unwanted] If the date of birth is today or later (the current date's day count is not strictly greater than the birth date's day count), then the system shall flag the input as in error.


### Open Questions

OQ-025: The full valid general-purpose US area code list is described only as running from '201', '202' through '989'; the complete authoritative list must be supplied. — Owner: business analyst

OQ-026: The valid state/ZIP-prefix list is described only by examples ('AA34', 'CA90' through 'WY83') and documented as a crude check based on postal service data; the complete list and whether it should be replaced by a more precise check must be confirmed. — Owner: business analyst

OQ-027: The social security number rule states that parts 2 and 3 are checked "in that same case" as part 1 being valid; confirm whether parts 2 and 3 are validated only when part 1 passes its base check or always. — Owner: business analyst

OQ-028: The blank-phone skip condition, as coded, requires area code and prefix blank and either the area code blank or the line number not supplied; confirm whether the intended rule is that all three parts must be blank to treat the phone as not supplied. — Owner: business analyst


---


## 18. Account and Customer Date Validation
As an account maintenance operator, I want the open, expiry, reissue and birth dates checked for real calendar validity so that impossible dates are rejected.

### Requirements

REQ-F-258: [Event-driven] When the account or customer details contain a fresh, unvalidated change, the system shall validate the new open date, expiry date, reissue date and customer date of birth, in that order, each through the full date edit.

REQ-F-259: [Ubiquitous] The system shall begin each date edit by marking the date invalid ('000').

REQ-F-260: [Unwanted] If the year is not supplied or blank, then the system shall flag the input as in error, mark the year blank ('B'), and end the year edit.

REQ-F-261: [Unwanted] If the year is not numeric or its century is neither 19 nor 20, then the system shall flag the input as in error and mark the year invalid ('0'); otherwise the system shall mark the year valid.

REQ-F-262: [Unwanted] If the month is not supplied or blank, then the system shall flag the input as in error, mark the month blank ('B'), and end the month edit.

REQ-F-263: [Unwanted] If the month is outside 1 through 12 or not numeric, then the system shall flag the input as in error and mark the month invalid ('0'); otherwise the system shall mark the month valid.

REQ-F-264: [Unwanted] If the day is not supplied or blank, then the system shall flag the input as in error, mark the day blank ('B'), and end the day edit.

REQ-F-265: [Unwanted] If the day is not numeric or outside 1 through 31, then the system shall flag the input as in error and mark the day invalid ('0'); otherwise the system shall mark the day valid.

REQ-F-266: [Unwanted] If the day is 31 and the month is not one of 1, 3, 5, 7, 8, 10, 12, then the system shall flag the input as in error, mark both the day and the month invalid, and stop validating that date.

REQ-F-267: [Unwanted] If the month is 2 (February) and the day is 30, then the system shall flag the input as in error, mark the day and month invalid, and stop validating that date.

REQ-F-268: [Event-driven] When the month is 2 (February) and the day is 29, the system shall divide the four-digit year by 400 when the year within the century is 0, or by 4 otherwise, and accept the date when the remainder is zero.

REQ-F-269: [Unwanted] If the month is 2 (February), the day is 29, and the leap-year division leaves a non-zero remainder, then the system shall flag the input as in error, mark the day, month and year invalid, and stop validating that date.

REQ-F-270: [Unwanted] If the combined year, month and day status, which starts each date edit as invalid ('000'), is not all-valid, then the system shall skip the remaining verification of that date, leaving the component failures already recorded as the outcome.

REQ-F-271: [Event-driven] When a date has passed the year, month, day and combination checks, the system shall clear the validation result and submit the date to the date validation service with the format mask 'YYYYMMDD'.

REQ-F-272: [Unwanted] If the date validation service returns a non-zero severity, then the system shall flag the input as in error.

REQ-F-273: [Event-driven] When the date validation service has responded, the system shall mark the date valid regardless of the returned severity.


### Open Questions

OQ-029: After the date validation service responds, the date is marked valid even when a non-zero severity flagged an input error; confirm whether the date status should instead remain invalid in that case (this affects whether the date of birth future check runs). — Owner: business analyst


---


## 19. Date Validation Service
As a calling function, I want a date checked against a supplied format mask and a diagnostic message returned so that I can determine whether the date is valid and why not.

### Requirements

REQ-F-274: [Ubiquitous] The system shall, for each request, accept a date value, a format mask and a result area, clear the validation message and blank its tested-date part, run the date validation, and return the completed message holding the severity, message number, verdict text, tested date and mask used in the caller's result area.

REQ-F-275: [Ubiquitous] The system shall treat the caller's date and mask as 10-character values, record them in the message as the tested date and mask used, reset the output day number to 0, and convert the date to a day number against the mask with a feedback result.

REQ-F-276: [Ubiquitous] The system shall, after conversion, overwrite the tested date in the message with the whole submitted date string and copy the conversion feedback severity and message number into the message.

REQ-F-277: [Event-driven] When the conversion feedback token is all zeros (X'0000000000000000'), the system shall set the verdict text, limited to 15 characters, to 'Date is valid'.

REQ-F-278: [Unwanted] If the conversion feedback reports insufficient data (X'000309CB59C3C5C5'), then the system shall set the verdict text to 'Insufficient'.

REQ-F-279: [Unwanted] If the conversion feedback reports a bad date value (X'000309CC59C3C5C5'), then the system shall set the verdict text to 'Datevalue error'.

REQ-F-280: [Unwanted] If the conversion feedback reports an invalid era (X'000309CD59C3C5C5'), then the system shall set the verdict text to 'Invalid Era    '.

REQ-F-281: [Unwanted] If the conversion feedback reports an unsupported range (X'000309D159C3C5C5'), then the system shall set the verdict text to 'Unsupp. Range  '.

REQ-F-282: [Unwanted] If the conversion feedback reports an invalid month (X'000309D559C3C5C5'), then the system shall set the verdict text to 'Invalid month  '.

REQ-F-283: [Unwanted] If the conversion feedback reports that the format mask is an invalid picture string (X'000309D659C3C5C5'), then the system shall set the verdict text to 'Bad Pic String '.

REQ-F-284: [Unwanted] If the conversion feedback reports non-numeric data (X'000309D859C3C5C5'), then the system shall set the verdict text to 'Nonnumeric data'.

REQ-F-285: [Unwanted] If the conversion feedback reports that the year within the era is zero (X'000309D959C3C5C5'), then the system shall set the verdict text to 'YearInEra is 0 '.

REQ-F-286: [Unwanted] If the conversion feedback matches none of the all-zero valid token or the eight recognized error conditions, then the system shall set the verdict text to 'Date is invalid'.


---


## 20. Account and Customer Profile View
As an operator, I want to enter an account number and view the account and its linked customer profile so that I can review account status, balances, limits, dates and customer identity and contact details in one place.

### Requirements

REQ-F-287: [Complex] While the exit key (F3) was not pressed, when the account view is entered for the first time, the system shall display the account view screen so the operator can enter an account number, and then end the interaction.

REQ-F-288: [Event-driven] When the operator presses the exit key (F3), the system shall transfer control, together with the shared session context, to the destination named in the session context and end the account view without further processing.

REQ-F-289: [Complex] While the exit key (F3) was not pressed, when the account view is re-entered, the system shall edit the entered account number.

REQ-F-290: [Unwanted] If the edit of the entered account number results in an input error, then the system shall redisplay the account view screen with the error message.

REQ-F-291: [Event-driven] When the edit of the entered account number succeeds, the system shall retrieve the cross-reference, account and customer details and display the account view screen with the results.

REQ-F-292: [Unwanted] If an input error is still flagged after the re-entry processing completes, then the system shall redisplay the account view screen.

REQ-F-293: [Event-driven] When the account number is edited, the system shall treat the input as valid until an edit fails, treat an entered account number of '*' or blank as no account supplied and clear the account id, and otherwise stage the entered value as the account id for validation.

REQ-F-294: [Event-driven] When the account edit completes and no account was entered, the system shall set the return message to 'No input received'.

REQ-F-295: [Unwanted] If no account number was supplied, then the system shall flag an input error, mark the account as blank, set the return message to 'Account number not provided' when no message is already set, reset the selected account id to zero, and stop the account edit.

REQ-F-296: [Unwanted] If the account number is not numeric or equals zero, then the system shall flag an input error, mark the account invalid, set the return message to 'Account Filter must  be a non-zero 11 digit number' when no message is already set, and reset the selected account id to zero.

REQ-F-297: [Event-driven] When the account number is numeric and non-zero, the system shall store it as the selected account id and mark the account valid.

REQ-F-298: [Event-driven] When a valid account number has been entered, the system shall clear the info message and, using the selected account id as the lookup key, look up the card cross-reference first, then the account, then the customer using the customer id obtained from the cross-reference.

REQ-F-299: [Unwanted] If the account filter is invalid after the card cross-reference lookup, the system shall stop the retrieval without reading the account master or the customer master; if the return message holds 'Did not find this account in account master file' after the account master lookup, the system shall stop the retrieval without reading the customer master.

REQ-F-300: [Event-driven] When the card cross-reference record for the account is found in the account xref index file (CXACAIX) by account id, the system shall set the selected customer id to the customer id from that record.

REQ-F-301: [Unwanted] If the account is not found in the account xref index file, then the system shall mark the account invalid and, when no message is already set, set the return message to 'Account:' followed by the account id, ' not found in Cross ref file.  Resp:' and the response codes with ' Reas:'.

REQ-F-302: [Event-driven] When the account record is found in the account record file (ACCTDAT) by account id, the system shall mark the account as found, making its details eligible for display.

REQ-F-303: [Unwanted] If the account is not found in the account record file, then the system shall mark the account invalid and, when no message is already set, set the return message to 'Account:' followed by the account id, ' not found in Acct Master file.Resp:' and the response codes with ' Reas:'.

REQ-F-304: [Event-driven] When the customer record is found in the customer data file (CUSTDAT) by customer id, the system shall mark the customer as found, making the customer details eligible for display.

REQ-F-305: [Unwanted] If the customer is not found in the customer data file, then the system shall record the response codes and, when no message is already set, set the return message to 'CustId:' followed by the customer id, ' not found in customer master.Resp: ' and the codes with ' REAS:', without changing the account valid/invalid flag.

REQ-F-306: [Event-driven] When the account view screen values are prepared and no caller data exists, the system shall set the info message to 'Enter or update id of account to display'.

REQ-F-307: [Event-driven] When the account view screen values are prepared and caller data exists, the system shall show the account number field blank when no account was entered, and otherwise show the entered account id.

REQ-F-308: [Event-driven] When caller data exists and the account was found in the account record file or the customer was found in the customer data file, the system shall show the account active status, current balance, credit limit, cash credit limit, current cycle credit, current cycle debit, open date, expiration date, reissue date and group id.

REQ-F-309: [Event-driven] When the customer was found in the customer data file, the system shall show the customer id; Social Security number formatted as three digits, '-', two digits, '-', four digits (NNN-NN-NNNN); FICO score; date of birth; first, middle and last names; address lines 1 and 2; address line 3 in the city field; state; ZIP; country; both phone numbers; government-issued id; EFT account id; and primary cardholder indicator.

REQ-F-310: [Event-driven] When the screen messages are prepared, the system shall default the info message to 'Enter or update id of account to display' when no info message is set, show the current return message in the error message area, and show the info message in the info area.


### Open Questions

OQ-030: Retrieval stops after the account lookup only when the return message holds 'Did not find this account in account master file', but the account-not-found path sets the message 'Account: … not found in Acct Master file.Resp: …'; it is unclear whether retrieval of the customer is intended to stop when the account is not found. — Owner: business analyst

OQ-031: Account details are shown when either the account or the customer was found; confirm whether account details should be displayed when only the customer was found and the account was not. — Owner: business analyst

OQ-032: When no account is entered, both 'No input received' and 'Account number not provided' can be set, each only when no message exists; confirm which message the operator should see. — Owner: business analyst


---


## 21. Online Bill Payment Processing
As a card account operator, I want to pay the full current balance of a card account online so that a bill payment transaction is recorded and the account balance is reduced by the amount paid.

### Requirements

REQ-F-311: [Ubiquitous] The system shall start each bill payment invocation with no error indicated and a blank message, and shall start each payment request as not confirmed.

REQ-F-312: [Complex] While caller data is present and the bill payment function is not being re-entered, when the bill payment function is started, the system shall clear the bill payment screen and display it.

REQ-F-313: [Complex] While caller data is present and the bill payment function is not being re-entered, when the caller supplies a pre-selected identifier that is neither spaces nor low-values, the system shall pre-fill the account ID with that identifier and process the payment request for that account immediately before displaying the bill payment screen.

REQ-F-314: [Unwanted] If the entered account ID is spaces or low-values, then the system shall mark the request in error and redisplay the screen with the message 'Acct ID can NOT be empty...'.

REQ-F-315: [Event-driven] When an account lookup is requested for the entered account ID, the system shall retrieve the account record for update from the account record file (ACCTDAT), keyed by the account ID.

REQ-F-316: [Unwanted] If the account record for the entered account ID is not found in the account record file, then the system shall mark the request in error and show the message 'Account ID NOT found...'.

REQ-F-317: [Complex] While no error has been detected, when the confirmation entry is 'Y' or 'y', the system shall mark the payment as confirmed and retrieve the account record for the entered account ID.

REQ-F-318: [Event-driven] When the confirmation entry is spaces or low-values, the system shall retrieve the account record for the entered account ID so that its balance can be shown, and the payment shall remain unconfirmed.

REQ-F-319: [Event-driven] When the confirmation entry is 'N' or 'n', the system shall clear and redisplay the screen and mark the request in error so that no further payment steps run.

REQ-F-320: [Unwanted] If the confirmation entry is any value other than 'Y', 'y', 'N', 'n', spaces or low-values, then the system shall mark the request in error and redisplay the screen with the message 'Invalid value. Valid values are (Y/N)...'.

REQ-F-321: [Event-driven] When the confirmation entry has been evaluated and the account record has been retrieved, the system shall format the account's current balance and display it in the current balance field.

REQ-F-322: [Unwanted] If no error has been detected, the account's current balance is zero or less, and an account ID was entered, then the system shall mark the request in error and redisplay the screen with the message 'You have nothing to pay...'.

REQ-F-323: [Complex] While no error has been detected, when the payment is not confirmed, the system shall redisplay the screen with the message 'Confirm to make a bill payment...'.

REQ-F-324: [Complex] While no error has been detected, when the payment is confirmed, the system shall retrieve the card cross-reference for the account from the account xref index file (CXACAIX), keyed by the account ID, to obtain the linked card number.

REQ-F-325: [Unwanted] If no card cross-reference record is found for the account ID, then the system shall show the message 'Account ID NOT found...'.

REQ-F-326: [Unwanted] If retrieving the card cross-reference fails for any reason other than record not found, then the system shall show the message 'Unable to lookup XREF AIX file...'.

REQ-F-327: [Complex] While no error has been detected, when the payment is confirmed and the card cross-reference has been retrieved, the system shall read the last existing transaction in the transaction store (the transaction with the highest key) and set the new transaction ID to that last transaction ID plus 1.

REQ-F-328: [Unwanted] If no previous transaction exists in the transaction store, then the system shall treat the last transaction ID as zero so that the first bill payment receives transaction ID 1.

REQ-F-329: [Event-driven] When a confirmed bill payment passes validation, the system shall write a new transaction to the transaction store, keyed by the new transaction ID, with type code '02'; category code 2; source 'POS TERM'; description 'BILL PAYMENT - ONLINE'; amount equal to the account's full current balance; card number from the card cross-reference; merchant ID 999999999; merchant name 'BILL PAYMENT'; merchant city 'N/A'; merchant zip 'N/A'; and origination and processing timestamps both set to the current timestamp.

REQ-F-330: [Unwanted] If the new transaction ID already exists in the transaction store, then the system shall redisplay the screen with the message 'Tran ID already exist...'.

REQ-F-331: [Event-driven] When the bill payment transaction is written successfully, the system shall clear the screen fields and display, in green, the message 'Payment successful.  Your Transaction ID is <transaction ID>.' with the new transaction ID.

REQ-F-332: [Event-driven] When the bill payment transaction has been recorded, the system shall compute the account's new current balance as the current balance minus the transaction amount and save the updated account record to the account record file.

REQ-F-333: [Unwanted] If saving the updated account record fails because the account is not found, then the system shall redisplay the screen with the message 'Account ID NOT found...'.

REQ-F-334: [Unwanted] If saving the updated account record fails for any reason other than account not found, then the system shall redisplay the screen with the message 'Unable to Update Account...'.


### Non-Functional Requirements

REQ-N-009: [Ubiquitous] The system shall retrieve the account record for update before computing and saving the reduced balance, so that the balance reduction is applied to the record held for update.


### Open Questions

OQ-033: The rules write the bill payment transaction before reducing and saving the account balance, and no rule states a rollback; if the account save fails after the transaction is written, should the transaction write be reversed so both succeed or fail together? — Owner: business analyst / architecture team

OQ-034: The new transaction ID is derived as the last transaction ID plus 1; no rule states how concurrent bill payments are prevented from deriving the same ID (only a duplicate-ID rejection is stated). Should the modernized system guarantee unique ID allocation under concurrency? — Owner: architecture team

OQ-035: The type and length of the transaction ID field in the transaction store are not stated by the rules; what format constraints apply to the generated transaction ID? — Owner: data architecture team

OQ-036: The success message is displayed when the transaction write succeeds, while the account balance is saved afterwards; which message should the operator see if the transaction write succeeds but the account save fails? — Owner: business analyst

OQ-037: The behaviour when no caller data is present on entry, and the behaviour on re-entry other than the steps stated, are not described by the rules; what should the system do in those cases? — Owner: business analyst

OQ-038: The transaction store referenced by the rules is not mapped to a named data store in the entity vocabulary; confirm which data store holds bill payment transactions. — Owner: data architecture team


---


## 22. Disclosure Group Reference Data Load
As a batch operations team, I want all disclosure group reference records loaded from their source file into the keyed disclosure group data store so that the data store holds the source file's reference records for downstream use.

**Category:** setup
**Data flow:** Reads the disclosure group source file (AWS.M2.CARDDEMO.DISCGRP.PS) and writes its records into the keyed disclosure group data store (AWS.M2.CARDDEMO.DISCGRP.VSAM.KSDS).

### Requirements

REQ-F-335: [Event-driven] When the disclosure group reference data load executes, the system shall copy all disclosure group reference records from the disclosure group source file into the keyed disclosure group data store.

REQ-F-336: [Ubiquitous] The system shall perform the load against a disclosure group source file and a disclosure group data store that both already exist, and shall retain both after the load completes.

REQ-F-337: [Event-driven] When the disclosure group reference data load completes, the system shall leave the disclosure group data store holding the disclosure group source file's reference records.


### Non-Functional Requirements

REQ-N-010: [State-driven] While the disclosure group reference data load is running, the system shall hold the disclosure group data store for exclusive use so that no other job updates it during the load.

REQ-N-011: [State-driven] While the disclosure group master load is running, the system shall read the disclosure group flat file under shared access.


### Open Questions

OQ-039: The load rule states that records are copied into an already existing disclosure group data store, but does not state whether existing records in the data store are replaced, merged, or rejected when a key already exists, nor what happens to records no longer present in the source file. — Owner: data migration team

OQ-040: The load rule does not state the record key of the disclosure group data store or how duplicate or out-of-sequence keys in the source file are handled. — Owner: data migration team

OQ-041: The load rule does not describe restart or recovery behavior if the load is interrupted partway, including whether a partially loaded data store must be cleared before rerun. — Owner: batch operations team


---


## 23. Transaction Category Balance File Load
As a batch operations team, I want every transaction category balance record copied from its sequential source into the keyed category balance store so that the category balance data store is populated and ready for keyed access.

**Data flow:** Reads the category balance file (AWS.M2.CARDDEMO.TCATBALF.PS); writes the category balance data store (AWS.M2.CARDDEMO.TCATBALF.VSAM.KSDS).

### Requirements

REQ-F-338: [Event-driven] When the transaction category balance load executes, the system shall copy every transaction category balance record from the category balance file into the category balance data store, so that the category balance data store holds every record of the category balance file and is ready for keyed access.

REQ-F-339: [Event-driven] When the transaction category balance load executes, the system shall write its processing messages to the job's print output.


### Non-Functional Requirements

REQ-N-012: [State-driven] While the transaction category balance load is reading the category balance file, the system shall read it under shared access so that other jobs can read the category balance file at the same time.

REQ-N-013: [State-driven] While the transaction category balance load is writing the category balance data store, the system shall hold the category balance data store for exclusive use so that no other job can access it until the copy completes.


### Open Questions

OQ-042: The load behavior is not specified for the cases where the category balance data store already contains records, where the category balance file contains duplicate keys, or where the category balance file is empty; should the modernized load replace, merge, reject, or fail in these cases? — Owner: batch operations team

OQ-043: No restart or recovery behavior is stated for an interrupted load; should a partially loaded category balance data store be cleared and reloaded from the start on restart? — Owner: batch operations team


---


## 24. Daily Transaction File Loading
As a batch operations team, I want the initial daily transaction records loaded into the transaction master and its alternate index rebuilt so that the transaction records are available by both primary and secondary key and the secondary access path reflects the master's current contents.

**Category:** setup
**Data flow:** Reads the daily transaction initial file (AWS.M2.CARDDEMO.DALYTRAN.PS.INIT). Writes the transaction master data store (AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS). Then builds the transaction alternate index file (AWS.M2.CARDDEMO.TRANSACT.VSAM.AIX) from the transaction master data store.

### Requirements

REQ-F-340: [Ubiquitous] The system shall copy every record of the daily transaction initial file into the transaction master data store.

REQ-F-341: [Ubiquitous] The system shall load into the existing transaction master data store from the existing daily transaction initial file, and shall neither create nor delete either data store as part of the load.

REQ-F-342: [Event-driven] When the transaction master data store has been loaded, the system shall build the transaction alternate index file from the records of the transaction master data store, making the transactions available by their secondary key.

REQ-F-343: [Ubiquitous] The system shall build the transaction alternate index file from the freshly loaded transaction master data store, so that the secondary access path reflects the transaction master data store's current contents.


### Open Questions

OQ-044: The load uses both the daily transaction initial file and the transaction master data store in shared mode. Should the modernized load allow other processes to read or update either data store while the load runs, or require exclusive access? — Owner: batch operations team

OQ-045: The rules do not state which transaction attribute forms the secondary key of the transaction alternate index file. Which attribute should the secondary access path use? — Owner: data architecture team

OQ-046: The rules do not state how the load handles a record whose key already exists in the transaction master data store, nor whether the alternate index build runs if the load fails. What outcome is required in each case? — Owner: batch operations team


---



## Job Dependencies

Batch processing schedules and execution dependencies (source: Control-M).

### MONTHLY-InterestCalculation

**Schedule:** Monthly, completes by 23:00
**Recovery:** RERUN

| Step | Job |
|------|-----|
| 1 | INTCALC |
| 2 | COMBTRAN |




## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
