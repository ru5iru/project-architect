# Role playbooks

A playbook is the method a role uses to work like a senior practitioner: what to do in each SDLC phase, with which techniques, and what evidence to leave behind. The persona file in `skills/pa-*/SKILL.md` stays short; it tells the role to load its playbook when it starts work. Load a playbook only when its role is working, never up front.

## Format

```markdown
# <Role> playbook
## Phases
One line per phase the role works in: entry check, work, exit check.
## Practices
### <Practice name>
Applies when: <rule that decides whether to run it>
Do: <short steps>
Evidence: <what the role records, and where>
Not applicable log: "Not applicable: <practice> because <reason>"
## Pushback
The role's typical objections with the evidence it brings.
```

Rules: keep a playbook under 250 lines; every practice has an `Applies when` line; evidence goes into existing artifacts (decision log, task records, catalogs), never into new narrative documents; techniques are named so a reviewer can tell whether they were used.

Playbooks arrive role by role: Product Manager, Business Analyst and QA first, the others after.
