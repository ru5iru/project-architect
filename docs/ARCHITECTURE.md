# How the skill is built

This page describes the skill itself, for maintainers and for anyone who wants to know what an agent loads and when. For what the skill produces, see [generated repository](GENERATED_REPOSITORY.md).

## Progressive disclosure

An agent reads `SKILL.md` first. It is kept short, and it links to detail that is loaded only when a mode or step needs it. This keeps the agent's context small and the instructions in one place each.

```mermaid
flowchart TD
  S[SKILL.md: tiers, modes, steps, quality bar] --> M{Operating mode}
  M -->|Greenfield| G1[discovery.md]
  G1 --> G2[planning.md]
  G2 --> G3[repository-contract.md + engineering-policy.md]
  G3 --> T[assets/templates]
  G3 --> V[check_repository.py]
  M -->|Existing project| B1[brownfield-discovery.md + repository-analysis.md]
  B1 --> B2[brownfield-contract.md]
  B2 --> T
  B2 --> V
  M -->|Feature or replanning| F[feature-planning.md]
  M -->|Modernization| MO[modernization.md]
  F --> B2
  MO --> B2
```

## What loads when

| Step or mode | Reads | Produces |
| --- | --- | --- |
| Step 1, discover | [discovery.md](../references/discovery.md) | Questions, decision ledger |
| Steps 2 and 3, decide and decompose | [planning.md](../references/planning.md) | Feasibility record, design, task backlog |
| Step 4, generate (greenfield) | [repository-contract.md](../references/repository-contract.md), [engineering-policy.md](../references/engineering-policy.md), [templates](../assets/templates/) | New isolated starter repository |
| Step 5, verify (greenfield) | `scripts/check_repository.py` | Real PASS, FAIL or NOT RUN evidence |
| Existing project | [brownfield-discovery.md](../references/brownfield-discovery.md), [repository-analysis.md](../references/repository-analysis.md), [brownfield-contract.md](../references/brownfield-contract.md) | Read-only findings, then an approved adoption diff |
| Feature planning, replanning | [feature-planning.md](../references/feature-planning.md) | Specification and backlog diff |
| Modernization | [modernization.md](../references/modernization.md) | Staged, reversible migration plan |
| Evaluating the skill | [evaluation.md](../references/evaluation.md) | Scenario results in [compatibility](COMPATIBILITY.md) |

## Keeping the parts consistent

Four things must agree, and each pair is enforced by a check:

| Contract | Enforced by |
| --- | --- |
| The files a generated project must have: [repository-contract.md](../references/repository-contract.md) and `REQUIRED` in `scripts/check_repository.py` | `check_repository.py` on any generated project |
| Every required file has a template in `assets/templates/` | `scripts/check_skill.py` (template coverage) |
| `SKILL.md` front matter follows the Agent Skills specification | `scripts/check_skill.py` (front matter) |
| Templates, checker and a complete sample project agree | CI runs `check_repository.py examples/golden --baseline` |

The scripts use only the Python standard library and check structure, not whether a design is good. `scripts/test_checker.py`, `scripts/test_check_skill.py` and `scripts/test_check_doc_freshness.py` test the scripts themselves. `scripts/check_doc_freshness.py` is separate because it reads Git history: it warns when design documents have not changed across many completed tasks.

## Design rules

- The core files name no agent client. Client-specific notes live only in [adapters](../adapters/README.md).
- The skill never assumes a stack, a platform or an AI requirement from an earlier example.
- Existing repositories are read-only until the owner approves an exact diff.
- Anything the agent could not run is reported NOT RUN, never PASS.
- A generated project carries its own task skill and instructions; the planning skill is not part of it.

## Changing the skill

Follow [AGENTS.md](../AGENTS.md) and [maintenance](MAINTENANCE.md): one change at a time, a record under [docs/changes/](changes/README.md), and the checks listed in the [README](../README.md#verify-locally).
