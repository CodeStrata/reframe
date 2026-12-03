# Golden datasets

One dataset per capability: the cases the new system must answer as the legacy one does. Each case comes from a worked example of a rule or a row of a decision table, and names its rule (`<CODE>-BR-<n>`), the legacy source lines and the acceptance criteria it backs.

**The expected outputs come from the reconciled rules and their worked examples, not from running the legacy programs: equivalence is asserted from the rules, not proven against the legacy system (P4-13 may capture real outputs).**

## A case

| Field | What it holds |
|---|---|
| `id` | `<capability>-GD-<n>`, kept with the capability's other IDs |
| `rule`, `from`, `source`, `program` | The rule it covers, the example or table row it comes from, and the legacy lines behind it |
| `input` | Each input field and value, with its kind: money, date, status, id, count or text |
| `expected` | The outcome in words, the messages and codes it quotes (`literals`), and any values to compare |
| `edge` | True for the failing or exceptional path: a validation or error-handling rule, or an outcome that rejects, fails or abends |
| `target` | What it is run against: a modern screen by its ID, the scheduled job that replaces a legacy program, or the capability's service |
| `criteria` | The acceptance criteria the case backs |

`uncovered` lists the input combinations a decision table leaves to no rule: each is a question for the owner, not a case.

## Running them

Run each case's input through the target on your stack, record what the system answered by case ID, then compare:

```bash
python3 golden/compare.py golden/<capability>.json actual.json --report report.json
```

`actual.json` maps each case ID to `{"text": "<what the system showed>", "values": {"<field>": "<value>"}}`. A quoted message must appear word for word, and money, dates, status codes, IDs and counts must have the same value. A difference only in how something is written (padding, case, spacing, an amount's or a date's layout) is reported as *formatting*, apart from a *business* difference. `compare.py` uses the Python standard library only; port it if your tests run elsewhere.

A case with nothing to compare (no quoted message and no stated value) is *unchecked*, and an unchecked case is never a pass: `compare.py` exits 0 only when every case was checked and none differs, 1 when a case differs or was not answered, and 2 when nothing differs but some cases were unchecked. Assert those outcomes in your own tests, then run it with `--allow-unchecked`.

## The datasets (126, 1420 cases)

| Capability | Status | Cases | Edge cases | Uncovered |
|---|---|---|---|---|
| [ABTP-C01](ABTP-C01.json) Export account master extracts | draft | 8 | 2 | 0 |
| [ABTP-C02](ABTP-C02.json) Calculate and post monthly interest | draft | 23 | 7 | 1 |
| [ABTP-C03](ABTP-C03.json) Validate daily transactions | draft | 31 | 27 | 1 |
| [ABTP-C04](ABTP-C04.json) Post daily transactions | draft | 24 | 13 | 0 |
| [ABTP-C05](ABTP-C05.json) Validate customer date of birth | draft | 2 | 2 | 0 |
| [ABTP-C06](ABTP-C06.json) Enter and check the account to update | draft | 12 | 8 | 0 |
| [ABTP-C07](ABTP-C07.json) Retrieve account and customer details | draft | 13 | 8 | 1 |
| [ABTP-C08](ABTP-C08.json) Show account and customer values on the update screen | draft | 11 | 5 | 1 |
| [ABTP-C10](ABTP-C10.json) Validate proposed account and customer changes | draft | 16 | 13 | 3 |
| [ABTP-C11](ABTP-C11.json) Protect the save against concurrent changes | draft | 3 | 3 | 0 |
| [ABTP-C12](ABTP-C12.json) Edit account and customer details on the update screen | draft | 9 | 1 | 2 |
| [ABTP-C13](ABTP-C13.json) Detect changes and control the update flow | draft | 8 | 1 | 1 |
| [ABTP-C14](ABTP-C14.json) Validate account and customer dates | draft | 16 | 14 | 0 |
| [ABTP-C15](ABTP-C15.json) Validate account status, holder flag and amounts | draft | 4 | 3 | 0 |
| [ABTP-C16](ABTP-C16.json) Validate customer names, address and phone numbers | draft | 18 | 17 | 2 |
| [ABTP-C17](ABTP-C17.json) Validate credit score, SSN and EFT account | draft | 11 | 10 | 0 |
| [ABTP-C19](ABTP-C19.json) Validate phone numbers on account update | draft | 9 | 9 | 3 |
| [ABTP-C20](ABTP-C20.json) Validate account changes before saving | draft | 9 | 5 | 0 |
| [ABTP-C21](ABTP-C21.json) Save confirmed account and customer changes | draft | 14 | 8 | 0 |
| [ABTP-C22](ABTP-C22.json) Navigate the account update screen | draft | 14 | 3 | 1 |
| [ABTP-C23](ABTP-C23.json) Look up an account to view | draft | 16 | 13 | 1 |
| [ABTP-C24](ABTP-C24.json) View account and customer details | draft | 6 | 1 | 0 |
| [ABTP-C25](ABTP-C25.json) Enter and navigate the bill payment screen | draft | 2 | 1 | 0 |
| [ABTP-C26](ABTP-C26.json) Validate and confirm a bill payment request | draft | 20 | 14 | 3 |
| [ABTP-C27](ABTP-C27.json) Post a confirmed bill payment | draft | 15 | 6 | 1 |
| [ABTP-C28](ABTP-C28.json) Validate a calendar date against a format mask | draft | 24 | 17 | 2 |
| [ABTP-C29](ABTP-C29.json) Run batch interest calculation and daily transaction posting | draft | 5 | 0 | 0 |
| [ABTP-C30](ABTP-C30.json) Load master files and produce account extracts | draft | 2 | 2 | 0 |
| [ASG-C02](ASG-C02.json) Produce one statement per card | draft | 7 | 0 | 0 |
| [ASG-C03](ASG-C03.json) Show holder and account details on the statement | draft | 3 | 0 | 0 |
| [ASG-C04](ASG-C04.json) List card transactions and statement total | draft | 3 | 0 | 0 |
| [ASG-C05](ASG-C05.json) Stop the statement run on file errors | draft | 10 | 8 | 0 |
| [ASG-C06](ASG-C06.json) Read statement data sources safely | draft | 5 | 0 | 0 |
| [TIRC-C01](TIRC-C01.json) Produce the daily transaction report | draft | 17 | 4 | 1 |
| [TIRC-C02](TIRC-C02.json) Consolidate transactions into the transaction master | draft | 1 | 0 | 0 |
| [TIRC-C03](TIRC-C03.json) Request a transaction report for a period | draft | 27 | 11 | 1 |
| [TIRC-C04](TIRC-C04.json) Confirm and submit the report job | draft | 7 | 1 | 0 |
| [TIRC-C05](TIRC-C05.json) Browse the transaction list | draft | 20 | 6 | 3 |
| [TIRC-C06](TIRC-C06.json) Browse and select transactions from the transaction list | draft | 17 | 2 | 2 |
| [TIRC-C07](TIRC-C07.json) View a transaction's details | draft | 18 | 9 | 0 |
| [TIRC-C08](TIRC-C08.json) Identify the account and card for a new transaction | draft | 17 | 13 | 0 |
| [TIRC-C09](TIRC-C09.json) Validate the details of a new transaction | draft | 25 | 25 | 0 |
| [TIRC-C10](TIRC-C10.json) Confirm and record a new transaction | draft | 9 | 5 | 2 |
| [TIRC-C11](TIRC-C11.json) Enter and leave the Transaction Add screen | draft | 6 | 2 | 2 |
| [TIRC-C12](TIRC-C12.json) Add a transaction online | draft | 23 | 16 | 1 |
| [TIRC-C13](TIRC-C13.json) Date check result codes | draft | 14 | 7 | 4 |
| [TIRC-C14](TIRC-C14.json) Category balance report | draft | 1 | 0 | 0 |
| [TIRC-C15](TIRC-C15.json) Back up the transaction master | draft | 2 | 2 | 0 |
| [TIRC-C16](TIRC-C16.json) Extract one day's transactions | draft | 2 | 0 | 0 |
| [TIRC-C17](TIRC-C17.json) Transaction report for a period | draft | 15 | 4 | 0 |
| [CADFM-C01](CADFM-C01.json) Decide card authorization requests | draft | 17 | 10 | 2 |
| [CADFM-C02](CADFM-C02.json) Look up card, account, customer and pending summary | draft | 7 | 7 | 0 |
| [CADFM-C03](CADFM-C03.json) Record authorization in pending summary and detail | draft | 7 | 2 | 0 |
| [CADFM-C05](CADFM-C05.json) Purge expired pending authorizations | draft | 17 | 5 | 0 |
| [CADFM-C06](CADFM-C06.json) Run the expired authorization purge batch with checkpoints | draft | 2 | 1 | 0 |
| [CADFM-C07](CADFM-C07.json) Answer account inquiry requests | draft | 8 | 6 | 0 |
| [CADFM-C08](CADFM-C08.json) Answer system date and time requests | draft | 9 | 6 | 0 |
| [CADFM-C09](CADFM-C09.json) Decide and answer card authorization requests | draft | 14 | 4 | 3 |
| [CADFM-C10](CADFM-C10.json) Record each authorization as pending | draft | 4 | 2 | 0 |
| [CADFM-C11](CADFM-C11.json) Look up an account's pending authorizations | draft | 14 | 6 | 1 |
| [CADFM-C12](CADFM-C12.json) Browse pending authorizations page by page | draft | 10 | 1 | 0 |
| [CADFM-C13](CADFM-C13.json) View an authorization's details | draft | 21 | 9 | 0 |
| [CADFM-C14](CADFM-C14.json) Mark or clear fraud on an authorization | draft | 12 | 1 | 1 |
| [CADFM-C15](CADFM-C15.json) Step through an account's authorizations | draft | 3 | 1 | 0 |
| [CADFM-C16](CADFM-C16.json) Mark or unmark an authorization as fraud | draft | 9 | 3 | 1 |
| [CADFM-C17](CADFM-C17.json) Record fraud actions in the authorization fraud table | draft | 7 | 2 | 0 |
| [PADBR-C01](PADBR-C01.json) Full image unload of the pending authorization database | draft | 2 | 2 | 0 |
| [PADBR-C02](PADBR-C02.json) Unload pending authorization summaries and details to GSAM files | draft | 7 | 1 | 2 |
| [PADBR-C03](PADBR-C03.json) Extract pending authorizations to root and child sequential files | draft | 11 | 4 | 1 |
| [PADBR-C04](PADBR-C04.json) Reload pending authorization summaries into the database | draft | 10 | 3 | 0 |
| [PADBR-C05](PADBR-C05.json) Reload pending authorization details under their summaries | draft | 10 | 4 | 0 |
| [CCRM-C01](CCRM-C01.json) Find cards in the card list | draft | 33 | 13 | 0 |
| [CCRM-C02](CCRM-C02.json) Page through the card list | draft | 10 | 0 | 0 |
| [CCRM-C03](CCRM-C03.json) Select a card to view or update | draft | 13 | 8 | 0 |
| [CCRM-C05](CCRM-C05.json) View card details | draft | 28 | 21 | 1 |
| [CCRM-C06](CCRM-C06.json) View a card's details | draft | 15 | 9 | 1 |
| [CCRM-C07](CCRM-C07.json) Find a card to update | draft | 19 | 12 | 2 |
| [CCRM-C08](CCRM-C08.json) Change and save a card's details | draft | 28 | 16 | 2 |
| [CCRM-C10](CCRM-C10.json) Find a card to update | draft | 6 | 3 | 4 |
| [CCRM-C11](CCRM-C11.json) Edit and validate card details | draft | 17 | 13 | 0 |
| [CCRM-C12](CCRM-C12.json) Save confirmed card changes | draft | 8 | 3 | 1 |
| [CCRM-C13](CCRM-C13.json) Start over after an update | draft | 2 | 0 | 0 |
| [UP-C03](UP-C03.json) Bind DB2 package and plan for CICS-DB2 programs | draft | 4 | 1 | 1 |
| [UP-C04](UP-C04.json) List the card master | draft | 8 | 3 | 2 |
| [UP-C05](UP-C05.json) List the card cross-reference master | draft | 2 | 0 | 0 |
| [UP-C06](UP-C06.json) List the customer master | draft | 2 | 0 | 0 |
| [UP-C07](UP-C07.json) Verify daily transactions against cards and accounts | draft | 11 | 4 | 2 |
| [UP-C08](UP-C08.json) Convert dates between YYYYMMDD and YYYY-MM-DD | draft | 6 | 4 | 1 |
| [UP-C11](UP-C11.json) Retain generations of transaction files and reports | draft | 7 | 0 | 0 |
| [BMDEI-C01](BMDEI-C01.json) Export the full card portfolio to one migration file | draft | 7 | 0 | 0 |
| [BMDEI-C02](BMDEI-C02.json) Stop the export on any file failure | draft | 5 | 5 | 0 |
| [BMDEI-C03](BMDEI-C03.json) Import the migration file into normalized target files | draft | 15 | 10 | 0 |
| [BMDEI-C04](BMDEI-C04.json) Log unknown record types during import | draft | 5 | 4 | 0 |
| [BMDEI-C05](BMDEI-C05.json) Abort the import on any file failure | draft | 10 | 7 | 1 |
| [SSOU-C04](SSOU-C04.json) Deliver a test file to a remote server | draft | 1 | 0 | 0 |
| [SSOU-C06](SSOU-C06.json) Grant card transaction to its security group | draft | 1 | 0 | 0 |
| [AMS-C01](AMS-C01.json) Sign on to CardDemo and be routed by user type | draft | 23 | 8 | 0 |
| [AMS-C02](AMS-C02.json) Choose a function from the main menu | draft | 17 | 6 | 1 |
| [AMS-C03](AMS-C03.json) Choose an administrator function from the admin menu | draft | 14 | 3 | 0 |
| [TTRDM-C01](TTRDM-C01.json) Batch maintenance of transaction types | draft | 12 | 5 | 0 |
| [TTRDM-C02](TTRDM-C02.json) Browse and page the transaction type list | draft | 14 | 3 | 0 |
| [TTRDM-C03](TTRDM-C03.json) Filter the transaction type list | draft | 19 | 5 | 0 |
| [TTRDM-C04](TTRDM-C04.json) Select a row action and edit a description | draft | 19 | 13 | 2 |
| [TTRDM-C05](TTRDM-C05.json) Confirm and apply an online update or delete | draft | 15 | 7 | 2 |
| [TTRDM-C06](TTRDM-C06.json) Delete or update a transaction type from the list with F10 confirmation | draft | 15 | 3 | 1 |
| [TTRDM-C07](TTRDM-C07.json) Browse the transaction type list and leave it | draft | 11 | 2 | 0 |
| [TTRDM-C08](TTRDM-C08.json) Edit and validate a transaction type description | draft | 18 | 8 | 2 |
| [TTRDM-C09](TTRDM-C09.json) Cancel a pending maintenance action with F12 | draft | 6 | 4 | 1 |
| [TTRDM-C10](TTRDM-C10.json) Show transaction type values and guidance on the maintenance screen | draft | 14 | 5 | 0 |
| [TTRDM-C12](TTRDM-C12.json) Find a transaction type to maintain | draft | 9 | 4 | 0 |
| [TTRDM-C13](TTRDM-C13.json) Change a transaction type description | draft | 17 | 5 | 3 |
| [TTRDM-C14](TTRDM-C14.json) Add a new transaction type | draft | 2 | 0 | 0 |
| [TTRDM-C15](TTRDM-C15.json) Delete a transaction type | draft | 6 | 2 | 1 |
| [TTRDM-C16](TTRDM-C16.json) Navigate the maintenance screen with function keys | draft | 17 | 8 | 2 |
| [TTRDM-C17](TTRDM-C17.json) Apply batch maintenance and extract transaction reference data | draft | 2 | 2 | 0 |
| [USPM-C01](USPM-C01.json) Browse user security records | draft | 18 | 2 | 1 |
| [USPM-C02](USPM-C02.json) Select a user to update or delete from the list | draft | 11 | 2 | 0 |
| [USPM-C03](USPM-C03.json) Add a new user | draft | 20 | 15 | 1 |
| [USPM-C04](USPM-C04.json) Look up a user for update | draft | 13 | 6 | 0 |
| [USPM-C05](USPM-C05.json) Update a user's security record | draft | 20 | 15 | 2 |
| [USPM-C06](USPM-C06.json) Leave or navigate the Update User screen | draft | 3 | 1 | 0 |
| [USPM-C07](USPM-C07.json) Look up a user before deletion | draft | 9 | 5 | 0 |
| [USPM-C08](USPM-C08.json) Delete a user | draft | 5 | 3 | 0 |
| [USPM-C09](USPM-C09.json) Navigate the Delete User screen | draft | 7 | 2 | 0 |
| [USPM-C10](USPM-C10.json) Set up the keyed user security file for sign-on | draft | 3 | 0 | 0 |
| [USPM-C11](USPM-C11.json) Seed the sequential and relative user security files | draft | 3 | 0 | 0 |
