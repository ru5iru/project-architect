# Project specification

Purpose: what must be true for the project to count as done, with observable acceptance.
Update when: scope or an acceptance criterion changes. Never renumber IDs.

## Problem and outcome
Release notes drift into inconsistent headings, which makes them hard to review. The tool flags structural problems early.

## Personas and scenarios
| Persona | Goal | Key scenario |
|---|---|---|
| Maintainer | Keep release notes consistent | Runs the tool before tagging a release |
| Reviewer | Spot structural mistakes in a pull request | Reads the tool's line-numbered report |

## Functional requirements
| ID | Requirement | Release | Measurable acceptance |
|---|---|---|---|
| FR-001 | Parse a Markdown changelog and identify release and category headings | MVP | A sample file yields every heading with its line number |
| FR-002 | Report each violation with a line number; exit non-zero when any exist | MVP | A violating fixture produces one report line per violation and a non-zero exit code |

## Nonfunctional requirements
| ID | Requirement | Release | Measurable acceptance |
|---|---|---|---|
| NFR-001 | Runs offline with no third-party dependencies | MVP | The project installs and runs with only a Python 3.9 interpreter |

## MVP boundary and non-goals
- MVP includes: parsing, rule checks, reporting, exit codes.
- Explicit non-goals: auto-fixing, other file formats, network access, plugin system.

## Constraints and assumptions
Assumption (unconfirmed): the heading convention follows the Keep a Changelog layout. CLC-002 confirms it against real sample files before rules are fixed.
