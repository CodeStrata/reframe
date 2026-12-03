# Design: Define the customer master file (UP-C10)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Overview

Creates the store that holds customer records, keyed by customer number, so customers can be saved and found by their number. It must make sure each customer number identifies exactly one customer record.

Runs as scheduled job.

## Screens and components

No screens: it runs as scheduled job.

## Data models

None found in the source.

## Business rules

Classes: a *business rule* is kept exactly; *formatting* may be restyled; *error handling* keeps its messages; a *side effect* is kept; a *historical artifact* is carried only after asking the owner; a *design note* is for the build, below.

| ID | Name | Class | Rule | Confidence | Evidence |
|---|---|---|---|---|---|
| UP-BR-046 | Create the keyed customer master file | design note | THE Customer File Definition job SHALL create the customer master file AWS.CUSTDATA.CLUSTER as a keyed file of fixed 500-byte records whose key is the first 10 bytes of each record, with a data part (AWS.CUSTDATA.CLUSTER.DATA) and an index part (AWS.CUSTDATA.CLUSTER.INDEX). | medium | app/jcl/DEFCUST.jcl:32-46 |

### Worked examples

- UP-BR-046: AWS.CUSTDATA.CLUSTER = does not exist → An empty keyed file AWS.CUSTDATA.CLUSTER is created, ready for 500-byte customer records keyed on their first 10 bytes.

## Decision tables

None.

## Design notes

- UP-BR-046: A schema migration that creates the customer table (or collection) with the customer number (the legacy 10-character key) as primary key, so lookups by customer number are direct. The legacy fixed 500-byte record and its separate data and index parts are replaced by the database's own storage and index.

## Open questions

- SME-236: Each customer record in the old system is a fixed 500 bytes. Must the new customer data store keep that size limit? (Data architect) On UP-BR-046.
- DEF-161: Is this intended? The clean-up step deletes AWS.CCDA.CUSTDATA.CLUSTER, not the AWS.CUSTDATA.CLUSTER the job defines, so a rerun fails on DEFINE because the file already exists. The job also uses a 10-byte key while the live customer file (CUSTFILE) uses a 9-byte key. Both steps are named STEP05, and the second step's comment says 'DELETE', which suggests a copy-and-paste slip. (Subject-matter expert) On UP-BR-046.

## Testing

Every acceptance criterion in requirements.md is a test named by its ID (1 in all).