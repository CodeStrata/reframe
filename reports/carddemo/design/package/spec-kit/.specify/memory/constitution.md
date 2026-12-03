# aws-mainframe-modernization modernization constitution

## Non-negotiables

1. The legacy source is read-only; it is the reference, never changed.
2. Data is synthetic only; no production or personal data in code, tests or logs.
3. Every requirement, rule, acceptance criterion and task keeps its ID, so the build stays traceable to the legacy source (traceability.md).
4. The target stack is the engineer's: not given yet; nothing that depends on it is built until it is.
5. Final capabilities (signed off) are built to as written; draft ones are confirmed with the owner first.
6. Order of replacement: the order below, from each capability's risk and what it touches (P4-12): read-only first, then updates, then money, security and audit; capabilities that share data or screens are built together. Draft ones are confirmed with the owner first.
7. A business rule is kept exactly; a historical artifact is carried only after asking.

## Roles

- `business-rules`: Implements the capability's business rules and requirements exactly as specified, in the service layer.
- `ui-modernization`: Builds the modern screens to the prototype in ui-reference/ and the screen specifications.
- `data`: Models the data contracts on the target stack: tables, entities and their types.
- `api`: Builds the services and scheduled jobs the capability runs as, from the design notes.
- `test-generation`: Writes an automated test for every acceptance criterion, named by its ID.
- `compliance`: Reviews capabilities that touch money, card data, personal data, security or audit.

## Order of replacement

1. ABTP-C28 Validate a calendar date against a format mask (read-only): Read-only, so first: it touches nothing on the list; low risk.
2. ASG-C05 Stop the statement run on file errors (read-only): Read-only, so first: it touches reporting only; low risk.
3. ASG-C07 Publish statements as PDF (read-only): Read-only, so first: it touches reporting only; low risk.
4. TIRC-C04 Confirm and submit the report job (read-only): Read-only, so first: it touches reporting only; low risk.
5. CCRM-C04 Return to the main menu (read-only): Read-only, so first: it touches nothing on the list; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
6. TTRDM-C02 Browse and page the transaction type list (read-only): Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
7. TTRDM-C03 Filter the transaction type list (read-only): Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
8. TTRDM-C07 Browse the transaction type list and leave it (read-only): Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
9. TTRDM-C10 Show transaction type values and guidance on the maintenance screen (read-only): Read-only, so first: it touches reporting only; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
10. TTRDM-C12 Find a transaction type to maintain (read-only): Read-only, so first: it touches nothing on the list; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
11. TTRDM-C16 Navigate the maintenance screen with function keys (read-only): Read-only, so first: it touches nothing on the list; low risk. Follows Confirm and submit the report job: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y.
12. TIRC-C13 Date check result codes (read-only): Read-only, so first: it touches nothing on the list; low risk.
13. CADFM-C08 Answer system date and time requests (read-only): Read-only, so first: it touches reporting only; low risk.
14. SSOU-C05 Back up the FTP test file and submit the follow-on job (read-only): Read-only, so first: it touches nothing on the list; low risk.
15. UP-C01 Build batch COBOL programs (read-only): Read-only, so first: it touches nothing on the list; low risk.
16. UP-C02 Build screen maps (read-only): Read-only, so first: it touches nothing on the list; low risk.
17. UP-C08 Convert dates between YYYYMMDD and YYYY-MM-DD (read-only): Read-only, so first: it touches nothing on the list; low risk.
18. UP-C09 Pause processing for a set interval (read-only): Read-only, so first: it touches nothing on the list; low risk.
19. UP-C11 Retain generations of transaction files and reports (read-only): Read-only, so first: it touches nothing on the list; low risk.
20. UP-C12 Read transactions by processed timestamp (read-only): Read-only, so first: it touches nothing on the list; low risk.
21. ABTP-C05 Validate customer date of birth (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk.
22. ABTP-C09 Capture proposed changes to account and customer fields (updates): It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.
23. ABTP-C10 Validate proposed account and customer changes (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.
24. ABTP-C14 Validate account and customer dates (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.
25. ABTP-C16 Validate customer names, address and phone numbers (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.
26. ABTP-C19 Validate phone numbers on account update (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.
27. ABTP-C20 Validate account changes before saving (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.
28. ABTP-C21 Save confirmed account and customer changes (updates): It changes data, so after the read-only capabilities: it touches personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.
29. ABTP-C22 Navigate the account update screen (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSLKPCDY, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDPY, CSUTLDWY, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y, S-ACCOUNT-EDIT.
30. ABTP-C23 Look up an account to view (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVACT01Y, CVACT03Y, CVCRD01Y, CVCUS01Y.
31. TIRC-C08 Identify the account and card for a new transaction (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CVACT01Y, CVACT03Y.
32. CADFM-C04 Process authorization request messages from the queue (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.
33. CADFM-C10 Record each authorization as pending (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.
34. CADFM-C14 Mark or clear fraud on an authorization (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
35. CADFM-C15 Step through an account's authorizations (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
36. CADFM-C16 Mark or unmark an authorization as fraud (updates): It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y.
37. CCRM-C02 Page through the card list (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
38. CCRM-C03 Select a card to view or update (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
39. CCRM-C06 View a card's details (updates): It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
40. CCRM-C07 Find a card to update (updates): It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
41. CCRM-C08 Change and save a card's details (updates): It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
42. CCRM-C09 Leave the card update screen (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
43. CCRM-C10 Find a card to update (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
44. CCRM-C11 Edit and validate card details (updates): It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
45. CCRM-C12 Save confirmed card changes (updates): It changes data, so after the read-only capabilities: it touches card data, personal data, record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
46. CCRM-C13 Start over after an update (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
47. BMDEI-C02 Stop the export on any file failure (updates): It changes data, so after the read-only capabilities: it touches card data, personal data; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.
48. BMDEI-C05 Abort the import on any file failure (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.
49. TTRDM-C04 Select a row action and edit a description (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
50. TTRDM-C05 Confirm and apply an online update or delete (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
51. TTRDM-C06 Delete or update a transaction type from the list with F10 confirmation (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
52. TTRDM-C08 Edit and validate a transaction type description (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
53. TTRDM-C09 Cancel a pending maintenance action with F12 (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
54. TTRDM-C13 Change a transaction type description (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
55. TTRDM-C14 Add a new transaction type (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
56. TTRDM-C15 Delete a transaction type (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Validate customer date of birth: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
57. UP-C05 List the card cross-reference master (updates): It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Validate customer date of birth: they share CVACT03Y.
58. UP-C06 List the customer master (updates): It changes data, so after the read-only capabilities: it touches personal data, reporting only; medium risk. Follows Validate customer date of birth: they share CVCUS01Y.
59. UP-C07 Verify daily transactions against cards and accounts (updates): It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.
60. UP-C04 List the card master (updates): It changes data, so after the read-only capabilities: it touches card data, reporting only; medium risk. Follows Look up an account to view: they share CVACT02Y.
61. CADFM-C06 Run the expired authorization purge batch with checkpoints (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.
62. PADBR-C02 Unload pending authorization summaries and details to GSAM files (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.
63. PADBR-C03 Extract pending authorizations to root and child sequential files (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.
64. PADBR-C04 Reload pending authorization summaries into the database (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.
65. PADBR-C05 Reload pending authorization details under their summaries (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk. Follows Process authorization request messages from the queue: they share CIPAUDTY, CIPAUSMY.
66. TTRDM-C01 Batch maintenance of transaction types (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk. Follows Select a row action and edit a description: they share TRANSACTION_TYPE.
67. TIRC-C02 Consolidate transactions into the transaction master (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk.
68. PADBR-C01 Full image unload of the pending authorization database (updates): It changes data, so after the read-only capabilities: it touches card data; medium risk.
69. SSOU-C01 Load account and customer masters (updates): It changes data, so after the read-only capabilities: it touches personal data, record updates; medium risk.
70. SSOU-C02 Load card master and its account index (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.
71. SSOU-C03 Load card cross-reference and its account index (updates): It changes data, so after the read-only capabilities: it touches card data, record updates; medium risk.
72. TTRDM-C17 Apply batch maintenance and extract transaction reference data (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk.
73. TTRDM-C18 Load and back up transaction reference files (updates): It changes data, so after the read-only capabilities: it touches record updates; medium risk.
74. UP-C10 Define the customer master file (updates): It changes data, so after the read-only capabilities: it touches personal data; medium risk.
75. ABTP-C01 Export account master extracts (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk.
76. ABTP-C02 Calculate and post monthly interest (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
77. ABTP-C03 Validate daily transactions (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.
78. ABTP-C04 Post daily transactions (money, security and audit): Money, security or audit, so last: it touches audit, card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
79. ABTP-C06 Enter and check the account to update (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.
80. ABTP-C07 Retrieve account and customer details (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.
81. ABTP-C08 Show account and customer values on the update screen (money, security and audit): Money, security or audit, so last: it touches money, personal data, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.
82. ABTP-C11 Protect the save against concurrent changes (money, security and audit): Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
83. ABTP-C12 Edit account and customer details on the update screen (money, security and audit): Money, security or audit, so last: it touches money, personal data, security; high risk. Follows Export account master extracts: they share CVACT01Y.
84. ABTP-C13 Detect changes and control the update flow (money, security and audit): Money, security or audit, so last: it touches money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.
85. ABTP-C15 Validate account status, holder flag and amounts (money, security and audit): Money, security or audit, so last: it touches money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
86. ABTP-C17 Validate credit score, SSN and EFT account (money, security and audit): Money, security or audit, so last: it touches money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.
87. ABTP-C18 Save updated account and customer records (money, security and audit): Money, security or audit, so last: it touches money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
88. ABTP-C24 View account and customer details (money, security and audit): Money, security or audit, so last: it touches money, personal data, security; high risk. Follows Export account master extracts: they share CVACT01Y.
89. ABTP-C25 Enter and navigate the bill payment screen (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.
90. ABTP-C26 Validate and confirm a bill payment request (money, security and audit): Money, security or audit, so last: it touches money; high risk. Follows Export account master extracts: they share CVACT01Y.
91. ABTP-C27 Post a confirmed bill payment (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
92. ASG-C01 Prepare card transactions for statements (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.
93. ASG-C02 Produce one statement per card (money, security and audit): Money, security or audit, so last: it touches money, personal data, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.
94. ASG-C03 Show holder and account details on the statement (money, security and audit): Money, security or audit, so last: it touches money, personal data, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.
95. ASG-C04 List card transactions and statement total (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.
96. TIRC-C09 Validate the details of a new transaction (money, security and audit): Money, security or audit, so last: it touches money; high risk. Follows Export account master extracts: they share CVACT01Y.
97. TIRC-C10 Confirm and record a new transaction (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
98. TIRC-C11 Enter and leave the Transaction Add screen (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Export account master extracts: they share CVACT01Y.
99. TIRC-C12 Add a transaction online (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
100. CADFM-C01 Decide card authorization requests (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.
101. CADFM-C02 Look up card, account, customer and pending summary (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.
102. CADFM-C03 Record authorization in pending summary and detail (money, security and audit): Money, security or audit, so last: it touches card data, money, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
103. CADFM-C07 Answer account inquiry requests (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk. Follows Export account master extracts: they share CVACT01Y.
104. CADFM-C09 Decide and answer card authorization requests (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.
105. CADFM-C11 Look up an account's pending authorizations (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data; high risk. Follows Export account master extracts: they share CVACT01Y.
106. CADFM-C12 Browse pending authorizations page by page (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.
107. CADFM-C13 View an authorization's details (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk. Follows Export account master extracts: they share CVACT01Y.
108. BMDEI-C01 Export the full card portfolio to one migration file (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data, security; high risk. Follows Export account master extracts: they share CVACT01Y.
109. BMDEI-C03 Import the migration file into normalized target files (money, security and audit): Money, security or audit, so last: it touches card data, money, personal data, record updates; high risk. Follows Export account master extracts: they share CVACT01Y.
110. BMDEI-C04 Log unknown record types during import (money, security and audit): Money, security or audit, so last: it touches audit; high risk. Follows Export account master extracts: they share CVACT01Y.
111. TIRC-C01 Produce the daily transaction report (money, security and audit): Money, security or audit, so last: it touches card data, money, reporting only; high risk. Follows Calculate and post monthly interest: they share CVACT03Y, CVTRA05Y.
112. TIRC-C03 Request a transaction report for a period (money, security and audit): Money, security or audit, so last: it touches reporting only, security; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.
113. TIRC-C05 Browse the transaction list (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.
114. TIRC-C06 Browse and select transactions from the transaction list (money, security and audit): Money, security or audit, so last: it touches card data, security; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.
115. TIRC-C07 View a transaction's details (money, security and audit): Money, security or audit, so last: it touches card data, money, security; high risk. Follows Calculate and post monthly interest: they share CVTRA05Y.
116. CCRM-C01 Find cards in the card list (money, security and audit): Money, security or audit, so last: it touches card data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSSTRPFY, CSUSR01Y, CVCRD01Y.
117. CCRM-C05 View card details (money, security and audit): Money, security or audit, so last: it touches card data, personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSTRPFY, CSUSR01Y, CVCRD01Y, CVCUS01Y.
118. AMS-C01 Sign on to CardDemo and be routed by user type (money, security and audit): Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
119. AMS-C02 Choose a function from the main menu (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
120. AMS-C03 Choose an administrator function from the admin menu (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
121. TTRDM-C11 Leave transaction type maintenance (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSMSG02Y, CSSETATY, CSSTRPFY, CSUSR01Y, CSUTLDWY, CVCRD01Y.
122. USPM-C01 Browse user security records (money, security and audit): Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
123. USPM-C02 Select a user to update or delete from the list (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
124. USPM-C03 Add a new user (money, security and audit): Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
125. USPM-C04 Look up a user for update (money, security and audit): Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
126. USPM-C05 Update a user's security record (money, security and audit): Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
127. USPM-C06 Leave or navigate the Update User screen (money, security and audit): Money, security or audit, so last: it touches security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
128. USPM-C07 Look up a user before deletion (money, security and audit): Money, security or audit, so last: it touches personal data, security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
129. USPM-C08 Delete a user (money, security and audit): Money, security or audit, so last: it touches personal data, security, record updates; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
130. USPM-C09 Navigate the Delete User screen (money, security and audit): Money, security or audit, so last: it touches security; high risk. Follows Enter and check the account to update: they share COCOM01Y, COTTL01Y, CSDAT01Y, CSMSG01Y, CSUSR01Y.
131. CADFM-C05 Purge expired pending authorizations (money, security and audit): Money, security or audit, so last: it touches money, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY, CIPAUSMY.
132. CADFM-C17 Record fraud actions in the authorization fraud table (money, security and audit): Money, security or audit, so last: it touches audit, card data, personal data, record updates; high risk. Follows Decide card authorization requests: they share CIPAUDTY.
133. ABTP-C29 Run batch interest calculation and daily transaction posting (money, security and audit): Money, security or audit, so last: it touches money, record updates; high risk.
134. ABTP-C30 Load master files and produce account extracts (money, security and audit): Money, security or audit, so last: it touches money, record updates; high risk.
135. ASG-C06 Read statement data sources safely (money, security and audit): Money, security or audit, so last: it touches money, personal data, reporting only; high risk.
136. TIRC-C14 Category balance report (money, security and audit): Money, security or audit, so last: it touches money, reporting only; high risk.
137. TIRC-C15 Back up the transaction master (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk.
138. TIRC-C16 Extract one day's transactions (money, security and audit): Money, security or audit, so last: it touches card data, money; high risk.
139. TIRC-C17 Transaction report for a period (money, security and audit): Money, security or audit, so last: it touches card data, money, reporting only; high risk.
140. SSOU-C04 Deliver a test file to a remote server (money, security and audit): Money, security or audit, so last: it touches security; high risk.
141. SSOU-C06 Grant card transaction to its security group (money, security and audit): Money, security or audit, so last: it touches security; high risk.
142. UP-C03 Bind DB2 package and plan for CICS-DB2 programs (money, security and audit): Money, security or audit, so last: it touches security; high risk.
143. USPM-C10 Set up the keyed user security file for sign-on (money, security and audit): Money, security or audit, so last: it touches personal data, security, record updates; high risk.
144. USPM-C11 Seed the sequential and relative user security files (money, security and audit): Money, security or audit, so last: it touches personal data, security, record updates; high risk.

## Technical context

- **Language and version:** [FILL IN: language and version]
- **Primary dependencies:** [FILL IN: frameworks and libraries]
- **Storage:** [FILL IN: database and version]
- **Front end:** [FILL IN: UI framework and component library]
- **Testing:** [FILL IN: test frameworks]
- **Target platform:** [FILL IN: runtime and hosting]
- **Performance goals:** [FILL IN: response times and batch windows]
- **Constraints:** [FILL IN: limits the build must respect]
- **Scale and scope:** [FILL IN: users, volumes, data size]

## House conventions

- Coding standards: [FILL IN: style guide, linters and formatters]
- Naming: [FILL IN: packages, modules, classes, endpoints, tables]
- Error handling and logging: [FILL IN: exception policy, log format, what is never logged (card numbers, personal data)]
- Style reference: [FILL IN: path or link to the house's example screens and code, or its design system]
- Branching and review: [FILL IN: branch naming, pull request rules, who reviews]
- Definition of done: [FILL IN: the checks a task must pass: tests, coverage, review, security scan]

## Conventions

- Keep every ID: name the requirement and rule IDs in a comment where they are implemented, and each acceptance criterion's ID in its test.
- A business rule is kept exactly; formatting may be restyled; error handling keeps its messages word for word; ask before carrying a historical artifact.
- The legacy source is read-only and only for reference. Use synthetic data only, never production or personal data.
- Build a draft capability only after the owner confirms it; build final ones first.
- Money is an exact decimal, never a float; keep each field's precision from the data contracts.
- The screens follow the prototype in the Claude Code form's ui-reference/ and the screen specifications; meet WCAG 2.2 AA.
- A capability is done when its acceptance criteria pass and its golden dataset in golden/ shows no business difference (golden/README.md).
