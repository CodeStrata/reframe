# aws-mainframe-modernization, modernized

Build the modernized application from the specifications here. Each capability's specification is in `specs/`; the build tasks, each for a role, are in `tasks.md`; the prototype in `ui-reference/index.html` is the UI to build to; the data contracts are in `data-contracts.md`; `traceability.md` takes every ID back to the legacy source.

## Target stack

- Front end: [FILL IN: front end, for example React with TypeScript]
- Back end: [FILL IN: back end, for example Java 21 with Spring Boot]
- Data: [FILL IN: data store, for example PostgreSQL]

**Not given yet.** Give it with `reframe design --stack "<front end>; <back end>; <data>"` and write the package again, so the data contracts get the stack's types; Reframe never chooses a stack. Until then, build nothing that depends on it.

### Target architecture

- Versions: [FILL IN: language, framework and runtime versions]
- Build and dependencies: [FILL IN: build tool, package manager, repository layout]
- Testing: [FILL IN: unit, integration and end-to-end test frameworks, and the command that runs them]
- Hosting and deployment: [FILL IN: where it runs, environments, CI/CD]
- Security: [FILL IN: authentication, authorization, secrets handling]
- Integration: [FILL IN: the systems it calls or is called by, messaging, file transfers]
- Non-functional needs: [FILL IN: response times, volumes, availability, batch windows, retention]

Or put these in `target-architecture.md` in the design context folder and write the package again with `--context`.

## Conventions

- Keep every ID: name the requirement and rule IDs in a comment where they are implemented, and each acceptance criterion's ID in its test.
- A business rule is kept exactly; formatting may be restyled; error handling keeps its messages word for word; ask before carrying a historical artifact.
- The legacy source is read-only and only for reference. Use synthetic data only, never production or personal data.
- Build a draft capability only after the owner confirms it; build final ones first.
- Money is an exact decimal, never a float; keep each field's precision from the data contracts.
- The screens follow the prototype in the Claude Code form's ui-reference/ and the screen specifications; meet WCAG 2.2 AA.
- A capability is done when its acceptance criteria pass and its golden dataset in golden/ shows no business difference (golden/README.md).

## House conventions

- Coding standards: [FILL IN: style guide, linters and formatters]
- Naming: [FILL IN: packages, modules, classes, endpoints, tables]
- Error handling and logging: [FILL IN: exception policy, log format, what is never logged (card numbers, personal data)]
- Style reference: [FILL IN: path or link to the house's example screens and code, or its design system]
- Branching and review: [FILL IN: branch naming, pull request rules, who reviews]
- Definition of done: [FILL IN: the checks a task must pass: tests, coverage, review, security scan]

## Skills

In `.claude/skills/`: `build-capability`, `write-acceptance-tests`, `model-data-contract`, `build-screen`. Fill in their placeholders first; START-HERE.md says how.

## Capabilities

- [ABTP-C01 Export account master extracts](specs/abtp-01-export-account-master-extracts.md): draft, scheduled job
- [ABTP-C02 Calculate and post monthly interest](specs/abtp-02-calculate-and-post-monthly-interest.md): draft, scheduled job
- [ABTP-C03 Validate daily transactions](specs/abtp-03-validate-daily-transactions.md): draft, scheduled job
- [ABTP-C04 Post daily transactions](specs/abtp-04-post-daily-transactions.md): draft, scheduled job
- [ABTP-C05 Validate customer date of birth](specs/abtp-05-validate-customer-date-of-birth.md): draft, online
- [ABTP-C06 Enter and check the account to update](specs/abtp-06-enter-and-check-the-account-to-update.md): draft, online
- [ABTP-C07 Retrieve account and customer details](specs/abtp-07-retrieve-account-and-customer-details.md): draft, online
- [ABTP-C08 Show account and customer values on the update screen](specs/abtp-08-show-account-and-customer-values-on-the-update-scr.md): draft, online
- [ABTP-C09 Capture proposed changes to account and customer fields](specs/abtp-09-capture-proposed-changes-to-account-and-customer-f.md): draft, online
- [ABTP-C10 Validate proposed account and customer changes](specs/abtp-10-validate-proposed-account-and-customer-changes.md): draft, online
- [ABTP-C11 Protect the save against concurrent changes](specs/abtp-11-protect-the-save-against-concurrent-changes.md): draft, online
- [ABTP-C12 Edit account and customer details on the update screen](specs/abtp-12-edit-account-and-customer-details-on-the-update-sc.md): draft, online
- [ABTP-C13 Detect changes and control the update flow](specs/abtp-13-detect-changes-and-control-the-update-flow.md): draft, online
- [ABTP-C14 Validate account and customer dates](specs/abtp-14-validate-account-and-customer-dates.md): draft, online
- [ABTP-C15 Validate account status, holder flag and amounts](specs/abtp-15-validate-account-status-holder-flag-and-amounts.md): draft, online
- [ABTP-C16 Validate customer names, address and phone numbers](specs/abtp-16-validate-customer-names-address-and-phone-numbers.md): draft, online
- [ABTP-C17 Validate credit score, SSN and EFT account](specs/abtp-17-validate-credit-score-ssn-and-eft-account.md): draft, online
- [ABTP-C18 Save updated account and customer records](specs/abtp-18-save-updated-account-and-customer-records.md): draft, online
- [ABTP-C19 Validate phone numbers on account update](specs/abtp-19-validate-phone-numbers-on-account-update.md): draft, online
- [ABTP-C20 Validate account changes before saving](specs/abtp-20-validate-account-changes-before-saving.md): draft, online
- [ABTP-C21 Save confirmed account and customer changes](specs/abtp-21-save-confirmed-account-and-customer-changes.md): draft, online
- [ABTP-C22 Navigate the account update screen](specs/abtp-22-navigate-the-account-update-screen.md): draft, online
- [ABTP-C23 Look up an account to view](specs/abtp-23-look-up-an-account-to-view.md): draft, online
- [ABTP-C24 View account and customer details](specs/abtp-24-view-account-and-customer-details.md): draft, online
- [ABTP-C25 Enter and navigate the bill payment screen](specs/abtp-25-enter-and-navigate-the-bill-payment-screen.md): draft, online
- [ABTP-C26 Validate and confirm a bill payment request](specs/abtp-26-validate-and-confirm-a-bill-payment-request.md): draft, online
- [ABTP-C27 Post a confirmed bill payment](specs/abtp-27-post-a-confirmed-bill-payment.md): draft, online
- [ABTP-C28 Validate a calendar date against a format mask](specs/abtp-28-validate-a-calendar-date-against-a-format-mask.md): draft, online
- [ABTP-C29 Run batch interest calculation and daily transaction posting](specs/abtp-29-run-batch-interest-calculation-and-daily-transacti.md): draft, scheduled job
- [ABTP-C30 Load master files and produce account extracts](specs/abtp-30-load-master-files-and-produce-account-extracts.md): draft, scheduled job
- [ASG-C01 Prepare card transactions for statements](specs/asg-01-prepare-card-transactions-for-statements.md): draft, scheduled job
- [ASG-C02 Produce one statement per card](specs/asg-02-produce-one-statement-per-card.md): draft, scheduled job
- [ASG-C03 Show holder and account details on the statement](specs/asg-03-show-holder-and-account-details-on-the-statement.md): draft, scheduled job
- [ASG-C04 List card transactions and statement total](specs/asg-04-list-card-transactions-and-statement-total.md): draft, scheduled job
- [ASG-C05 Stop the statement run on file errors](specs/asg-05-stop-the-statement-run-on-file-errors.md): draft, scheduled job
- [ASG-C06 Read statement data sources safely](specs/asg-06-read-statement-data-sources-safely.md): draft, scheduled job
- [ASG-C07 Publish statements as PDF](specs/asg-07-publish-statements-as-pdf.md): draft, scheduled job
- [TIRC-C01 Produce the daily transaction report](specs/tirc-01-produce-the-daily-transaction-report.md): draft, scheduled job
- [TIRC-C02 Consolidate transactions into the transaction master](specs/tirc-02-consolidate-transactions-into-the-transaction-mast.md): draft, scheduled job
- [TIRC-C03 Request a transaction report for a period](specs/tirc-03-request-a-transaction-report-for-a-period.md): draft, online
- [TIRC-C04 Confirm and submit the report job](specs/tirc-04-confirm-and-submit-the-report-job.md): draft, online
- [TIRC-C05 Browse the transaction list](specs/tirc-05-browse-the-transaction-list.md): draft, online
- [TIRC-C06 Browse and select transactions from the transaction list](specs/tirc-06-browse-and-select-transactions-from-the-transactio.md): draft, online
- [TIRC-C07 View a transaction's details](specs/tirc-07-view-a-transaction-s-details.md): draft, online
- [TIRC-C08 Identify the account and card for a new transaction](specs/tirc-08-identify-the-account-and-card-for-a-new-transactio.md): draft, online
- [TIRC-C09 Validate the details of a new transaction](specs/tirc-09-validate-the-details-of-a-new-transaction.md): draft, online
- [TIRC-C10 Confirm and record a new transaction](specs/tirc-10-confirm-and-record-a-new-transaction.md): draft, online
- [TIRC-C11 Enter and leave the Transaction Add screen](specs/tirc-11-enter-and-leave-the-transaction-add-screen.md): draft, online
- [TIRC-C12 Add a transaction online](specs/tirc-12-add-a-transaction-online.md): draft, online
- [TIRC-C13 Date check result codes](specs/tirc-13-date-check-result-codes.md): draft, online
- [TIRC-C14 Category balance report](specs/tirc-14-category-balance-report.md): draft, scheduled job
- [TIRC-C15 Back up the transaction master](specs/tirc-15-back-up-the-transaction-master.md): draft, scheduled job
- [TIRC-C16 Extract one day's transactions](specs/tirc-16-extract-one-day-s-transactions.md): draft, scheduled job
- [TIRC-C17 Transaction report for a period](specs/tirc-17-transaction-report-for-a-period.md): draft, scheduled job
- [CADFM-C01 Decide card authorization requests](specs/cadfm-01-decide-card-authorization-requests.md): draft, online
- [CADFM-C02 Look up card, account, customer and pending summary](specs/cadfm-02-look-up-card-account-customer-and-pending-summary.md): draft, online
- [CADFM-C03 Record authorization in pending summary and detail](specs/cadfm-03-record-authorization-in-pending-summary-and-detail.md): draft, online
- [CADFM-C04 Process authorization request messages from the queue](specs/cadfm-04-process-authorization-request-messages-from-the-qu.md): draft, online
- [CADFM-C05 Purge expired pending authorizations](specs/cadfm-05-purge-expired-pending-authorizations.md): draft, scheduled job
- [CADFM-C06 Run the expired authorization purge batch with checkpoints](specs/cadfm-06-run-the-expired-authorization-purge-batch-with-che.md): draft, scheduled job
- [CADFM-C07 Answer account inquiry requests](specs/cadfm-07-answer-account-inquiry-requests.md): draft, online
- [CADFM-C08 Answer system date and time requests](specs/cadfm-08-answer-system-date-and-time-requests.md): draft, online
- [CADFM-C09 Decide and answer card authorization requests](specs/cadfm-09-decide-and-answer-card-authorization-requests.md): draft, online
- [CADFM-C10 Record each authorization as pending](specs/cadfm-10-record-each-authorization-as-pending.md): draft, online
- [CADFM-C11 Look up an account's pending authorizations](specs/cadfm-11-look-up-an-account-s-pending-authorizations.md): draft, online
- [CADFM-C12 Browse pending authorizations page by page](specs/cadfm-12-browse-pending-authorizations-page-by-page.md): draft, online
- [CADFM-C13 View an authorization's details](specs/cadfm-13-view-an-authorization-s-details.md): draft, online
- [CADFM-C14 Mark or clear fraud on an authorization](specs/cadfm-14-mark-or-clear-fraud-on-an-authorization.md): draft, online
- [CADFM-C15 Step through an account's authorizations](specs/cadfm-15-step-through-an-account-s-authorizations.md): draft, online
- [CADFM-C16 Mark or unmark an authorization as fraud](specs/cadfm-16-mark-or-unmark-an-authorization-as-fraud.md): draft, online
- [CADFM-C17 Record fraud actions in the authorization fraud table](specs/cadfm-17-record-fraud-actions-in-the-authorization-fraud-ta.md): draft, online
- [PADBR-C01 Full image unload of the pending authorization database](specs/padbr-01-full-image-unload-of-the-pending-authorization-dat.md): draft, scheduled job
- [PADBR-C02 Unload pending authorization summaries and details to GSAM files](specs/padbr-02-unload-pending-authorization-summaries-and-details.md): draft, scheduled job
- [PADBR-C03 Extract pending authorizations to root and child sequential files](specs/padbr-03-extract-pending-authorizations-to-root-and-child-s.md): draft, scheduled job
- [PADBR-C04 Reload pending authorization summaries into the database](specs/padbr-04-reload-pending-authorization-summaries-into-the-da.md): draft, scheduled job
- [PADBR-C05 Reload pending authorization details under their summaries](specs/padbr-05-reload-pending-authorization-details-under-their-s.md): draft, scheduled job
- [CCRM-C01 Find cards in the card list](specs/ccrm-01-find-cards-in-the-card-list.md): draft, online
- [CCRM-C02 Page through the card list](specs/ccrm-02-page-through-the-card-list.md): draft, online
- [CCRM-C03 Select a card to view or update](specs/ccrm-03-select-a-card-to-view-or-update.md): draft, online
- [CCRM-C04 Return to the main menu](specs/ccrm-04-return-to-the-main-menu.md): draft, online
- [CCRM-C05 View card details](specs/ccrm-05-view-card-details.md): draft, online
- [CCRM-C06 View a card's details](specs/ccrm-06-view-a-card-s-details.md): draft, online
- [CCRM-C07 Find a card to update](specs/ccrm-07-find-a-card-to-update.md): draft, online
- [CCRM-C08 Change and save a card's details](specs/ccrm-08-change-and-save-a-card-s-details.md): draft, online
- [CCRM-C09 Leave the card update screen](specs/ccrm-09-leave-the-card-update-screen.md): draft, online
- [CCRM-C10 Find a card to update](specs/ccrm-10-find-a-card-to-update.md): draft, online
- [CCRM-C11 Edit and validate card details](specs/ccrm-11-edit-and-validate-card-details.md): draft, online
- [CCRM-C12 Save confirmed card changes](specs/ccrm-12-save-confirmed-card-changes.md): draft, online
- [CCRM-C13 Start over after an update](specs/ccrm-13-start-over-after-an-update.md): draft, online
- [UP-C01 Build batch COBOL programs](specs/up-01-build-batch-cobol-programs.md): draft, scheduled job
- [UP-C02 Build screen maps](specs/up-02-build-screen-maps.md): draft, scheduled job
- [UP-C03 Bind DB2 package and plan for CICS-DB2 programs](specs/up-03-bind-db2-package-and-plan-for-cics-db2-programs.md): draft, scheduled job
- [UP-C04 List the card master](specs/up-04-list-the-card-master.md): draft, scheduled job
- [UP-C05 List the card cross-reference master](specs/up-05-list-the-card-cross-reference-master.md): draft, scheduled job
- [UP-C06 List the customer master](specs/up-06-list-the-customer-master.md): draft, scheduled job
- [UP-C07 Verify daily transactions against cards and accounts](specs/up-07-verify-daily-transactions-against-cards-and-accoun.md): draft, service
- [UP-C08 Convert dates between YYYYMMDD and YYYY-MM-DD](specs/up-08-convert-dates-between-yyyymmdd-and-yyyy-mm-dd.md): draft, scheduled job
- [UP-C09 Pause processing for a set interval](specs/up-09-pause-processing-for-a-set-interval.md): draft, scheduled job
- [UP-C10 Define the customer master file](specs/up-10-define-the-customer-master-file.md): draft, scheduled job
- [UP-C11 Retain generations of transaction files and reports](specs/up-11-retain-generations-of-transaction-files-and-report.md): draft, scheduled job
- [UP-C12 Read transactions by processed timestamp](specs/up-12-read-transactions-by-processed-timestamp.md): draft, service
- [BMDEI-C01 Export the full card portfolio to one migration file](specs/bmdei-01-export-the-full-card-portfolio-to-one-migration-fi.md): draft, scheduled job
- [BMDEI-C02 Stop the export on any file failure](specs/bmdei-02-stop-the-export-on-any-file-failure.md): draft, scheduled job
- [BMDEI-C03 Import the migration file into normalized target files](specs/bmdei-03-import-the-migration-file-into-normalized-target-f.md): draft, scheduled job
- [BMDEI-C04 Log unknown record types during import](specs/bmdei-04-log-unknown-record-types-during-import.md): draft, scheduled job
- [BMDEI-C05 Abort the import on any file failure](specs/bmdei-05-abort-the-import-on-any-file-failure.md): draft, scheduled job
- [SSOU-C01 Load account and customer masters](specs/ssou-01-load-account-and-customer-masters.md): draft, scheduled job
- [SSOU-C02 Load card master and its account index](specs/ssou-02-load-card-master-and-its-account-index.md): draft, scheduled job
- [SSOU-C03 Load card cross-reference and its account index](specs/ssou-03-load-card-cross-reference-and-its-account-index.md): draft, scheduled job
- [SSOU-C04 Deliver a test file to a remote server](specs/ssou-04-deliver-a-test-file-to-a-remote-server.md): draft, scheduled job
- [SSOU-C05 Back up the FTP test file and submit the follow-on job](specs/ssou-05-back-up-the-ftp-test-file-and-submit-the-follow-on.md): draft, scheduled job
- [SSOU-C06 Grant card transaction to its security group](specs/ssou-06-grant-card-transaction-to-its-security-group.md): draft, scheduled job
- [AMS-C01 Sign on to CardDemo and be routed by user type](specs/ams-01-sign-on-to-carddemo-and-be-routed-by-user-type.md): draft, online and scheduled job
- [AMS-C02 Choose a function from the main menu](specs/ams-02-choose-a-function-from-the-main-menu.md): draft, online
- [AMS-C03 Choose an administrator function from the admin menu](specs/ams-03-choose-an-administrator-function-from-the-admin-me.md): draft, online
- [TTRDM-C01 Batch maintenance of transaction types](specs/ttrdm-01-batch-maintenance-of-transaction-types.md): draft, scheduled job
- [TTRDM-C02 Browse and page the transaction type list](specs/ttrdm-02-browse-and-page-the-transaction-type-list.md): draft, online
- [TTRDM-C03 Filter the transaction type list](specs/ttrdm-03-filter-the-transaction-type-list.md): draft, online
- [TTRDM-C04 Select a row action and edit a description](specs/ttrdm-04-select-a-row-action-and-edit-a-description.md): draft, online
- [TTRDM-C05 Confirm and apply an online update or delete](specs/ttrdm-05-confirm-and-apply-an-online-update-or-delete.md): draft, online
- [TTRDM-C06 Delete or update a transaction type from the list with F10 confirmation](specs/ttrdm-06-delete-or-update-a-transaction-type-from-the-list.md): draft, online
- [TTRDM-C07 Browse the transaction type list and leave it](specs/ttrdm-07-browse-the-transaction-type-list-and-leave-it.md): draft, online
- [TTRDM-C08 Edit and validate a transaction type description](specs/ttrdm-08-edit-and-validate-a-transaction-type-description.md): draft, online
- [TTRDM-C09 Cancel a pending maintenance action with F12](specs/ttrdm-09-cancel-a-pending-maintenance-action-with-f12.md): draft, online
- [TTRDM-C10 Show transaction type values and guidance on the maintenance screen](specs/ttrdm-10-show-transaction-type-values-and-guidance-on-the-m.md): draft, online
- [TTRDM-C11 Leave transaction type maintenance](specs/ttrdm-11-leave-transaction-type-maintenance.md): draft, online
- [TTRDM-C12 Find a transaction type to maintain](specs/ttrdm-12-find-a-transaction-type-to-maintain.md): draft, online
- [TTRDM-C13 Change a transaction type description](specs/ttrdm-13-change-a-transaction-type-description.md): draft, online
- [TTRDM-C14 Add a new transaction type](specs/ttrdm-14-add-a-new-transaction-type.md): draft, online
- [TTRDM-C15 Delete a transaction type](specs/ttrdm-15-delete-a-transaction-type.md): draft, online
- [TTRDM-C16 Navigate the maintenance screen with function keys](specs/ttrdm-16-navigate-the-maintenance-screen-with-function-keys.md): draft, online
- [TTRDM-C17 Apply batch maintenance and extract transaction reference data](specs/ttrdm-17-apply-batch-maintenance-and-extract-transaction-re.md): draft, scheduled job
- [TTRDM-C18 Load and back up transaction reference files](specs/ttrdm-18-load-and-back-up-transaction-reference-files.md): draft, scheduled job
- [USPM-C01 Browse user security records](specs/uspm-01-browse-user-security-records.md): draft, online
- [USPM-C02 Select a user to update or delete from the list](specs/uspm-02-select-a-user-to-update-or-delete-from-the-list.md): draft, online
- [USPM-C03 Add a new user](specs/uspm-03-add-a-new-user.md): draft, online
- [USPM-C04 Look up a user for update](specs/uspm-04-look-up-a-user-for-update.md): draft, online
- [USPM-C05 Update a user's security record](specs/uspm-05-update-a-user-s-security-record.md): draft, online
- [USPM-C06 Leave or navigate the Update User screen](specs/uspm-06-leave-or-navigate-the-update-user-screen.md): draft, online
- [USPM-C07 Look up a user before deletion](specs/uspm-07-look-up-a-user-before-deletion.md): draft, online
- [USPM-C08 Delete a user](specs/uspm-08-delete-a-user.md): draft, online
- [USPM-C09 Navigate the Delete User screen](specs/uspm-09-navigate-the-delete-user-screen.md): draft, online
- [USPM-C10 Set up the keyed user security file for sign-on](specs/uspm-10-set-up-the-keyed-user-security-file-for-sign-on.md): draft, service
- [USPM-C11 Seed the sequential and relative user security files](specs/uspm-11-seed-the-sequential-and-relative-user-security-fil.md): draft, scheduled job
