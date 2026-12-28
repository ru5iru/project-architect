# Diagram formats

Ask which format before drawing, once per project, and record the answer in `docs/DECISIONS.md`. Offer these with a recommendation based on what the owner already uses (a Markdown-rendering host suggests Mermaid; no rendering suggests a text format):

| Format | Strength | Cost |
|---|---|---|
| Mermaid in a Markdown code block | Renders on GitHub and most hosts, diffable text | Limited layout control |
| PlantUML | Rich UML, diffable text | Needs a renderer or server |
| ASCII or plain text | Works everywhere | Poor for anything large |
| Image file (SVG or PNG) | Exact look | Not diffable, goes stale silently |
| Whiteboard or HTML page artifact | Interactive, good for discussion | Lives outside the repository |
| Chat only | No file to maintain | Lost when the conversation ends |

Then ask where it lives: inside the document it explains (recommended), a `docs/diagrams/` folder, or chat only. A diagram is created when it explains more than a paragraph, and is updated by the task that makes it untrue, like any document.

Wireframes are diagrams for this purpose: ask the format once (see [ux-design.md](ux-design.md) for fidelity levels) and reuse it. Diagram types by role: the Business Analyst draws process flows, use cases and data relationships; the Architect draws components, sequences and deployment; the UX Designer draws user flows and screen maps.
