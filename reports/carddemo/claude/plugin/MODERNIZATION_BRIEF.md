# Modernization Brief: aws-mainframe-modernization (AWS CardDemo)

**Status:** draft for approval. Written 2026-12-01 from the read-only Reframe snapshot (SHA-256 `d9a77d54…402541a`).
Nothing has been built.

**Inputs and their timestamps (all 2026-12-01, local time):**

| Input | Modified | Notes |
|---|---|---|
| `INTENT.md` | 20:26:57 | Goal is "understand it first"; target "not chosen in this pass". The file says it was written on 2026-12-02, which is later than its timestamp. |
| `PREFLIGHT.md` | 20:29:17 | Standalone codebase. Nothing outside it depends on this code. |
| `ASSESSMENT.md` | 20:35:50 | Recommends a domain-by-domain refactor (`transform`). |
| `topology.json` and `*.mmd` | 20:49:27–20:49:55 | 11 domains, 4 business flows. |
| `BUSINESS_RULES.md` and `DATA_OBJECTS.md` | 23:31:46 | 263 rules, 27 of them P0. |
| `RULE_REVIEWS.*` | — | Not present. No rule has been reviewed by a person yet. |
| `DELTA_CATALOG.md` | — | Not needed. This is a cross-stack rewrite, not an uplift. |

**How to steer this plan:** edit this file. The build commands read it and treat every criterion as
binding. An edited criterion is honored; a chat message is not. A build command may tick a box or add a
note, but it never rewords a criterion. It proposes a change on a `Proposed revision:` line for you to
accept or reject.

---

## 1. Objective

CardDemo is an IBM z/OS credit-card servicing application. It has 43.5 KSLOC: 44 COBOL programs, 21
CICS/BMS screens, 61 JCL members, VSAM, and optional DB2, IMS DB and MQ add-ons. This plan moves it,
domain by domain, to a **Java / Spring Boot service with Spring Batch on PostgreSQL**, with
the business behavior pinned by the extracted rules. **Why now:** the assessment found defects that
are flaws in the design, not the platform:
- Five transactions run without sign-on, and one makes any caller an admin.
- Passwords, PAN, CVV and SSN are stored in cleartext.
- Bill payment can lower a balance without writing a transaction record.

Rehosting would carry these defects forward. A rewrite can fix them by design. The system has no tests
and no telemetry, so the extracted rules are the only specification it has. They lose value as the code
drifts from this snapshot.

**This plan goes beyond the recorded intent.** `INTENT.md` says the goal is analysis only, with no
target chosen. The target stack below is a **recommendation** drawn from the assessment, not a
decision. Approving this brief means choosing that target and widening the goal to a rewrite. Record
both in `INTENT.md` before Phase 1 starts (see §7).

## 2. Target Architecture

**Recommended stack and why:**
- **Java (newest LTS) with Spring Boot.** It is the most common target for COBOL refactoring, and
  `BigDecimal` reproduces COBOL's packed-decimal (`COMP-3`) arithmetic exactly.
- **Spring Batch** for the JCL batch steps. Its read, process and write chunks with restart map onto
  the posting, interest and report jobs one to one.
- **One PostgreSQL database** replaces VSAM, DB2 and IMS. Every record layout in `DATA_OBJECTS.md` is
  keyed and relational in practice, and transactions fix the non-atomic bill payment.
- **Server-rendered web UI (Thymeleaf)** for the 21 BMS screens. They are internal, form-shaped
  screens for staff; a single-page app would add a second toolchain for little gain.
- **Spring Security** with hashed credentials and a role check on every request, not on menu routing.

### End state

```mermaid
C4Container
  title CardDemo target: container view
  Person(rep, "Service rep / admin", "Back-office staff (today: 3270 users)")
  Person(ops, "Operations", "Runs and monitors batch")
  System_Ext(network, "Card network / merchant", "Sends authorization requests (optional add-on)")
  System_Ext(sched, "Enterprise scheduler", "Today CA7 / Control-M; decision in section 7")
  System_Ext(idp, "Identity provider", "Optional SSO; decision in section 7")

  System_Boundary(cd, "CardDemo") {
    Container(web, "CardDemo Web", "Spring Boot, Spring MVC, Thymeleaf, Spring Security", "Sign-on, menus, user admin, account, card, transaction, bill pay and report screens")
    Container(api, "Domain services", "Spring Boot modules in the same deployable", "Account, Card, Transaction, Payment, User, Report request; one transaction per business operation")
    Container(batch, "CardDemo Batch", "Spring Batch on Spring Boot", "Posting, interest, transaction report, statements, export and import, authorization purge")
    Container(auth, "Authorization service (optional)", "Spring Boot, JMS listener", "Approve or decline purchase authorizations; fraud flagging")
    ContainerDb(db, "CardDemo DB", "PostgreSQL", "Accounts, customers, cards, xref, transactions, category balances, disclosure groups, transaction types, users, pending authorizations, fraud")
    Container(files, "Batch file area", "Object storage or a mounted volume", "Daily transaction input, reject files, reports, statements (text, HTML, PDF), export files")
  }
  System_Ext(mq, "Message broker", "IBM MQ kept, or replaced; decision in section 7")

  Rel(rep, web, "Uses", "HTTPS")
  Rel(web, idp, "Authenticates (optional)", "OIDC")
  Rel(web, api, "Calls", "in-process")
  Rel(api, db, "Reads and writes", "JDBC")
  Rel(sched, batch, "Starts jobs", "CLI / job launcher")
  Rel(ops, batch, "Monitors, restarts")
  Rel(batch, db, "Reads and writes", "JDBC")
  Rel(batch, files, "Reads input, writes reports and statements")
  Rel(api, batch, "Requests a transaction report (replaces TDQ JOBS)", "job launch")
  Rel(network, mq, "Authorization request / reply")
  Rel(mq, auth, "Delivers requests", "JMS")
  Rel(auth, db, "Reads accounts, writes pending authorizations", "JDBC")
```

### Legacy to target mapping

| Legacy component | Domain | Target component |
|---|---|---|
| `COSGN00C`, `COMEN01C`, `COADM01C`, menu tables `COMEN02Y`/`COADM02Y`, COMMAREA `COCOM01Y` | D1 | CardDemo Web: Spring Security sign-on, role-guarded menu controllers. The COMMAREA becomes a server-side session; the role is never trusted from the client. |
| `COUSR00C`–`03C`, VSAM `USRSEC` | D1 | User service + `app_user` table with hashed passwords |
| `COACTVWC`, `COACTUPC`, `ACCTDAT`, `CUSTDAT`, `CXACAIX` | D2 | Account service; `account`, `customer`, `card_xref` tables; optimistic locking by version column |
| `COCRDLIC`, `COCRDSLC`, `COCRDUPC`, `CARDDAT`, `CARDAIX` | D3 | Card service; `card` table (CVV not stored, see §7) |
| `COTRN00C`–`02C`, `COBIL00C`, `TRANSACT` | D4 | Transaction and Payment services; `transaction` table with a database sequence for IDs |
| `CORPT00C` + TDQ `JOBS` to the internal reader | D4 | Report-request controller that launches the Spring Batch report job |
| `CBTRN02C` / `POSTTRAN`, `CBACT04C` / `INTCALC`, `CBTRN03C` / `TRANREPT`, `COMBTRAN`, `TRANIDX`, `TRANBKP`, `DALYREJS`, `PRTCATBL`, `REPTFILE` | D5 | CardDemo Batch jobs: posting, interest, transaction report. Sort, combine and re-index steps become SQL, not separate jobs. |
| `CBSTM03A`, `CBSTM03B`, `CREASTMT`, `TXT2PDF1` | D6 | Statement job: text, HTML and PDF renderers. No fixed 51 × 10 tables. |
| `CBACT01C`–`03C`, `CBCUS01C`, `CBEXPORT`, `CBIMPORT`, IDCAMS define/REPRO jobs, GDG definitions | D7 | Flyway schema migrations; one-off data migration loader (VSAM extract to PostgreSQL); export and import jobs |
| `CSUTLDTC` (CEEDAYS), `COBDATFT` (asm), `COBSWAIT`, `MVSWAIT` | D7 | `java.time` date-validation component (one copy, not three); wait utilities retired |
| `COTRTLIC`, `COTRTUPC`, `COBTUPDT`, DB2 `TRANSACTION_TYPE*`, `TRANEXTR` | D8 (optional) | Transaction-type admin screens; tables in the same database, so the DB2-to-VSAM extract is no longer needed |
| `COPAUA0C`, `COPAUS0C`–`2C`, `CBPAUP0C`, IMS `DBPAUTP0`, DB2 `AUTHFRDS`, unload and load utilities | D9 (optional) | Authorization service (JMS listener), pending-authorization and fraud tables, purge job. The IMS unload and reload utilities are retired. |
| `COACCT01`, `CODATE01` | D10 (optional) | Inquiry endpoints on the broker or HTTP, authenticated |
| CA7 / Control-M definitions, `run_*.sh`, `CLOSEFIL`/`OPENFIL`/`WAITSTEP` | D11 | Scheduler entries that call Spring Batch jobs. Closing and reopening files is retired, because the database lets batch and online run side by side. |

### Target versions

**Every lookup failed in this session.** The sandbox refused `endoflife.date` and Maven Central, and no
web search or fetch tool was available. Per the version rule, no version number is given from memory.
Each row states the rule to apply. A person pins the number from the listed page before Phase 1
(open question Q3).

| Component | Version | Support ends | Checked (source, date) | Status |
|---|---|---|---|---|
| Java runtime (Eclipse Temurin) | newest LTS | — | lookup failed 2026-12-01; check https://endoflife.date/eclipse-temurin and https://adoptium.net/support/ | unverified |
| Spring Boot (manages Spring Framework, Spring Batch, Spring Security, Thymeleaf, Flyway, Testcontainers, JDBC driver) | newest stable release that supports the chosen Java LTS | — | lookup failed 2026-12-01; check https://spring.io/projects/spring-boot#support and https://endoflife.date/spring-boot | unverified |
| PostgreSQL | newest stable major | — | lookup failed 2026-12-01; check https://www.postgresql.org/support/versioning/ | unverified |
| Apache Maven | newest stable | — | lookup failed 2026-12-01; check https://maven.apache.org/docs/history.html | unverified |
| IBM MQ JMS client (`com.ibm.mq:com.ibm.mq.jakarta.client`); Phase 6 only, if MQ is kept | newest in Maven Central that supports the Spring Boot line | — | lookup failed 2026-12-01; check Maven Central and https://www.ibm.com/support/pages/lifecycle/ | unverified |

## 3. Phased Sequence

**Ordering: strangler fig.** Lowest risk and fewest dependencies come first:
- **Batch first**, because its inputs and outputs are files and equivalence can be proven against
  `app/data`.
- **Then identity**, because 12 online programs return to `COMEN01C` and share one COMMAREA. Sign-on
  and navigation must exist before any online domain can move.
- **Then the online domains.**
- **The optional add-ons last**, and only if they are in scope.

**Shared data decides the cutover.** `TRANSACT` has 8 writers and `ACCTDATA` 5, spread across online
and batch. Until both sides move, the target runs **in shadow**: it runs against PostgreSQL loaded from
the same VSAM extract, and its outputs are compared with the legacy outputs. Production ownership of
the core data switches **once, after Phase 5**, unless a change-data-capture bridge is chosen (Q6). Each
phase below is therefore "proven equivalent in shadow". Going live is a separate, explicit cutover
decision.

**Not rewritten; retired once an SME confirms (Q8):**
- `CBTRN01C`: never run.
- `COCRDSEC` / `CDV1`: no source.
- `job:CBADMCDJ`: a stale CSD build.

**Phase 1 is a pilot, and this brief is a hypothesis.** Legacy systems hide their surprises in the
build and the runtime, not the source. Expect the pilot to surface things the analysis missed:
- a record-layout detail,
- an EBCDIC or packed-decimal conversion quirk,
- a scheduler dependency nobody wrote down.

When it does, regenerating this brief is the normal next step, not a failure.

```mermaid
flowchart LR
  P1["Phase 1<br/>Batch posting, interest<br/>and reporting (pilot)"]
  P2["Phase 2<br/>Statements, data<br/>provisioning, utilities"]
  P3["Phase 3<br/>Identity, sign-on,<br/>menus, user admin"]
  P4["Phase 4<br/>Account and card<br/>servicing"]
  P5["Phase 5<br/>Transactions, bill pay,<br/>report request + core data cutover"]
  P6["Phase 6<br/>Optional add-ons:<br/>transaction types, authorizations, MQ inquiry"]
  P1 --> P2
  P1 --> P5
  P2 --> P4
  P3 --> P4
  P4 --> P5
  P3 --> P6
  P5 --> P6
```

#### Phase 1 — Batch posting, interest and reporting (pilot)
Command: /code-modernization:modernize-transform
Modules: CBTRN02C, CBACT04C, CBTRN03C, job:POSTTRAN, job:INTCALC, job:COMBTRAN, job:TRANIDX, job:TRANBKP, job:DALYREJS, job:TRANREPT, proc:TRANREPT, job:PRTCATBL, job:REPTFILE, script:run_posting, script:run_interest_calc, script:run_full_batch
Scale: M
Risk: Medium. (1) No legacy runtime to record a baseline: mitigate by running the three batch programs (plain file I/O, no CICS/SQL/DL/I) under GnuCOBOL on the `app/data` sample, or by supplying outputs captured on z/OS or the Micro Focus runtime (Q5). (2) Packed-decimal and truncation fidelity (RULE-050's `S9(09)V99` intermediate, RULE-003's end-of-file branch): mitigate with `BigDecimal` at the legacy scales and property-based tests at the field limits.
Entry criteria:
- [ ] `INTENT.md` records the approved target stack and a goal that allows a rewrite (Q1, Q2)
- [ ] Every Target versions row for Java, Spring Boot, PostgreSQL and Maven holds a pinned version with status `supported` (Q3)
- [ ] RULE-003 and RULE-050 are confirmed or corrected by an SME in `RULE_REVIEWS.md` (`/code-modernization:modernize-review`)
- [ ] A legacy baseline for POSTTRAN, INTCALC and TRANREPT on the `app/data` sample is recorded in `analysis/aws-mainframe-modernization/BASELINE.md`, with the output files it points to (DALYREJS, TRANSACT, ACCTDATA, TCATBALF, SYSTRAN, TRANREPT)
- [ ] First slice is `CBTRN02C` (posting); `CBACT04C` and `CBTRN03C` follow its recipe
- [ ] The decision on whether core posting keeps the CA7 dependency on `CBPAUP0J` is recorded (Q7)
Exit criteria:
- [ ] PostgreSQL schema for accounts, card xref, transactions, category balances, disclosure groups, transaction types and categories exists as Flyway migrations, and a loader reproduces the `app/data` VSAM content row for row
- [ ] P0 rules RULE-003, RULE-004, RULE-007 and RULE-050 pass as executable tests in the target
- [ ] Target posting, interest and report outputs on the baseline input match the recorded legacy outputs field for field, with every difference listed and signed off
- [ ] Posting rejects carry the same reason codes as `DALYREJS` for every rejected record in the baseline
- [ ] `/code-modernization:modernize-verify` gives a passing verdict for each module of this phase
- [ ] A pilot note in `analysis/aws-mainframe-modernization/` records what the pilot found that this brief did not predict

#### Phase 2 — Statements, data provisioning and shared utilities
Command: /code-modernization:modernize-transform
Modules: CBSTM03A, CBSTM03B, job:CREASTMT, job:TXT2PDF1, CBACT01C, CBACT02C, CBACT03C, CBCUS01C, CBEXPORT, CBIMPORT, CSUTLDTC, COBDATFT, COBSWAIT, MVSWAIT, job:ACCTFILE, job:CARDFILE, job:CUSTFILE, job:XREFFILE, job:TRANFILE, job:DISCGRP, job:TCATBALF, job:TRANCATG, job:TRANTYPE, job:DUSRSECJ, job:DEFCUST, job:DEFGDGB, job:DEFGDGD, job:ESDSRRDS, job:CBEXPORT, job:CBIMPORT, job:READACCT, job:READCARD, job:READCUST, job:READXREF, job:FTPJCL, job:INTRDRJ1, job:INTRDRJ2, proc:REPROC
Scale: M
Risk: Medium. (1) `CBSTM03A` overflows its fixed 51 × 10 tables silently (debt #4), so legacy output is only a valid oracle under those limits: mitigate by building the baseline within them, then adding property tests past them, with the behavior change approved (Q4). (2) Export carries PAN, CVV and SSN in clear (RULE-199): mitigate by deciding masking or encryption before the export job is built (Q4), and by asserting the record layout, not the sensitive values.
Entry criteria:
- [ ] Phase 1 exit criteria are all ticked
- [ ] RULE-006 is confirmed or corrected by an SME in `RULE_REVIEWS.md` (sort order of TRNXFILE and XREFFILE; card and transaction volumes)
- [ ] Decision on RULE-199 (export in clear) is recorded in §7 Q4
- [ ] A legacy baseline for CREASTMT, CBEXPORT/CBIMPORT and the READ* listing jobs on the `app/data` sample is recorded in `analysis/aws-mainframe-modernization/BASELINE.md`
- [ ] First slice is `CBSTM03A` with `CBSTM03B`
- [ ] Each of `job:FTPJCL`, `job:INTRDRJ1`, `job:INTRDRJ2`, `job:ESDSRRDS`, `COBSWAIT` and `MVSWAIT` is marked rewrite or retire in §7 Q8
Exit criteria:
- [ ] P0 rules RULE-005 and RULE-006 pass as executable tests in the target
- [ ] Target text and HTML statements on the baseline input match the legacy statements line for line, apart from approved differences
- [ ] Export followed by import round-trips the `app/data` sample with no record lost or altered, and the export applies the RULE-199 decision
- [ ] One date-validation component replaces the copies of the `CSUTLDTC` block, and it reproduces the legacy result for every date in the baseline, including the code-2513 cases or their approved replacement (RULE-123, RULE-131)
- [ ] `/code-modernization:modernize-verify` gives a passing verdict for each module of this phase

#### Phase 3 — Identity, sign-on, menus and user administration
Command: /code-modernization:modernize-transform
Modules: COSGN00C, COMEN01C, COADM01C, COUSR00C, COUSR01C, COUSR02C, COUSR03C, scr:COSGN00, scr:COMEN01, scr:COADM01, scr:COUSR00, scr:COUSR01, scr:COUSR02, scr:COUSR03
Scale: M
Risk: High. (1) Security behavior must change on purpose (hashed passwords, a server-side role check, lockout, one generic sign-on error), so "equivalent" means equivalent where the person has not approved a change: mitigate by listing each intended change against its rule (RULE-053, RULE-035, RULE-200, RULE-202, RULE-203) in §5 with sign-off. (2) Migrating existing plaintext passwords: mitigate by forcing a reset at first sign-on rather than carrying passwords over (Q9).
Entry criteria:
- [ ] Phase 1 exit criteria are all ticked
- [ ] RULE-200 is confirmed or corrected by an SME in `RULE_REVIEWS.md`, including whether CICS/RACF security outside the code restricted the admin transactions
- [ ] Decisions Q9 (credential migration) and Q10 (identity provider or local accounts) are recorded
- [ ] First slice is `COSGN00C` with its screen
Exit criteria:
- [ ] P0 rules RULE-053, RULE-146, RULE-202 and RULE-203 pass as executable tests, each in its approved target form
- [ ] Every admin page and admin action refuses a non-admin user on the server side, whatever the client sends (closes CWE-269/285; RULE-200)
- [ ] No password is stored or displayed in clear (closes CWE-256 and CWE-522; findings 5 and 16)
- [ ] The menu offers the same options to each role as the legacy menu tables `COMEN02Y` and `COADM02Y`
- [ ] `/code-modernization:modernize-verify` gives a passing verdict for each module of this phase

#### Phase 4 — Account and card servicing
Command: /code-modernization:modernize-transform
Modules: COACTVWC, COACTUPC, COCRDLIC, COCRDSLC, COCRDUPC, scr:COACTVW, scr:COACTUP, scr:COCRDLI, scr:COCRDSL, scr:COCRDUP
Scale: XL
Risk: High. (1) `COACTUPC` is about 4.2k lines with 51 GO TOs and edits mixed with I/O (debt #5): mitigate by splitting it into validation, decision and write steps, with characterization tests on every edit rule before restructuring. (2) RULE-010's CVV overwrite and account re-linking, and RULE-144's customer-lock failure reported as success, are suspected defects: mitigate by getting an SME answer before building, and by never reproducing a confirmed defect silently.
Entry criteria:
- [ ] Phase 2 and Phase 3 exit criteria are all ticked
- [ ] RULE-010, RULE-144 and RULE-201 are confirmed or corrected by an SME in `RULE_REVIEWS.md`
- [ ] Decision on CVV storage is recorded (Q4)
- [ ] Recorded traces for the account view and update and the card list, view and update screens (input, files before, files after) are captured in `analysis/aws-mainframe-modernization/BASELINE.md` from a running legacy region, or the substitute source is approved (Q5)
- [ ] First slice is `COACTVWC` (read-only account view); the other programs follow its recipe
Exit criteria:
- [ ] P0 rules RULE-008, RULE-010, RULE-051, RULE-052, RULE-144 and RULE-201 pass as executable tests, each in its confirmed form
- [ ] Every account and card operation checks that the signed-on user may act on that account (closes CWE-639) and that the user is signed on (closes CWE-306 for CAVW, CAUP, CCLI, CCDL, CCUP)
- [ ] Two concurrent saves of the same account or card produce exactly one success and one "changed by someone else" outcome
- [ ] The full SSN is not shown on any screen (finding 19), unless Q4 records otherwise
- [ ] `/code-modernization:modernize-verify` gives a passing verdict for each module of this phase

#### Phase 5 — Transactions, bill payment, report request and core data cutover
Command: /code-modernization:modernize-transform
Modules: COTRN00C, COTRN01C, COTRN02C, COBIL00C, CORPT00C, scr:COTRN00, scr:COTRN01, scr:COTRN02, scr:COBIL00, scr:CORPT00, job:CLOSEFIL, job:OPENFIL, job:WAITSTEP
Scale: M
Risk: High. (1) Bill payment is non-atomic and transaction IDs are "max + 1" (RULE-009, RULE-011, RULE-235; debt #1 and #3): mitigate by doing the payment as one database transaction and taking IDs from a sequence, with the ID format kept, and with both changes approved in §5. (2) The core data cutover moves ownership of `TRANSACT` and `ACCTDATA` from VSAM to PostgreSQL: mitigate with a rehearsed cutover runbook, a reconciliation count and checksum per table, and a rollback path.
Entry criteria:
- [ ] Phase 4 exit criteria are all ticked
- [ ] RULE-234 and RULE-235 are confirmed or corrected by an SME in `RULE_REVIEWS.md`
- [ ] Recorded traces for transaction list, view and add, bill payment and report request are captured in `analysis/aws-mainframe-modernization/BASELINE.md`
- [ ] The coexistence model (single cutover or change-data-capture bridge) is recorded (Q6)
- [ ] First slice is `COTRN01C` (read-only transaction view)
Exit criteria:
- [ ] P0 rules RULE-009, RULE-011 and RULE-145 pass as executable tests, each in its approved target form
- [ ] A forced failure of the transaction insert during bill payment leaves the account balance unchanged
- [ ] Concurrent transaction adds and payments never produce a duplicate or rejected ID
- [ ] A report request from the screen starts the Phase 1 report job and produces the same report as the batch run for the same date range
- [ ] A cutover rehearsal on a copy of the data reconciles row counts and amount totals for every core table, and the rollback path is tested
- [ ] Online and batch run against the same database without `CLOSEFIL`/`OPENFIL`
- [ ] `/code-modernization:modernize-verify` gives a passing verdict for each module of this phase

#### Phase 6 — Optional add-ons: transaction types, pending authorizations, MQ inquiry
Command: /code-modernization:modernize-transform
Modules: COTRTLIC, COTRTUPC, COBTUPDT, job:CREADB21, job:MNTTRDB2, job:TRANEXTR, scr:COTRTLI, scr:COTRTUP, COPAUA0C, COPAUS0C, COPAUS1C, COPAUS2C, CBPAUP0C, DBUNLDGS, PAUDBLOD, PAUDBUNL, job:CBPAUP0J, job:DBPAUTP0, job:LOADPADB, job:UNLDGSAM, job:UNLDPADB, scr:COPAU00, scr:COPAU01, COACCT01, CODATE01
Scale: L
Risk: High. (1) The authorization path is an external contract (MQ message layouts, reply-to queues), and it has defects: it accepts negative amounts, skips the expiry check, and replies to whatever queue the requester names (findings 11 and 17, RULE-002). Mitigate with contract tests on the exact message layouts, and fix the defects only where §5 approves it. (2) The scope is undecided: mitigate by building nothing here until Q11 is answered, and split the phase per add-on if only some are kept.
Entry criteria:
- [ ] Q11 records which of D8, D9 and D10 are in scope; the modules of any add-on out of scope are deleted from this line
- [ ] Q12 (MQ kept or replaced) is recorded, and if kept, the IBM MQ client row in Target versions is pinned and `supported`
- [ ] RULE-002 is confirmed or corrected by an SME in `RULE_REVIEWS.md`
- [ ] MQ request and reply message samples for `COPAUA0C`, `COACCT01` and `CODATE01` are captured in `analysis/aws-mainframe-modernization/BASELINE.md`
- [ ] First slice is `COTRTUPC` (transaction-type update) if D8 is in scope, else `COPAUA0C`
Exit criteria:
- [ ] P0 rules RULE-001, RULE-002, RULE-142, RULE-143, RULE-197 and RULE-198 pass as executable tests (for the add-ons in scope)
- [ ] Contract tests prove the reply message layouts byte for byte against the captured samples
- [ ] `CTLI` direct entry no longer grants admin rights (closes CWE-269), and MQ inquiry requires authentication (closes CWE-306, finding 10)
- [ ] `/code-modernization:modernize-verify` gives a passing verdict for each module of this phase

## 4. Business Walkthroughs

### Service rep updates an account
| Persona | What happens | Legacy modules | Replaced in |
|---|---|---|---|
| Customer-service rep | Signs on with user ID and password | `COSGN00C`, screen `COSGN00`, `USRSEC` | Phase 3 |
| | Chooses "Account Update" from the main menu | `COMEN01C`, screen `COMEN01` | Phase 3 |
| | Looks up the account and its customer | `COACTUPC`; `CARDXREF`, `ACCTDATA`, `CUSTDATA` | Phase 4 |
| | Entered dates are checked as real calendar dates | `CSUTLDTC` | Phase 2 |
| | Saves the changed account and customer together; it is refused if someone else changed them meanwhile | `COACTUPC` | Phase 4 |

### Cardholder pays their bill
| Persona | What happens | Legacy modules | Replaced in |
|---|---|---|---|
| Cardholder, through the service rep | Chooses "Bill Payment" from the menu | `COMEN01C`, `COBIL00C`, screen `COBIL00` | Phase 3 (menu), Phase 5 |
| | The card for the account is found and the current balance read | `COBIL00C`; `CARDXREF`, `ACCTDATA` | Phase 5 |
| | A payment for the full balance is recorded | `COBIL00C`; `TRANSACT` | Phase 5 |
| | The balance goes to zero. In the target this happens only if the payment record was saved (today it can happen without it) | `COBIL00C`; `ACCTDATA` | Phase 5 |

### Nightly posting, interest and statements
| Persona | What happens | Legacy modules | Replaced in |
|---|---|---|---|
| Cardholder (receives the statement) | Online files are closed so batch can update them | `CLOSEFIL` | Phase 5 (retired) |
| | The day's card transactions are posted; invalid ones (unknown card, over limit, expired) are rejected with a reason | `POSTTRAN`, `CBTRN02C`; `DALYTRAN`, `TRANSACT`, `DALYREJS` | Phase 1 |
| | Account balances and per-category balances are updated | `CBTRN02C`; `ACCTDATA`, `TCATBALF` | Phase 1 |
| | A month's interest is charged per category at the account group's rate | `INTCALC`, `CBACT04C`; `DISCGRP` | Phase 1 |
| | Transactions are combined and re-indexed | `COMBTRAN`, `TRANIDX` | Phase 1 |
| | Each cardholder's statement is produced as text and HTML (and PDF) | `CREASTMT`, `CBSTM03A`, `CBSTM03B`, `TXT2PDF1` | Phase 2 |
| | Online files are reopened | `OPENFIL` | Phase 5 (retired) |

### Merchant authorization is approved or declined (optional add-on)
| Persona | What happens | Legacy modules | Replaced in |
|---|---|---|---|
| Merchant / card network | A purchase authorization request arrives over MQ | `COPAUA0C`, trigger queue | Phase 6 |
| | The card, account and customer are looked up and available credit checked | `COPAUA0C`; `CARDXREF`, `ACCTDATA`, `CUSTDATA` | Phase 6 |
| | The pending authorization is stored and an approve or decline reply sent | `COPAUA0C`; IMS `DBPAUTP0`, reply queue | Phase 6 |
| Fraud analyst | Reviews authorizations and flags or unflags fraud | `COPAUS0C`, `COPAUS1C`, `COPAUS2C`; DB2 `AUTHFRDS` | Phase 6 |
| Operations | Expired pending authorizations are purged nightly | `CBPAUP0J`, `CBPAUP0C` | Phase 6 |

## 5. Behavior Contract

These are the 27 **P0 rules** from `BUSINESS_RULES.md`. Each must pass as an executable test in the
target before its phase ships; together they are the regression suite. No rule has been reviewed by a
person yet (`RULE_REVIEWS.md` is absent).

The **Kind** column marks rules where the target is meant to **differ** from the legacy behavior:
- **Preserve:** reproduce the legacy behavior exactly.
- **Change (approve):** the legacy behavior is a defect or a security gap. The target behavior shown
  must be signed off (Q4) before the phase starts. The test then proves the *approved* behavior, and
  the legacy behavior is kept as a recorded difference.

**Blockers:** the rules marked **Medium** need an SME confirmation in `RULE_REVIEWS.md` before their
phase starts. Each is also an entry criterion above.

| Rule | What must hold | Confidence | Kind | Phase |
|---|---|---|---|---|
| RULE-003 | When the account changes in category order, that account's interest total is added to its current balance and rewritten | **Medium: blocker** (last account at end of file may never be posted) | Preserve, or Change once confirmed | 1 |
| RULE-004 | Monthly interest = category balance × annual rate ÷ 1200, per category | High | Preserve | 1 |
| RULE-007 | Posting adds the amount to the current balance, and to cycle credit if ≥ 0 or cycle debit if < 0 | High | Preserve | 1 |
| RULE-050 | Reject with reason 102 when cycle credit − cycle debit + amount > credit limit (equal passes) | **Medium: blocker** (sign conventions; truncated intermediate) | Preserve | 1 |
| RULE-005 | Statement total = signed sum of the card's transaction amounts, starting at zero | High | Preserve | 2 |
| RULE-006 | Transactions grouped by card and matched to xref cards in ascending order | **Medium: blocker** (sort guarantee; 51 × 10 limits) | Preserve within limits; Change past them | 2 |
| RULE-199 | Export includes SSN, government ID, DOB, EFT account, full PAN and CVV in clear | High | **Change (approve)**: mask or encrypt (PCI DSS) | 2 |
| RULE-053 | Sign-on succeeds only if the user ID exists and the password matches | High | **Change (approve)**: compare against a hash; lockout; one generic error | 3 |
| RULE-146 | PF5 on user delete removes that user so they can no longer sign on | High | Preserve | 3 |
| RULE-200 | The admin menu performs no user-type check | **Medium: blocker** | **Change (approve)**: enforce admin role on the server | 3 |
| RULE-202 | A regular user cannot open an admin-only menu option | High | Preserve, enforced on the server | 3 |
| RULE-203 | After sign-on, admins go to the admin menu and others to the main menu | High | Preserve | 3 |
| RULE-008 | On save, dates are YYYY-MM-DD, phones (AAA)PPP-LLLL, SSN 9 digits, amounts signed 2-decimal | High | Preserve | 4 |
| RULE-010 | Card rewrite composition (new name, expiry YYYY-MM-DD, status, account) | **Medium: blocker** (CVV overwritten with spaces; account re-link) | Change once confirmed | 4 |
| RULE-051 | Account and customer save abandoned if either changed since it was shown | High | Preserve | 4 |
| RULE-052 | Card save abandoned if CVV, name, expiry or status changed since it was shown | High | Preserve (CVV part depends on Q4) | 4 |
| RULE-144 | Account and customer updated as one unit, rolled back together | **Medium: blocker** (customer lock failure reported as success) | Preserve the unit; Change the false success | 4 |
| RULE-201 | Non-admin card visibility per the header is not enforced | **Medium: blocker** | **Change (approve)**: non-admins see only their accounts' cards | 4 |
| RULE-009 | A bill payment pays the full current balance, leaving it at zero | High | Preserve the amount; **Change (approve)**: atomic with the transaction write (RULE-235) | 5 |
| RULE-011 | New transaction ID = highest existing + 1, 16-digit zero-padded | High | **Change (approve)**: database sequence, same 16-digit format | 5 |
| RULE-145 | A confirmed manual transaction is written with the resolved card, codes, amount, merchant and dates, and the new ID is reported | High | Preserve | 5 |
| RULE-001 | Decline for insufficient funds when amount > available credit (from the summary, else the account) | High | Preserve | 6 |
| RULE-002 | Pending-authorization summary running totals | **Medium: blocker** (declined amount uses the previous message's amount; cash balance reset) | Change once confirmed | 6 |
| RULE-142 | PF5 toggles fraud status: confirmed becomes removed, anything else becomes confirmed | High | Preserve | 6 |
| RULE-143 | A fraud report or removal is inserted into the fraud table, or only its flag and date are updated if present | High | Preserve | 6 |
| RULE-197 | The nightly purge deletes a pending authorization once its age reaches the expiry days (default 5) | High | Preserve | 6 |
| RULE-198 | Approved → code 00 and the full amount; declined → code 05 and zero | High | Preserve | 6 |

## 6. Validation Strategy

No legacy runtime is available here (no z/OS, no CICS, DB2, IMS or MQ), so every baseline is either
**executed** (GnuCOBOL for plain batch programs) or **recorded** (traces captured on z/OS or on the
Micro Focus or UniKix runtimes in `samples/m2`, Q5).

| Phase | Characterization tests | Contract tests | Dual-execution diff | Property-based tests | Manual UAT |
|---|---|---|---|---|---|
| 1 Batch posting / interest / report | ✅ every P0 and P1 rule of D5 | ✅ input and output record layouts (DALYTRAN, DALYREJS, TRANREPT) | ✅ legacy vs target outputs on `app/data`, field by field | ✅ amounts at the `S9(9)V99`/`S9(10)V99` limits, signs, zero rates | — |
| 2 Statements / provisioning | ✅ | ✅ export record layout; statement text and HTML layout | ✅ statements and export/import round trip | ✅ more than 51 cards and more than 10 transactions per card; date validation over calendar edge cases | ✅ statement appearance (text, HTML, PDF) |
| 3 Identity | ✅ menu options per role | — | — | ✅ authorization: random role and route pairs never reach an admin action as a user | ✅ sign-on and admin screens with operations staff |
| 4 Account and card | ✅ every edit rule in `COACTUPC`/`COCRDUPC` | — | ✅ recorded screen traces replayed against the target (files before and after) | ✅ concurrent-update interleavings | ✅ servicing screens with reps |
| 5 Transactions / bill pay / cutover | ✅ | — | ✅ recorded traces; cutover rehearsal reconciliation | ✅ concurrent ID generation and payment | ✅ bill pay and report request; cutover sign-off |
| 6 Add-ons | ✅ | ✅ MQ message layouts byte for byte | ✅ recorded request and reply pairs | ✅ authorization amounts (negative, zero, over limit, expired) | ✅ fraud review screens |

## 7. Open Questions

Each must be answered before the phase it gates. Q1–Q5 and Q7–Q8 gate Phase 1.

- [ ] **Q1. Target stack.** Accept Java (LTS) / Spring Boot / Spring Batch / PostgreSQL with a server-rendered UI as recommended, or name another. Record it in `INTENT.md` under **To**.
- [ ] **Q2. Goal.** `INTENT.md` says analysis only, with no code rebuilt. Change the goal to a rewrite (`transform`), and state what must stay true for the move (for example the statement format and the MQ contract).
- [ ] **Q3. Pin versions.** Every Target versions row is `unverified` because all lookups were blocked. Pin each from the listed page, or re-run this brief with network access to endoflife.date and Maven Central.
- [ ] **Q4. Sensitive data and deliberate changes.** Approve the "Change (approve)" rows in §5: no CVV stored after authorization (PCI DSS 3.3.1.2); PAN and SSN encrypted at rest; export masked or encrypted (RULE-199); full SSN not displayed. Also approve how statements behave past the legacy 51 × 10 limits.
- [ ] **Q5. Baseline source.** How will legacy behavior be recorded? (a) GnuCOBOL for the Phase 1–2 batch programs on `app/data`; (b) traces captured on a z/OS region or on the Micro Focus or UniKix runtime in `samples/m2` for online and MQ (provenance unknown, finding 20); (c) production data extracts (needs masking). Phases 4–6 need (b).
- [ ] **Q6. Coexistence.** Single core-data cutover after Phase 5 (recommended for a system this size), or a change-data-capture bridge between VSAM and PostgreSQL so phases can go live one at a time.
- [ ] **Q7. Batch dependency on the IMS add-on.** CA7 runs core `POSTTRAN` after the optional `CBPAUP0J`. Keep that ordering in the target scheduler, or drop it?
- [ ] **Q8. Retirements.** Confirm retiring `CBTRN01C`, `COCRDSEC`/`CDV1` and `CBADMCDJ`, and the missing `CLOSEFIL1`/`CLOSEFIL2`. Mark each of `FTPJCL`, `INTRDRJ1`/`2`, `ESDSRRDS`, `COBSWAIT` and `MVSWAIT` as rewrite or retire.
- [ ] **Q9. Credential migration.** Force every user to reset their password at first sign-on (recommended), or another path. The seeded default password must not survive.
- [ ] **Q10. Identity.** Local accounts in the application, or single sign-on through an organization identity provider (OIDC)?
- [ ] **Q11. Add-on scope.** Which of D8 (transaction types, DB2), D9 (pending authorizations, IMS/DB2/MQ) and D10 (VSAM-MQ inquiry) are in scope?
- [ ] **Q12. Messaging.** Keep IBM MQ as the integration contract with the card network (target talks JMS to it), or replace it? Who owns the counterpart systems?
- [ ] **Q13. Hosting and scheduler.** Where the target runs (containers on which platform), and whether CA7 or Control-M stays as the scheduler calling the Spring Batch jobs.
- [ ] **Q14. Build machinery (from preflight).** Confirm whether `scripts/remote_compile.sh` and its missing `Makefile` are still how the legacy is built. This matters only if a legacy baseline is to be rebuilt.
- [ ] **Q15. SME review of the P0 blockers.** Run `/code-modernization:modernize-review aws-mainframe-modernization` for RULE-002, -003, -006, -010, -050, -144, -200 and -201 (and the phase-linked RULE-234, -235). Each blocks its phase until answered.

## 8. Approval Block

```
Approved by: ________________  Date: __________
Approval covers: Phase 1 only | Full plan
```

After approval, the next step is Phase 1:
`/code-modernization:modernize-transform aws-mainframe-modernization` with `CBTRN02C` as the first slice,
once its entry criteria are ticked.
