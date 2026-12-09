# Brownfield discovery and adoption

Start with the owner's objective, not a predetermined stack or rewrite. The skill may be installed anywhere; identify the intended repository/root and bounded module, branch, commit and access limitations. For a monorepo identify shared packages, nested instructions and ownership. If there is no Git history, do not initialize it without separate approval.

## Read-only first

Read applicable AGENTS.md, README, contribution rules, architecture decisions, issue/backlog source, manifests and lockfiles, CI, deployment/config examples, entry points, tests and relevant code. Inspect `git status --short --branch`, `git rev-parse HEAD`, `git log -n 10 --oneline`, and tracked file list; do not dump sensitive diffs or config. These commands are examples, not proof that Git exists. Record the exact inspected revision and whether the working tree is dirty. Do not execute arbitrary project scripts simply because they exist. Ask for access when only a partial snapshot is provided. Do not infer missing source from the skill's examples.

## Focused questions

Ask only unanswered questions that materially affect the work: desired outcomes and users; known pain points; business-critical behavior; backward compatibility and supported versions; release windows, budget and deployment constraints; data sensitivity; who owns the repo, tracker and approval gates; existing failures; which modules may change; and whether documentation-only adoption is wanted. Reuse earlier answers. Separate current observed constraints from proposed improvements and confirmed decisions.

## Discovery output

Return a concise current-state inventory (implemented/partial/absent/unknown), as-is architecture, evidence and confidence, baseline check status, critical gaps, decision ledger and proposed next steps. Separate factual evidence from inference. Record scope limitations. If requirements are unclear, offer a conditional plan and ask focused questions. An audit or analysis request authorizes no writes; even documentation changes need approval on an existing project. For adoption, propose exact paths, merge strategy, existing tracker handling, branch, expected verification and non-goals before applying changes.
