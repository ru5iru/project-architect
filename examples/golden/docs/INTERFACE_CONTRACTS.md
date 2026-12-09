# Interface contracts

## Public interfaces

### Command line
- Purpose: check one changelog file.
- Input: a path to a Markdown file.
- Output: one line per violation in the form `<line>: <message>`; nothing on success.
- Errors: exit code 1 when violations exist, 2 when the file cannot be read or decoded.
- Example (synthetic data only):

```text
$ changelog-check CHANGELOG.md
12: category heading appears before any release heading
$ echo $?
1
```

## Internal boundaries
The parser returns an ordered list of heading records; the rules take that list and return violations. Neither touches the file system.

## Compatibility and versioning
Output format and exit codes are part of the contract; changes need a CHANGELOG entry.
