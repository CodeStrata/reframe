# Design: Run batch interest calculation and daily transaction posting (ABTP-C29)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Two scheduled runs for operations. The monthly interest run works from each account's transaction category balances and disclosure groups, updates the accounts and produces system transactions. The daily posting run posts the day's transactions to accounts and category balances and keeps every rejected transaction for investigation. A failed run must never leave partial output behind.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| ABTP-BR-287 | Generate system transactions from category balances | design note | THE monthly Interest Calculation run SHALL run the interest program (CBACT04C) with processing date '2022071800', reading the transaction category balances, card cross-reference and disclosure groups, and opening the account master for update. | medium | app/jcl/INTCALC.jcl:22-41, app/cbl/CBACT04C.cbl:28-53, app/cbl/CBACT04C.cbl:236-309, app/cbl/CBACT04C.cbl:350-356 |
| ABTP-BR-288 | Generate system transactions from category balances | side effect | THE Interest Calculation run SHALL write a new generation of the system transaction file (AWS.M2.CARDDEMO.SYSTRAN) of fixed 350-byte records, kept and catalogued when the step ends normally and deleted when it fails. | medium | app/jcl/INTCALC.jcl:22-41, app/cbl/CBACT04C.cbl:28-53, app/cbl/CBACT04C.cbl:236-309, app/cbl/CBACT04C.cbl:350-356 |
| ABTP-BR-289 | Generate system transactions from category balances | historical artifact | THE Interest Calculation run SHALL allocate the card cross-reference alternate path (XREFFIL1) although the interest program never opens it. | medium | app/jcl/INTCALC.jcl:22-41, app/cbl/CBACT04C.cbl:28-53, app/cbl/CBACT04C.cbl:236-309, app/cbl/CBACT04C.cbl:350-356 |
| ABTP-BR-290 | Run daily transaction posting with reject capture | design note | THE Daily Transaction Posting Run SHALL run the posting program (CBTRN02C) against the daily transaction file, with shared access to the transaction master, the card cross-reference, the account master and the transaction category balance file. | medium | app/jcl/POSTTRAN.jcl:19-42 |
| ABTP-BR-291 | Run daily transaction posting with reject capture | side effect | THE Daily Transaction Posting Run SHALL write rejected transactions to a new generation of the daily reject file (AWS.M2.CARDDEMO.DALYREJS) of fixed 430-byte records, kept and catalogued when the step ends normally and deleted if the step fails. | medium | app/jcl/POSTTRAN.jcl:19-42 |

### Worked examples

- ABTP-BR-287: Processing date (PARM) = '2022071800' → Interest transactions written by the run carry IDs that start with 2022071800.
- ABTP-BR-288: Step outcome = normal end → A new SYSTRAN generation (+1) is catalogued holding the interest transactions.
- ABTP-BR-288: Step outcome = abend → The new SYSTRAN generation is deleted.
- ABTP-BR-289: Alternate path XREFFIL1 = AWS.M2.CARDDEMO.CARDXREF.VSAM.AIX.PATH → The path is allocated in shared mode but no record is read from it.
- ABTP-BR-290: daily transaction file = AWS.M2.CARDDEMO.DALYTRAN.PS → CBTRN02C posts the day's transactions using AWS.M2.CARDDEMO.TRANSACT.VSAM.KSDS, CARDXREF, ACCTDATA and TCATBALF, all opened shared.
- ABTP-BR-291: posting step outcome = ends normally → A new DALYREJS generation (+1) of 430-byte records is catalogued.
- ABTP-BR-291: posting step outcome = abends → The new DALYREJS generation is deleted.

## Decision tables

None.

## Design notes

- ABTP-BR-287: A monthly scheduled job that takes the processing date as a parameter, currently '2022071800', rather than as a hard-coded value. It reads category balances, card links and disclosure groups and updates accounts in transactions.
- ABTP-BR-290: A daily scheduled job that reads the day's transaction input and updates transactions, accounts and category balances. Online users keep access while it runs, so the job must use row-level transactional updates rather than exclusive table locks.

## Open questions

- SME-010: The interest calculation run has its processing date fixed at '2022071800'. In the new system, should the processing date come from the business calendar or be supplied by the operator for each run? (Batch operations) On ABTP-BR-289.
- SME-011: What format and length rules apply to the generated interest transaction ID, including its run-date part and its running sequence suffix? (Data architecture team) On ABTP-BR-289.
- SME-012: If the interest run fails partway, accounts already updated keep their posted interest, but the interest transactions written for them are discarded. Should the account updates and the interest transactions be committed together, and how should a failed run be restarted without posting interest twice? (Batch operations) On ABTP-BR-289.
- SME-013: The run is documented as computing interest and fees, but only interest is calculated. Should this monthly run charge fees (late, over-limit, annual and so on)? If so, what are the fee rules and amounts? Or are fees deliberately out of scope for the new system? (Product owner / credit policy owner) On ABTP-BR-289.
- SME-042: During daily posting, if the account cannot be found when its balance is being updated (reject reason 109), what should happen to the transaction? Should it be rejected, counted, or still written to the transaction master? Note that the category balance has already been updated by then. (Business analyst, account posting) On ABTP-BR-291.
- SME-043: For each transaction, daily posting updates the category balance and the account and writes the posted transaction. Should these three updates succeed or fail together, and how should a restart after a failure avoid posting a transaction twice? (Batch architecture team) On ABTP-BR-291.
- SME-044: Reject reasons 101 and 109 each appear with two different descriptions, for example 'ACCOUNT RECORD (ACCOUNT-FILE) NOT FOUND' and 'ACCOUNT RECORD NOT FOUND'. Which exact text must appear on the reject record? (Business analyst, transaction rejection) On ABTP-BR-291.
- SME-045: The job documentation says daily posting loads the daily transaction file, creates category balances and updates the transaction master. Does that fully match the posting behaviour described in the rules? (Application SME) On ABTP-BR-291.
- DEF-113: Is this intended? The processing date is fixed at '2022071800' in the job, so every monthly run stamps its interest transactions with the same date prefix in their IDs unless the job is edited. (Subject-matter expert) On ABTP-BR-289.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (7 in all).