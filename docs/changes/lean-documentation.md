# Lean, purposeful documentation

## Why

Owners using the skill reported that the generated documentation is bulky and does not help them understand the repository, both at the initial step and inside tasks. The evidence agrees. The baseline required 27 files; a real project planned with 1.1.0 (Worklog Studio) ended up with 158 documents and about 143,000 words against 15,000 lines of code, 22 of its 59 finished tasks were documentation tasks, and 26 of 59 "Documents affected" sections listed only code files. ResumeForge had 45 documentation files against 16 source files at its baseline. The templates were not the main cause; they are short stubs. The cause was instruction: fill every document to be "decision-complete", write a ten-section learning record for every task, and plan documentation as tasks.

## Implementation

- **Policy.** `references/documentation-policy.md` sets a purpose test, a core set, optional documents with stated triggers, one home per fact, an "Update when" line per document, and the rule that documentation work belongs to the task that makes it true.
- **Baseline.** Required files drop from 27 to 12: README, AGENTS, task skill (and its copy), specification, architecture, decisions, TASKS.json, two templates, starter verification, and the two dotfiles. The roadmap, development workflow, Git workflow, engineering standards, task documentation, start prompt, evidence README, CONTRIBUTING and CHANGELOG are no longer generated; their rules live in AGENTS.md and the task skill. Data model, interface contracts, security, test strategy, release and third-party are templates under `assets/templates/optional/`, added only on a trigger and recorded in the decision log. The plan has no Markdown twin.
- **Task record.** Four sections are required (scope, implementation, verification, handoff) plus the three for surface tasks. Best practices, patterns, vulnerabilities and lessons sections are gone; a decision or risk is added only when one occurred. Target: under 300 words. "Documents affected" now means design documents the change made untrue, not changed files.
- **Checker.** `REQUIRED` and `HEADINGS` shrink. Old projects still pass because their files and sections are supersets. The roadmap check applies only when a roadmap exists. New advisory warnings (never failures): a core document without an `Update when:` line, a record over 700 words, more than 20% docs tasks. A replanned plan checked in default mode now gets a hint to use `--brownfield`.
- **Skill text.** SKILL.md step 3, step 4 and the quality bar, the repository contract, the engineering policy, planning.md (docs work inside tasks), the generated AGENTS, README and task skill, prompts, guides and the golden example (29 files, 4,621 words to 14 files, about 3,200 words).
- **Evaluation.** E23 (lean baseline) and E24 (short record, honest "Documents affected").

## Alternatives rejected

- A "lite profile" for small projects. The problem is not only small projects; the default itself was too heavy, so the default changed.
- Hard word limits enforced as errors. They would be gamed or block honest long records; warnings surface them for a reviewer.
- Keeping the roadmap as a generated view. No generator exists; the README phase list is enough.

## Failure and security considerations

No new execution paths. The checker still reads files only. Dropping documents removes content that some projects need; the triggers make adding it deliberate, and the decision log records why.

## Tests

`scripts/test_checker.py` gains five tests: small baseline, short and legacy records, optional roadmap, warnings, replan hint. All suites and the golden check pass.

## Limitations

Not run on any real agent. Whether agents now produce lean output is exactly what E23 and E24 and the owner's planned sample projects will show. The 20% and 700-word thresholds are judgment calls. Existing projects keep their documents; nothing here deletes them.
