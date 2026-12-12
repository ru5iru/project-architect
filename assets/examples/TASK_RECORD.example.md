# EXAMPLE-002 — Validate input contract

> **Illustrative example only.** This record shows the expected depth and honesty of a task record for a hypothetical project. It is not real evidence. Do not copy its claims, file names or results into a real record. Replace every statement with what actually happened in the real task.

Local acceptance: PASS

## Objective and scope
Accept valid plain-text input and reject unsupported content with a typed error (requirement FR-001). Depends on EXAMPLE-001 (locked dependencies). Excludes file upload and persistence, which later tasks own.

## Implementation
Before: input reached the parser unchecked. After: `validate_input(text)` in `src/input_contract.py` returns the text or raises `UnsupportedInputError` with a reason code. Validation checks type, maximum length and a control-character allow-list, in that order, so cheap checks run first. `src/parser.py` now calls it at the single entry point.

## Best practices followed
- Validate at the trust boundary. Input is checked once where it enters, so inner code can assume valid data. Evidence: the only call site is `parser.parse`.
- Typed errors instead of booleans. Callers can distinguish too-long from bad-characters without parsing messages. Evidence: `tests/test_input_contract.py::test_error_codes`.

## Decisions and alternatives
Chosen: a plain validation function. Rejected: a schema library, because one rule set does not justify a new dependency and its supply-chain review. Rejected: validating inside the parser, because it mixes two responsibilities. Trade-off: a schema library would scale better if the number of input types grows; revisit then and record an ADR.

## Design patterns and principles
No pattern was needed. A single pure function is the simplest thing that satisfies the acceptance checks (KISS, YAGNI). Introducing a Strategy for validators would add indirection with one implementation.

## Errors and vulnerabilities
- Oversized input could exhaust memory. Mitigation: length check runs before any processing. Verified by the boundary test at the limit and limit plus one. Residual risk: limit chosen as a hypothesis, to be measured.
- Control characters could corrupt downstream output. Mitigation: allow-list. Observed in tests: rejected. Whether a downstream consumer is affected is hypothetical and not tested here.

## Verification
Environment: Python 3.12 on Linux (hypothetical). Commands and results:
- `python -m unittest tests.test_input_contract`: PASS, 6 tests.
- `python tools/check_repository.py .`: PASS.
- Full-suite run: NOT RUN in this example, because no other tests exist yet.
Acceptance mapping: valid text accepted (`test_valid_text`); unsupported input returns typed error (`test_error_codes`).

## Exercised through
Hypothetical: ran `app sample.txt` on a valid file and on a file with a control character. The first exited 0 and echoed the text; the second printed `UNSUPPORTED_CHARACTERS` and exited 1. This task is surface `internal`; the command was added by the wiring task EXAMPLE-003.

## Stand-ins introduced
None. The maximum length is a configured constant, labeled as a hypothesis in `docs/SPECIFICATION.md`.

## Documents affected
`docs/INTERFACE_CONTRACTS.md`: added the error codes to the input contract. No other document describes input validation.

## Transferable learning
Order checks from cheapest to most expensive, and fail with a reason code a caller can act on. A common mistake is validating in several layers with slightly different rules; keep one authoritative check.

## Risks and follow-ups
The length limit needs measurement against realistic input. A later task should cover non-UTF-8 input, which this task deliberately excludes.

## Handoff
Task status: local candidate. Branch: `task/example-002-validate-input`. Review and CI pending; next task EXAMPLE-003 only after this one is accepted on the integration branch.
