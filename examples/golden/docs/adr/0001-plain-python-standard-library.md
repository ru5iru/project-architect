# ADR 0001: Use plain Python and the standard library

- Status: accepted (illustrative)
- Context: The tool reads one Markdown file and prints text. It must be easy to install and audit.
- Decision: Implement it in Python using only the standard library.
- Alternatives considered: A Markdown parsing library (more accurate for edge cases, but adds a dependency and a license review); a shell script (no portable testing story).
- Consequences: No dependency supply chain. Heading detection is line-based and will not understand every Markdown edge case; document that limit.
- Revisit when: Real changelogs need constructs a line-based parser cannot handle.
