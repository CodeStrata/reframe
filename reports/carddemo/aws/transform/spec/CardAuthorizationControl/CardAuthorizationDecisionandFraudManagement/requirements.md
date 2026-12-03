# Card Authorization Decision and Fraud Management — Requirements


## Global Preconditions

- All operations require valid input data and appropriate authorization.
- Processing constraints and scheduling dependencies are documented in the Job Dependencies section.


## 1. Expired Pending Authorization Removal
As a card authorization operations team, I want expired pending authorizations purged in batch, with authorization summaries adjusted and removed when exhausted, so that the pending authorization records hold only authorizations that have not reached the expiry threshold.

### Requirements

REQ-F-001: [Ubiquitous] The expired authorization purge run shall execute as a batch process with shared access to the authorization database definitions, and shall receive the single control record `00,00001,00001,Y` as its run input.

REQ-F-002: [Event-driven] When the purge run starts, the system shall capture the current date in year-plus-day-of-year form (YYDDD) and read the run parameters, including the expiry-days parameter.

REQ-F-003: [Event-driven] When the purge run reads its parameters and the expiry-days parameter is numeric, the system shall use the supplied expiry-days value as the expiry threshold.

REQ-F-004: [Unwanted] If the expiry-days parameter is not numeric, then the system shall default the expiry threshold to 5 days.


REQ-F-006: [Event-driven] When the end of the authorization data is reached or an error is flagged with value 'Y', the system shall stop processing summaries.

REQ-F-007: [Event-driven] When an authorization detail is evaluated for expiry, the system shall derive the authorization date as 99999 minus the stored authorization date key, and compute the authorization age in days as the current date (YYDDD) minus that authorization date.

REQ-F-008: [Event-driven] When an authorization detail's age is greater than or equal to the expiry threshold, the system shall mark the detail as qualified for deletion; otherwise it shall mark the detail as not qualified for deletion.

REQ-F-009: [Complex] While an authorization detail qualifies for deletion, when the detail's authorization response code is '00', the system shall decrement the summary's approved authorization count by one and subtract the detail's approved amount from the summary's approved authorization amount.

REQ-F-010: [Complex] While an authorization detail qualifies for deletion, when the detail's authorization response code is not '00', the system shall treat the detail as declined, decrement the summary's declined authorization count by one, and subtract the detail's transaction amount from the summary's declined authorization amount.

REQ-F-011: [Event-driven] When an authorization detail is qualified for deletion, the system shall delete that detail from the authorization detail data store.

REQ-F-012: [Unwanted] If the deletion of a qualified authorization detail does not succeed, then the system shall end the purge run abnormally.

REQ-F-013: [Event-driven] When all authorization details under a summary have been processed and the summary's approved authorization count is zero or below, the system shall delete that summary from the authorization summary data store.

REQ-F-014: [Unwanted] If the deletion of an authorization summary does not succeed, then the system shall end the purge run abnormally.


### Open Questions

OQ-001: The control record `00,00001,00001,Y` is supplied as run input, but the meaning of each value (and whether any relates to the expiry-days parameter, checkpoint frequency, or a debug switch) is not stated; the modernized system needs the field definitions. — Owner: authorization business analyst

OQ-002: The summary deletion condition tests the approved authorization count for zero or below on both sides of an AND; it is unclear whether the intended condition was approved count and declined count both zero or below. Should a summary with remaining declined authorizations be deleted? — Owner: authorization business owner

OQ-003: Authorization age is computed by subtracting dates in year-plus-day-of-year (YYDDD) form, which does not yield a true day count across a year boundary. Should the modernized system compute calendar-day differences, or preserve the legacy arithmetic? — Owner: authorization business owner

OQ-004: The rules state that summary counts and amounts are reduced for each expired detail, but do not state whether a summary that is not deleted is written back with the reduced totals. Confirm the persistence behavior for adjusted, retained summaries. — Owner: authorization technical lead

OQ-005: No rule describes commit, checkpoint, or restart behavior for the purge run; it is unclear whether deletions made before an abnormal end are retained or rolled back, and whether the run can be safely rerun. — Owner: batch operations team


OQ-027: [Unverified — no traceable business rule; confirm] While pending authorization summaries remain in the authorization summary data store (DBPAUTP0/PAUTSUM0) and no error is flagged, the system shall process each summary in turn, evaluate every authorization detail beneath it in the authorization detail data store (DBPAUTP0/PAUTDTL1) for expiry until no more details remain under that summary, and then advance to the next summary.

---


## 2. Account Inquiry Request and Reply
As a requesting system, I want to submit an account inquiry request and receive a reply with the account details or an invalid-parameters notice so that I can obtain account information or learn why the request could not be satisfied.

### Requirements

REQ-F-015: [Ubiquitous] The system shall clear the reply message at the start of processing each inquiry request.

REQ-F-016: [Event-driven] When an inquiry request is received with function code 'INQA' and an account key greater than zero, the system shall use the account key as the account id and read the account from the account record file (ACCTDAT) by that account key.

REQ-F-017: [Event-driven] When a valid 'INQA' inquiry finds the account in the account record file, the system shall send a reply to the reply queue that carries each of the following account details with its label from the response layout: account id; active status; current balance; credit limit; cash credit limit; open date; expiration date; reissue date; current-cycle credit; current-cycle debit; group id. The labels shall include 'ACCOUNT ID : ' and 'BALANCE : '.

REQ-F-018: [Unwanted] If a valid 'INQA' inquiry with an account key greater than zero does not find the account in the account record file, then the system shall send a reply to the reply queue that reads 'INVALID REQUEST PARAMETERS ' followed by 'ACCT ID : ' and the requested account key.

REQ-F-019: [Unwanted] If the function code is not 'INQA' or the account key is not greater than zero, then the system shall not read the account record file and shall send a reply to the reply queue that reads 'INVALID REQUEST PARAMETERS ', then 'ACCT ID : ' with the supplied account key, then 'FUNCTION : ' with the supplied function code.


### Open Questions

OQ-006: The rules name only the labels 'ACCOUNT ID : ' and 'BALANCE : ' for the found-account reply; the exact label text for the remaining nine details (active status, credit limit, cash credit limit, open date, expiration date, reissue date, current-cycle credit, current-cycle debit, group id) must be confirmed from the response layout. — Owner: integration team

OQ-007: This data path is titled for card authorization request and response routing, but the rules provided describe only an account inquiry request-reply service. Should card authorization decisioning rules be captured separately for this path? — Owner: business analyst, card authorization


---


## 3. Card Authorization Request Queue Routing — System Date and Time Reply Service
As a requesting application, I want each request message on the triggering input queue answered with a reply containing the current system date and time, matched to my original request, so that I can correlate the reply with the request I sent.

### Requirements

REQ-F-020: [Event-driven] When a processing run starts, the system shall blank the input queue name, the queue manager name and the request message area, and clear the error display.

REQ-F-021: [Event-driven] When a processing run starts, the system shall open the error queue and then identify the triggering queue before opening any other queue.

REQ-F-022: [Event-driven] When the transaction is started by a trigger message and the trigger message is retrieved successfully, the system shall use the triggering queue name as the input queue name and set the reply queue name to 'CARD.DEMO.REPLY.DATE'.

REQ-F-023: [Unwanted] If retrieval of the trigger message fails, the system shall record the error location 'CICS RETRIEVE' with a return message built from 'RESP: ', the primary and secondary response codes, and 'END', send an error notification, and terminate.

REQ-F-024: [Event-driven] When the triggering queue has been identified, the system shall open the input queue and the reply queue and get the first request message.

REQ-F-025: [State-driven] While request messages remain available on the input queue (the no-more-messages indicator is not 'Y'), the system shall keep getting and serving request messages one at a time.

REQ-F-026: [Ubiquitous] The system shall clear the message identifier and correlation identifier in the message descriptor before each read from the input queue, and shall read into a request buffer of 1000 bytes with a wait of up to 5000 milliseconds, with data conversion, and with the fail-if-quiescing option.

REQ-F-027: [Complex] While the request processing loop is active, when a request message is received from the input queue within the 5000 millisecond wait, the system shall save the request's message identifier and correlation identifier and serve the request with a date/time reply.

REQ-F-028: [Event-driven] When a request has been received, the system shall clear the reply text, obtain the current system date and time, and build the reply text 'SYSTEM DATE : ' followed by the date formatted as month-day-year with '-' separators (MM-DD-YYYY), followed by 'SYSTEM TIME : ' followed by the time formatted with separators.

REQ-F-029: [Event-driven] When a date/time reply has been composed, the system shall put the reply on the queue 'CARD.DEMO.REPLY.DATE' carrying the saved request message identifier and correlation identifier, string format, the queue manager's character set, default context, and the fail-if-quiescing option.

REQ-F-030: [Event-driven] When the reply put succeeds, the system shall record the returned codes.

REQ-F-031: [Unwanted] If the reply put fails, the system shall record the returned codes and the reply queue name with 'MQPUT ERR', send an error notification, and terminate.

REQ-F-032: [Event-driven] When no more messages are available on the input queue (the no-more-messages indicator is 'Y'), the system shall run termination, closing the open queues and ending processing.


### Non-Functional Requirements

REQ-N-001: [Ubiquitous] The system shall perform each request read from the input queue and each reply put to the reply queue under a unit-of-work (commit-controlled) scope.


### Open Questions

OQ-008: The time portion of the reply is stated only as "formatted with separators"; the exact time format (e.g., field order, separator character, precision) is not stated and must be confirmed. — Owner: business analyst

OQ-009: Reads and puts are performed under a unit-of-work scope, but no rule states when the unit of work is committed or rolled back (per message, at termination, or on error termination). — Owner: application architect

OQ-010: The rules state that an error notification is sent on trigger retrieval failure and reply put failure, but do not state the content layout of the notification or whether failures of open, get or close steps also produce notifications. — Owner: operations support team


---


## 4. Card Authorization Decision and Recording
As a card authorization service, I want each incoming authorization request validated against card, account and customer data, decided on available credit, answered to the requester, and recorded against the account so that requesters receive an approve/decline response and the account's pending authorization position stays current.

### Requirements

REQ-F-033: [Event-driven] When a request message is received, the system shall split the comma-delimited message, up to its data length, into the request fields in this order: auth date; auth time; card number; auth type; card expiry; message type; message source; processing code; amount text; merchant category; acquirer country; POS entry mode; merchant id; name; city; state; zip; transaction id.

REQ-F-034: [Event-driven] When a request message has been split into request fields, the system shall convert the amount text to a numeric transaction amount and use it as the working transaction amount for the request.

REQ-F-035: [Event-driven] When an authorization request has been parsed, the system shall default the decision to approve and default the card and the account to found before looking up the card.

REQ-F-036: [Event-driven] When an authorization request has been parsed, the system shall look up the request card number in the card cross-reference file (CCXREF) to resolve the card to its customer identifier and account identifier.

REQ-F-037: [Event-driven] When the card is found in the card cross-reference file, the system shall mark the card as found.

REQ-F-038: [Unwanted] If the card is not found in the card cross-reference file, then the system shall mark both the card and the account as not found, log a warning with location 'A001' and message 'CARD NOT FOUND IN XREF' keyed by the card number, and continue processing the request.

REQ-F-039: [Unwanted] If reading the card cross-reference file fails for any reason other than card not found, then the system shall log a critical error with location 'C001' and message 'FAILED TO READ XREF FILE' and end the run.

REQ-F-040: [State-driven] While the card is marked as found in the card cross-reference file, the system shall read the account, the customer and the pending authorization summary for the request; when the card is not found, the system shall not perform these reads.

REQ-F-041: [Event-driven] When a found card's account must be retrieved, the system shall read the account record file (ACCTDAT) by the account identifier taken from the card cross-reference and, on success, mark the account as found.

REQ-F-042: [Unwanted] If the account is not found in the account record file, then the system shall mark the account as not found and log a warning with location 'A002' and message 'ACCT NOT FOUND IN XREF'.

REQ-F-043: [Unwanted] If reading the account record file fails for any reason other than account not found, then the system shall log a critical error with location 'C002' and message 'FAILED TO READ ACCT FILE' and end the run.

REQ-F-044: [Event-driven] When a found card's customer must be retrieved, the system shall read the customer data file (CUSTDAT) by the customer identifier taken from the card cross-reference and, on success, mark the customer as found.

REQ-F-045: [Unwanted] If the customer is not found in the customer data file, then the system shall mark the customer as not found and log a warning with location 'A003' and message 'CUST NOT FOUND IN XREF'.

REQ-F-046: [Unwanted] If reading the customer data file fails for any reason other than customer not found, then the system shall log a critical error with location 'C003' and message 'FAILED TO READ CUST FILE' and end the run.

REQ-F-047: [Event-driven] When a found card's account summary must be retrieved, the system shall read the authorization summary data store (DBPAUTP0/PAUTSUM0) where the account key equals the cross-reference account identifier, marking the summary as found when the status is OK (blank or 'FW') and as not found when the status is 'GE'.

REQ-F-048: [Unwanted] If reading the authorization summary data store returns any status other than blank, 'FW' or 'GE', then the system shall log a critical error with location 'I002' and message 'IMS GET SUMMARY FAILED' and end the run.

REQ-F-049: [Event-driven] When the authorization decision is made, the system shall echo the request card number and transaction id into the response and use the request auth time as the authorization id code.

REQ-F-050: [State-driven] While a pending authorization summary exists for the account, the system shall compute available credit as the summary credit limit minus the summary credit balance and decline with reason insufficient funds when the transaction amount is greater than the available credit.

REQ-F-051: [State-driven] While no pending authorization summary exists but the account was found, the system shall compute available credit as the account credit limit minus the account current balance and decline with reason insufficient funds when the transaction amount is greater than the available credit.

REQ-F-052: [State-driven] While neither a pending authorization summary nor the account was found, the system shall set the decision to decline.

REQ-F-053: [Event-driven] When the decision is decline, the system shall mark the response declined, set the response code to '05', and set the approved amount to 0.

REQ-F-054: [Event-driven] When the decision is approve, the system shall mark the response approved, set the response code to '00', and set the approved amount to the full requested transaction amount.

REQ-F-055: [Ubiquitous] The system shall default the response reason to '0000', and approved responses shall keep the reason '0000'.

REQ-F-056: [Event-driven] When the response is declined, the system shall set the response reason to the first matching reason in this order: card, account or customer not found gives '3100'; insufficient funds gives '4100'; card not active gives '4200'; account closed gives '4300'; card fraud gives '5100'; merchant fraud gives '5200'; anything else gives '9000'.

REQ-F-057: [Ubiquitous] The system shall evaluate the not-found condition before insufficient funds when assigning a decline reason, so that a not-found condition takes precedence over insufficient funds.

REQ-F-058: [Event-driven] When the response code and reason have been set, the system shall build the response as a comma-separated string of card number, transaction id, auth id code, response code, response reason and display-formatted approved amount, each followed by a comma, and use the ending position as the response length.

REQ-F-059: [Event-driven] When the authorization response has been formatted, the system shall put the response on the requester's reply queue as a non-persistent reply message in string format with the original correlation identifier and an expiry of 50, using the response length.

REQ-F-060: [Unwanted] If putting the response on the reply queue fails, then the system shall log a critical error with location 'M004' and message 'FAILED TO PUT ON REPLY MQ' keyed by the card number and end the run.

REQ-F-061: [State-driven] While the card is marked as found in the card cross-reference file, the system shall record the authorization by first updating the account's pending authorization summary and then inserting the authorization detail; when the card is not found, the system shall not record the authorization.

REQ-F-062: [Event-driven] When no pending authorization summary was found for the account, the system shall start a new summary with all numeric totals set to zero, keyed by the cross-reference account identifier and carrying the cross-reference customer identifier.

REQ-F-063: [Event-driven] When a pending authorization summary already existed for the account, the system shall keep the retrieved summary and accumulate the authorization into it as is.

REQ-F-064: [Ubiquitous] The system shall, for every recorded authorization whether approved or declined, set the summary credit limit to the account credit limit and the summary cash limit to the account cash advance credit limit.

REQ-F-065: [Event-driven] When the authorization response is approved ('A'), the system shall increase the summary approved count by one, add the approved amount to both the summary approved total and the summary credit balance, and set the summary cash balance to 0.

REQ-F-066: [Event-driven] When the authorization response is declined ('D'), the system shall increase the summary declined count by one and add the authorization detail transaction amount to the summary declined total, leaving the credit balance and cash balance unchanged.

REQ-F-067: [Event-driven] When a pending authorization summary already existed for the account ('Y'), the system shall replace the stored summary in the authorization summary data store with the accumulated summary.

REQ-F-068: [Event-driven] When no pending authorization summary existed for the account, the system shall insert the newly built summary into the authorization summary data store, which allows only one summary per account identifier.

REQ-F-069: [Event-driven] When an authorization for a found card is recorded after the summary update, the system shall build the detail key with a date key equal to 99999 minus the current year/day-of-year (YYDDD) and a time key equal to 999999999 minus the current time with milliseconds (HHMMSS times 1000 plus milliseconds).

REQ-F-070: [Event-driven] When an authorization detail is built, the system shall copy into it the request dates, card, type, expiry, message type and source, processing code, amount, merchant details and transaction id, and the response auth id, response code, reason and approved amount.

REQ-F-071: [Event-driven] When an authorization detail is built, the system shall set the match status to 'P' when the response is approved and 'D' otherwise, and set the fraud indicator and fraud report date to blank.

REQ-F-072: [Event-driven] When an authorization detail is built, the system shall insert it into the authorization detail data store (DBPAUTP0/PAUTDTL1) under the authorization summary for the account identifier.

REQ-F-073: [Unwanted] If inserting the authorization detail returns a non-OK status, then the system shall log a critical error with location 'I004' and message 'IMS INSERT DETL FAILED' and end the run.


### Open Questions

OQ-011: The summary update and the detail insert are performed as two separate steps, and a detail insert failure ends the run; no rule states whether the already-written summary update is rolled back. Should the modernized system treat summary update and detail insert as a single atomic unit? — Owner: authorization domain architect

OQ-012: The response is sent to the requester before the authorization is recorded; if recording then fails and the run ends, the requester holds a response with no matching recorded authorization. Is this acceptable, or should recording precede the response? — Owner: authorization business owner

OQ-013: On approval the summary cash balance is reset to 0 rather than accumulated. Is this intended business behavior or a legacy defect? — Owner: authorization business owner

OQ-014: Summary limits are refreshed from the account on every recorded authorization, but recording occurs whenever the card is found, even if the account was not found in the account record file. What limit values should be applied in that case? — Owner: authorization domain architect

OQ-015: The account-not-found warning message reads 'ACCT NOT FOUND IN XREF' and the customer-not-found message reads 'CUST NOT FOUND IN XREF', although the lookups are against the account record file and customer data file. Should the message text be preserved verbatim? — Owner: operations support

OQ-016: The declined reason codes '4200' (card not active), '4300' (account closed), '5100' (card fraud) and '5200' (merchant fraud) are assignable, but no rule states what condition sets those decline reasons during decisioning. What determines these conditions? — Owner: fraud management team

OQ-017: The field types and lengths of the inverted date and time detail keys are not stated; what format constraints apply to these keys in the modernized detail store? — Owner: data architect


---


## 5. Pending Authorization Summary View
As an operator, I want to view a credit card account's customer details, account limits, pending authorization summary totals and a paged list of up to five pending authorizations, and select one for detail, so that I can review authorization activity for the account.

### Requirements

REQ-F-074: [Event-driven] When the pending authorization list is entered from another function with caller data and the list is not being re-entered from its own screen, the system shall use the caller's account number as the working account number when it is numeric, show it in the account number field, gather the account details and display the screen.

REQ-F-075: [Unwanted] If the caller's account number supplied on entry from another function is not numeric, the system shall blank the account number field, clear the working account number, gather the account details and display the screen.

REQ-F-076: [Complex] While the list is re-entered from its own screen, when the operator presses Enter, the system shall validate the entered account number and any row selection, show the account number in the account number field (blank when the working account number has been cleared) and redisplay the screen.

REQ-F-077: [Complex] While the list is re-entered from its own screen, when the operator presses the page-back key, the system shall page the authorization list backward and redisplay the screen.

REQ-F-078: [Complex] While the list is re-entered from its own screen, when the operator presses the page-forward key, the system shall page the authorization list forward and redisplay the screen.

REQ-F-079: [Unwanted] If the operator presses a key other than Enter, the exit key, page-back or page-forward, then the system shall show the message 'Invalid key pressed. Please see below...' and redisplay the screen.

REQ-F-080: [Unwanted] If, when Enter is processed, the entered account number is blank or empty, then the system shall clear the working account number, set the error indicator to 'Y' and show the message 'Please enter Acct Id...'.

REQ-F-081: [Unwanted] If the entered account number is not numeric, then the system shall clear the working account number, set the error indicator to 'Y' and show the message 'Acct Id must be Numeric ...'.

REQ-F-082: [Event-driven] When a numeric account number is entered, the system shall store it as both the working account number and the caller's account number, and, checking list rows 1 to 5 in order, record the selection code of the first row with a non-blank selection code and that row's displayed authorization key as the selected authorization.

REQ-F-083: [Unwanted] If a numeric account number is entered and no list row among rows 1 to 5 carries a selection code, then the system shall blank both the recorded selection code and the selected authorization key.

REQ-F-084: [Event-driven] When both the recorded selection code and the selected authorization key are non-blank and the selection code is 'S' or 's', the system shall transfer control to the destination function, passing the caller data including the selected authorization, and end list processing.

REQ-F-085: [Unwanted] If a row is selected with a selection code other than 'S' or 's', then the system shall show the message 'Invalid selection. Valid value is S' and continue to gather the account details.

REQ-F-086: [Event-driven] When a working account number is present for the inquiry, the system shall gather the account, customer and pending authorization summary details, clear the five list rows and, when the pending authorization summary was found, fill the first page of authorizations.

REQ-F-087: [Unwanted] If no working account number is present for the inquiry, then the system shall gather no account, customer, summary or authorization details.

REQ-F-088: [Event-driven] When page-back is requested and the current page number is greater than 1, the system shall reduce the page number by 1, use the first authorization key stored for that page as the starting key, re-read the pending authorization summary, clear the list rows and fill the page starting from that key.

REQ-F-089: [Unwanted] If page-back is requested while the page number is 1 or less, then the system shall show the message 'You are already at the top of the page...'.

REQ-F-090: [Unwanted] If page-forward is requested and the last authorization key shown on the current page is blank or empty, then the system shall clear the starting key.

REQ-F-091: [Event-driven] When page-forward is requested and a last authorization key shown on the current page exists, the system shall use that key as the starting key, re-read the pending authorization summary and reposition the authorization detail list at that key.

REQ-F-092: [Event-driven] When page-forward is requested and, after positioning, a next page is available (next-page indicator = 'Y'), the system shall clear the list rows and fill the next page of authorizations.

REQ-F-093: [Unwanted] If page-forward is requested and no next page is available (next-page indicator is not 'Y'), then the system shall show the message 'You are already at the bottom of the page...'.

REQ-F-094: [State-driven] While no error has been recorded (error indicator = 'N'), the row number is 5 or less and authorizations remain, the system shall fill the list starting at row 1 by repositioning at the starting key for the first row on a page-back request and otherwise reading the next authorization, placing each successfully read authorization in the current row and increasing the row number by 1.

REQ-F-095: [Event-driven] When the list-filling loop ends and authorizations still remain with no error recorded, the system shall read one more authorization ahead.

REQ-F-096: [Event-driven] When an authorization is placed in the list, the system shall show the approved amount as an edited display amount, the original time (HHMMSS) reformatted as HH:MM:SS and the original date (YYMMDD) reformatted as MM/DD/YY.

REQ-F-097: [Event-driven] When an authorization is placed in the list, the system shall set its approval status to 'A' (approved) when the response code is '00' and to 'D' (declined) for any other response code.

REQ-F-098: [Event-driven] When account details are gathered for an entered account, the system shall show the customer id; the name built from first name, middle initial and last name; address line 1 as address lines 1 and 2 joined by a comma; address line 2 as address line 3, state code and the first 5 digits of the ZIP separated by commas; the primary phone; and the credit limit and cash credit limit as edited amounts.

REQ-F-099: [Event-driven] When the pending authorization summary is found for the account, the system shall show the approved count, declined count, credit balance, cash balance, approved amount and declined amount, each as an edited value.

REQ-F-100: [Unwanted] If no pending authorization summary exists for the account, then the system shall show zero for the approved count, declined count, credit balance, cash balance, approved amount and declined amount.

REQ-F-101: [Event-driven] When account details are requested, the system shall read the account xref index file (CXACAIX) using the working account number as the key to obtain the customer id and account id.

REQ-F-102: [Unwanted] If no card cross-reference exists for the account in the account xref index file, then the system shall show the message 'Account:' + account + ' not found in XREF file. Resp:' + response + ' Reas:' + reason and display the screen.

REQ-F-103: [Event-driven] When the cross-reference account id is known, the system shall read the account record file (ACCTDAT) using that account id as the key to obtain the credit limits and continue processing on success.

REQ-F-104: [Unwanted] If the account is not found in the account record file, then the system shall show the message 'Account:' + key + ' not found in ACCT file. Resp:' + response + ' Reas:' + reason and display the screen.

REQ-F-105: [Event-driven] When the cross-reference customer id is known, the system shall read the customer data file (CUSTDAT) using that customer id as the key and continue processing on success.

REQ-F-106: [Unwanted] If the customer is not found in the customer data file, then the system shall show the message 'Customer:' + id + ' not found in CUST file. Resp:' + response + ' Reas:' + reason and display the screen.

REQ-F-107: [Event-driven] When the pending authorization summary is needed for the account, the system shall read the authorization summary data store (PAUTSUM0) for the summary whose account id matches the caller's account number and mark the summary found ('Y') when the read succeeds (return code blank or 'FW').

REQ-F-108: [Unwanted] If the pending authorization summary is not found in the authorization summary data store (return code 'GE'), then the system shall mark the summary not found ('N').


### Open Questions

OQ-018: Requests made with the exit key are stated to be routed outside this capability; the destination and data passed on exit are not defined here. — Owner: business analyst

OQ-019: The destination function receiving control on selection 'S'/'s' is not named; confirm the target (presumably an authorization detail view) and the data it requires beyond the selected authorization key. — Owner: business analyst

OQ-020: The rules do not state how the next-page indicator ('Y') is set or how the first authorization key of each page is stored for page-back; confirm whether the read-ahead in REQ-F-022 determines next-page availability. — Owner: development lead

OQ-021: Return codes blank, 'FW' and 'GE' are legacy database status values; confirm the equivalent found/not-found conditions for the modernized authorization summary data store and whether any other return code requires handling. — Owner: data architect

OQ-022: The rules do not state whether processing continues (e.g., customer or summary lookup) after a cross-reference, account or customer lookup failure, nor which message prevails when several messages are set in one interaction. — Owner: business analyst


---


## 6. Pending Authorization Detail View and Navigation
As a card authorization operator, I want to view the details of a selected pending authorization and move to the next authorization for the account so that I can review each authorization's approval status, decline reason, merchant data and fraud status.

### Requirements

REQ-F-109: [Event-driven] When the authorization view is opened for the first time with caller data, or the operator presses Enter on re-entry, the system shall reset the error indicator to no error, request a full screen erase, clear the message, load the selected authorization for the account and display the authorization view screen.

REQ-F-110: [Event-driven] When caller data is present on invocation of the authorization view, the system shall restore the account identifier, the customer identifier and the selected authorization key from the session context.

REQ-F-111: [Complex] While the authorization view has been re-entered, when the operator presses PF8, the system shall position on the next pending authorization for the account and redisplay the authorization view screen.

REQ-F-112: [Complex] While the authorization view has been re-entered, when the operator presses a key other than Enter, PF3, PF5 or PF8, the system shall reload the selected authorization, set the message to 'Invalid key pressed. Please see below...' and redisplay the authorization view screen.

REQ-F-113: [Event-driven] When the selected authorization is to be loaded for display, the system shall clear the screen content and, when the account identifier is numeric and the selected authorization key is neither spaces nor low-values, read the authorization record for that account and key, then populate the authorization details.

REQ-F-114: [Unwanted] If the account identifier is not numeric or the selected authorization key is spaces or low-values when the selected authorization is to be loaded, then the system shall raise the error indicator so that no authorization details are shown.

REQ-F-115: [Event-driven] When an authorization record is requested for an account and authorization key, the system shall read the pending authorization summary from the authorization summary data store (DBPAUTP0/PAUTSUM0) keyed by account identifier and, on status blank or 'FW', mark authorizations as available.

REQ-F-116: [Unwanted] If the authorization summary read returns not found ('GE') or end of database ('GB'), then the system shall mark authorizations as exhausted and skip the authorization detail read.

REQ-F-117: [Unwanted] If the authorization summary read returns any status other than blank, 'FW', 'GE' or 'GB', then the system shall raise the error indicator, build the message ' System error while reading Auth Summary: Code:' followed by the status, and display the screen.

REQ-F-118: [State-driven] While authorizations are marked as available after the summary read, the system shall read the authorization detail under that summary from the authorization detail data store (DBPAUTP0/PAUTDTL1) keyed by the selected authorization key and, on status blank or 'FW', keep authorizations marked as available.

REQ-F-119: [Unwanted] If the authorization detail read returns not found ('GE') or end of database ('GB'), then the system shall mark authorizations as exhausted.

REQ-F-120: [Unwanted] If the authorization detail read returns any status other than blank, 'FW', 'GE' or 'GB', then the system shall raise the error indicator, build the message ' System error while reading Auth Details: Code:' followed by the status, and display the screen.

REQ-F-121: [Event-driven] When the operator requests the next authorization, the system shall read the currently selected authorization using the account identifier and selected authorization key, read the following authorization detail under the current account summary and, when one is found, populate the newly read authorization's details.

REQ-F-122: [Event-driven] When the next authorization detail read returns status blank or 'FW', the system shall keep authorizations marked as available; when it returns 'GE' or 'GB', the system shall mark authorizations as exhausted.

REQ-F-123: [Unwanted] If the next authorization detail read returns any status other than blank, 'FW', 'GE' or 'GB', then the system shall raise the error indicator, build the message ' System error while reading next Auth: Code:' followed by the status, and display the screen.

REQ-F-124: [Unwanted] If no further authorization exists when the operator requests the next authorization, then the system shall display the screen without erasing it and show the message 'Already at the last Authorization...'.

REQ-F-125: [State-driven] While no error has been flagged, the system shall show the card number as stored, the original authorization date (stored as YYMMDD) as MM/DD/YY, the original authorization time (stored as HHMMSS) as HH:MM:SS, and the approved amount in signed currency format.

REQ-F-126: [Event-driven] When the authorization response code is evaluated, the system shall show 'A' (approved) in green when the code is '00', otherwise show 'D' (declined) in red.

REQ-F-127: [Event-driven] When the authorization response reason is looked up in the decline reason table ('0000' APPROVED; '3100' INVALID CARD; '4100' INSUFFICNT FUND; '4200' CARD NOT ACTIVE; '4300' ACCOUNT CLOSED; '4400' EXCED DAILY LMT; '5100' CARD FRAUD; '5200' MERCHANT FRAUD; '5300' LOST CARD; '9000' UNKNOWN) and a match is found, the system shall show the reason as the code, '-', then the description.

REQ-F-128: [Unwanted] If the authorization response reason matches no entry in the decline reason table, then the system shall show the reason as '9999-ERROR'.

REQ-F-129: [Ubiquitous] The system shall show the processing code as the authorization code, the point-of-sale entry mode, the message source as the authorization source, the merchant category code, the authorization type, the transaction id, the match status, and the card expiry date (stored as MMYY) as MM/YY.

REQ-F-130: [Event-driven] When the fraud status is evaluated for display, the system shall show the fraud status, '-', then the fraud report date when the status is 'F' (confirmed fraud) or 'R' (fraud removed), otherwise show only '-'.

REQ-F-131: [Ubiquitous] The system shall show the merchant name, merchant id, merchant city, merchant state and merchant ZIP code of the authorization.


### Open Questions

OQ-023: Behavior when the authorization view is invoked with no caller data and the handling of PF3 are not described; what should the modernized system do in these cases? — Owner: business analyst, authorization operations


---


## 7. Authorization Fraud Marking
As a card authorization operator, I want to mark a selected pending authorization as fraud or remove an existing fraud mark so that confirmed fraud is recorded and the authorization's fraud status is kept up to date.

### Requirements

REQ-F-132: [Complex] While the authorization view has been re-entered, when the operator presses PF5, the system shall toggle the fraud mark on the selected authorization and redisplay the authorization view screen with the resulting details and message.

REQ-F-133: [Event-driven] When the operator requests the fraud toggle on the selected authorization, the system shall read the authorization for the account identifier and selected authorization key and, when its fraud status is confirmed ('F'), set the fraud status to removed ('R') and the fraud action to remove ('R').

REQ-F-134: [Event-driven] When the operator requests the fraud toggle and the selected authorization's fraud status is not confirmed ('F'), the system shall set the fraud status to confirmed ('F') and the fraud action to report ('F').

REQ-F-135: [Event-driven] When the fraud flag has been toggled on the selected authorization, the system shall submit a fraud request containing the updated authorization record, the account identifier and the customer identifier to the fraud service (the fraud processing program configured as 'COPAUS2C').

REQ-F-136: [Event-driven] When the fraud service call completes normally and reports update status success ('S'), the system shall replace the pending authorization detail in the authorization detail data store with the authorization record from the fraud request, persisting the toggled fraud flag.

REQ-F-137: [Unwanted] If the fraud service call completes normally but does not report update status success ('S'), then the system shall show the action message returned by the fraud service.

REQ-F-138: [Event-driven] When the fraud request submission has been handled, the system shall populate the authorization details for display.

REQ-F-139: [Event-driven] When the authorization detail replacement after a successful fraud service response returns status blank or 'FW', the system shall show 'AUTH FRAUD REMOVED...' when the fraud status is removed ('R'), otherwise show 'AUTH MARKED FRAUD...'.

REQ-F-140: [Unwanted] If the authorization detail replacement after a successful fraud service response returns any status other than blank or 'FW', then the system shall raise the error indicator, build the message ' System error while FRAUD Tagging, ROLLBACK' followed by the status, and display the screen.


### Open Questions

OQ-024: The handling of an abnormal (not normally completed) fraud service call is not described; what should the operator see and should the authorization detail remain unchanged? — Owner: business analyst, fraud operations

OQ-025: The fraud-tagging failure message text ends with 'ROLLBACK||' in the source; is '||' part of the message or a concatenation artifact, and does a rollback of the authorization fraud data store entry actually occur when the authorization detail replacement fails after the fraud service has already recorded the change? — Owner: fraud operations / technical lead


---


## 8. Authorization Fraud Reporting
As a fraud operations team, I want each fraud mark or fraud removal recorded in the authorization fraud data store with the authorization details and the report date so that reported fraud is tracked per card authorization.

### Requirements

REQ-F-141: [Ubiquitous] The system shall, each time a fraud report is processed, obtain the current system date, format it as a month-day-year date with separators and return it to the caller as the fraud report date.

REQ-F-142: [Ubiquitous] The system shall rebuild the authorization timestamp by taking year, month and day from positions 1-2, 3-4 and 5-6 of the original authorization date, computing the authorization time as 999999999 minus the complemented authorization time key, and taking hour, minute, second and millisecond from positions 1-2, 3-4, 5-6 and 7-9 of that result. The timestamp shall be formatted as year, month and day separated by '-', a space, hour, minute and second separated by '.', followed by the milliseconds and a fixed '000' suffix.

REQ-F-143: [Ubiquitous] The system shall insert a new row into the authorization fraud data store (CARDDEMO.AUTHFRDS) containing the card number, the rebuilt authorization timestamp (parsed with the format 'YY-MM-DD HH24.MI.SSNNNNNN'), authorization type, card expiry date, message type and source, authorization ID code, response code and reason, processing code, transaction and approved amounts, merchant category code, acquirer country code, entry mode, merchant ID, name, city, state and zip, transaction ID, match status, the fraud flag taken from the requested fraud action, the account identifier, the customer identifier, and a fraud report date of the current date. The merchant name length shall be set to the full declared length of the supplied merchant name.

REQ-F-144: [Event-driven] When the new fraud row is inserted successfully, the system shall set the fraud update status to success ('S') and return the fraud action message 'ADD SUCCESS' to the caller.

REQ-F-145: [Unwanted] If the fraud row insert is rejected as a duplicate (-803), then the system shall update the existing row in the authorization fraud data store whose card number matches the supplied card number and whose authorization timestamp matches the rebuilt timestamp (parsed with the format 'YY-MM-DD HH24.MI.SSNNNNNN'), setting the fraud flag to the requested fraud action and the fraud report date to the current date.

REQ-F-146: [Event-driven] When the existing fraud row is updated successfully, the system shall set the fraud update status to success ('S') and return the fraud action message 'UPDT SUCCESS' to the caller.


### Open Questions

OQ-026: The outcomes for a fraud row insert failure other than a duplicate (-803), and for a failed update of an existing fraud row, are not described; what status and message should be returned to the caller? — Owner: fraud operations / technical lead


---



## Generation Notes

The following context was trimmed or split for size during generation. All business rules were still processed (rules are never dropped); only supplementary naming/context blocks were reduced. This is disclosed for completeness:

- Entity catalog trimmed from 274 to 200 entries for this work item
