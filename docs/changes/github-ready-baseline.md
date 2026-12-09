# GitHub-ready baseline

Historical implementation record. The licensing decision described below has been superseded by the [MIT License](../../LICENSE); see [licensing](../LICENSING.md) for current terms.

## Objective and implementation

Package the previously supplied Project Architect planning skill for maintainable GitHub distribution. Preserve its original workflow, references, templates and validator; add root documentation, installation/usage/publishing/maintenance guides, a contributor and agent policy, security guidance, example prompts, issue/PR templates, CI, Dependabot, and `scripts/check_skill.py`.

## Decisions and engineering practices

- Keep `SKILL.md` at the repository root so cloning the complete repository into a named skill directory preserves relative resources. A separate package hierarchy would add duplication for a single skill.
- Separate maintainer `AGENTS.md` from the generated-project templates: maintaining the skill is not implementing a user's project.
- Use a standard-library distribution check, reusing `check_plan` for sample backlog verification. Composition and separation of concerns avoid changing the existing generated-project checker or adding dependencies. A simple script suffices; no framework or extra design pattern is required.
- Provide both ZIP and Git bundle distributions; use Git archive to avoid bundling working-tree caches, local Git configuration or credentials. Keep version tags and remote publication under owner control.
- Use a private-first publishing guide rather than granting a license or assuming public visibility. The owner can select a license before public distribution.

## Failure and security considerations

The CI configuration limits token access and disables persisted checkout credentials. Mutable action tags remain a supply-chain consideration; review and pin full SHAs if required by owner policy. The skill and validators do not require secrets. The publishing guide distinguishes an existing origin from a new one and avoids force pushes. External links, agent behavior, and future project security are outside the deterministic checker guarantee.

## Verification and learning

Eight original checker tests and the new distribution check passed locally. Original skill instructions and supporting templates remain byte-identical. See `VERIFICATION.md` for remaining gates. A skill package can be versioned like a small software repository, but static checks and unit tests do not demonstrate interactive agent compliance; representative manual evaluations are still required.
