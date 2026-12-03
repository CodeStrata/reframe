# Tasks: Process authorization request messages from the queue (CADFM-C04)

**Status: DRAFT**: the function is not signed off yet. Confirm with the owner before building to it.

**Order of replacement:** 32 of 144, updates. It changes data, so after the read-only capabilities: it touches card data; medium risk. Follows Validate customer date of birth: they share CVACT01Y, CVACT03Y, CVCUS01Y.

Each task names the role that does it; the role files are in .claude/agents/.

- [ ] CADFM-C04-T1 [data] Model the data the capability reads and writes. Requirements: CADFM-REQ-F-023, CADFM-REQ-F-024, CADFM-REQ-F-025.
  - Stored records (file records, tables or entities): CCPAUERY, CCPAURQY, CVACT01Y, CVACT03Y, CVCUS01Y (see data-contracts.md).
  - Working records it passes or builds: CCPAURLY, CIPAUDTY, CIPAUSMY.
- [ ] CADFM-C04-T2 [api] Build the services behind the screens. Requirements: CADFM-REQ-F-023, CADFM-REQ-F-024, CADFM-REQ-F-025. Rules: CADFM-BR-022, CADFM-BR-023, CADFM-BR-024. After: CADFM-C04-T1.
  - CADFM-BR-022: Define the authorization request as a message contract with the 18 named fields in fixed order and a numeric amount; parse and validate it at the channel adapter before the decision.
  - CADFM-BR-023: A message consumer that takes one request per transaction and acknowledges it after commit, with a configurable per-invocation cap (501 today) so remaining messages stay on the request queue.
  - CADFM-BR-024: The consumer polls with a 5-second receive timeout and ends its run when the timeout expires with no message.
- [ ] CADFM-C04-T3 [test-generation] Write a test for every acceptance criterion. Requirements: CADFM-REQ-F-023, CADFM-REQ-F-024, CADFM-REQ-F-025. Criteria: CADFM-C04-AC-01, CADFM-C04-AC-02, CADFM-C04-AC-03, CADFM-C04-AC-04. After: CADFM-C04-T1, CADFM-C04-T2.
  - 4 acceptance criteria, each a test named by its ID.
- [ ] CADFM-C04-T4 [compliance] Review the handling of card data. Requirements: CADFM-REQ-F-023, CADFM-REQ-F-024, CADFM-REQ-F-025. After: CADFM-C04-T1, CADFM-C04-T2.
  - Check storage, logs, screens and audit against the rules.
