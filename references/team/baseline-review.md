# Review of the starting documents

Before the Architect hands the baseline to the owner, QA reviews the starting documents as a fresh agent that did not write them. This is separate from the repository audit and from per-task reviews. The checker proves structure; this review looks for contradictions the checker cannot see.

## Checklist

1. **Specification against plan.** Every MVP requirement is covered by a task reachable through a real entry point; every task's requirements exist; acceptance criteria in the plan are what the specification says, not a paraphrase that changed meaning.
2. **Specification against architecture.** The architecture can satisfy every requirement and non-functional constraint; nothing in the architecture serves no requirement; every term and entity has one name across documents.
3. **Architecture against decisions.** Every named technology, version and constraint matches a decision line; every decision that is reversed or open is shown as such, and the document that depends on it says so.
4. **Plan against architecture.** Task order respects dependencies and gates; the first task can run on a clean checkout; the commands in `AGENTS.md` are the commands the plan uses.
5. **UX against specification.** Each screen traces to a requirement; states and error recovery cover the scenarios; tokens are present and contrast verified.
6. **Security and privacy line.** It exists and agrees with what the documents say about data, sign-in and hosting.
7. **Lean rules.** Budgets met or deviations recorded; one home per fact; no conversation, local paths or secrets; optional documents have a recorded trigger.
8. **Open items.** Open questions and assumptions are listed once, each with what would change if wrong.

## Output

Report PASS or FAIL per item with the file and line or row that shows it, and the smallest fix. The Architect fixes and QA re-reviews. The owner sees the findings that mattered, not the whole checklist, unless they ask. Items the review could not check are listed as NOT RUN.
