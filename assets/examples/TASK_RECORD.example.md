# EXAMPLE-002 — Validate input contract

> **Illustrative example only.** This record shows the expected size and honesty of a task record for a hypothetical project. It is not real evidence. Do not copy its claims, file names or results into a real record.

Local acceptance: PASS

## Objective and scope
Accept valid plain-text input and reject unsupported content with a typed error (FR-001). Depends on EXAMPLE-001. File upload and persistence belong to later tasks.

## Implementation
`validate_input(text)` in `src/input_contract.py` returns the text or raises `UnsupportedInputError` with a reason code. It checks type, maximum length and a control-character allow-list, cheapest first. `src/parser.py` calls it at the single entry point. A plain function was chosen over a schema library: one rule set does not justify a new dependency; revisit if input types multiply.

## Verification
Python 3.12 on Linux (hypothetical).
- `python -m unittest tests.test_input_contract`: PASS, 6 tests (valid text, each error code, limit and limit plus one).
- `python tools/check_repository.py .`: PASS.
- Full suite: NOT RUN in this example; no other tests exist yet.

## Exercised through
Hypothetical: ran `app sample.txt` on a valid file and on one with a control character. The first exited 0 and echoed the text; the second printed `UNSUPPORTED_CHARACTERS` and exited 1. The task is surface `internal`; the command is added by EXAMPLE-003.

## Stand-ins introduced
None. The maximum length is a configured constant, labeled a hypothesis in `docs/PROJECT_SPECIFICATION.md`.

## Documents affected
`docs/ARCHITECTURE.md`: added the error codes to the input interface. No other document describes input validation.

## Risks and follow-ups
The length limit needs measuring against realistic input. A later task should cover non-UTF-8 input, which this task excludes.

## Handoff
Local candidate on `task/example-002-validate-input`. Review and CI pending; EXAMPLE-003 only after this is accepted on the integration branch.
