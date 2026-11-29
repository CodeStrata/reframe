# Reframe: how it works

Reframe turns a legacy codebase into reviewed requirements, business rules and a design to build from. It is open source (MIT), runs on your machine as one command line, `reframe`, and leaves the legacy source as it found it. Version 1.1 takes any codebase Claude's code-modernization plugin reads: mainframe COBOL, CICS and JCL as before, and now Java, .NET and PHP.

## The idea

Two machines reading the same code disagree, and both can be wrong. Reframe does not pick one: it checks each business rule against the code itself, with evidence it can verify, and shows a person only what needs a person. Everything it says cites `file:line`, and Reframe checks that the line exists and says what is claimed before it keeps the claim. What it cannot settle it says, as a question or an open item, never a guess.

## The four pipelines

**1. AWS Transform (mainframe only).** For mainframe code, Reframe can run AWS Transform's assess-and-reimagine job beside Claude. It sets up what the job needs with Terraform, answers the job's questions by rule, downloads its business rules and requirements, and removes every resource it made, by the IDs it recorded, with `reframe teardown`. Outside the mainframe a run is Claude only, since AWS Transform writes requirements only for mainframe code.

**2. The Claude assessment.** Claude Code with Anthropic's code-modernization plugin assesses a snapshot of the source: preflight, an inventory and risk assessment, a dependency map, and business rules as Given/When/Then cards with citations. Reframe drives it in steps, estimates time and cost first, stops cleanly at a usage limit, and resumes without repeating finished work. The result is a business review page.

**3. The reconciliation.** Every rule the two assessments do not agree on (with Claude alone, every rule) is decided against the source code, in batches, by a checked Claude step. The answer must cite real lines; one that fails is asked again with the reasons, then kept open. The outcome is a set of recommended rules and requirements, possible defects (where the code does not do what a rule says), one list of questions for a subject-matter expert, and a reconciliation page where reviewers sign off each business function. Their review downloads, answered questions and documents go back in with `--context`, and the next round redoes only what they change. An accuracy audit samples rules for a second judge, and an expert's blind review can be read back in.

**4. The design.** From the reconciled results, Reframe designs the modern application:

- **Screens and flow:** read from the code with no model wherever a pattern settles it (BMS maps and CICS transfers on a mainframe; views, routes, links, forms, redirects, includes and layouts on Java, .NET and PHP), with a checked Claude step for the rest. A codebase without screens (batch jobs, services, libraries) gets its specifications without them.
- **Journeys, modern screens and a clickable prototype**, with every legacy screen, field and action mapped to what replaces it, and why.
- **A specification per capability:** requirements, rules, acceptance criteria, decision tables with their gaps, data contracts (from copybooks, SQL DDL or entity classes), and how it runs: online, a scheduled job, a service or a library. A capability is *final* when its function is signed off, *draft* until then.
- **Golden datasets:** the cases the new system must answer as the legacy one does, with `compare.py`, which tells a business difference from a formatting one.
- **An order of replacement:** read-only capabilities first, then updates, then money, security and audit, with the reason for each.
- **The AI-DLC package**, in Kiro, Claude Code and Spec Kit forms: every ID traced back to the legacy source, `[FILL IN: ...]` where only your team can decide (versions, hosting, house conventions), and `START-HERE.md` to take an engineer from copy to build. The target stack is yours: `reframe design --stack "<front end>; <back end>; <data>"` adds its code and column types, and Reframe never chooses one for you.

## Traceability: from a line of legacy code to a test

Every item carries an ID, and every ID leads back to the code:

| Item | ID | Leads back to |
|---|---|---|
| Business function | `CB` (a short code per function) | its domain and the reconciled function |
| Business rule | `CB-BR-004` | the files and lines it was checked against (`ItemMapper.xml:47-74`), and the reconciliation's decision |
| Requirement | `CB-REQ-F-003` | the rules it rests on |
| Capability | `CB-C03` | its requirements, rules, screens and data contracts |
| Acceptance criterion | `CB-C03-AC-02` | its requirement and rule |
| Task | `CB-C03-T2` | the requirement, rule and criterion IDs it implements, and its role |
| Golden case | `CB-C03-GD-05` | its rule, the worked example or table row, and the legacy lines |
| Modern screen | `S-CART` | the legacy screens it replaces, field by field |

- `traceability.md` in every form of the package lists each ID with its run key (the reconciliation's own key), its rules, criteria and tasks, and each rule's evidence lines.
- The IDs are kept from one design round to the next (`design/package-ids.json`), so a new round never renumbers what a team is already building.
- The package's conventions ask the build to name each requirement and rule ID where it is implemented, and each criterion's ID in its test. A test result or a golden-case difference therefore leads back, through the IDs, to the legacy line it came from.
- `CHANGES.md` says, by ID, what a new version of the package changed.

## Reviews: where a reviewer's marks live, and how they come back

The review pages are single HTML files that need no server: the business reviews, the reconciliation page, the comparison and the clickable prototype.

1. **Marking.** On each requirement, rule, open question or screen, a reviewer marks *Agree*, *Needs change* or *Question*, with a comment. On the reconciliation page they can also sign off a whole business function.
2. **Kept in the browser.** Marks are saved as the reviewer goes, in that browser's own storage. They are kept apart for each project, run and source snapshot, so two pages never mix. Close the file and open it again in the same browser, and the marks are still there. Another browser or computer starts empty, and so does a browser whose site data was cleared. The browser is a convenience, not the record.
3. **The record is the download.** *Your review* downloads the marks as JSON (format `reframe-review/1`: reviewer, run, source, and every mark with its key, status, comment and time) or as CSV. The SME list downloads as a CSV for answers.
4. **Back into Reframe.** Put the downloads, answered questions and any documents in a context folder:
   - `reframe review --context <folder>` shows each reviewer's coverage and sign-offs, and where two reviewers disagree. It runs nothing.
   - `reframe reconcile --context <folder>` reads them all. *Needs change* and *Question* outrank *Agree*, and every comment keeps its reviewer's name. A rule someone agreed is kept, with who agreed. A signed-off function's capabilities become *final* in the next design. Only what the context touches is redone.
   - `reframe design --context <folder>` does the same with the prototype's marks, and with personas, decisions and a design system.
5. **What the next page shows.** The regenerated page shows the last round's decisions from the run's own files, not from the browser: who agreed, what was signed off, and what is still open.

Downloads made from a published copy name items by cleaned keys; Reframe reads them back with the run's own keys.

## Sharing the results

`reframe export` writes the reconciled results as one Excel workbook, or the design's backlog as a Jira or Azure DevOps import file with acceptance criteria. `reframe publish` makes a cleaned copy of the reports, with account details and keys removed, to send or to publish on GitHub Pages after a typed yes.

## How a run goes

```
reframe run --tools claude --source <folder>   # or a guided run with no options
reframe reconcile
reframe design --stack "React; Java 21 with Spring Boot; PostgreSQL"
reframe export --to jira
```

`reframe status` says where a run is and what to do next. Runs live in `.reframe/<project>/<run>/` of the folder you run from. Claude signs in with your subscription, an Anthropic API key, or Amazon Bedrock.

## What it is careful about

- An estimate before every paid step, and a stop at a limit you set.
- The source is read-only; Claude works on a snapshot.
- No secrets are written; a published copy is cleaned and checked first.
- AWS resources are made only for a mainframe run with both tools, and removed by their recorded IDs, never by name.
- Nothing is guessed: what is not settled is shown as a question, a draft or an open item.

## How far it is proven

Mainframe: end to end on AWS CardDemo with both tools, with an audited accuracy of 91% of sampled rules, and a public example of its output. Java, .NET and PHP: offline on test fixtures; Java and .NET live, Claude only, on JPetStore 6 and eShopModernizing (the 1.1 acceptance runs).
