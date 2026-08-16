# Version Control Fundamentals: Git & Bitbucket

## What It Is and Why It Matters

Version control records changes to files over time so that teams can compare revisions, recover from mistakes, and collaborate without overwriting each other's work. It matters to data engineers, AI engineers, and data scientists for three reasons:

1. **Reproducibility.** A machine learning model or an analytics pipeline is only trustworthy if you can say exactly which code produced it. A commit ID identifies that code state; signed commits and protected hosting controls add authorship and policy assurances.
2. **Collaboration.** Modern data teams are multi-disciplinary. Without a shared history and a merge process, two people editing the same dbt model, Airflow DAG, or notebook will destroy each other's work.
3. **Recovery and auditability.** Production incidents, bad deploys, and regulatory audits all demand the ability to answer "what changed, when, and who changed it?" Git answers all three.

Git is a **distributed version control system (DVCS)**. Unlike older centralized systems (Subversion, Perforce), every clone of a Git repository contains the *entire* history. You can commit, branch, and inspect history fully offline; the network is only needed when you explicitly synchronize with a remote.

A critical distinction that trips up beginners: **Git is the version-control system; Bitbucket is the collaboration host.** Git tracks changes locally. Bitbucket Cloud hosts remote Git repositories and adds pull requests, code review, Jira integration, Pipelines, permissions, and audit controls. GitHub and GitLab provide comparable hosting layers. Git history can move between hosts, but platform metadata such as pull requests, branch rules, users, and pipeline configuration requires separate migration work. This repository targets Bitbucket Cloud, so the examples use Bitbucket URLs and terminology.

## Core Concepts

**Repository (repo).** A directory whose history Git tracks. It contains your working files plus a hidden `.git/` folder that stores the entire object database: every commit, tree, and blob ever recorded.

**Commit.** A snapshot of the project at a point in time, plus metadata: author, timestamp, message, and a pointer to its parent commit(s). Commits form a directed acyclic graph (DAG) — the "history."

**The three-tree model.** Git manages three "trees" (collections of files):

- **Working tree** — the actual files on disk you edit.
- **Staging area (index)** — a holding area where you assemble exactly what will go into the next commit. This lets you commit a logical change even when your working tree contains unrelated edits.
- **Repository** — the committed history in `.git/`.

The everyday mental loop is: edit in the working tree → `git add` to stage → `git commit` to record into the repository.

**HEAD.** A pointer to the commit you currently have checked out — normally the tip of your current branch. Almost every Git command that "defaults to where you are" defaults to HEAD.

**Branch.** A lightweight, movable reference to a commit. Branches let you isolate work (a feature, a fix, an experiment) from the main line of development, conventionally called `main` (older repositories may use `master`). Git may store references as individual files or in packed form, so their on-disk representation is an implementation detail.

**Merging vs. rebasing.** Both integrate changes from one branch into another:

- `git merge` creates a **merge commit** with two parents, preserving the true history of both branches. Safe, non-destructive, and the default for shared work.
- `git rebase` **replays** your commits on top of another branch, producing a linear history. It rewrites commit IDs, so do not rebase shared history without team agreement. It is most straightforward for cleaning up your own branch before review.

**Remotes.** Named references to copies of the repository on a server. By convention, the remote you cloned from is called `origin`. `git fetch` downloads new data without touching your working tree; `git pull` is fetch plus merge (or rebase); `git push` uploads your commits.

**Clone vs. fork.** A **clone** is a local copy of a repository. A **fork** is a server-side copy under your own account on the hosting platform, used when you lack write access to the original — the standard open-source contribution pattern (fork → clone your fork → push → pull request upstream).

**Pull request (PR) / merge request (MR).** A platform feature (not a Git feature) proposing that one branch be merged into another, with a review UI, discussion threads, status checks (CI), and approval gates. GitHub and Bitbucket call it a pull request; GitLab calls it a merge request. They are the same idea.

**.gitignore.** A file listing path patterns Git should refuse to track — build artifacts, virtual environments, secrets, data files. Ignored files stay out of history entirely.

**Commit anatomy (object ID).** Most repositories identify a commit with a 40-hex-character SHA-1 object ID; repositories initialized with Git's SHA-256 object format use 64 hexadecimal characters. The ID covers the commit metadata, root tree, and parent IDs, so changing any of that produces a different ID. Git accepts an unambiguous abbreviation, whose required length depends on the repository. An object ID detects changed content; it does not by itself prove who authored the commit.

**Detached HEAD.** Normally HEAD points to a branch, which points to a commit. If you `git checkout <sha>` directly, HEAD points to the commit itself — a "detached HEAD" state. It is safe for inspecting old code, but commits made here belong to no branch and can be garbage-collected. To keep work done in this state, create a branch immediately: `git switch -c rescue-branch`.

## Hands-On Essentials

### Setup: config, init, clone

```bash
# One-time identity setup (appears in every commit you author)
git config --global user.name "Ada Lovelace"
git config --global user.email "ada@example.com"
git config --global init.defaultBranch main
git config --global pull.rebase false   # explicit default for git pull

# Start a brand-new repository in the current directory
git init -b main

# Or copy an existing Bitbucket repository over SSH
git clone git@bitbucket.org:acme/data-pipeline.git
```

| Command | Purpose |
|---|---|
| `git config --global <key> <value>` | Set user-level Git configuration |
| `git init -b main` | Create a new repo with `main` as its initial branch |
| `git clone <url> [dir]` | Download a full copy of a remote repo |

### Connecting to Bitbucket Cloud

For interactive Git use, prefer an SSH key: add the public key to your Bitbucket account, verify it with `ssh -T git@bitbucket.org`, and use an SSH remote such as `git@bitbucket.org:<workspace>/<repository>.git`.

HTTPS is also supported. Bitbucket Cloud **API tokens with scopes** replaced app passwords; app passwords were removed in July 2026. For clone-and-push access, create a narrowly scoped API token with repository read and write permissions, then let Git's credential helper prompt for and store it securely:

```bash
git clone https://<bitbucket-username>@bitbucket.org/<workspace>/<repository>.git
# Enter the API token when Git prompts for a password.
```

Never embed the token in a committed script or permanent remote URL. Automation should use an appropriate repository/workspace access token, SSH access key, or OIDC-backed integration according to its scope.

### Everyday flow: status, add, commit, log, diff

```bash
git status                      # what's changed, what's staged, what branch you're on
git add src/transform.py        # stage one file
git add -p                      # stage interactively, hunk by hunk (great for clean commits)
git commit -m "feat: add null checks to customer transform"
git diff                        # unstaged changes (working tree vs index)
git diff --staged               # staged changes (index vs HEAD)
git log --oneline --graph --decorate --all   # compact visual history
```

| Command | Purpose |
|---|---|
| `git status` | Show working tree and staging state |
| `git add <path>` | Stage changes for the next commit |
| `git commit -m "<msg>"` | Record staged changes with a message |
| `git diff [--staged]` | Show line-level changes |
| `git log --oneline --graph` | Browse history compactly |

### Branching and merging

```bash
git branch feature/customer-360     # create a branch (does not switch)
git switch feature/customer-360     # move to it (modern syntax)
git switch -c fix/null-handling     # create AND switch in one step
# ...work, commit...
git switch main
git merge feature/customer-360      # integrate the branch into main
git branch -d feature/customer-360  # delete the merged branch
```

`git checkout` is the older, overloaded equivalent of `switch` (for branches) and `restore` (for files). New code should prefer the split commands — they are harder to misuse.

### Undoing things: restore, reset, revert

| Goal | Command | History rewritten? | Safe on shared branches? |
|---|---|---|---|
| Discard uncommitted changes in a file | `git restore <file>` | No | Yes |
| Unstage a file, keep edits | `git restore --staged <file>` | No | Yes |
| Undo last commit, keep changes staged | `git reset --soft HEAD~1` | Yes | No |
| Undo last commit, keep changes unstaged | `git reset --mixed HEAD~1` (default) | Yes | No |
| Undo last commit, **destroy** changes | `git reset --hard HEAD~1` | Yes | No (and destroys work) |
| Undo a pushed commit with a new inverse commit | `git revert <sha>` | No (adds a commit) | **Yes** |

Rule of thumb: **`reset` rewrites, `revert` reverses.** If the commit has been pushed and others may have pulled it, always `revert`. Reserve `reset --hard` for local disasters you are sure about — it permanently discards uncommitted work.

### Remotes: fetch, pull, push

```bash
git remote -v                              # list remotes and URLs
git fetch origin                           # download updates, change nothing locally
git pull                                   # fetch + merge into current branch
git push                                   # upload commits for the tracked branch
git push -u origin feature/customer-360    # first push: set upstream tracking
```

`fetch` is read-only inspection; `pull` modifies your branch. When in doubt on a shared repository, `git fetch` then `git log HEAD..origin/main --oneline` to see what is incoming before merging.

### Resolving merge conflicts step-by-step

A conflict occurs when both sides of a merge changed the same lines. Git stops the merge and marks the file. The `MARKER:` prefixes below keep this guide from containing real conflict-marker lines; they are not part of Git's output:

```text
def aggregate(df):
MARKER: <<<<<<< HEAD
    return df.groupby("region").sum()
MARKER: =======
    return df.groupby("region").agg({"revenue": "sum", "orders": "count"})
MARKER: >>>>>>> feature/better-aggregation
```

Resolution procedure:

```bash
git status                       # 1. see which files are "both modified"
# 2. open each file, choose/edit the correct code, DELETE the <<<, ===, >>> markers
git add src/aggregate.py         # 3. mark the conflict resolved
git commit                       # 4. complete the merge commit (message pre-filled)
# Escape hatches:
git merge --abort                # bail out entirely, back to pre-merge state
```

Never commit a file that still contains conflict markers — add a CI check or pre-commit hook to catch `<<<<<<<` strings.

### Stashing

```bash
git stash push -m "wip: half-finished dbt model"   # shelve uncommitted work
git switch main                                     # handle the urgent thing
git switch -
git stash pop                                       # reapply and drop the stash
git stash list                                      # see all stashes
```

### Tagging and releases

```bash
git tag -a v1.4.0 -m "Release 1.4.0: customer-360 pipeline"   # annotated tag
git push origin v1.4.0                                        # publish the tag
```

Tags mark release points. Annotated tags store tagger and message metadata and are the normal choice for releases; Bitbucket displays pushed tags and can associate build and deployment information with the tagged commit.

### .gitignore patterns for Python/data projects

```gitignore
# --- Python ---
__pycache__/
*.pyc
.venv/
*.egg-info/

# --- Secrets & environment ---
.env
*.pem
secrets.yaml

# --- Data (version code, not data) ---
data/
*.csv
*.parquet

# --- Jupyter ---
.ipynb_checkpoints/

# --- Tooling ---
.idea/
.vscode/*
!.vscode/settings.json
!.vscode/extensions.json
.DS_Store
```

Add `.gitignore` at repository creation, not after a 2 GB CSV has already been committed — ignoring a file does not untrack it (`git rm --cached <file>` does).

### Interactive rebase: squashing before you share

```bash
git rebase -i HEAD~4    # rewrite the last 4 commits
```

In the editor, change `pick` to `squash` (or `s`) on the commits you want to fold into the one above, then write a single clean message. This turns "wip", "typo", "actually fix it" into one reviewable commit. Rebasing an unpublished branch is safest; if you rewrite a published feature branch, coordinate with its users and update it with `git push --force-with-lease`, never plain `--force`.

### Conventional Commits message style

A widely adopted format: `<type>(<scope>): <imperative summary>`

```text
feat(dbt): add customer_lifetime_value model
fix(airflow): retry Slack alert task on timeout
refactor(etl): extract date parsing into utils
docs: document dbt setup in README
chore(deps): bump pandas to 2.2
```

Types (`feat`, `fix`, `docs`, `refactor`, `test`, `chore`) make history greppable and enable automated changelogs and semantic-version bumps.

### The pull-request workflow, end-to-end

```bash
git switch -c feat/sessionization        # 1. branch from an up-to-date main
# ...edit, add, commit with good messages...
git push -u origin feat/sessionization   # 2. publish the branch
# 3. open a Bitbucket PR: title, description, reviewers, and linked Jira work item
# 4. address review comments with new commits (or rewrite only your coordinated branch)
git switch main && git pull              # 5. after approval & merge, sync main
git branch -d feat/sessionization        # 6. delete the local branch
# If Bitbucket did not delete it on merge: git push origin --delete feat/sessionization
```

### Bitbucket Repository Controls

For a shared repository, configure the host as carefully as the local Git workflow:

- Protect `main` with **branch permissions** so contributors merge through pull requests instead of pushing directly.
- Add reviewers and use merge checks appropriate to the workspace plan. Some required merge checks are Bitbucket Premium features, so confirm which controls your plan can enforce.
- Run documentation or code validation from `bitbucket-pipelines.yml` and surface the build status on the pull request.
- Link branches, commits, and pull requests to Jira work items using the team's key convention, such as `DATA-123`.
- Grant people and automation the narrowest repository, project, or workspace permission they need. Keep human credentials out of CI variables when a scoped automation identity is available.

The core Git commands transfer to other hosts, but review rules, authentication, CI syntax, permissions, and repository metadata are platform-specific.

## Role-Specific Applications

### For Data Engineers

Pipeline code *is* production software, and it should be treated with the same review discipline. Every change to a dbt model, Airflow DAG, or Spark job should arrive via pull request: a reviewer checks SQL logic, idempotency, and backfill behavior, while CI runs `dbt build` or DAG-parsing tests against a scratch schema before merge. Keep dbt projects and DAG repositories small and focused, and protect `main` with required reviews and passing checks.

Version your schemas deliberately. When a table contract changes, tag the repo with [semantic versioning](https://semver.org) — `MAJOR` for breaking changes (removed columns, changed semantics), `MINOR` for backward-compatible additions, `PATCH` for fixes — and let downstream consumers pin against tags. A tagged commit plus a migration script answers the two questions every incident review asks: *what did the data contract look like then, and how do we roll forward or back?*

### For AI Engineers

Git versions *code*; it does not version *models* or *datasets*. A 3 GB checkpoint or a 50 GB training set does not belong in a Git object database — commits would balloon, clones would take hours, and the platform will reject pushes over its file-size limit. The standard solution stack is:

- **DVC (Data Version Control)** — stores large files/artifacts outside Git, committing only small `.dvc` pointer files so `git checkout <sha>` + `dvc checkout` restores the exact code-data-model triple of any experiment.
- **Model registries** (MLflow, Weights & Biases, platform-native registries) — version trained artifacts with metrics and lineage metadata.
- **Git LFS** — acceptable for moderately sized binary assets when full DVC is overkill.

Use **experiment branching** as a first-class habit: one branch per hypothesis, commits tagged with the config/hash of each training run, so "the good run from Tuesday" is a commit hash, not a memory. Reproducibility demands the triple — code commit, data version, environment lockfile — and Git supplies the first third for free.

### For Data Scientists

Jupyter notebooks are the pain point: `.ipynb` files are JSON containing code, output blobs, and execution counts, so diffs are unreadable and two people running the same notebook produce spurious conflicts. Two tools fix most of it:

- **nbstripout** — strips outputs and execution counts on commit, keeping history clean and diff-able (`nbstripout --install` once per repo).
- **Jupytext** — pairs each notebook with a plain `.py` or `.md` file; you version the text file and regenerate the notebook, getting real diffs and real code review.

Commit analyses like an engineer: small commits, conventional-commit messages, one branch per analysis, and PRs for anything feeding a shared dashboard or decision. When collaborating with engineers, meet them in the repo — exploratory work can live in `notebooks/`, but anything destined for production should be refactored into reviewed modules, with the notebook kept as documentation of the exploration.

## Common Pitfalls and Best Practices

1. **Committing secrets.** API keys, database passwords, and `.env` files end up in history constantly — and deleting them in a later commit does *not* remove them from history. Prevent with `.gitignore` and scanners (gitleaks, platform secret scanning); remediate by rotating the credential immediately and purging history with `git filter-repo` or BFG. Treat any committed secret as compromised.
2. **Giant data files in Git.** Committing CSVs, Parquet files, or model checkpoints bloats the repo permanently — every clone downloads every historical blob. Use `.gitignore` for data, **Git LFS** for large binaries you must track, and DVC for dataset/model versioning.
3. **Force-pushing to shared branches.** `git push --force` rewrites remote history and can silently destroy teammates' commits. Never force-push `main`; on your own feature branches, prefer `--force-with-lease`, which refuses to overwrite if someone else pushed in the meantime.
4. **Vague commit messages.** "fix", "updates", "asdf" destroy the value of `git log` and `git blame` — the tools you will desperately need during an incident at 2 a.m. Write imperative, specific messages ("fix(airflow): retry Slack alert on timeout"), ideally in Conventional Commits format.
5. **Merge-commit spaghetti.** Indiscriminate `git pull` and long-lived branches produce tangled, unreadable history. Keep branches short-lived, rebase your own work before opening a PR, and agree as a team on a merge strategy (merge commits, squash merges, or rebase merges) — then enforce it in platform settings.

## Go Deeper

- [Pro Git (free book)](https://git-scm.com/book/en/v2) — the definitive, free, full-length Git reference from the source.
- [Official Git documentation](https://git-scm.com/doc) — reference pages and videos for every command.
- [Bitbucket Cloud documentation](https://support.atlassian.com/bitbucket-cloud/) — repositories, pull requests, permissions, Pipelines, and administration.
- [Bitbucket API tokens](https://support.atlassian.com/bitbucket-cloud/docs/api-tokens/) — current scoped user-token model and limitations.
- [Bitbucket branch permissions](https://support.atlassian.com/bitbucket-cloud/docs/use-branch-permissions/) — protect branches and control direct writes and merges.
- [Atlassian Git Tutorials](https://www.atlassian.com/git/tutorials) — visual walkthroughs for branching, merging, rebasing, and collaboration.
- [Learn Git Branching](https://learngitbranching.js.org) — interactive browser sandbox that builds real intuition for branching, rebasing, and remotes.
- [DVC Documentation](https://dvc.org/doc) — version data and models alongside Git for reproducible ML.
- [Git LFS](https://git-lfs.com) — official site for Git's Large File Storage extension.
- [Oh Shit, Git!?!](https://ohshitgit.com) — plain-language recipes for escaping common Git disasters.

## Practice Checklist

- [ ] Set `user.name` and `user.email` globally, and verify with `git config --list`.
- [ ] Initialize a new repo with `git init -b main`, make three commits, and inspect them with `git log --oneline --graph`.
- [ ] Clone an existing repository and identify its remotes with `git remote -v`.
- [ ] Create a feature branch with `git switch -c`, commit on it, and merge it back into `main`.
- [ ] Deliberately create a merge conflict, resolve the `<<<<<<<` markers, and complete the merge commit.
- [ ] Undo a local commit three ways — `reset --soft`, `reset --mixed`, `revert` — and explain the difference in each outcome.
- [ ] Stage a typo, stash it, switch branches, and recover it with `git stash pop`.
- [ ] Write a `.gitignore` for a Python data project covering `data/`, `*.pyc`, `.env`, and `.ipynb_checkpoints/`.
- [ ] Squash four messy commits into one using `git rebase -i HEAD~4`.
- [ ] Connect a repository to Bitbucket Cloud with SSH or an API-token-backed HTTPS credential helper; do not store a token in the remote URL.
- [ ] Complete the full Bitbucket PR loop: branch → push `-u` → open pull request → address a review comment → pass Pipelines → merge → delete the branch locally and remotely.

<!-- chapter-nav:start -->
---

[← Previous: Linux, Shell & Bash](03-linux-shell.md) · [Contents](../README.md) · [Next: Python →](05-python.md)
<!-- chapter-nav:end -->
