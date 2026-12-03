# Implementation plan: Deliver a test file to a remote server (SSOU-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

## Technical context

As in the constitution's *Technical context* (.specify/memory/constitution.md); the target stack is not given yet.

Runs as scheduled job.

## Constitution check

- The legacy source is read-only; data is synthetic only.
- Every requirement, rule and criterion keeps its ID in code and tests.
- This capability is draft.

## Screens

No screens: it runs as scheduled job.

## Data model

None found in the source.

## Design notes

- SSOU-BR-007: A scheduled outbound transfer task that connects to the configured host (172.31.21.124) as 'carddemousr' and sends the test file in text mode to /ftpfolder/welcome.txt. The password ('ftpdemo1' in the legacy job) comes from a secrets store, not from the job, and a secure protocol (SFTP or FTPS) should replace plain FTP. The task logs the remote directory listing and the transfer result, and fails visibly if it cannot connect or send.

## Decision tables

None.
