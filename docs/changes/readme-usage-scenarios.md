# README usage scenarios

## Objective and implementation

Expand the root README with exact, copyable prompts for ten planning and development scenarios (twelve prompt blocks). Preserve the original quick start, workflow, guides and status. Add an Unreleased changelog entry. No changes to the planning skill, task templates, validator or application behavior.

## Decisions, alternatives and engineering practices

- Keep the prompts in README rather than only linking to the existing usage guide, because the requested entry point is the GitHub landing page. Add a scenario index to make the longer README navigable.
- Use a single fictional resume-generator example for interactive planning continuity, plus a different one-shot example to demonstrate project independence. The sample technology choices are not universal defaults.
- Separate planning, baseline review and project task execution explicitly. This preserves the existing separation of concerns and avoids starting implementation in the skill repository. No new software pattern or dependency is needed.
- Distinguish client-specific invocation from ordinary prompts, preserving the skill's portable file-based workflow without promising native installation.

## Failure and security considerations

Prompts retain owner-controlled remote Git actions, prerequisite acceptance, task scope, real verification and no secret/private fixture requirements. Review prompts are read-only by default. The resumption prompt requires the actual prior plan rather than assuming access to earlier conversations. These instructions reduce ambiguity but do not enforce agent behavior.

## Verification and learning

- `python scripts/test_checker.py`: 8 tests passed locally.
- `python scripts/check_skill.py`: PASS for manifest, distribution files, sample backlog and relative Markdown links.
- `git diff --check`: passed.
- Manually compared the prompts with the existing planning and generated task skills; no workflow or permission changes intended.

A useful README offers both a minimal quick start and a scenario-based reference. Copyable prompts should specify scope, constraints, deliverables and stop conditions. Static checks do not verify actual agent compliance, native skill discovery, GitHub rendering or hosted CI; those remain untested in this change.
