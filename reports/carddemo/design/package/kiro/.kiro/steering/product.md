---
inclusion: always
---

# Product: aws-mainframe-modernization, modernized

The modernized application, designed by Reframe from the legacy source's reconciled requirements and rules. Signed-off functions are final; the rest are draft.

## Functions

- **Account Statement Generation: Account Balance and Transaction Processing (ABTP)**, draft: 30 capabilities
- **Account Statement Generation: Account Statement Generation (ASG)**, draft: 7 capabilities
- **Account Statement Generation: Transaction Inquiry Reporting and Consolidation (TIRC)**, draft: 17 capabilities
- **Card Authorization Control: Card Authorization Decision and Fraud Management (CADFM)**, draft: 17 capabilities
- **Card Authorization Control: Pending Authorization Database Backup and Restore (PADBR)**, draft: 5 capabilities
- **Credit Card Record Management: Credit Card Record Management (CCRM)**, draft: 13 capabilities
- **Programs not in a business function: Unassigned-Programs (UP)**, draft: 12 capabilities
- **System Configuration Migration: Branch Migration Data Export and Import (BMDEI)**, draft: 5 capabilities
- **System Configuration Migration: System Setup and Operational Utilities (SSOU)**, draft: 6 capabilities
- **Technical: Application Menu and Signon (AMS)**, draft: 3 capabilities
- **Transaction Type Reference Maintenance: Transaction Type Reference Data Maintenance (TTRDM)**, draft: 18 capabilities
- **User Security Profile Management: User Security Profile Management (USPM)**, draft: 11 capabilities

## Journeys

- J01 Find and view an account: Look up an account by number and see its balances, limits, dates and the linked customer's details.
- J02 Update an account: Change an account's status, dates, limits and balances and its customer's personal details, with every change checked before it is saved.
- J03 Pay a bill: Pay off an account's current balance online and have the payment recorded as a transaction.
- J04 Find and view a transaction: Browse the transactions on file, pick one and see its full details, including card and merchant.
- J05 Add a transaction: Key in a new transaction for an account or card, have it checked and confirmed, and record it.
- J06 Request a transaction report: Submit a monthly, yearly or custom date-range transaction report for printing.
- J07 Review an account's pending authorizations: Look up an account, see its customer details, limits and pending-authorization totals, page through its authorizations and open any of them to see the full decision and merchant details.
- J08 Mark or clear fraud on an authorization: Find a pending authorization and report it as fraud, or remove a wrongly reported fraud mark, with the change recorded in the fraud table.
- J09 Find cards in the card list: Browse the credit card list, narrowed by account or card number, to find the card record to work on.
- J10 View a card from the card list: Pick a card in the card list and see its embossed name, expiry date and active status.
- J11 Look up a card by number: Look up a credit card by its account and card number and see its details.
- J12 Update a card from the card list: Pick a card in the card list, change its embossed name, active status or expiry date, and save the change safely.
- J13 Update a card by number: Look up a card by account and card number, change its embossed name, active status or expiry date, and save the change safely.
- J14 Sign in: Sign on with a User ID and Password and reach the menu meant for your user type.
- J15 Open a function from the main menu: Pick a numbered option from the main menu to open an account, card, transaction, report, bill payment or pending authorization function, then sign off.
- J16 Open an administration function: Sign on as an administrator and pick a user-security or transaction-type administration function from the admin menu.
- J17 Browse and maintain transaction types from the list: Find transaction types by paging and filtering the list, then change a description or delete a type right on the list after confirming with F10.
- J18 Look up, change or delete a transaction type: Look up one transaction type by its code, then change its description or delete it after confirming, or cancel without changing anything.
- J19 Add a new transaction type: Create a transaction type that is not yet in the reference table, giving its code and description.
- J20 Browse users: Find a user of the application by paging through the user list from a chosen user ID.
- J21 Add a user: Create a new user with a user ID, password and user type so they can sign in.
- J22 Update a user: Change a user's name, password or user type.
- J23 Delete a user: Remove a user so they can no longer sign in.
