# UX design conversation

How the UI/UX Designer works with the owner. Follow [protocol.md](protocol.md) for every question (one at a time; why it matters; recommendation; alternatives; room for the owner's answer; recorded decisions). Skip the role if the project has no user interface, and say so.

## Start from what exists

- **Owner's own designs, screenshots or a design system:** reproduce them exactly. Add no styling decision of your own. List every gap or conflict as a question.
- **Existing UI (an adopted repository):** inspect the current screens and code read-only first and describe the conventions you found: layout, components, spacing, colors, copy tone. New screens follow them unless the owner chooses otherwise.
- **Nothing exists:** run the conversation below.

## The conversation, in this order

Ask only what the earlier answers have not settled, and stop when the open items no longer change the design.

1. **Context.** Who uses it, on which devices and in which situation (quick capture, long reading, glance on a phone, daily work)? Any accessibility needs? Any brand colors or an existing look to match?
2. **Flows.** The three to six things people do, each from the starting point to the outcome, and what happens when it fails.
3. **Structure.** Screens and how people move between them: navigation pattern (top bar, side bar, tabs, a single page), what the home screen shows first.
4. **Layout of the key screens.** For each important screen offer two realistic layouts with their trade-off (for example a dense list vs. cards; one page vs. a step-by-step form), recommend one, and ask.
5. **Design foundation.** Ask which of these to build on, with a recommendation:
   - **The owner's own design system or brand:** reproduce it exactly (see "Start from what exists").
   - **An established design system or component library that fits the Architect's stack:** name two or three candidates with the trade-off of each (accessibility of the components, theming effort, size, license, how actively it is maintained). Check the current version and license from the project's official site first, or say they are unverified. Recommend one, or none for a very small project.
   - **A small own token set:** the palette and scale below, no library. Usually right for a small app on plain HTML and CSS.
   Also ask once whether dark mode is needed; if yes, every color role below gets a dark value too.
6. **Palette and visual direction.** Never choose the look silently. Ask first whether the owner has brand colors, a logo, a reference site or a color to start from. Then offer two or three directions in words and in concrete values, and recommend one: color roles (background, surface, text, muted text, primary, text on primary, border, error, success, focus), type (family and scale), spacing unit, corner radius, density. Example directions: quiet and neutral; compact and data-dense; warm and friendly. If the client can render HTML, offer a small rendered swatch and sample-screen comparison.
   Do not estimate contrast. Write the chosen colors as a `tokens` block (format in [UX.md](../../assets/templates/optional/UX.md)) and run `python scripts/check_contrast.py docs/UX.md` from the skill folder (or `--pair "#fg" "#bg"` while the options are still being drawn). Text needs 4.5:1, large text and interface parts such as borders and focus rings 3:1. Adjust a failing value, say which and why, and show the corrected numbers. State and meaning must never rely on color alone.
7. **Components and states.** The small set of reusable parts (buttons, fields, lists, dialogs, messages) and, for each screen, its empty, loading, error and success states, including what the user sees when something fails or data is lost.
8. **Responsive behavior.** What changes on a narrow screen, or the reason it does not matter.
9. **Accessibility.** Keyboard use, visible focus, labels, error messages tied to fields, contrast, no meaning by color alone, zoom and reflow.

Record each decision as a line in `docs/DECISIONS.md`; the result goes into `docs/UX.md`. A later UI task that needs a color, size or component the tokens do not have asks for a new decision row first.

## External design skills

If the owner names a design or front-end skill for this role (for example a design-system or UI skill installed in their client), check that it is available, say so, load it and use it for steps 5 and 6 and for the wireframes. Whatever tokens, components or rules it supplies are reproduced exactly; where it conflicts with what the owner has decided, that is a question, not a silent override. Record the skill in `AGENTS.md` under the UI/UX Designer, and the chosen foundation and palette as decision rows. If it is not available, say so and continue with the method above, or stop if the owner prefers. Never describe a skill you have not loaded.

## Wireframes, only if needed

Offer wireframes when a screen's layout is hard to agree in words (many regions, a dense form, a dashboard) or when the owner asks. For a simple form or list a screen description in UX.md is enough; say so and let the owner decide. Ask once: for which screens, how detailed, and in which format, then record the answer. The format follows [diagrams.md](diagrams.md).

| Fidelity | Format | Good for | Cost |
|---|---|---|---|
| Outline | A list of regions, data and actions in UX.md | Simple screens | Nothing to render |
| Low | ASCII or text boxes in a code block | Layout and hierarchy, in any client | Coarse |
| Flow | Mermaid screen map or user flow | Navigation and branching | No layout detail |
| Medium | SVG wireframe file | Exact layout, diffable, renders in browsers | Needs a viewer |
| Interactive | Static HTML and CSS prototype with no external dependencies | Clickable flows, comparing directions, real states | Must be opened in a browser; a reference, not product code |
| High | Image or a design-tool export from the owner's tool | Visual polish | Not diffable, goes stale |

Conventions: grayscale, real labels and realistic sample content (no lorem ipsum), each screen named with the same ID as in UX.md, the primary action obvious, interactions and states annotated beside the sketch, one layout grid across screens.

```text
+-------------------------------------------------+
| Library                         [ Search...  ]  |
+-------------------------------------------------+
| [+ New item]                                    |
| Atomic Habits           Book      Finished      |
|   "Small changes compound" (3 takeaways)        |
| Why We Sleep            Book      In progress   |
+-------------------------------------------------+
Empty state: "Nothing saved yet. Add a book, article, video or course."
```

## Review loop

Show one screen or flow at a time. Ask what to change, with options: keep it, adjust one named thing, or try the other layout. Revise and show again. Stop on the owner's approval of that screen. Keep only the approved version in the repository; Git is the history. Record the decision lines, not the back and forth.

## Honest checks

If the client can render a prototype or an SVG, render it, look at the result and fix layout problems before showing it. If it cannot, say that the wireframe has not been viewed and tell the owner how to open the file. Do not claim a rendering you did not see.

## Placement and handoff

- Text, Mermaid and small SVG go inside `docs/UX.md`, next to the screen they explain.
- An HTML prototype goes in `docs/ux/prototype/` only when the owner asks for one, and `docs/DECISIONS.md` names that trigger. It is a reference for the Developer, never copied into the product as is.
- Hand the Architect and Developer: flows, the screen inventory with states, the chosen design foundation, the visual direction and the `tokens` block (colors verified by the contrast check, type scale, spacing, radius), accessibility rules and the location of any wireframes. UI tasks in the plan name the screens and states they must show, and their records say which states were actually exercised.
