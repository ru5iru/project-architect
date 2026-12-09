# Publish Project Architect to GitHub

This guide publishes the **skill itself**, not a generated application. No remote repository has been created by this package.

## 1. Prepare the local repository

Recommended: clone the supplied Git bundle to retain the initial commit:

```bash
git clone Project-Architect-GitHub.git.bundle project-architect
cd project-architect
git status
git log --oneline
python scripts/test_checker.py
python scripts/check_skill.py
```

The clone's `origin` initially points to the local bundle. You will replace it in step 3. If using the ZIP instead, extract it, enter `project-architect`, and initialize Git only if it is not already a repository:

```bash
git init -b main
git add .
git diff --cached --stat
git diff --cached --check
git commit -m "chore(repo): initialize project architect skill"
```

Configure your real Git author locally (`git config user.name` and `git config user.email`) if needed. Never copy credentials into the repository. Review all files and [licensing](LICENSING.md) before publication. Start private until you intentionally choose a public license and visibility.

## 2. Create an empty repository

On GitHub choose New repository, name it `project-architect`, choose Private, and leave README, license and .gitignore initialization unchecked. Those options would create a separate history. Suggested description: “Reusable agent skill for refining software ideas into verified, agent-ready starter repositories.” Suggested topics: `agent-skills`, `software-architecture`, `project-planning`, `codex`, `developer-tools`, `software-engineering`.

## 3. Connect and push

Replace `OWNER` with the real account/organization. Inspect `git remote -v` first. If an origin already exists (e.g. from cloning the bundle):

```bash
git remote set-url origin https://github.com/OWNER/project-architect.git
```

If no origin exists instead:

```bash
git remote add origin https://github.com/OWNER/project-architect.git
```

Then:

```bash
git branch -M main
git remote -v
git push -u origin main
```

For a new remote using GitHub CLI instead of steps 2–3, run `gh auth login`, inspect existing remotes, and if origin is just the local bundle remove it with `git remote remove origin`. Then `gh repo create project-architect --private --source=. --remote=origin --push`. Do not run both creation methods. If the target repository already has commits, inspect/fetch and integrate deliberately rather than force pushing.

## 4. Configure safeguards

In GitHub Settings, configure a main branch ruleset where supported: require pull requests and successful CI checks, block force pushes/deletions, and require review where a separate reviewer is available. For a solo owner, use deliberate self-review without claiming an independent approval. Set workflow token permissions to read-only unless a future workflow truly needs more. Check Actions after the first push; local PASS is not hosted CI PASS. Enable available dependency and secret scanning features and review alerts. These settings are not established by the supplied files; plan and repository visibility may affect availability.

## 5. Optional release

After CI, manual evaluation and license review, follow [maintenance](MAINTENANCE.md) for a reviewed version tag and release asset. Do not publish publicly or create a release unless you intend to distribute it. For installation, share the actual repository URL or release archive and the [installation guide](INSTALLATION.md).

Official references: [GitHub importing local code](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github), [managing remotes](https://docs.github.com/en/get-started/git-basics/managing-remote-repositories), [Python CI](https://docs.github.com/en/actions/tutorials/build-and-test-code/python).
