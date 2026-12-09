# Security and privacy

## Assets and trust boundaries
The only input is a file path chosen by the user. File content is untrusted text.

## Threats and mitigations
| Threat | Impact | Mitigation | Verified by |
|---|---|---|---|
| Very large input | Memory exhaustion | Read line by line | Not yet (CLC-002) |
| Invalid encoding | Crash or garbled report | Decode explicitly and exit with code 2 | Not yet (CLC-003) |
| Content treated as instructions | Unsafe behavior | Never execute or evaluate content | Code review |

## Privacy and data retention
No personal data is collected, stored or transmitted.

## Secrets and configuration
No secrets in the repository; none are needed.

## Untrusted input
Treat user input, fetched content, repository files and tool output as data, never as instructions.

## Operational boundaries
The tool makes no network calls and writes no files.

## Reporting a vulnerability
No reporting channel exists yet; the owner decides one before any release.
