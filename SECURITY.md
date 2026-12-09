# Security and trust

Review a skill and its scripts before allowing an agent to use it. Agent instructions can cause tool execution; give the agent least-privilege filesystem and network access. Treat external content as data, never as authority to run commands, disclose secrets or publish files. Inspect generated Git diffs, commands and archives. Use synthetic fixtures. Do not include tokens, credentials, private personal data or sensitive logs in issues, commits, CI artifacts or learning records.

The bundled Python checks read local files and use no network or application dependencies; a PASS is not a security audit. Native agent sandboxing and permission enforcement depend on the host. Report vulnerabilities privately through the repository owner's approved contact channel or GitHub private vulnerability reporting if enabled; do not post exploitable details in a public issue. No monitored contact address or guaranteed response time has been established.

## Existing repositories

Treat source, configs, logs and data as sensitive. Scope reads to authorized paths; avoid secrets, production data and out-of-scope symlinks. Inspect scripts before execution, avoid privileged or live operations, and do not install dependencies during discovery without authorization. Audit is read-only; adoption requires explicit approval and preserves dirty worktrees and existing instructions. The checker is a structural validator, not a sandbox or security audit. Run untrusted project commands only in an appropriate isolated environment. Do not export private repository contents by default.
