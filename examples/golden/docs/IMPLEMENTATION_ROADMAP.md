# Implementation roadmap

[TASKS.json](TASKS.json) is canonical for IDs, content and status. This table must match it; do not record status here.

| ID | Title | Phase | Release | Depends on | Deliverable | Acceptance | Verification | Requirements | Surface | Gate |
|---|---|---|---|---|---|---|---|---|---|---|
| CLC-001 | Set up project layout and test runner | 0 - Bootstrap | MVP | none | Package layout, an empty passing test, and a documented test command | The documented test command runs and passes on a clean checkout | Run python -m unittest discover -s tests and record the output | infrastructure | n/a | none  |
| CLC-002 | Parse changelog headings | 1 - Parsing | MVP | CLC-001 | Parser that returns release and category headings with line numbers, with tests | A well-formed sample yields every release and category heading with its line number; An empty file yields an empty result instead of an error | Run the parser unit tests for the sample, empty and malformed inputs | FR-001 | internal (wired by CLC-003) | none  |
| CLC-003 | Report violations and exit status | 2 - Reporting | MVP | CLC-002 | Rule checks, a reporter printing line-numbered violations, and a non-zero exit code on violations | Each known violation in a fixture is reported once with the correct line number; The exit code is non-zero when violations exist and zero otherwise | Run the CLI on a clean and a violating fixture and compare output and exit codes | FR-001, FR-002 | CLI: changelog-check FILE | none  |
| CLC-004 | Document usage and limits | 3 - Documentation | MVP | CLC-003 | README usage section with verified commands and a limitations list | Every command in the README was run and its output recorded | Run each documented command and record the results in the task record | infrastructure | n/a | none  |

## Order and gates
Linear order: bootstrap, parse, report, document. No task has an owner gate. CLC-002 follows the parser decision in [ADR 0001](adr/0001-plain-python-standard-library.md).

## Traceability
FR-001 and FR-002 are both reached through the CLI by CLC-003; CLC-002 builds the parser it calls (internal, wired by CLC-003). CLC-001 and CLC-004 are infrastructure and documentation tasks.
