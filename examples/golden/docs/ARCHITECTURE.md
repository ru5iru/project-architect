# Architecture

Purpose: how the system is built and why, so a new reader can change it safely.
Update when: a component boundary, data shape, public interface or major trade-off changes.

## Summary
A single Python package with three small parts: a parser, a rule set and a reporter, joined by a command-line entry point. No service, no network, no stored data.

## Components and boundaries
| Component | Responsibility | Depends on | Does not do |
|---|---|---|---|
| Parser | Turn file text into heading records (kind, text, one-based line number) | standard library | Judge correctness |
| Rules | Decide which headings violate the convention | Parser output | Read files or print |
| Reporter and CLI | Read the file, run rules, print results, set the exit code | Parser, Rules | Modify files |

## Data and interfaces
File text goes to the parser, then to the rules, then to the reporter. Heading records live in memory for one run; nothing is stored or logged.

Command line: `changelog-check FILE`. It prints one line per violation as `<line>: <message>` and nothing on success. Exit code 0 means clean, 1 means violations, 2 means the file cannot be read or decoded; nothing is partially reported. Output format and exit codes are the public contract; changing them needs a changelog note.

```text
$ changelog-check CHANGELOG.md
12: category heading appears before any release heading
$ echo $?
1
```

## Trade-offs
| Choice | Chosen because | Simpler alternative | Revisit when |
|---|---|---|---|
| Line-based heading detection | Simple and testable | Full Markdown parser library | Real files need nested or fenced edge cases |

## Risks and unknowns
That the proposed heading convention matches how real changelogs are written; CLC-002 tests it on sample files before rules are written. The only input is a user-chosen path and its content is untrusted text: read line by line, decode explicitly, never evaluate content.
