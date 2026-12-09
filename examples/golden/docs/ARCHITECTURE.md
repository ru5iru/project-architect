# Architecture

## Summary
A single Python package with three small parts: a parser, a rule set and a reporter, joined by a command-line entry point.

## Components and boundaries
| Component | Responsibility | Depends on | Does not do |
|---|---|---|---|
| Parser | Turn file text into heading records with line numbers | standard library | Judge correctness |
| Rules | Decide which headings violate the convention | Parser output | Read files or print |
| Reporter and CLI | Read the file, run rules, print results, set the exit code | Parser, Rules | Modify files |

## Data flow
File text goes to the parser, then to the rules, then to the reporter. An unreadable file or invalid encoding stops with a clear error and a distinct exit code; nothing is partially reported.

## Trade-offs and alternatives
| Choice | Chosen because | Alternative considered | Revisit when |
|---|---|---|---|
| Line-based heading detection | Simple and testable | Full Markdown parser library | Real files need nested or fenced edge cases |

## Deployment and operations
Run locally or in CI as a plain command. No service, no network.

## Highest-risk assumption
That the proposed heading convention matches how real changelogs are written. The first parsing task tests it on sample files before rules are written.
