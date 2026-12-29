# User experience

Purpose: how people use the product: flows, screens, look and states, so a developer builds what was agreed.
Update when: a flow, a screen or its states, the visual direction or an accessibility rule changes.

## Users and flows
| Flow | Who | Steps (start to outcome) | Failure or exit path |
|---|---|---|---|
| {{FLOW}} | {{USER}} | {{STEPS}} | {{FAILURE_PATH}} |

## Screens
| Screen | Purpose | Data shown | Actions | States (empty, loading, error, success) |
|---|---|---|---|---|
| {{SCREEN}} | {{PURPOSE}} | {{DATA}} | {{ACTIONS}} | {{STATES}} |

## Design foundation and visual direction
Foundation: {{OWNER_DESIGN_SYSTEM_NAMED_LIBRARY_OR_OWN_TOKEN_SET}} ({{DECISION_ID}}). Direction: {{DIRECTION_NAME_AND_WHY}}. Type: {{FAMILY_AND_SCALE}}. Spacing and radius: {{VALUES}}. Density: {{DENSITY}}. Dark mode: {{YES_WITH_VALUES_OR_NO}}. Responsive: {{WHAT_CHANGES_ON_NARROW_SCREENS_OR_WHY_NOT}}.

The colors are the source of truth for the product. UI tasks use these tokens and add no color of their own. `scripts/check_contrast.py` and the repository checker verify every `pair:` line (4.5:1 for text; add ` large` or ` ui` for 3:1).

```tokens
background: {{HEX}}
text: {{HEX}}
primary: {{HEX}}
onPrimary: {{HEX}}
error: {{HEX}}
pair: text on background
pair: onPrimary on primary
pair: error on background
pair: primary on background ui
```

## Wireframes
{{NONE_NEEDED_OR_THE_WIREFRAMES_IN_THE_FORMAT_THE_OWNER_CHOSE_ONE_PER_SCREEN_WITH_THE_SCREEN_ID}}

## Conventions
{{DESIGN_SYSTEM_OR_OWNER_DESIGNS_TO_FOLLOW_EXACTLY_AND_ACCESSIBILITY_RULES_THAT_APPLY}}

<!-- Fenced diagrams and wireframes do not count toward the word budget. An HTML prototype lives in docs/ux/prototype/ only if the owner asked for one. Delete this comment. The tokens block is fenced, so it does not count toward the word budget. -->
