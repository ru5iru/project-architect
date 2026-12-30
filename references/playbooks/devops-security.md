# DevOps and Security playbook

Load when DevOps/Security works. Triggers: other people's data, sign-in, payments, untrusted input, real deployment, or Tier High-assurance. Tier and gates: [framework.md](../team/framework.md).

## Practices

### Threat model with abuse cases
Applies when: the trigger fires; mandatory in High-assurance.
Do: list assets, entry points and trust boundaries, then for each entry point the abuse cases (who would misuse it, how, impact) and the control for each; map controls to requirements and QA cases (for example IDOR, injection, XSS, CSRF, brute force, privilege escalation, data exposure).
Evidence: a short table in `docs/ARCHITECTURE.md` or `docs/SECURITY.md` within budget.

### Environments and pipeline
Applies when: the project runs somewhere other than the owner's machine.
Do: name the environments (local, test, production), what differs, how configuration and secrets are supplied, and the pipeline: build, test, scan, deploy, rollback. Production must not run with debug on or a default secret.

### Observability and operations
Applies when: the project is hosted.
Do: what is logged (without secrets or personal data), what is monitored, who is alerted, a runbook of five lines for start, stop, restore from backup, roll back and the most likely failure. Backups are restore-tested once.

### Dependency and secret scanning
Applies when: the project has dependencies or a repository others can read.
Do: add dependency audit and secret scanning to the pipeline or a pre-commit step, and a task to patch regularly.

### Data protection
Applies when: personal data is stored. Minimize what is collected, set retention, restrict access, encrypt where the stack supports it, and name the applicable law (for example Sri Lanka's PDPA) as a requirement to verify, not as legal advice.

## Pushback
Secrets or default credentials in the repository, debug on in production, or personal data with no retention rule: stop and show the evidence.
