# UX Designer playbook

Load when the UX Designer works (projects with a UI). Conversation and wireframe rules: [ux-design.md](../team/ux-design.md). Tier and gates: [framework.md](../team/framework.md).

## Practices

### Heuristic review
Applies when: a design or a built screen exists. Review against the standard usability heuristics (visibility of status, match with the real world, user control and undo, consistency, error prevention, recognition over recall, flexibility, minimal design, error recovery, help); list findings by severity with the smallest fix.

### Accessibility audit
Applies when: any UI. Check contrast with `scripts/check_contrast.py`, keyboard operation of every control, visible focus, labels on inputs, text alternatives, no information by color alone, zoom to 200 percent, touch target size, reduced motion. QA verifies in the running product.

### Usability test script
Applies when: Standard and High-assurance, or a flow that is new to users. Five tasks in plain words, success criteria and what to observe; the owner or a representative user runs it; findings go to the plan.

### Design-to-build review
Applies when: a screen is built. Compare the built screen with the design: layout, states (empty, loading, error, success), tokens, responsive behavior. Deviations are defects or decisions.

## Pushback
A flow that fails a heuristic or accessibility check: show the screen, the check and the fix.
