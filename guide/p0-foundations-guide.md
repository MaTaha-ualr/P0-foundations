<!-- Source: chapters/. Rebuild with python tools/build_guide.py. -->

# P0 Foundations: The One-Stop Engineering Guide

This guide covers the shared foundation for data engineers, AI engineers, and data scientists before role-specific specialization. It is organized as nine self-contained chapters and maintained as Markdown so it is readable, reviewable, and searchable directly in Bitbucket.

## How to Use This Guide

Read the chapters in order if you are building the foundation from scratch, or jump to the topic needed for your current work. Each technical chapter follows the same structure:

1. **What It Is and Why It Matters** explains the purpose and practical value.
2. **Core Concepts** establishes the mental model and vocabulary.
3. **Hands-On Essentials** provides commands and code to practice.
4. **Role-Specific Applications** connects the topic to data, AI, and analytics work.
5. **Common Pitfalls and Best Practices** highlights failure modes and safer patterns.
6. **Go Deeper** links to primary or canonical documentation.
7. **Practice Checklist** defines concrete tasks for self-assessment.

Examples intentionally span more than one operating system, cloud, and database dialect. Read the label around each example before adapting it, and use temporary credentials and non-production data while practicing.

## Chapters

1. [Agile Basics & Jira](../chapters/01-agile-jira.md)
2. [IDEs and Code Editors](../chapters/02-ides-editors.md)
3. [Linux, Shell & Bash](../chapters/03-linux-shell.md)
4. [Version Control Fundamentals: Git & Bitbucket](../chapters/04-git-bitbucket.md)
5. [Python: Typing, Async & Pydantic](../chapters/05-python.md)
6. [Data Tooling: pandas, boto3 & the AWS CLI](../chapters/06-pandas-aws.md)
7. [REST APIs, JSON & Secrets Management](../chapters/07-rest-apis.md)
8. [SQL](../chapters/08-sql.md)
9. [Engineering Best Practices](../chapters/09-engineering-practices.md)

## Suggested Learning Routes

- **Data engineer:** 1 → 3 → 4 → 5 → 6 → 7 → 8 → 9, using chapter 2 as setup.
- **AI engineer:** 1 → 2 → 4 → 5 → 7 → 6 → 8 → 9, adding chapter 3 before remote or GPU work.
- **Data scientist:** 1 → 2 → 4 → 5 → 8 → 6 → 7 → 9, adding chapter 3 for production handoff.

These are starting routes, not rigid prerequisites. The practice checklists are the better measure of readiness.

---

# Agile Basics & Jira

## What It Is and Why It Matters

Agile is a family of iterative approaches to software and data work defined by the **Agile Manifesto** (2001), written by seventeen practitioners frustrated with heavyweight, plan-everything-upfront ("waterfall") delivery. Instead of specifying all requirements at the start and building for months before anyone sees results, Agile teams deliver small increments of working output frequently, gather feedback, and adjust priorities continuously.

**Jira** is Atlassian's work-tracking platform and a common way to implement Agile workflows. In current Jira Cloud terminology, related work lives in a **space** and each feature, bug, or investigation is a **work item** that moves through a defined **workflow** on a visual **board**. Older installations, APIs, and teams may still say *project*, *issue*, or *ticket*; this guide uses *work item* for the Jira object and *ticket* as informal shorthand.

Why this matters for you specifically: technical skill gets you hired, but process fluency determines whether you are effective inside a team. Engineers and scientists who ignore process skills predictably struggle:

- **They cannot answer "when will it be done?"** Estimation and velocity tracking exist so teams can forecast; "it'll be ready when it's ready" forces everyone to plan around a black box.
- **Their work is invisible.** If it is not a ticket, it does not exist for planning — untracked work leaves you overloaded (nobody sees your load) and under-credited (nobody sees your output).
- **They thrash on priorities.** Ceremonies are where priority decisions get made; skip them and you lose the forum for pushing back on impossible requests or surfacing blockers.
- **Handoffs break.** Data engineering feeds AI engineering feeds analytics; a pipeline ticket without acceptance criteria means the downstream team discovers the schema change in production.

Learning Agile and Jira is not about loving process; it is about making your work legible, plannable, and defensible.

## Core Concepts

### The Agile Manifesto

The manifesto states four value pairs — the items on the left are valued *more*, not exclusively:

| We value | over |
|---|---|
| Individuals and interactions | processes and tools |
| Working software | comprehensive documentation |
| Customer collaboration | contract negotiation |
| Responding to change | following a plan |

Twelve principles follow. Condensed: deliver working output **early and continuously**, in **weeks, not months**; **welcome changing requirements**, even late; business people and builders **work together daily**; build around **motivated individuals** and trust them; **face-to-face conversation** is the most efficient communication; **working output is the primary measure of progress**; maintain a **sustainable pace**; attend continuously to **technical excellence**; **simplicity** — maximizing work not done — is essential; the best architectures emerge from **self-organizing teams**; and teams regularly **reflect and tune** their behavior.

### Scrum

**Scrum** is the most common Agile framework, structuring work into fixed-length iterations called **sprints** (typically two weeks).

**Accountabilities:**

- **Product Owner (PO):** is accountable for maximizing product value and managing the Product Backlog.
- **Scrum Master:** establishes Scrum, improves the team's effectiveness, and helps remove impediments.
- **Developers:** the people who create the usable increment. They decide how to turn selected work into that increment.

Together, these accountabilities make up one **Scrum Team**; Scrum does not define a separate project-manager role inside that team.

**Events and ongoing activity:**

- **The Sprint:** the fixed-length container (one month or less) in which the other Scrum events occur and a usable increment is created.
- **Sprint Planning:** the team defines why the Sprint is valuable, selects what it forecasts it can complete, and plans how to do the work. Output: a Sprint Goal and Sprint Backlog.
- **Daily Scrum:** a 15-minute event for Developers to inspect progress toward the Sprint Goal and adapt the plan. The familiar three questions are optional, not a rule.
- **Sprint Review:** inspect the outcome with stakeholders and adapt the Product Backlog based on feedback and changed conditions.
- **Sprint Retrospective:** inspect how the Sprint went and select practical improvements.
- **Backlog Refinement:** an ongoing activity in which upcoming work is clarified, split, and sized. Teams often schedule a session for it, but the Scrum Guide does not define it as a formal event.

### Kanban

**Kanban** is a flow-based alternative with no sprints. Work items move across a board (To Do → In Progress → Review → Done) as capacity allows, and each column has a **WIP limit** (work-in-progress limit) — a cap on how many items may sit in that state. When a column is full, the team must finish or unblock existing work before pulling more. Kanban suits interrupt-driven work (on-call, data incidents, ad-hoc requests) where commitments cannot wait for a sprint boundary.

### Scrum vs Kanban

| Dimension | Scrum | Kanban |
|---|---|---|
| Cadence | Fixed sprints (1–4 weeks) | Continuous flow |
| Work selection | Forecast around a Sprint Goal; adapt the Sprint Backlog as needed | Pull as capacity frees up |
| Roles | PO, Scrum Master, team | No prescribed roles |
| Change mid-iteration | Discouraged | Allowed anytime by priority |
| Key constraint | Sprint timebox | WIP limits |
| Key metric | Velocity (points per sprint) | Cycle time, throughput |
| Best for | Project work with plannable scope | Ops, support, interrupt-driven work |

Many data teams run a hybrid: Scrum for project work, Kanban for incident and maintenance streams.

### Estimation and Velocity

- **Story points** are a relative unit of effort/complexity, not hours; teams commonly use a modified Fibonacci scale (1, 2, 3, 5, 8, 13). A 5-point ticket is roughly twice a 2–3 point ticket for *this team* — points are never comparable across teams.
- **Velocity** is the average points a team completes per sprint, measured over recent sprints. It is a forecasting tool for the team itself, never a performance metric.
- **Epic → Story → Task/Bug:** an **epic** spans multiple sprints ("Migrate warehouse to dbt"); a **story** is a user- or system-facing piece of value deliverable within one sprint ("As an analyst, I want a clean `orders` table so I can stop joining raw staging tables"); **tasks** are technical sub-steps; a **bug** is a defect in existing behavior.
- **Definition of Done (DoD):** the shared checklist an item must satisfy before it counts as complete — e.g., code reviewed, tests passing, deployed, documentation updated, data quality checks green.
- **Acceptance criteria:** the ticket-specific conditions that define success, ideally written as testable statements: "Given a date range, the pipeline backfills all partitions without duplicates."

## Hands-On Essentials

### Spaces, Work Types, and Workflows

A Jira **space** is a container for related work, usually mapped to a team, product, or service. Standard **work types** include Epic, Story, Task, Bug, and Subtask; many teams add Spike or Incident. Each work item moves through a **workflow** — a state machine of statuses and allowed transitions. The default is `To Do → In Progress → Done`, but data teams often extend it:

```text
To Do → In Progress → Code Review → QA / Data Validation → Done
              ↘ Blocked (from any state) ↙
```

Transitions can carry rules: required fields, automatic assignment, notifications. Know your team's workflow — a ticket sitting in "Code Review" that nobody owns is a classic silent blocker.

### Boards

- **Scrum board:** shows the active sprint; work is pulled in at planning and the board empties by sprint end.
- **Kanban board:** shows the continuous backlog with per-column WIP limits; work flows as capacity allows.

### Writing Good Tickets

A good ticket lets a teammate pick it up without talking to you. Bad ticket:

> **Title:** Fix the pipeline
> **Description:** It's broken, please look ASAP.

Good ticket:

> **Title:** `daily_orders` DAG failing on duplicate key since 2024-05-12
> **Type:** Bug | **Priority:** High | **Component:** orders-pipeline | **Fix version:** 2024.21
> **Description:** Since the 05-12 run, `daily_orders` fails in task `load_to_warehouse` with `UniqueViolation` on `order_id`. Suspected cause: upstream now emits late-arriving duplicates (linked incident INC-4821). Reproduces on any partition after 05-11.
> **Acceptance criteria:**
>
> - Dedup logic added before warehouse load; DAG runs green for 05-12 through today.
> - Data quality check `no_duplicate_order_ids` added to the pipeline.
> - Backfill completes with zero row-count drift vs. source.

The good version states *what, since when, suspected cause, and verifiable done conditions*.

### Labels, Components, Fix Versions, and Links

- **Components:** structured, project-defined areas (`ingestion`, `feature-store`, `model-serving`).
- **Labels:** freeform tags (`tech-debt`, `flaky`) — use sparingly and consistently.
- **Fix versions:** the release the work ships in; essential for release notes and rollbacks.
- **Issue links:** connect related tickets — `blocks / is blocked by`, `relates to`, `duplicates`, and parent-child via epics. Linking a bug to the incident that caused it is what makes a project navigable six months later.

### Filters and JQL

**JQL (Jira Query Language)** searches work items the way SQL queries a database. Save frequent queries as **filters**, and pin filters to **dashboards** — shared pages of charts and lists built from filters. For compatibility, JQL still uses established field and function names such as `project` and `issue`. Essential examples:

```jql
-- Everything assigned to me that isn't finished
assignee = currentUser() AND statusCategory != Done ORDER BY priority DESC
```

```jql
-- Open bugs in my team's project, high priority or above
project = DATA AND type = Bug AND statusCategory != Done
  AND priority >= High ORDER BY created DESC
```

```jql
-- Work in the current sprint (Scrum boards)
project = ML AND sprint in openSprints() ORDER BY status ASC
```

```jql
-- Stale tickets: in progress but untouched for a week
project = DATA AND status = "In Progress" AND updated <= -7d
```

```jql
-- Unestimated work headed into planning
project = DS AND sprint is EMPTY AND "Story Points" is EMPTY
  AND statusCategory != Done
```

```jql
-- Tech debt created this quarter
project = DATA AND labels = tech-debt AND created >= startOfQuarter()
```

```jql
-- Everything blocking my ticket
issue in linkedIssues("DATA-1234", "is blocked by") AND statusCategory != Done
```

### Sprint Workflow Walkthrough

A typical two-week sprint:

1. **Refinement (prior week):** PO presents candidates; you flag that the "add CDC to orders" story depends on a vendor decision, so it stays out.
2. **Planning (day 1):** the team pulls stories until the point total matches velocity (say 30 points). You break your 5-point story into sub-tasks: schema design, DAG changes, backfill, data-quality checks.
3. **During the sprint:** move your ticket to In Progress; when blocked, add a comment and the `blocked` flag the day it happens — don't suffer silently; standup daily in 60 seconds.
4. **Review (day 10):** demo the working backfill with row-count evidence.
5. **Retro:** the team notes two tickets were blocked on warehouse permissions; action item — pre-provision access during planning. Unfinished tickets return to the backlog; they do not quietly roll over without a conversation.

## Role-Specific Applications

### For Data Engineers

Pipeline work maps naturally to tickets: one epic per initiative ("Real-time inventory feed"), stories per deliverable capability ("ingest CDC events into Bronze layer"), tasks for implementation steps. **Incident tickets** deserve their own discipline: create the ticket during the incident, link it to the alerting source, and capture follow-up actions or a postmortem before Done. **Tech debt** must be visible to be funded: tag debt items (`tech-debt` label + component), estimate them honestly, and agree on an explicit capacity policy so the board reflects reality.

### For AI Engineers

Distinguish **experiment tracking** from **ticket tracking**. Tools like MLflow or Weights & Biases record experiment parameters, metrics, and artifacts; Jira records *decisions and deliverables* — "evaluate gradient boosting vs. transformer baseline," "promote churn model v3 to staging." The ticket holds the acceptance criteria and a link to the experiment runs; it does not duplicate them. For **model deployment** and MLOps work, break down along the lifecycle: data validation → training pipeline → evaluation gate → packaging → staging → canary → production → monitoring. Each stage is a story with its own DoD (e.g., evaluation gate Done means the model beats the baseline on the frozen test set and the comparison report is attached).

### For Data Scientists

Exploratory analysis resists estimation, so frame it as a **spike**: a time-boxed investigation ticket whose deliverable is knowledge, not code — "Spike (3 days): determine whether session-level features justify a personalization model." A spike is Done when its question is answered and findings are written up. When asked to estimate, give ranges with explicit uncertainty drivers ("2–5 days depending on whether the clickstream join is clean") and attach assumptions to the ticket so later surprises read as new information, not missed commitments. For **ambiguous stakeholder requests** ("can you look into churn?"), convert them at refinement into answerable questions with acceptance criteria: which churn definition, which cohort, what decision the answer feeds. If the stakeholder can't name the decision the analysis informs, that is itself a finding to raise at planning.

## Common Pitfalls and Best Practices

| Pitfall | Why it hurts | Better practice |
|---|---|---|
| **Story-point abuse** — comparing velocity across teams or using points as KPIs | Inflates estimates, destroys trust in forecasting | Velocity is team-internal only; compare sprint-to-sprint, never team-to-team |
| **Tickets as micromanagement** — a ticket per hour, status interrogated daily | Kills the autonomy the manifesto starts with | Ticket = unit of value; standup surfaces blockers, not surveillance |
| **Vague tickets** ("improve performance") | Unestimable, unverifiable, endless scope creep | Acceptance criteria + DoD on every story; refuse unrefined work in planning |
| **Skipping retrospectives** | The same process failures repeat every sprint | One hour per sprint, one or two owned action items, reviewed next time |
| **Carrying silent blockers** | Sprint goal dies quietly; help never arrives | Flag blocked status the day it happens; escalate at standup |
| **Gold-plating mid-sprint** — expanding scope "while I'm in there" | Velocity becomes meaningless; reviews slip | New scope gets a new ticket; PO decides its priority |
| **Treating the backlog as a dumping ground** | Refinement becomes archaeology; real priorities drown | PO curates ruthlessly; close stale tickets; the backlog is a queue, not an archive |

## Go Deeper

- [Agile Manifesto](https://agilemanifesto.org) — the original four values and twelve principles.
- [The Scrum Guide](https://scrumguides.org) — the canonical 13-page definition of Scrum, maintained by its creators.
- [Atlassian Agile Coach](https://www.atlassian.com/agile) — practical, tool-agnostic guides to Scrum, Kanban, estimation, and ceremonies.
- [Atlassian Jira documentation](https://support.atlassian.com/jira-software-cloud/) — official docs for spaces, work items, boards, workflows, and permissions.
- [Atlassian JQL reference](https://support.atlassian.com/jira-software-cloud/docs/use-advanced-search-with-jira-query-language-jql/) — full JQL syntax, operators, and functions.
- *Scrum: The Art of Doing Twice the Work in Half the Time* by Jeff Sutherland (book) — readable rationale for Scrum from its co-creator.
- *Kanban: Successful Evolutionary Change for Your Technology Business* by David J. Anderson (book) — the foundational Kanban text for knowledge work.

## Practice Checklist

- [ ] Explain the four Agile values and at least six of the twelve principles without looking them up.
- [ ] Describe Scrum's three accountabilities and five events, including their purposes and timeboxes.
- [ ] Explain when a team should choose Kanban over Scrum, and what a WIP limit enforces.
- [ ] Write a well-formed ticket with title, context, repro or rationale, and testable acceptance criteria.
- [ ] Estimate a set of stories relatively using story points and justify the estimates against reference work.
- [ ] Write and save JQL filters for: your open work, your team's open bugs, current-sprint items, and stale in-progress tickets.
- [ ] Build or extend a Jira workflow in a practice space with a custom state (e.g., Data Validation) and explain why it exists.
- [ ] Walk a ticket through a full sprint: refinement → planning → In Progress → review → Done, updating status and links throughout.
- [ ] Frame an open-ended analysis request as a time-boxed spike with a defined deliverable.
- [ ] Link related issues (blocks/relates to/parent epic) so a stranger can reconstruct the dependency graph from the board alone.

---

# IDEs and Code Editors

## What It Is and Why It Matters

An **Integrated Development Environment (IDE)** is an application that combines the core tools of software work — a source-code editor, a debugger, build/execution integration, and intelligent code assistance — into a single, coherent interface. A **code editor** (such as VS Code in its base form, Sublime Text, or Vim) is a lighter-weight tool focused on editing text, which can be extended toward IDE-like capability through plugins. A **notebook** (Jupyter, for example) is a third paradigm: an interactive document that interleaves executable code cells with their outputs and narrative text, optimized for exploration rather than for building maintainable software.

The distinctions matter less than the practical question: *how fluently do you operate your tools?* Data and AI work is dominated by iterative loops — write code, run it, inspect output, fix, repeat. Every bug caught by a linter before runtime and every session debugged with breakpoints instead of scattered `print()` calls shortens that loop. Because Data Engineers, AI Engineers, and Data Scientists all write Python — often against remote machines, containers, and GPU clusters — editor fluency is a high-leverage part of the daily toolchain. This chapter centers on VS Code, with PyCharm and JupyterLab as strong alternatives.

## Core Concepts

Modern IDEs share a common anatomy. Understanding each component lets you configure any tool, not just memorize one.

- **Editor.** The text-editing surface. Beyond typing, a good editor provides multi-cursor editing, symbol navigation ("go to definition", "find references"), and refactoring (rename, extract function). These are semantic operations — the tool understands your code's structure, not just its characters.
- **Debugger.** Executes your program under controlled conditions so you can pause at **breakpoints**, step through lines, and inspect live variable state. A debugger replaces the guesswork of print-debugging with direct observation of program state.
- **Linter and formatter integration.** A **linter** statically analyzes code for errors, bugs, and style violations (e.g., Ruff, Flake8, Pylint); a **formatter** rewrites code to a canonical style (e.g., Black, Ruff, isort for import ordering). Integrated into the IDE, they surface problems as you type and normalize code on save.
- **IntelliSense and the Language Server Protocol (LSP).** Code completion, hover documentation, parameter hints, and real-time diagnostics are powered by a *language server* — a background process that parses your code. The **Language Server Protocol** standardizes communication between editors and language servers. In VS Code, Microsoft's commonly used Python language server is **Pylance**, built on the Pyright type checker; other editors and teams may choose different servers.
- **Virtual environment awareness.** A professional IDE knows which Python interpreter — and which virtual environment or conda environment — your project uses. This determines which packages IntelliSense can see, which interpreter runs your code, and which environment the debugger attaches to. Misconfigured interpreters are the number-one cause of "it works in my terminal but not in my editor."
- **Terminal integration.** An embedded terminal shares the project's working directory and activated environment, so you can run scripts, `pip install`, or git commands without leaving the window.
- **Extensions.** A marketplace of plugins adds language support, linters, Git tooling, remote access, and more. Extensions are powerful but have a cost: each consumes memory and startup time, so curate rather than collect.
- **Remote development.** Modern IDEs can run their editing UI locally while executing code, terminals, and language servers on a remote host — over SSH, inside a Docker container, or in Windows Subsystem for Linux (WSL). For data work, where compute often lives on a server or GPU box, this is transformative: your laptop becomes a thin client to a powerful remote environment.
- **Jupyter integration.** VS Code and PyCharm can open, edit, and execute `.ipynb` notebooks against local or remote Jupyter kernels, blending the notebook's interactivity with the IDE's editing and debugging power.

## Hands-On Essentials

### VS Code: The Default Choice

Install VS Code, then build a Python/data setup with these essential extensions:

| Extension | Purpose |
|---|---|
| **Python** (Microsoft) | Core language support: interpreter selection, running, debugging, environments |
| **Pylance** (Microsoft) | Fast IntelliSense, type checking, hover docs via LSP |
| **Jupyter** (Microsoft) | Open and run `.ipynb` notebooks and interactive cells |
| **Ruff** (Astral) | Linting and formatting in one extremely fast tool |
| **Black Formatter** or Ruff's formatter | Code formatting on save |
| **isort** (or Ruff's `I` rules) | Automatic import sorting |
| **GitLens** | Git blame, history, and diff superpowers in the editor |
| **Remote - SSH** | Edit and run code on remote servers as if local |
| **Dev Containers** | Develop inside a Docker container defined by your repo |

### Keyboard Shortcuts

Shortcuts are where fluency lives. Learn these first (Windows/Linux / macOS):

| Action | Windows/Linux | macOS |
|---|---|---|
| Command Palette (run any command) | `Ctrl+Shift+P` | `Cmd+Shift+P` |
| Quick file open | `Ctrl+P` | `Cmd+P` |
| Go to symbol in file | `Ctrl+Shift+O` | `Cmd+Shift+O` |
| Go to definition | `F12` | `F12` |
| Find all references | `Shift+F12` | `Shift+F12` |
| Rename symbol (refactor) | `F2` | `F2` |
| Toggle line comment | `Ctrl+/` | `Cmd+/` |
| Duplicate line | `Shift+Alt+Down` | `Shift+Option+Down` |
| Add cursor to next match | `Ctrl+D` | `Cmd+D` |
| Toggle terminal | `` Ctrl+` `` | `` Cmd+` `` |
| Start/continue debugging | `F5` | `F5` |
| Step over / into / out | `F10` / `F11` / `Shift+F11` | same |
| Toggle breakpoint | `F9` | `F9` |
| Run current cell (notebook/percent cell) | `Shift+Enter` | `Shift+Enter` |
| Format document | `Shift+Alt+F` | `Shift+Option+F` |

### Debugging Walkthrough

The debugger is the skill most data practitioners underuse. Consider this script, `etl.py`:

```python
def load_records() -> list[dict]:
    return [
        {"user": "ada", "revenue": "120.5"},
        {"user": "grace", "revenue": "N/A"},   # data quality bug
        {"user": "edsger", "revenue": "88.0"},
    ]

def total_revenue(records: list[dict]) -> float:
    return sum(float(r["revenue"]) for r in records)

if __name__ == "__main__":
    recs = load_records()
    print(f"Total: {total_revenue(recs)}")
```

Running it raises `ValueError: could not convert string to float: 'N/A'`. Instead of adding prints, debug it:

1. **Set a breakpoint**: click the gutter left of the `return sum(...)` line (or press `F9`). A red dot appears.
2. **Start debugging**: press `F5` and choose "Python File". Execution pauses at the breakpoint.
3. **Inspect state**: the **Variables** pane shows `records` with all three dicts. The **Watch** pane lets you add expressions like `[r["revenue"] for r in records]` to evaluate them live.
4. **Step**: `F10` steps over, `F11` steps into functions, `Shift+F11` steps out. The **Call Stack** pane shows how you got here (`<module>` → `total_revenue`).
5. **Debug Console**: a REPL attached to the *paused* process — type `records[1]` and see the `"N/A"` culprit directly.
6. For repeated failures, right-click the breakpoint to make it a **conditional breakpoint** (e.g., `r["revenue"] == "N/A"`) so it fires only when relevant.

### Interpreters and Conda Environments

Press `Ctrl+Shift+P` → **Python: Select Interpreter** to point the project at the right environment. VS Code auto-detects venvs (`.venv/`) and conda environments. The selected interpreter governs IntelliSense, the debugger, and "Run Python File". Rule of thumb: one environment per project, selected once, verified in the status bar (bottom-left).

### settings.json Basics

Settings live at user level (all projects) or workspace level (`.vscode/settings.json`, committable to git so the whole team shares them):

```json
{
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "charliermarsh.ruff",
  "editor.codeActionsOnSave": {
    "source.organizeImports": "explicit"
  },
  "python.analysis.typeCheckingMode": "basic",
  "files.exclude": { "**/__pycache__": true }
}
```

### launch.json: Repeatable Debug Configurations

For anything beyond "debug this file" — arguments, environment variables, module execution — define configurations in `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "ETL: dev run",
      "type": "debugpy",
      "request": "launch",
      "module": "etl.pipeline",
      "args": ["--input", "data/sample.parquet", "--limit", "1000"],
      "env": { "LOG_LEVEL": "DEBUG" },
      "console": "integratedTerminal",
      "justMyCode": true
    }
  ]
}
```

`justMyCode: true` keeps stepping inside your code rather than library internals.

### Notebook Workflow: `.ipynb` vs `.py` with Percent Cells

VS Code offers two interactive styles. Classic **`.ipynb`** notebooks store cells plus outputs in JSON — ideal for exploration and reporting. **Percent-format scripts** (`.py` files with `# %%` cell markers) run cell-by-cell in the Interactive window with full variable inspection, while remaining plain text: they diff cleanly in git, import cleanly as modules, and lint cleanly. A pragmatic pattern: explore in notebooks, then migrate stable logic to `# %%` scripts or plain modules.

### PyCharm Strengths

PyCharm is JetBrains' unified Python IDE. Its core features, including local Jupyter support, are free; a Pro subscription unlocks additional data-science, web, database, and remote capabilities. Its standouts:

- **Refactoring**: the deepest, safest automated refactoring in the Python ecosystem — rename, move, extract method, inline, change signature — all with project-wide awareness.
- **Data-science tooling:** notebooks, DataFrame/array viewers, plots, and cell execution are integrated; some advanced and remote features require Pro.
- **Out-of-the-box completeness**: debugger, test runner, database tools, profiler, and VCS integration work immediately with minimal extension hunting.

### VS Code vs PyCharm vs JupyterLab

| Dimension | VS Code | PyCharm | JupyterLab |
|---|---|---|---|
| Model | Editor + extensions | Full IDE | Notebook environment |
| Cost | Free Microsoft build based on the open-source Code - OSS project | Free core; paid Pro features | Free, open source |
| Python smarts | Excellent (Pylance) | Excellent, best-in-class refactoring | Basic completion |
| Debugger | Strong; launch.json configs | Strong; superb GUI, watches, frames | Limited (visual debugger extension) |
| Notebooks | Native `.ipynb` + `# %%` cells | Native local notebooks; advanced/remote features vary by license | The reference experience |
| Remote dev | Strong SSH, containers, and WSL support | Strong remote interpreters and Gateway support; licensing varies | Natural via a server; browser client |
| Non-Python (SQL, JS, YAML…) | Excellent, polyglot by design | Good | Weak |
| Setup effort | Medium (curate extensions) | Low | Low |
| Best for | Polyglot data/AI work, remote dev | Large pure-Python codebases, refactoring | Exploration, teaching, quick analysis |

## Role-Specific Applications

### For Data Engineers

Data engineering means code that runs somewhere else: Airflow workers, Spark clusters, warehouse-adjacent VMs. **Remote - SSH** lets you edit DAGs and pipeline code directly on the dev server with full IntelliSense against the server's environment — no more edit-locally, `scp`, run-remotely loops. Pair it with **Dev Containers** so the Airflow/Docker environment you develop in matches production. Add SQL tooling — extensions like SQLTools provide connections, schema browsing, and inline query execution against Postgres, BigQuery, or Snowflake — so pipelines and their target schemas live in one window. Docker integration (the Docker extension) lets you build images, inspect containers, and tail logs without leaving the editor.

### For AI Engineers

GPU work almost always happens on remote machines or cloud instances. The standard pattern is Remote-SSH into the GPU host (or attach a Dev Container on it), giving you local-quality editing with remote CUDA environments and large datasets that never touch your laptop. Treat **experiment scripts as first-class citizens**: a `train.py` with a `launch.json` entry (`args`, seed env vars, `justMyCode: false` when you must step into framework code) is reproducible and debuggable in ways a notebook is not. Use notebooks for data probing and results visualization, but keep training loops, evaluation, and model definitions in modules. Dev Containers with a pinned `Dockerfile`/`devcontainer.json` solve the classic "CUDA + driver + framework version" reproducibility problem — a new teammate (or your future self) opens the repo and gets the identical environment.

### For Data Scientists

A notebook-first workflow is legitimate for exploration; the pitfall is stopping there. In VS Code or JupyterLab, structure notebooks so the narrative reads top-to-bottom and heavy lifting lives in imported `.py` modules. When an analysis stabilizes, **convert notebooks to scripts**: `jupyter nbconvert --to script analysis.ipynb`, or refactor into percent-format files that keep cell execution while gaining lintability and git-friendly diffs. Use **data viewers** aggressively: VS Code's Data Viewer (from the Jupyter extension) and PyCharm's SciView render DataFrames as sortable, filterable grids and plot arrays/images inline — far faster than printing `.head()` repeatedly. Keep one kernel per project environment, and restart-and-run-all before sharing any notebook.

## Common Pitfalls and Best Practices

1. **Living in notebooks forever.** Notebooks encourage hidden state: cells run out of order, stale variables linger, and results become irreproducible. Best practice: restart and run top-to-bottom frequently; graduate mature logic into modules.
2. **Print-debugging instead of using the debugger.** Scattered `print()` calls are slower to write, easier to leave behind, and blind to program state between prints. A conditional breakpoint plus the Debug Console answers the same questions in seconds.
3. **Unconfigured linters and formatters.** If Ruff/Black aren't running on save, style debt and trivial bugs accumulate silently. Configure once in `settings.json`, check it into the repo, and never argue about formatting again.
4. **Wrong interpreter selected.** Symptom: red squiggles on installed packages, or "module not found" at runtime. Fix: `Python: Select Interpreter`, and commit the intended environment path to workspace settings when practical.
5. **Extension bloat.** Every extension costs startup time and memory; some conflict. Audit installed extensions quarterly and remove what you don't use.
6. **Editing locally, running remotely by hand.** If you regularly `scp` files to a server, switch to Remote-SSH or Dev Containers — the friction you tolerate daily is a solved problem.
7. **Giant `settings.json` drift.** Prefer workspace settings for project specifics and user settings for personal preferences; document non-obvious choices in the repo.
8. **Ignoring type checking.** Pylance's `typeCheckingMode: basic` catches a large class of data-shape bugs (wrong column dtypes passed, `None` leaks) before runtime — nearly free value for data code.

## Go Deeper

- [VS Code official documentation](https://code.visualstudio.com/docs) — the authoritative reference for every editor feature, from settings to remote development.
- [Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial) — Microsoft's official tutorial for the Python extension: environments, debugging, and linting.
- [VS Code Remote Development](https://code.visualstudio.com/docs/remote/remote-overview) — overview of Remote-SSH, Dev Containers, and WSL workflows.
- [PyCharm product page and documentation](https://www.jetbrains.com/pycharm/) — JetBrains' hub for PyCharm features, editions, and the full help system.
- [JupyterLab documentation](https://jupyterlab.readthedocs.io) — official docs for the JupyterLab interface, kernels, and extensions.
- [Language Server Protocol](https://microsoft.github.io/language-server-protocol/) — the specification that powers IntelliSense across editors.
- [Ruff documentation](https://docs.astral.sh/ruff/) — configuration and rules for the fast Python linter/formatter used in this chapter.
- [Dev Containers specification](https://containers.dev/) — the open spec behind `devcontainer.json` for reproducible development environments.

## Practice Checklist

- [ ] Install VS Code plus the Python, Pylance, Jupyter, and Ruff extensions; disable one extension you don't need.
- [ ] Create a project with a venv or conda environment and select it via **Python: Select Interpreter**.
- [ ] Enable format-on-save and import organization in `.vscode/settings.json`; verify by saving a messy file.
- [ ] Run the `etl.py` debugging example: set a breakpoint, step into `total_revenue`, and evaluate an expression in the Debug Console.
- [ ] Add a conditional breakpoint that fires only for the `"N/A"` record.
- [ ] Write a `launch.json` configuration that runs a module with CLI arguments and a custom environment variable.
- [ ] Open an `.ipynb` notebook in VS Code, run all cells, then convert it to a percent-format `.py` script and run a cell in the Interactive window.
- [ ] Learn five shortcuts from the table until they are muscle memory (start with Command Palette, Quick Open, `F12`, `F2`, `F5`).
- [ ] Connect to a remote machine (or a local container) with Remote-SSH or Dev Containers and run Python there from the editor.
- [ ] Use the Data Viewer (or PyCharm SciView) to inspect a DataFrame instead of printing it.

---

# Linux, Shell & Bash

## What It Is and Why It Matters

Linux is an open-source operating system kernel and, by extension, the family of distributions (Ubuntu, Debian, RHEL, Amazon Linux, and others) built around it. It is not an exaggeration to say that modern data and ML infrastructure *is* Linux: the overwhelming majority of cloud servers, every major container image, Hadoop and Spark clusters, GPU training machines, and managed services like Databricks and SageMaker all run Linux underneath. macOS ships with a Unix-compatible shell, and Windows users reach Linux daily through WSL, Docker, and remote servers — so even if your laptop is not Linux, your production environment almost certainly is.

The **shell** is the text-based program that interprets your commands and talks to the operating system on your behalf. **Bash** (Bourne Again SHell) is the most common shell; a **terminal** is just the window displaying it. When you SSH into an EC2 instance, `kubectl exec` into a container, or open a notebook terminal on a JupyterHub server, you are dropped into a shell.

Why does this matter for you specifically? Because the moment anything goes wrong — an Airflow task fails at 3 a.m., a training run eats all GPU memory, a CSV is malformed in row 4,000,001 — the fix happens in a shell on a Linux box. Data engineers live in cron schedules and log files. AI engineers babysit multi-day GPU jobs over SSH. Data scientists prototype on remote servers where the data actually lives. Fluency here is the difference between being blocked and being dangerous.

## Core Concepts

**Filesystem hierarchy.** Linux organizes everything under a single root, `/` — there are no drive letters. The layout is standardized (the Filesystem Hierarchy Standard), so the same mental map works on any server:

| Directory | Purpose | Why you care |
|---|---|---|
| `/etc` | System-wide configuration files | Service configs, `crontab`, host settings |
| `/var` | Variable data that grows at runtime | Logs live in `/var/log` — your first stop when debugging |
| `/home` | Per-user home directories | Your dotfiles, virtualenvs, SSH keys |
| `/tmp` | Temporary files, cleared according to system policy | Scratch space; never assume anything here is durable |
| `/opt` | Optional/third-party software | Vendor tools, custom installs |
| `/usr`, `/bin`, `/sbin` | Programs and system binaries | Where installed executables live |
| `/proc` | Virtual view of kernel/process state | `/proc/cpuinfo`, `/proc/meminfo` for quick hardware checks |

**Permissions.** Every file and directory has an owner, a group, and a permission set for *owner / group / others*, each expressed as `r` (read, 4), `w` (write, 2), `x` (execute, 1). `ls -l` shows them as a string like `-rwxr-x---`. Numeric (octal) notation sums the bits: `755` = owner rwx, group rx, others rx; `600` = owner rw only (what your SSH private key must be). `chmod` changes permissions; `chown` changes ownership. For directories, `x` means "may enter," which trips up many beginners.

**Users and sudo.** Linux is multi-user by design. The **root** user can do anything; everyone else should not be able to. `sudo` ("superuser do") runs one command with elevated privileges and is the auditable, sanctioned way to administer a system. On cloud VMs you typically log in as an unprivileged user (`ubuntu`, `ec2-user`) and `sudo` as needed.

**Processes.** A process is a running instance of a program, identified by a PID. Processes form a tree (`init`/`systemd` is PID 1), have states (running, sleeping, zombie), and consume CPU and memory that you inspect with `ps` and `top`. Every data job, notebook kernel, and training run is just a process you can observe and signal.

**Environment variables and PATH.** Environment variables are key-value pairs inherited by child processes — `HOME`, `USER`, and critically `PATH`, the colon-separated list of directories the shell searches when you type a command. If `python` "is not found," the real problem is that its directory is not in `PATH`. Secrets and configuration (database URLs, API keys) are conventionally passed to programs as environment variables.

**Streams, pipes, and redirection.** Every process has three standard streams: **stdin** (input, fd 0), **stdout** (normal output, fd 1), and **stderr** (error output, fd 2). The pipe operator `|` connects one command's stdout to the next command's stdin; `>` redirects stdout to a file (overwriting), `>>` appends, `2>` captures errors, and `2>&1` merges stderr into stdout. This single idea — small tools composed through streams — is the Unix philosophy and the reason shell one-liners can outperform a page of Python for quick exploration.

**Exit codes.** Every command returns an integer exit code: `0` means success, anything else means failure. Check the last one with `echo $?`. Exit codes are how cron, CI systems, and orchestrators like Airflow decide whether a job succeeded — a script that prints an error but exits 0 will look "green" to your scheduler.

## Hands-On Essentials

### Navigation and File Operations

| Command | What it does | Common flags / examples |
|---|---|---|
| `pwd` | Print current directory | `pwd` |
| `ls` | List files | `ls -lah` (long, human sizes, hidden files) |
| `cd` | Change directory | `cd -` (previous dir), `cd ~` (home) |
| `find` | Search for files | `find /var/log -name "*.log" -mtime -1` |
| `cp` | Copy files/dirs | `cp -r data/ backup/` |
| `mv` | Move or rename | `mv old.csv new.csv` |
| `rm` | Delete | `rm -rf build/` — irreversible, see pitfalls |
| `mkdir` | Create directories | `mkdir -p a/b/c` (create parents) |
| `touch` | Create empty file / update mtime | `touch marker.done` |
| `ln` | Create links | `ln -s /data/v3/current current` (symlink) |

### Viewing Files

| Command | Use it for |
|---|---|
| `cat` | Dump small files; concatenate |
| `less` | Page through large files interactively (`/` to search, `q` to quit) |
| `head -n 100` | First N lines — inspect a schema fast |
| `tail -n 50` | Last N lines — see the freshest log entries |
| `tail -f` | Follow a growing file — watch a job's log live |

### Text Processing — the everyday toolkit

```bash
grep "ERROR" app.log              # lines containing ERROR
grep -i "error" app.log           # case-insensitive
grep -c "ERROR" app.log           # count matches;  -v inverts,  -r recurses,  -n numbers

awk '{print $1, $4}' access.log   # print columns 1 and 4 (whitespace-split)
awk -F',' '$3 > 100' sales.csv    # filter CSV rows where column 3 > 100
awk '{sum += $2} END {print sum}' numbers.txt   # running total

sed 's/foo/bar/g' file.txt        # replace all foo with bar (prints to stdout)
sed -i.bak 's/http:/https:/g' urls.txt   # in-place edit, keep .bak backup

cut -d',' -f1,3 data.csv          # columns 1 and 3 of a CSV
sort -nrk2 counts.txt             # numeric sort, reverse, on column 2
sort file | uniq -c | sort -nr    # the classic "top values" pipeline
wc -l events.jsonl                # line count — "how many records?"
tr ',' '\t' < data.csv            # translate commas to tabs
find . -name "*.tmp" | xargs rm   # feed file list to another command
```

### Composing Pipes

The power is in composition — each tool does one thing, and `|` chains them:

```bash
# Top 10 most frequent HTTP status codes in a web log
awk '{print $9}' access.log | sort | uniq -c | sort -nr | head

# Find the 5 largest directories under /data
du -sh /data/* | sort -rh | head -5

# Count distinct users who hit errors today
grep "$(date +%F)" app.log | grep ERROR | cut -d' ' -f4 | sort -u | wc -l
```

A pipe stages work left to right: read it aloud as "take X, then Y, then Z."

### Compression and Archives

```bash
tar -czf logs.tar.gz logs/     # create gzipped archive (c=create, z=gzip, f=file)
tar -xzf logs.tar.gz           # extract it
gzip big.csv                   # compress in place -> big.csv.gz;  gunzip reverses it
zip -r report.zip report/      # zip for Windows colleagues;  unzip to extract
```

### Permissions

```bash
chmod 755 run_pipeline.sh      # rwxr-xr-x — make a script executable
chmod 600 ~/.ssh/id_ed25519    # private keys must be owner-only
chmod u+x script.sh            # symbolic: add execute for the owner
chown -R airflow:airflow /opt/dags   # change owner and group recursively
```

### Process Management

| Command | Purpose |
|---|---|
| `ps aux` | Snapshot of all processes (`ps aux \| grep python`) |
| `top` / `htop` | Live CPU/memory dashboard; `htop` is friendlier |
| `kill PID` | Send SIGTERM (polite stop); `kill -9 PID` forces it |
| `killall python` | Kill by process name |
| `jobs`, `bg`, `fg` | Manage jobs within the current shell |
| `nohup cmd &` | Keep running after you log out, output to `nohup.out` |

### Disk and Memory

```bash
df -h          # filesystem usage — is the disk full? (frequent job-failure cause)
du -sh /data/* # what is eating the space?
free -h        # RAM and swap usage
```

### Networking and File Transfer

```bash
ping -c 3 db.internal                 # is the host reachable?
curl -I https://api.example.com       # fetch headers — quick health check
curl -s https://api.example.com/v1/status | jq .   # API call from the shell
wget https://example.com/big.tar.gz   # download a file
ss -tlnp                              # which ports are listening (modern netstat)
scp file.csv user@host:/data/incoming/           # copy over SSH
rsync -avz --progress data/ user@host:/data/     # efficient, resumable sync
```

Prefer `rsync` over `scp` for anything large or repeated: it transfers only deltas, resumes interrupted transfers, and shows progress.

### SSH — your lifeline to remote machines

```bash
ssh-keygen -t ed25519 -C "you@company.com"   # generate a key pair
ssh-copy-id user@gpu-box                     # install your public key on the server
ssh user@gpu-box                             # key-based authentication from now on
```

A `~/.ssh/config` file turns long commands into short names:

```sshconfig
Host gpu-box
    HostName 10.20.30.40
    User ubuntu
    IdentityFile ~/.ssh/id_ed25519
    LocalForward 8888 localhost:8888   # tunnel a remote Jupyter to your laptop

Host bastion
    HostName bastion.company.com
    User deploy
```

Now `ssh gpu-box` connects and forwards port 8888, so `localhost:8888` in your browser is the Jupyter server running on the remote machine.

### Package Managers

Debian/Ubuntu use **apt**; RHEL-family systems use **yum** or its successor **dnf**:

```bash
sudo apt update && sudo apt install -y htop tmux jq   # Debian/Ubuntu
sudo dnf install -y htop tmux                         # Fedora/RHEL/Rocky
```

### Bash Scripting Essentials

```bash
#!/usr/bin/env bash          # shebang: which interpreter runs this file
set -euo pipefail            # exit on error, undefined vars, failed pipes

NAME="${1:-world}"           # variable with default value
echo "Hello, ${NAME}"

for f in data/*.csv; do      # loop over files
    echo "Processing ${f}"
done

if [[ -s "${f}" ]]; then     # conditional: file exists and is non-empty
    wc -l "${f}"
else
    echo "WARN: ${f} is empty" >&2
fi

greet() {                    # functions take positional args too
    echo "Hi, $1"
}

echo "args: $#, all: $*"     # $# = arg count, $@ / $* = all args, $1 = first
```

`set -euo pipefail` is a useful default: `-e` exits after many unhandled command failures, `-u` treats unset variables as errors, and `pipefail` makes a pipeline fail if *any* stage fails (by default only the last command's exit code counts). `-e` has exceptions in conditionals, command substitutions, and other shell contexts, so it is not a substitute for explicit checks around operations that require cleanup or a custom error message.

### Cron — scheduled execution

Cron runs commands on a schedule. Edit your personal schedule with `crontab -e`. The five fields are `minute hour day-of-month month day-of-week`:

```cron
# Every day at 02:30 — nightly ingest
30 2 * * * /opt/jobs/ingest.sh >> /var/log/ingest.log 2>&1

# Every 15 minutes — heartbeat check
*/15 * * * * /opt/jobs/healthcheck.sh

# Mondays at 06:00 — weekly model refresh
0 6 * * 1 /opt/jobs/retrain.sh >> /var/log/retrain.log 2>&1
```

Always redirect output to a log file (including stderr via `2>&1`) — otherwise failures vanish silently.

### Mini-Script 1: Log Analyzer

```bash
#!/usr/bin/env bash
# log_report.sh — summarize an application log
set -euo pipefail

LOG="${1:?usage: log_report.sh <logfile>}"

echo "=== Error counts by level ==="
grep -oE '\[(INFO|WARN|ERROR|FATAL)\]' "$LOG" | sort | uniq -c | sort -nr

echo "=== Top 5 error messages ==="
grep '\[ERROR\]' "$LOG" | cut -d']' -f2- | sort | uniq -c | sort -nr | head -5

echo "=== Errors per hour ==="
grep '\[ERROR\]' "$LOG" | awk '{print substr($1, 1, 13)}' | sort | uniq -c
```

### Mini-Script 2: Scheduled Data Ingest

```bash
#!/usr/bin/env bash
# ingest.sh — pull daily extract, validate, load, and archive
set -euo pipefail

DATE="$(date +%F)"
SRC="https://vendor.example.com/exports/orders_${DATE}.csv.gz"
DEST="/data/raw/orders_${DATE}.csv.gz"
ARCHIVE_DIR="/data/archive"
LOG="/var/log/ingest.log"
: "${WAREHOUSE_DSN:?set WAREHOUSE_DSN through the job's secret configuration}"

mkdir -p "$(dirname "$DEST")" "$ARCHIVE_DIR"

echo "[$(date -Is)] starting ingest for ${DATE}" >> "$LOG"

curl --fail --show-error --silent "$SRC" --output "$DEST"

# Sanity check: refuse to load an empty or truncated file
if [[ $(zcat "$DEST" | wc -l) -lt 2 ]]; then
    echo "[$(date -Is)] FATAL: file looks empty" >> "$LOG"
    exit 1
fi

FILE_SIZE="$(du -h "$DEST" | cut -f1)"
zcat "$DEST" | psql "$WAREHOUSE_DSN" -c "\copy staging.orders FROM stdin CSV HEADER"
mv "$DEST" "$ARCHIVE_DIR/"
echo "[$(date -Is)] done size=${FILE_SIZE} archive=${ARCHIVE_DIR}/$(basename "$DEST")" >> "$LOG"
```

### Mini-Script 3: Watchdog for a Long-Running Job

```bash
#!/usr/bin/env bash
# watchdog.sh — restart train.py if it died; run from cron every 5 min
set -euo pipefail

if ! pgrep -f "train.py" > /dev/null; then
    echo "[$(date -Is)] train.py not running — restarting" >> /var/log/watchdog.log
    cd /opt/training && nohup python train.py >> /var/log/train.log 2>&1 &
fi
```

## Role-Specific Applications

### For Data Engineers

Your day is orchestration, logs, and moving bytes. Cron (or systemd timers) schedules the jobs Airflow doesn't; when a DAG task fails, the real error is often in a log on a worker node: `tail -f` the relevant log, `grep -n ERROR` around the failure window, and check `df -h` when disk pressure is plausible. Use `rsync -av` to backfill data between servers and `scp` for one-off pulls. Debug a failed job by re-running its exact command manually with `bash -x` (trace mode) to see each line as it executes, and remember that cron runs with a minimal environment: a script that works in your shell may fail because `PATH` or an expected credential is missing. Define non-secret configuration explicitly and inject secrets through a protected environment file, service manager, or secrets system; do not paste secrets into the script.

### For AI Engineers

GPU machines are just Linux servers with expensive passengers. `nvidia-smi` is your dashboard — GPU utilization, memory per process, temperature — and `watch -n 2 nvidia-smi` refreshes it live. Long training runs must survive your SSH session: launch them inside **tmux** (`tmux new -s train`, detach with `Ctrl-b d`, reattach with `tmux attach -t train`) or under `nohup ... &`, because a dropped laptop connection otherwise kills your run. On a fresh cloud VM, your setup ritual is apt packages, a Python environment, and pulling code with git — script it once as `bootstrap.sh` so every new instance is reproducible. During training, monitor with `tail -f logs/train.log`, watch RAM with `free -h` (data loaders balloon), and clean up zombie GPU processes with `kill` when memory doesn't free after a crash.

### For Data Scientists

Before pandas, the shell is your fastest profiling tool. On a remote Jupyter server, open a terminal (or use `!` cell magics) and explore data too big to load blindly: `head -5 huge.csv` shows the schema, `wc -l` counts records, `shuf -n 1000 huge.csv > sample.csv` draws a random sample small enough for local iteration. Quick exploration without loading anything: `awk -F',' '{print $7}' events.csv | sort | uniq -c | sort -nr | head` gives you the top values of a categorical column in seconds on a 50 GB file. Reach remote notebooks through SSH port forwarding (`ssh -L 8888:localhost:8888` or the `LocalForward` config shown earlier), and use `rsync` to pull result files and figures back to your laptop.

## Common Pitfalls and Best Practices

- **`rm -rf` is irreversible.** There is no trash bin. Validate the resolved target before deleting and make required variables fail closed, for example `target="${TARGET_DIR:?TARGET_DIR is required}"`. Avoid composing destructive targets from unchecked variables or globs; use `rm -i` for interactive confirmation when practical.
- **Spaces in filenames break unquoted code.** `for f in $(ls)` splits on whitespace; iterate with globs (`for f in *.csv`) or `find ... -print0 | xargs -0` instead. Better: don't create files with spaces in the first place.
- **Always quote variable expansions.** Write `"$file"`, not `$file`. Unquoted variables undergo word-splitting and glob expansion, turning one filename into several arguments.
- **Don't run as root.** One typo as root is a system-destroying typo. Work as a normal user, `sudo` per command, and never run pipelines as root "for convenience" — it also creates root-owned files that break everything downstream.
- **Use strict mode deliberately.** `set -u` and `pipefail` prevent common silent failures, while `set -e` is helpful but has context-dependent behavior. Add explicit error handling where cleanup, retries, or diagnostics matter.
- **Cron has a minimal environment.** Use absolute paths where ambiguity is costly, define `PATH` explicitly, inject secrets through protected configuration, and route stdout/stderr to a monitored destination.
- **Test destructive one-liners read-only first.** Run the `find` or `grep` half of a pipeline and eyeball the output before piping it into `xargs rm`.

## Go Deeper

- [The Missing Semester of Your CS Education (MIT)](https://missing.csail.mit.edu) — a free course covering shell, scripting, Vim, and related command-line tools.
- [The Linux Command Line — William Shotts](https://linuxcommand.org) — a complete, free online book that takes you from `ls` to writing real shell programs.
- [explainshell](https://explainshell.com) — paste any shell command and get each flag and argument explained from the man pages.
- [GNU Bash Reference Manual](https://www.gnu.org/software/bash/manual/) — the authoritative specification of bash behavior; dry but definitive.
- [man7.org Linux man pages](https://man7.org/linux/man-pages/) — the canonical, searchable web version of the manual pages for every command and syscall.
- [OverTheWire: Bandit](https://overthewire.org/wargames/bandit/) — a hands-on wargame that teaches shell skills by making you SSH in and solve progressively harder levels.

## Practice Checklist

- [ ] Navigate a filesystem with `cd`, `ls -lah`, and `find`, and locate the three largest files under your home directory.
- [ ] Create a script, make it executable with `chmod 755`, and run it via both `./script.sh` and `bash script.sh`.
- [ ] Build a three-stage pipe (e.g., `grep | sort | uniq -c | sort -nr`) that ranks error messages in a real log file.
- [ ] Sample 1,000 random lines from a large file with `shuf` and inspect the header with `head`.
- [ ] Generate an SSH key pair, install it on a remote machine with `ssh-copy-id`, and add a named host to `~/.ssh/config`.
- [ ] Start a long-running command inside `tmux`, detach, log out, log back in, and reattach to find it still running.
- [ ] Write a script with `set -euo pipefail`, a loop, a conditional, and at least one function; pass it an argument with `$1`.
- [ ] Schedule the script with `crontab -e` to run every 15 minutes and verify its output in a log file.
- [ ] Use `rsync -avz` to mirror a directory to (or from) a remote server, then re-run it and observe that only changes transfer.
- [ ] Kill a runaway process three ways: `Ctrl-C` in the foreground, `kill PID`, and `kill -9 PID` — and explain the difference.

---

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

---

# Python: Typing, Async & Pydantic

## What It Is and Why It Matters

Python is the lingua franca of data and AI. Data engineers build pipelines in Airflow, dbt, and Spark whose business logic is overwhelmingly Python. AI engineers wrap model inference in FastAPI services, orchestrate LLM calls, and glue together vector stores, embedding models, and eval harnesses — all in Python. Data scientists prototype in notebooks and, increasingly, ship their analysis and models as Python packages. Whatever your role, the ecosystem assumes Python fluency.

Code that runs locally may still be difficult to maintain or operate. Type hints expose interface mistakes during development, runtime validation rejects malformed boundary data, and appropriate concurrency improves throughput for independent work. This chapter covers those three areas: **type hints**, **concurrency models**, and **runtime validation with Pydantic**.

## Core Concepts

We assume you already know basic Python syntax: functions, classes, list comprehensions, `with` statements, and decorators. If you need a refresher, work through the [official Python tutorial](https://docs.python.org/3/tutorial/) first; the rest of this chapter builds directly on that baseline.

### Pillar 1: Type Hints

Python is dynamically typed — types attach to values at runtime, not variables — but since PEP 484 (Python 3.5) it supports **gradual typing**: you annotate as much or as little of the codebase as you want, and a **static type checker** such as **mypy** verifies consistency *before* the code ever runs. The Python interpreter does not enforce annotations automatically, although annotations are available at runtime and frameworks such as Pydantic and FastAPI inspect them. Their payoff is large: IDEs autocomplete accurately, refactors become safer, and whole classes of bugs (`None` where a string was expected, wrong argument order) surface at check time. In data work, where functions routinely shuttle records between schemas, type hints are executable documentation.

### Pillar 2: Concurrency Models

In standard CPython builds, the **Global Interpreter Lock (GIL)** allows only one thread at a time to execute Python bytecode. Consequently, threads usually do not speed up CPU-bound pure-Python work, but they *do* help I/O-bound work because the GIL is released while a thread waits on the network, disk, or some C extensions. CPython also offers optional free-threaded builds starting with Python 3.13; those can run Python threads in parallel, but package compatibility and performance characteristics still need testing. For the standard build used by most environments, choose among these tools:

| Model | Mechanism | GIL behavior | Best for | Watch out for |
|---|---|---|---|---|
| `threading` | OS threads in one process | Standard build: released during many I/O waits | I/O-bound tasks with sync libraries (e.g., `requests`) | Shared-state races; normally no pure-Python CPU speedup in a GIL-enabled build |
| `multiprocessing` | Separate processes, each with its own interpreter & GIL | Bypassed entirely | CPU-bound work: parsing, transforms, feature engineering | Startup cost; data must be pickled between processes |
| `asyncio` | One thread, one **event loop** that interleaves **coroutines** at `await` points | Irrelevant — cooperative, not preemptive | Massively I/O-bound work: thousands of concurrent API calls, websockets, serving | Requires async-native libraries; one blocking call stalls everything |

Rule of thumb for a standard CPython build: CPU-bound → processes; a manageable number of I/O waits with sync code → threads; high-concurrency network I/O with async-native libraries → asyncio. Measure the real workload before adding concurrency.

### Pillar 3: Runtime Data Validation

Static typing checks your *code*; it cannot check the *data* that arrives at runtime from an API, a Kafka topic, or a CSV dump. Data pipelines and APIs live or die on the assumption that inputs match an expected schema — and that assumption breaks constantly in the real world: upstream teams rename fields, nulls appear in "required" columns, dates arrive as strings. **Pydantic** closes this gap: you declare a model as a typed Python class, and Pydantic validates, coerces, and reports errors on every payload at the system boundary, converting silent corruption into immediate, diagnosable failures. It is also the validation backbone of FastAPI, the de facto standard for serving ML models.

## Hands-On Essentials

### Type Hints and Static Checking

Annotate function signatures and variables. Hints are optional at runtime but checked by mypy:

```python
# Basic annotations: parameter types and return type
def revenue_per_user(total_revenue: float, user_count: int) -> float:
    if user_count == 0:
        return 0.0
    return total_revenue / user_count

# Variable annotations (rarely needed — mypy infers most locals)
threshold: float = 0.95
```

The `typing` module provides generic and special forms:

```python
from typing import Optional, Union, Callable, Iterable, Protocol, TypeVar

# Note: since Python 3.9 you can write list[int] directly instead of
# typing.List[int]; since 3.10, `int | None` instead of Optional[int].
def first_valid(values: list[int | None]) -> Optional[int]:
    """Return the first non-None value, or None if all are None."""
    for v in values:
        if v is not None:
            return v
    return None

# Union: a value that may be one of several types
def parse_id(raw: Union[str, int]) -> int:   # modern: str | int
    return int(raw)

# Tuple with fixed shape: (name, score, passed)
def grade(student: tuple[str, float, bool]) -> str:
    name, score, passed = student
    return f"{name}: {'PASS' if passed else 'FAIL'} ({score:.1f})"

# Callable[[arg types], return type] — type a function parameter
def apply_threshold(scores: Iterable[float],
                    predicate: Callable[[float], bool]) -> list[float]:
    return [s for s in scores if predicate(s)]

passing = apply_threshold([0.4, 0.9, 0.7], lambda s: s >= 0.5)

# Protocol: structural typing — "anything with a .save() method"
class Persistable(Protocol):
    def save(self, path: str) -> None: ...

def backup(obj: Persistable, path: str) -> None:
    obj.save(path)  # mypy accepts any class with a matching save()

# TypeVar: generic functions that preserve the element type
T = TypeVar("T")
def first(items: list[T]) -> T | None:
    return items[0] if items else None

x = first([1, 2, 3])        # mypy infers x: int | None
y = first(["a", "b"])       # mypy infers y: str | None
```

**TypedDict** gives structure to plain dictionaries — ideal for JSON records you don't want to promote to full classes:

```python
from typing import TypedDict

class UserEvent(TypedDict):
    user_id: int
    event: str
    timestamp: float

def route_event(e: UserEvent) -> str:
    # mypy knows e["user_id"] is an int and flags e["usr_id"] (typo)
    return f"{e['event']} from user {e['user_id']}"
```

**Dataclasses** combine typed fields with auto-generated `__init__`, `__repr__`, and equality:

```python
from dataclasses import dataclass, field

@dataclass
class TrainingRun:
    model_name: str
    epochs: int = 10
    learning_rate: float = 3e-4
    tags: list[str] = field(default_factory=list)  # NEVER use tags=[] — see Pitfalls

run = TrainingRun("bert-base", epochs=3, tags=["nlp", "v2"])
```

Run mypy from the shell:

```bash
pip install mypy
mypy pipeline.py            # check one file
mypy src/ --strict          # strict mode: no implicit Any, full coverage
```

Pin mypy behavior in `pyproject.toml` so the whole team shares one config:

```toml
[tool.mypy]
python_version = "3.11"
strict = true                # or enable flags individually:
warn_unused_ignores = true
disallow_untyped_defs = true
ignore_missing_imports = true   # pragmatic for untyped third-party libs
```

### Async Python

A **coroutine** is a function defined with `async def`; calling it returns a coroutine object that does nothing until awaited. The **event loop** is the scheduler that runs coroutines, suspending each at `await` points and resuming it when the awaited I/O completes. `asyncio.run(main())` creates the loop, runs your top-level coroutine, and shuts everything down.

```python
import asyncio

async def fetch_job(job_id: int, delay: float) -> dict:
    print(f"start job {job_id}")
    await asyncio.sleep(delay)          # yields control to the loop
    print(f"done job {job_id}")
    return {"job_id": job_id}

async def main() -> None:
    # gather: run coroutines concurrently, results in submission order
    results = await asyncio.gather(
        fetch_job(1, 0.3),
        fetch_job(2, 0.1),
        fetch_job(3, 0.2),
    )
    print(results)  # total wall time ≈ 0.3s, not 0.6s

asyncio.run(main())
```

`asyncio.gather` is the simple "run these together" tool. `asyncio.create_task` schedules a coroutine *now* and returns a `Task` handle you can await later — use it when you want to interleave other work. It is not safe fire-and-forget by default: retain the task, observe its exception, and define how it will be cancelled during shutdown.

```python
async def main() -> None:
    task = asyncio.create_task(fetch_job(99, 0.5))  # starts immediately
    print("task scheduled; doing other work meanwhile")
    result = await task                              # wait for completion
```

For a group of related tasks on Python 3.11+, prefer `asyncio.TaskGroup`: leaving the context waits for every task and gives related failures structured cancellation behavior.

`async with` and `async for` are the async forms of context managers and iteration, used for connections and streaming results. A realistic ingestion example with **aiohttp** plus a **semaphore** for rate limiting:

```python
import asyncio
import aiohttp

URLS = [f"https://jsonplaceholder.typicode.com/posts/{i}" for i in range(1, 21)]

async def fetch_one(session: aiohttp.ClientSession,
                    sem: asyncio.Semaphore,
                    url: str) -> dict | None:
    async with sem:                      # at most N requests in flight
        try:
            async with session.get(url) as resp:   # async context manager
                resp.raise_for_status()
                return await resp.json()
        except aiohttp.ClientError as exc:
            print(f"failed {url}: {exc}")
            return None

async def ingest() -> list[dict]:
    sem = asyncio.Semaphore(5)           # rate limit: 5 concurrent requests
    timeout = aiohttp.ClientTimeout(total=10)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        tasks = [fetch_one(session, sem, u) for u in URLS]
        results = await asyncio.gather(*tasks)
    return [r for r in results if r is not None]

records = asyncio.run(ingest())          # 20 API calls, ~4 batches of 5
```

Mixing sync and async: never call blocking code inside a coroutine — offload it to a thread so the loop keeps running:

```python
import time

def legacy_sync_parse(raw: bytes) -> dict:
    time.sleep(0.2)                      # CPU-heavy or blocking library
    return {"rows": len(raw)}

async def process(raw: bytes) -> dict:
    # to_thread runs the sync function in a thread pool, awaiting the result
    return await asyncio.to_thread(legacy_sync_parse, raw)
```

**Common async bugs:**

- **Forgetting `await`**: `coro = fetch_job(1, 0.1)` creates a coroutine and runs nothing; Python emits "coroutine was never awaited". Every async call needs `await`, `asyncio.gather`, or `create_task`.
- **Blocking the loop**: calling `time.sleep()` or `requests.get()` inside a coroutine freezes *every* task on the loop. Use `asyncio.sleep`, `aiohttp`, or `asyncio.to_thread` instead.
- **Async without need**: wrapping a single sequential script in asyncio adds complexity with zero speedup. Async pays off for I/O-bound fan-out — batch calls to LLM or data APIs, scraping hundreds of pages, serving many concurrent requests — not for CPU-bound computation (use multiprocessing) and not for one-at-a-time scripts.

### Pydantic

Pydantic v2 models are classes inheriting from `BaseModel`; fields are declared with type hints and validated/coerced at construction:

```python
from pydantic import BaseModel, Field, ValidationError

class Order(BaseModel):
    order_id: int
    amount: float
    currency: str = "USD"          # default value
    tags: list[str] = Field(default_factory=list)

# Coercion: "123" becomes int(123), "19.99" becomes float
order = Order(order_id="123", amount="19.99", tags=["priority"])
print(order.amount)                # 19.99 (a real float)

# Invalid data raises a detailed ValidationError, not a silent bug
try:
    Order(order_id="abc", amount="19.99")
except ValidationError as e:
    print(e)   # -> order_id: Input should be a valid integer...
```

Use `Field(...)` for constraints and metadata, and **validators** for custom rules. `field_validator` checks one field; `model_validator` checks cross-field invariants:

```python
from pydantic import BaseModel, Field, field_validator, model_validator

class FeatureVector(BaseModel):
    name: str = Field(min_length=1, max_length=64)
    values: list[float] = Field(min_length=1)
    learning_rate: float = Field(gt=0, le=1)   # 0 < lr <= 1

    @field_validator("values")
    @classmethod
    def no_nan_or_negative(cls, v: list[float]) -> list[float]:
        if any(x < 0 for x in v):
            raise ValueError("feature values must be non-negative")
        return v

    @model_validator(mode="after")
    def name_matches_size(self) -> "FeatureVector":
        if self.name.startswith("wide") and len(self.values) < 100:
            raise ValueError("wide vectors need >= 100 values")
        return self
```

Nested models compose schemas, and `model_validate` / `model_dump` / `model_dump_json` move between dicts, JSON, and validated objects — the standard pattern for API payloads and pipeline records:

```python
from datetime import UTC, datetime

class Address(BaseModel):
    city: str
    country: str

class Customer(BaseModel):
    customer_id: int
    email: str
    address: Address                       # nested model
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

payload = {
    "customer_id": 7,
    "email": "ada@example.com",
    "address": {"city": "London", "country": "UK"},
}
customer = Customer.model_validate(payload)      # dict -> validated model
as_dict = customer.model_dump()                  # model -> dict
as_json = customer.model_dump_json()             # model -> JSON string
roundtrip = Customer.model_validate_json(as_json)
```

**Settings management** with `pydantic-settings` replaces hand-rolled `os.environ` parsing: environment variables are read, coerced, and validated into a typed object — the clean way to configure pipelines and services:

```python
# pip install pydantic-settings
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="APP_")

    database_url: str                    # required: APP_DATABASE_URL
    batch_size: int = 1000               # optional with default
    debug: bool = False
    api_keys: list[str] = Field(default_factory=list)  # parses JSON from the env var

settings = AppSettings()   # reads env vars / .env; fails fast if invalid
```

The same models double as **config file schemas** (validate a YAML/JSON config by `model_validate`-ing the parsed dict) and as **API contracts** (FastAPI uses them to validate requests and generate OpenAPI docs automatically).

**Pydantic v2 notes:** validation is powered by the Rust-based `pydantic-core` and is often substantially faster than v1. The v1 API changed: `@validator` → `@field_validator`, `.dict()`/`.json()` → `model_dump()`/`model_dump_json()`, and `parse_obj()` → `model_validate()`. Field validators are commonly class methods; an `after` model validator, like the example above, operates on the validated instance. When maintaining older code, use the migration guide rather than mixing v1 and v2 styles.

## Role-Specific Applications

### For Data Engineers

- **Validated pipeline records:** define one Pydantic model per source schema at the ingestion boundary. Bad records raise `ValidationError` with the exact field and reason — route them to a dead-letter table instead of letting them corrupt downstream joins.
- **Typed ETL functions:** annotate transforms as `def normalize(records: list[RawEvent]) -> list[CleanEvent]:` and run mypy in CI. Refactoring a schema becomes a compile-time exercise instead of a grep-and-pray exercise.
- **Async API ingestion:** pulling from dozens of REST endpoints is pure I/O-bound fan-out — the aiohttp + semaphore pattern above turns a sequential overnight pull into minutes. Reach for `asyncio.to_thread` when a required client library is sync-only.

### For AI Engineers

- **Typed model configs:** a Pydantic `ModelConfig` with fields like `temperature: float = Field(ge=0, le=2)` guarantees every experiment and deployment starts from a validated config, and `model_dump_json()` gives you reproducibility for free.
- **Async batch inference:** LLM APIs are network-bound; bounded concurrency behind a semaphore can reduce wall time substantially compared with a sequential loop. Provider rate limits, token limits, latency, retries, and cost still bound safe throughput.
- **Request validation in serving:** FastAPI endpoints declare request and response models as Pydantic classes. Malformed inference requests are rejected with HTTP 422 before they ever touch the GPU, and the OpenAPI schema doubles as client documentation.

### For Data Scientists

- **Experiment configs as dataclasses or Pydantic models:** replace scattered notebook constants with a single `ExperimentConfig` object; every run is reproducible and comparable because its config is one serializable artifact.
- **Typing as a review tool:** when analysis moves from notebook to shared module, annotations on function signatures let teammates review your data transformations without reverse-engineering DataFrame column assumptions.
- **Notebooks vs typed modules:** explore freely in notebooks; the moment code is rerun by others, scheduled, or imported, promote it to a typed, validated `.py` module with mypy in CI. Untyped notebooks are for thinking; typed modules are for shipping.

## Common Pitfalls and Best Practices

| Pitfall | Why it hurts | Best practice |
|---|---|---|
| `Any` everywhere | Silences the checker; typos and wrong types pass CI | Annotate public function signatures fully; use `Any` only at genuinely dynamic boundaries, and narrow it with Pydantic |
| Async for everything | Complexity with no speedup; blocking calls inside coroutines freeze the loop | Profile first; use async only for high-concurrency I/O; keep CPU-bound work in multiprocessing |
| Mutable default arguments (`def f(items=[])`) | The default list is shared across calls — state leaks between invocations | Use `None` as the default and create the list inside, or `field(default_factory=list)` in dataclasses |
| God classes | One 2,000-line class owns parsing, validation, I/O, and business logic; untestable | Small typed functions and small Pydantic models, composed |
| Ignoring mypy errors / blanket `# type: ignore` | The ratchet only works if errors trend to zero; ignores hide real bugs | Fix or justify each error; set `warn_unused_ignores = true`; make mypy a blocking CI step |
| Validating too late | Bad records discovered three pipeline stages downstream, already joined | Validate at the boundary (ingestion, API entry) and fail fast with a dead-letter path |
| Trusting coercion blindly | `"19.99"` → `19.99` is convenient until `"NaN"` or locale-formatted numbers slip through | Use `Field` constraints and validators for business invariants; consider `Strict*` types for IDs |

## Go Deeper

- [Python typing module — official docs](https://docs.python.org/3/library/typing.html) — the reference for every generic, special form, and Protocol.
- [asyncio — official docs](https://docs.python.org/3/library/asyncio.html) — event loop, tasks, synchronization primitives, and subprocess support.
- [Python free-threading guide](https://docs.python.org/3/howto/free-threading-python.html) — how optional GIL-disabled CPython builds differ from standard builds.
- [Real Python](https://realpython.com) — deep, practical tutorials on typing, concurrency, and Pydantic.
- [mypy documentation](https://mypy.readthedocs.io) — configuration, strictness flags, and how to type real-world code incrementally.
- [Pydantic documentation](https://docs.pydantic.dev/latest/) — models, fields, validators, and serialization for Pydantic v2.
- [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) — typed environment-variable and `.env` configuration management.
- [FastAPI documentation](https://fastapi.tiangolo.com) — the standard for serving ML/AI endpoints with automatic Pydantic validation.
- [Official Python tutorial](https://docs.python.org/3/tutorial/) — baseline syntax refresher assumed by this chapter.

## Practice Checklist

- [ ] Annotate all public functions in one existing module and make `mypy --strict` pass (or justify each remaining error).
- [ ] Add a `[tool.mypy]` section to `pyproject.toml` and wire mypy into CI as a blocking check.
- [ ] Refactor one dict-based record structure into a `TypedDict` and one into a `@dataclass`; compare trade-offs.
- [ ] Write a generic helper using `TypeVar` and a `Protocol`-based interface, and verify mypy infers types correctly at call sites.
- [ ] Convert a sequential loop of API calls into `asyncio.gather` over coroutines and measure the speedup.
- [ ] Add an `asyncio.Semaphore` to cap concurrency and observe how it changes throughput and error rates.
- [ ] Deliberately block the event loop (`time.sleep` inside a coroutine), observe the stall, then fix it with `asyncio.to_thread`.
- [ ] Define a nested Pydantic model for a real payload from your work, with at least one `field_validator` and one `model_validator`.
- [ ] Build a `BaseSettings` class that loads all configuration for a script from environment variables and a `.env` file.
- [ ] Feed malformed data into your Pydantic model and confirm the `ValidationError` pinpoints the failing field — then route failures to a dead-letter path.

---

# Data Tooling: pandas, boto3 & the AWS CLI

## What It Is and Why It Matters

Two widely used tools in Python-based data work are **pandas** and the **AWS SDK for Python (boto3)**, together with its command-line sibling, the **AWS CLI**.

**pandas** is a workhorse library for tabular data in Python. It provides the `DataFrame`, an in-memory, two-dimensional, labeled data structure that combines ideas from spreadsheets, SQL tables, and NumPy arrays. pandas is not a distributed big-data engine and most workflows expect the working set to fit comfortably in memory, although some underlying readers and numerical kernels can use multiple threads. It is an effective choice for local analysis and medium-sized transformations; use a database or distributed/streaming engine when the data or computation no longer fits that model.

**Amazon Web Services (AWS)** is a major public cloud, and **Amazon S3** (Simple Storage Service) is commonly used for data lakes, model artifacts, logs, and backups. **boto3** is the official AWS SDK for Python; the **AWS CLI** exposes service operations as shell commands for scripts and ad hoc work. This chapter teaches the intersection of all three: pandas fluency, AWS fundamentals, and the plumbing that connects them.

## Core Concepts

### pandas: the mental model

**Series vs DataFrame.** A `Series` is a one-dimensional labeled array — a single column with an index. A `DataFrame` is a dictionary-like collection of Series sharing one index. Keep the distinction in mind: `df["col"]` returns a Series; `df[["col"]]` returns a single-column DataFrame.

**Index semantics.** Every DataFrame has an *index* — row labels pandas uses for alignment. Adding two Series aligns them by index labels, not position, a common source of silent `NaN`s. The index is not necessarily unique or meaningful; after filtering it keeps its original values until you call `.reset_index(drop=True)`. Selection splits into two families: `.loc` is **label-based** (slices inclusive of both endpoints), `.iloc` is **position-based** (end-exclusive, like Python slicing).

**Vectorization vs row loops.** Operations implemented in C/NumPy over whole columns ("vectorized") are typically 10–1000× faster than Python-level loops over rows. The performance hierarchy, fastest to slowest: built-in vectorized methods → NumPy functions on `.to_numpy()` → `df.apply()` along an axis → `iterrows()`/`itertuples()`. Treat explicit row iteration as a code smell.

**dtypes and memory.** Each column has a data type (`int64`, `float64`, `str`/`string`, `object`, `datetime64[ns]`, `category`, nullable `Int64`, and so on). pandas 3 uses a dedicated string dtype by default; `object` remains for mixed or arbitrary Python objects and is often expensive. Converting repeated, low-cardinality labels to `category` can reduce memory, but measure before and after with `df.info(memory_usage="deep")` because the benefit depends on cardinality and backend.

**Copy-on-Write and chained assignment.** Copy-on-Write is the only mode in pandas 3. A derived DataFrame or Series behaves like a copy, so `df[df.a > 0]["b"] = 1` cannot update `df` and raises a chained-assignment warning. The rule is **one selection, one assignment**: update the original object through a single `.loc` call, such as `df.loc[df.a > 0, "b"] = 1`. Older pandas 2.x code may refer to `SettingWithCopyWarning`; pandas 3 replaced that ambiguous behavior with consistent Copy-on-Write semantics.

### AWS: the mental model

**Regions and Availability Zones.** AWS infrastructure is divided into geographic **Regions** (e.g., `us-east-1`, `eu-west-1`), each containing multiple isolated **Availability Zones (AZs)**. Most resources, including S3 buckets, live in exactly one region; cross-region transfer costs money and adds latency, so co-locate compute and storage.

**IAM: users, roles, and policies.** **Identity and Access Management (IAM)** controls who can do what. A **user** is a long-lived identity with credentials; a **role** is an assumable identity with *temporary* credentials, typically attached to an EC2 instance, Lambda function, or SageMaker job; a **policy** is a JSON document granting specific *actions* on specific *resources*. The governing principle is **least privilege**: grant only the actions (`s3:GetObject`) on only the resources (`arn:aws:s3:::my-bucket/raw/*`) the workload actually needs. Prefer roles over users; never use the root account for daily work.

**The credentials chain.** When boto3 needs credentials, it checks an ordered provider chain and stops at the first match. The full chain includes explicit session/client parameters, environment variables, assume-role and web-identity providers, IAM Identity Center profiles, shared config/credential files, container credentials, and EC2 instance metadata. In practice, prefer short-lived IAM Identity Center or federated profiles for people and workload roles for AWS compute. Do not hardcode keys; environment variables are appropriate only when a secure CI or runtime system injects temporary credentials.

**S3 concepts.** S3 is an *object store*, not a filesystem. A **bucket** is a globally uniquely named container; an **object** is a file plus metadata; a **key** is the object's full name (e.g., `raw/events/dt=2026-08-16/part-0001.parquet`). Strings like `raw/events/` are **prefixes** — there are no real folders; the console merely renders keys containing `/` as if there were. "Renaming a folder" actually copies and deletes every object under the prefix, and listing is a flat, paginated scan of keys.

## Hands-On Essentials

### pandas

The following script is self-contained:

```python
import numpy as np
import pandas as pd

# --- Reading data: control parsing explicitly instead of letting pandas guess ---
df = pd.read_csv(
    "orders.csv",
    dtype={"customer_id": "string", "quantity": "Int32"},  # nullable Int32 keeps NaNs
    parse_dates=["order_ts"],          # parse timestamps at load time
    usecols=["order_id", "customer_id", "order_ts", "quantity", "price"],
)
# Parquet: columnar, typed, supports predicate pushdown; pandas+s3fs reads S3 directly.
events = pd.read_parquet(
    "s3://my-bucket/events/",
    engine="pyarrow",
    filters=[("dt", "=", "2026-08-16")],               # row-group pruning: read only matches
    columns=["user_id", "event_type", "dt"],
)
# read_sql: push filtering into the database, not into pandas.
import os
from sqlalchemy import create_engine
engine = create_engine(os.environ["DATABASE_URL"])
customers = pd.read_sql(
    "SELECT customer_id, country, segment FROM customers WHERE active",
    con=engine,
)

# --- Selection ---
big = df.loc[df["quantity"] > 5, ["customer_id", "price"]]  # label-based rows + cols
first_100 = df.iloc[:100]                                   # positional slice
# Boolean masks compose with & | ~ — always parenthesize each condition:
subset = df.loc[df["price"].between(10, 100) & df["quantity"].gt(0)]

# --- groupby: agg (one row per group) vs transform (one value per row) ---
summary = (
    df.groupby("customer_id")
      .agg(total_spend=("price", "sum"),
           n_orders=("order_id", "count"),
           last_order=("order_ts", "max"))
)
df["cust_avg_price"] = df.groupby("customer_id")["price"].transform("mean")  # feature-ready

# --- merge / join ---
# validate= catches fan-out bugs early: 'm:1' asserts left keys may repeat, right may not.
enriched = df.merge(
    customers,
    on="customer_id",
    how="left",
    validate="m:1",
    indicator=True,                    # _merge column for auditing unmatched rows
)

# --- concat: stack frames vertically (axis=1 stacks horizontally) ---
daily_frames = [pd.read_parquet(f"part_{i}.parquet") for i in range(3)]
all_days = pd.concat(daily_frames, ignore_index=True)   # clean RangeIndex

# --- wide <-> long ---
wide = enriched.pivot_table(index="customer_id", columns="country",
                            values="price", aggfunc="sum", fill_value=0)  # long -> wide
long = wide.reset_index().melt(id_vars="customer_id",
                               var_name="country", value_name="spend")    # wide -> long

# --- Missing data ---
df["price"] = df["price"].fillna(df["price"].median())   # impute
df = df.dropna(subset=["order_id"])                      # drop rows missing a key
df["quantity"] = df["quantity"].interpolate()            # fill by interpolation

# --- apply vs vectorized: np.where is often 100x+ faster than axis=1 apply ---
# Avoid: df.apply(lambda r: ..., axis=1)  # row-wise Python, slow
df["discounted"] = np.where(df["quantity"] >= 10, df["price"] * 0.9, df["price"])

# --- Window functions: 7-order rolling mean per customer ---
# On a datetime index, rolling("30D") gives time-based windows instead.
df = df.sort_values(["customer_id", "order_ts"])
df["rolling_7_spend"] = (
    df.groupby("customer_id")["price"]
      .transform(lambda s: s.rolling(7, min_periods=1).mean())
)

# --- Writing output ---
df.to_parquet("out/orders_enriched.parquet", index=False, compression="snappy")
df.to_csv("out/orders_enriched.csv", index=False)   # human-readable but slow + untyped

# --- Method chaining: each step reads top-to-bottom ---
result = (
    pd.read_parquet("s3://my-bucket/events/", engine="pyarrow")
      .query("event_type == 'purchase'")
      .assign(revenue=lambda d: d["quantity"] * d["price"])
      .groupby("user_id", as_index=False)
      .agg(total_revenue=("revenue", "sum"))
      .sort_values("total_revenue", ascending=False)
)

# --- Memory reduction: category for low-cardinality strings, downcast numerics ---
print(df.memory_usage(deep=True).sum() / 1e6, "MB before")
if df["customer_id"].nunique() / len(df) < 0.5:
    df["customer_id"] = df["customer_id"].astype("category")
df["quantity"] = pd.to_numeric(df["quantity"], downcast="integer")  # int64 -> int8 if safe
print(df.memory_usage(deep=True).sum() / 1e6, "MB after")
```

Key takeaways: parse types at read time, filter as early as possible (in SQL or via Parquet filters), set values through `.loc`, and reach for a vectorized primitive before `apply`.

### AWS CLI

The CLI mirrors the AWS APIs: high-level `aws s3` commands behave like filesystem tools; everything else follows `aws <service> <operation> --params`.

```bash
# --- Configuration for a human user: prefer short-lived IAM Identity Center credentials ---
aws configure sso --profile analytics
aws sso login --profile analytics
# `aws configure` can create a long-lived access-key profile when federation is unavailable;
# protect ~/.aws/credentials and follow your organization's rotation policy.
aws sts get-caller-identity --profile analytics  # sanity check: "who am I authenticated as?"

# --- S3 essentials ---
aws s3 mb s3://acme-datalake-dev --region eu-west-1        # make bucket (name is GLOBAL)
aws s3 ls s3://acme-datalake-dev/raw/                      # list under a prefix
aws s3 cp orders.parquet s3://acme-datalake-dev/raw/orders.parquet   # upload
aws s3 cp s3://acme-datalake-dev/raw/orders.parquet ./     # download
aws s3 sync ./data s3://acme-datalake-dev/raw/ --delete    # mirror dir (rsync-like)
aws s3 sync ./data s3://acme-datalake-dev/raw/ \
    --exclude "*" --include "*.parquet"                    # sync only Parquet files
aws s3 rm s3://acme-datalake-dev/tmp/ --recursive          # delete a prefix (careful!)

# --- Global flags override profile defaults ---
aws s3 ls --profile analytics --region eu-west-1
AWS_PROFILE=analytics aws s3 ls                    # equivalent via env var

# --- Presigned URL: time-limited GET access without sharing keys ---
aws s3 presign s3://acme-datalake-dev/raw/orders.parquet --expires-in 3600

# --- --query: JMESPath filtering of JSON output ---
aws s3api list-buckets --query "Buckets[].Name"          # bucket names only
aws s3api list-objects-v2 --bucket acme-datalake-dev \
    --query "Contents[?Size > `1000000000`].{Key: Key, GB: Size}" --output table
aws ec2 describe-instances --region eu-west-1 \
    --query "Reservations[].Instances[?State.Name=='running'].InstanceId" --output text
```

| Task | Command pattern |
|---|---|
| Upload/download one file | `aws s3 cp <src> <dst>` |
| Mirror directories | `aws s3 sync <src> <dst> [--delete]` |
| Filtered sync | `--exclude "*" --include "<glob>"` |
| Share an object temporarily | `aws s3 presign <s3-uri> --expires-in <secs>` |
| Filter JSON output | `--query "{JMESPath}" --output {text,table,json}` |
| Switch identity/region | `--profile <name>` / `--region <code>` |

### boto3

```python
import io
import boto3
import pandas as pd
from botocore.exceptions import ClientError

# --- Session, client, resource ---
# A Session bundles credentials + region. Named profile on a laptop:
session = boto3.Session(profile_name="analytics", region_name="eu-west-1")
# On EC2/Lambda/SageMaker use plain boto3.Session(): the instance role is picked
# up automatically from the metadata service. Never hardcode keys in source code.

# CLIENT: low-level, 1:1 with the AWS API — verbose but complete and predictable.
s3 = session.client("s3")
# RESOURCE: legacy higher-level OO wrapper. AWS no longer adds new features to it;
# prefer clients for new production code.
bucket = session.resource("s3").Bucket("acme-datalake-dev")

# --- Upload / download ---
s3.upload_file("orders.parquet", "acme-datalake-dev", "raw/orders.parquet")
s3.download_file("acme-datalake-dev", "raw/orders.parquet", "orders_local.parquet")

# --- Listing with a paginator ---
# list_objects_v2 caps at 1000 keys per call; paginators handle continuation
# tokens. Always use them in production — buckets grow past 1000 keys fast.
paginator = s3.get_paginator("list_objects_v2")
keys = []
for page in paginator.paginate(Bucket="acme-datalake-dev", Prefix="raw/dt=2026-08-16/"):
    for obj in page.get("Contents", []):          # empty pages have no 'Contents'
        keys.append(obj["Key"])

# --- Error handling ---
try:
    s3.head_object(Bucket="acme-datalake-dev", Key="raw/maybe-missing.parquet")
except ClientError as e:
    status = e.response["ResponseMetadata"]["HTTPStatusCode"]
    if status == 404:
        print("Object does not exist — handle it, don't crash the pipeline.")
    else:
        # 403 can mean either "forbidden" or a hidden missing key; do not label it absent.
        raise

# --- Read an S3 object straight into pandas (no temp file) ---
obj = s3.get_object(Bucket="acme-datalake-dev", Key="raw/orders.parquet")
df = pd.read_parquet(io.BytesIO(obj["Body"].read()), engine="pyarrow")
df = pd.read_parquet("s3://acme-datalake-dev/raw/orders.parquet")  # simpler, via s3fs

# --- Other services you'll meet ---
# Secrets Manager: fetch structured DB credentials at runtime instead of env files.
import json
secrets = session.client("secretsmanager")
secret_payload = secrets.get_secret_value(SecretId="prod/analytics-db")["SecretString"]
db_password = json.loads(secret_payload)["password"]

# SQS: pull a message from a queue (event-driven pipelines).
sqs = session.client("sqs")
msgs = sqs.receive_message(
    QueueUrl="https://sqs.eu-west-1.amazonaws.com/123456789012/etl-jobs",
    MaxNumberOfMessages=1, WaitTimeSeconds=10,    # long polling reduces empty polls
)
```

Client vs resource at a glance:

| Aspect | Client (`boto3.client`) | Resource (`boto3.resource`) |
|---|---|---|
| Abstraction | Thin wrapper over the raw API | Object-oriented, higher level |
| Coverage | Every service, every operation | Subset; lags new features |
| Return values | Plain dicts (`.response["Key"]`) | Attribute access, lazy objects |
| Pagination | Manual or via paginators | Often automatic via collections |
| Recommended for | New production code, full control | Maintaining existing resource-based code or limited exploration |

## Role-Specific Applications

### For Data Engineers

S3 is the storage backbone of most data lakes. Raw and curated zones live in buckets organized by **partitioned layouts** that mirror how downstream jobs filter data:

```bash
s3://acme-datalake/curated/orders/dt=2026-08-16/part-0000.parquet
s3://acme-datalake/curated/orders/dt=2026-08-16/part-0001.parquet
```

The `dt=YYYY-MM-DD/` Hive-style convention lets query engines (Athena, Spark, DuckDB, pandas+pyarrow) prune partitions — reading only the days requested instead of scanning terabytes. Partition on the column people actually filter by (usually date); avoid high-cardinality keys like `user_id`, which produce millions of tiny files and glacial listings.

The CLI's `sync` is a workhorse for ingestion. A cron entry landing vendor drops nightly:

```bash
# crontab: 02:15 UTC daily — mirror local landing zone into the lake, log everything
15 2 * * * /usr/local/bin/aws s3 sync /data/landing s3://acme-datalake/raw/vendor_a/ \
  --profile etl --exclude "*" --include "*.csv.gz" >> /var/log/s3_sync.log 2>&1
```

Inside Airflow DAGs or ETL scripts, boto3 paginators enumerate new partitions, `ClientError` handling makes retries explicit, and `upload_file(..., ExtraArgs={"ServerSideEncryption": "aws:kms"})` satisfies encryption policies. The golden rule: pipelines run under an IAM role whose policy names the exact bucket prefixes they may touch — nothing more.

### For AI Engineers

Training workflows treat S3 as the system of record for **datasets and model artifacts**. A typical pattern: versioned datasets under `s3://acme-ml/datasets/vision/v12/`, checkpoints under `s3://acme-ml/runs/<run-id>/checkpoints/`, and the final exported model plus metrics under `.../artifacts/`. SageMaker, MLflow, and DVC all speak S3 natively — SageMaker training jobs read input channels from S3 URIs and write model output back to S3 — so fluency with URIs, prefixes, and IAM is a prerequisite, not a bonus.

Pulling data onto a training box is a one-liner:

```bash
# Fast parallel download of one dataset version to local NVMe
aws s3 sync s3://acme-ml/datasets/vision/v12/ /nvme/datasets/v12/ --profile ml-train
```

```python
import boto3
s3 = boto3.client("s3")
# Fetch a checkpoint back for fine-tuning
s3.download_file("acme-ml", "runs/run-4815/checkpoints/step_20000.pt", "step_20000.pt")
```

**Credentials hygiene on GPU boxes** deserves emphasis: shared training instances are a classic leak vector. Never paste long-lived keys into notebooks or leave them in `~/.aws/credentials` on a shared machine. Attach an instance role scoped to `s3:GetObject` on dataset buckets and `s3:PutObject` on the runs bucket. If temporary keys are unavoidable (e.g., on-prem GPUs), issue them via `aws sts assume-role` with short expiry, store them as environment variables rather than files, and keep them out of configs pushed to Git.

### For Data Scientists

pandas is the daily driver for exploratory data analysis: load, slice, aggregate, plot, repeat. Fluency pays enormously, and it mostly comes from the habits above — vectorized ops, `.loc`, `groupby().transform()`, and method chaining for readable, replayable notebooks.

Two S3-related skills pay off immediately. First, **reading directly from the lake** without a manual download step:

```python
import pandas as pd

# Reads straight from S3 via s3fs (pip install s3fs pyarrow)
df = pd.read_parquet(
    "s3://acme-datalake/curated/orders/",
    engine="pyarrow",
    filters=[("dt", ">=", "2026-08-01"), ("country", "=", "DE")],  # partition + row-group pruning
    columns=["customer_id", "price", "quantity", "dt"],             # only the columns you need
)
```

Second, **subsetting large files with pyarrow filters** so a 50 GB dataset becomes a 300 MB DataFrame: `filters` are pushed down to the reader, so non-matching row groups are never decompressed into memory. Combined with `columns=` projection, this is how a laptop survives a data lake. When filters are not enough, sample a few `part-*` files before committing to a full pull. Finally, write outputs back with `df.to_parquet("s3://acme-datalake/scratch/alice/churn_features.parquet")` so colleagues and pipelines get a typed, compressed format rather than emailed CSVs.

## Common Pitfalls and Best Practices

### pandas Pitfalls

- **Iterating rows.** `for i, row in df.iterrows()` is usually much slower than a vectorized expression on large frames. Prefer vectorized methods, `np.where`/`np.select`, and `groupby().transform()` where they keep the logic clear; use row iteration when the operation genuinely cannot be expressed column-wise.
- **Ignoring dtypes.** Letting `read_csv` infer everything can waste memory and break joins when the same ID is numeric in one frame and text in another. Declare `dtype=` at read time, use nullable types (`Int64`, `string`, `boolean`) for data with gaps, and consider `category` for repeated low-cardinality values after measuring.
- **Chained assignment.** `df[df.x > 0]["y"] = 1` cannot update the original under pandas 3 Copy-on-Write semantics and emits a chained-assignment warning. Older pandas releases may show `SettingWithCopyWarning`. Assign through the original in one operation: `df.loc[mask, "y"] = 1`.
- **Bonus traps:** forgetting to decide whether source indexes should be preserved when concatenating, and comparing timezone-naive with timezone-aware timestamps. Use `ignore_index=True` when a new sequential index is intended, and localize or convert timestamps explicitly.

### AWS Pitfalls

- **Hardcoded credentials.** Keys in source code end up in Git history, and Git history ends up in public — automated scanners find them within minutes. Use profiles locally, roles on AWS compute, and Secrets Manager for non-AWS secrets; rotate any key that ever touched a repo.
- **Public buckets.** An "accidentally public" bucket is the canonical cloud breach story. Enable S3 Block Public Access at the account level, audit with `aws s3api get-bucket-policy-status`, and share objects via presigned URLs instead of opening the bucket.
- **Using the root account.** Root can do everything, including closing the account, and its keys cannot be scoped down. Lock it away with MFA, create IAM identities for all work, and set billing alerts from day one.
- **Surprise transfer and request costs.** Pricing varies by region, transfer path, storage class, and request type. A laptop notebook that repeatedly downloads a large dataset can become expensive. Check current S3 pricing, co-locate compute with data, use filters and column projection to shrink transfers, and cache appropriate development inputs locally.
- **Bonus trap:** treating prefixes as folders — "moving a folder" on a million-object prefix means a million copies plus a million deletes. Plan key layouts before loading data.

## Go Deeper

- [pandas documentation](https://pandas.pydata.org/docs/) — the authoritative API reference, including the indispensable "10 minutes to pandas" quickstart and full user guide.
- [pandas Copy-on-Write guide](https://pandas.pydata.org/docs/user_guide/copy_on_write.html) — pandas 3 assignment semantics and migration patterns.
- [boto3 documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) — every service client and operation, with request/response shapes and examples.
- [AWS CLI User Guide](https://docs.aws.amazon.com/cli/latest/userguide/) — installation, configuration, profiles, and the complete command reference.
- [AWS CLI IAM Identity Center setup](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html) — recommended short-lived authentication for human users.
- [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) — AWS's own guidance on least privilege, roles, MFA, and credential rotation.
- [Modern Pandas by Tom Augspurger](https://tomaugspurger.github.io/posts/modern-1-intro/) — classic multi-part series on idiomatic, performant pandas.
- [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/) — Jake VanderPlas's free online book; its NumPy and pandas chapters are superb foundations.

## Practice Checklist

- [ ] Load a CSV with `dtype=`, `parse_dates=`, and `usecols=`; verify types and memory with `df.info(memory_usage="deep")`.
- [ ] Select rows with a boolean mask via `.loc`; fix a chained-assignment bug by rewriting it as one `.loc` assignment.
- [ ] Compute per-group stats with `groupby().agg()`, then attach a per-row group mean with `groupby().transform()`.
- [ ] Merge two DataFrames with `validate="m:1"` and audit the result with `indicator=True`.
- [ ] Reshape long to wide with `pivot_table()` and back with `melt()`.
- [ ] Rewrite a row-wise `apply` as vectorized `np.where`/`np.select` and time both versions.
- [ ] Cut a DataFrame's memory by 50%+ using `category` and downcast numeric dtypes.
- [ ] Configure two named AWS CLI profiles; verify each with `aws sts get-caller-identity --profile <name>`.
- [ ] `aws s3 sync` a directory to S3 with `--exclude`/`--include` filters; generate a presigned URL for one object.
- [ ] In boto3, list a prefix with a paginator, catch a missing-key `ClientError`, and read a Parquet object from S3 into pandas with a pyarrow filter.

---

# REST APIs, JSON & Secrets Management

## What It Is and Why It Matters

An **API (Application Programming Interface)** is a contract that lets one piece of software request data or actions from another over a network. The dominant style on the modern web is **REST (Representational State Transfer)**, an architectural convention in which resources (users, orders, sensor readings) are identified by URLs and manipulated through standard HTTP methods. Almost every data source you will touch in a professional setting — warehouse webhooks, SaaS platforms, cloud provider control planes, LLM inference endpoints — is a REST API. APIs are the connective tissue of data systems: when no database connection or file export exists, the API is the pipeline.

**JSON (JavaScript Object Notation)** is a common data format for APIs. It represents structured data using objects (key/value maps), arrays, strings, numbers, booleans, and null. Despite the name, it is language-independent and supported across modern programming languages. Many APIs accept and return JSON, so this chapter covers how to read, validate, and transform it safely.

Finally, **secrets**—API keys, tokens, and passwords that authenticate a caller—need deliberate handling. A credential committed to a public repository can be discovered quickly and used to incur charges, access data, or impersonate an application. Keep secrets outside source control, scope them narrowly, and rotate them when exposure is suspected.

## Core Concepts

### HTTP Methods and Semantics

Every HTTP request pairs a method (also called a *verb*) with a URL. The method declares intent:

| Method | Typical semantic | Body sent? | Idempotent? |
|---|---|---|---|
| GET | Retrieve a resource; no side effects | No | Yes |
| POST | Create a resource or trigger an action | Yes | No (by default) |
| PUT | Replace a resource entirely | Yes | Yes |
| PATCH | Update part of a resource | Yes | No (usually) |
| DELETE | Remove a resource | No | Yes |

**Idempotency** means that performing the same request multiple times has the same intended effect as performing it once. This matters enormously for retries: GET is defined as safe and idempotent by HTTP semantics, although a broken API can violate that contract; retrying a POST may create duplicates unless the server supports an *idempotency key* (a unique client-supplied token, e.g., an `Idempotency-Key` header, that lets the server deduplicate retries).

### Status Codes

The server answers every request with a three-digit status code. Learn the families, then memorize the common codes:

| Family | Meaning | Common codes |
|---|---|---|
| 2xx | Success | 200 OK, 201 Created, 202 Accepted, 204 No Content |
| 3xx | Redirect | 301 Moved Permanently, 304 Not Modified |
| 4xx | Client error (you did something wrong) | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 429 Too Many Requests |
| 5xx | Server error (they broke) | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable, 504 Gateway Timeout |

The 401 vs 403 distinction trips people up: **401** means "we don't know who you are" (missing/invalid credentials); **403** means "we know who you are and you're not allowed." **429** means you have exceeded a rate limit and should back off, typically for the duration given in a `Retry-After` header.

### Headers, Params, and Bodies

A request carries information in four places:

- **Headers** are metadata key/value pairs (`Authorization: Bearer <token>`, `Content-Type: application/json`, `Accept: application/json`).
- **Path parameters** identify a specific resource inside the URL: `/users/42/orders/7`.
- **Query parameters** modify or filter the request after the `?`: `/orders?status=open&limit=50`. They belong on GET requests; they should never appear in the URL you hardcode as a credential carrier (never put API keys in query strings on production systems — they end up in logs).
- **Body** is the payload, typically JSON, sent with POST/PUT/PATCH.

### Authentication Patterns

- **API key**: a static secret string sent in a header (e.g., `X-API-Key: ...`) or, less safely, a query param. Simple, common for server-to-server calls.
- **Basic auth**: `Authorization: Basic base64(username:password)`. Only acceptable over HTTPS; mostly legacy.
- **Bearer token**: `Authorization: Bearer <token>`. The token may be a signed JWT (JSON Web Token) or an opaque string. Whoever holds the token is trusted — protect it like a password.
- **OAuth2 client credentials**: for machine-to-machine flows, your service exchanges a client ID and client secret at a token endpoint for a short-lived access token, then uses that token as a Bearer credential. The short lifetime limits blast radius if a token leaks.

### Pagination

APIs never return "all rows." Common pagination styles:

- **Offset/limit**: `?offset=200&limit=100`. Simple, but unstable if data changes between pages and slow at large offsets.
- **Cursor-based**: the response includes an opaque `next_cursor` token you pass back. Stable and efficient; standard in modern APIs (Stripe, Slack, OpenAI list endpoints).
- **Link header**: the `Link` response header contains prebuilt URLs for `next`/`prev` pages (GitHub's style).

### Rate Limiting, Retries, and Backoff

APIs cap request rates to protect themselves. When you hit a 429 (or a transient 5xx), retry — but with **exponential backoff**: wait 1s, then 2s, then 4s, doubling each attempt, plus random **jitter** so that many clients don't retry in lockstep (the "thundering herd" problem). Cap the number of attempts and give up loudly rather than looping forever.

### JSON Essentials

JSON syntax is strict: keys must be double-quoted strings; there are no comments, no trailing commas, and no `undefined`. The scalar values are strings, numbers, `true`, `false`, and `null` (lowercase — not Python's `True`/`None`). Objects and arrays nest arbitrarily. A JSON object maps almost exactly onto a Python `dict`, and a JSON array onto a `list`; the `json` module converts between them. **JSON Lines** (JSONL, or NDJSON) is a format with one complete JSON object per line — the standard for log exports, bulk API downloads, and LLM fine-tuning datasets, because it streams well and survives partial writes.

### Secrets Management

A **secret** is anything that grants access: API keys, tokens, passwords, private certificates, connection strings with embedded credentials. Core practices:

- **Environment variables** are the baseline delivery mechanism: the process reads secrets from its environment at startup, so secrets never live in source code.
- **.env files** collect environment variables for local development. They must be listed in `.gitignore` and never committed.
- **Secrets managers** (AWS Secrets Manager, HashiCorp Vault, Doppler, GCP Secret Manager, Azure Key Vault) centralize storage, access control, rotation, and audit logging. In production, your application fetches secrets from the manager at startup rather than from a static file.

## Hands-On Essentials

### Consuming an API with `requests`

```python
import requests

url = "https://api.github.com/search/repositories"

response = requests.get(
    url,
    params={"q": "data engineering", "sort": "stars", "per_page": 5},  # query params
    headers={"Accept": "application/vnd.github+json"},                 # metadata
    timeout=10,  # ALWAYS set a timeout: (connect, read) seconds
)

response.raise_for_status()  # raise HTTPError for any 4xx/5xx

data = response.json()       # parse the JSON body into Python objects
for repo in data["items"]:
    print(repo["full_name"], repo["stargazers_count"])
```

`timeout` prevents your code from hanging forever on a dead connection; `raise_for_status()` turns silent failures into loud exceptions. Both should be reflexes.

### curl Equivalents

| Action | curl | `requests` |
|---|---|---|
| GET with query param | `curl "https://api.example.com/items?limit=10"` | `requests.get(url, params={"limit": 10})` |
| GET with header | `curl -H "Authorization: Bearer $TOKEN" URL` | `requests.get(url, headers={"Authorization": f"Bearer {token}"})` |
| POST JSON | `curl -X POST -H "Content-Type: application/json" -d '{"a":1}' URL` | `requests.post(url, json={"a": 1})` |
| Show response headers | `curl -i URL` | `print(r.headers)` |
| Verbose debugging | `curl -v URL` | enable `logging` for `urllib3` |

### Handling Pagination End-to-End (Cursor Style)

```python
import requests

def fetch_all_items(base_url: str, token: str) -> list[dict]:
    """Follow cursor pagination until the API says there are no more pages."""
    headers = {"Authorization": f"Bearer {token}"}
    all_items: list[dict] = []
    cursor = None  # first request has no cursor

    while True:
        params = {"limit": 100}
        if cursor:
            params["cursor"] = cursor

        r = requests.get(base_url, headers=headers, params=params, timeout=10)
        r.raise_for_status()
        payload = r.json()

        all_items.extend(payload["items"])
        cursor = payload.get("next_cursor")  # None when the last page is reached
        if not cursor:
            break

    return all_items
```

### Retries with Exponential Backoff

```python
import random
import time

import requests

def get_with_retry(url: str, max_attempts: int = 5, **kwargs) -> requests.Response:
    """Retry selected transient failures with exponential backoff and jitter."""
    retryable_statuses = {429, 500, 502, 503, 504}

    for attempt in range(1, max_attempts + 1):
        response = None
        try:
            response = requests.get(url, timeout=10, **kwargs)
        except (requests.ConnectionError, requests.Timeout):
            if attempt == max_attempts:
                raise
        else:
            if response.status_code not in retryable_statuses:
                response.raise_for_status()  # permanent 4xx errors fail immediately
                return response
            if attempt == max_attempts:
                response.raise_for_status()

        # This compact example handles the common delta-seconds form. A production
        # client should also parse an HTTP-date Retry-After value.
        retry_after = response.headers.get("Retry-After") if response is not None else None
        wait = (
            float(retry_after)
            if retry_after and retry_after.isdigit()
            else (2 ** (attempt - 1)) + random.uniform(0, 1)
        )
        time.sleep(wait)
```

For production code, use the [`tenacity`](https://tenacity.readthedocs.io) library, which packages this pattern as a decorator with configurable stop conditions, waits, and jitter.

### Parsing Nested JSON

```python
import json

raw = '{"user": {"id": 7, "name": "Ada", "address": {"city": "London"}}, "tags": ["admin"]}'

# str -> Python objects
data = json.loads(raw)

# Safe deep access: .get() returns a default instead of raising KeyError
city = data.get("user", {}).get("address", {}).get("city", "unknown")

# Python objects -> str (indent for readability; ensure_ascii=False keeps UTF-8)
pretty = json.dumps(data, indent=2, ensure_ascii=False)

# Flatten nested records for tabular analysis
import pandas as pd

df = pd.json_normalize([data], sep="_")  # -> columns like user_address_city
print(df[["user_id", "user_name", "user_address_city"]])
```

### Writing JSONL

```python
import json

records = [
    {"event": "click", "user_id": 1, "ts": "2024-06-01T10:00:00Z"},
    {"event": "purchase", "user_id": 1, "ts": "2024-06-01T10:05:00Z"},
]

with open("events.jsonl", "w", encoding="utf-8") as f:
    for record in records:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")  # one object per line

# Read it back line by line (streams; no need to load the whole file)
with open("events.jsonl", encoding="utf-8") as f:
    for line in f:
        print(json.loads(line))
```

### POSTing JSON

```python
import requests

payload = {
    "name": "nightly-load",
    "schedule": "0 2 * * *",
    "config": {"source": "s3://bucket/raw/", "target": "warehouse.staging"},
}

r = requests.post(
    "https://api.example.com/v1/jobs",
    json=payload,  # serializes to JSON AND sets Content-Type: application/json
    headers={"Authorization": "Bearer <token>"},
    timeout=10,
)
r.raise_for_status()
print(r.status_code, r.json())  # expect 201 Created and the new job object
```

### Reading Secrets from the Environment

```python
import os

# Fail-fast pattern: crash immediately at startup if the secret is missing,
# instead of failing mysteriously deep inside a pipeline run.
API_KEY = os.environ.get("EXAMPLE_API_KEY")
if not API_KEY:
    raise RuntimeError("EXAMPLE_API_KEY is not set. Export it before running.")
```

### python-dotenv for Local Development

```bash
pip install python-dotenv
```

```python
from dotenv import load_dotenv
import os

load_dotenv()  # reads .env in the project root into os.environ (dev only!)
api_key = os.environ["EXAMPLE_API_KEY"]
```

`.env` file (never commit it):

```bash
# .env — local development secrets ONLY
EXAMPLE_API_KEY=sk-example-replace-me
DATABASE_URL=postgresql://user:pass@localhost:5432/devdb
```

Matching `.gitignore`:

```gitignore
# .gitignore
.env
.env.*
!.env.example   # a committed template with placeholder values is fine
```

This is the **12-factor app** config principle: store config that varies between deploys (credentials, hosts) in the environment, strictly separated from code.

### If You Leak a Key

Rotate immediately — revoke the exposed key and issue a new one. Removing the key from the latest commit does **not** help: it remains in git history, and scrapers likely captured it within seconds. After rotating, scrub history if the repo warrants it, then investigate what the key was used for (most providers offer usage/audit logs).

### A Minimal FastAPI Server

Understanding the server side makes you a better client. This exposes one GET and one POST endpoint:

```python
# pip install fastapi uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Job(BaseModel):  # request body schema for POST
    name: str
    schedule: str


JOBS: dict[int, dict] = {1: {"id": 1, "name": "nightly-load", "schedule": "0 2 * * *"}}


@app.get("/jobs/{job_id}")            # path parameter
def get_job(job_id: int):
    job = JOBS.get(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="job not found")
    return job


@app.post("/jobs", status_code=201)   # body validated against the Job model
def create_job(job: Job):
    new_id = max(JOBS, default=0) + 1
    JOBS[new_id] = {"id": new_id, **job.model_dump()}
    return JOBS[new_id]
```

Run it and test it:

```bash
uvicorn main:app --reload
curl http://127.0.0.1:8000/jobs/1
curl -X POST http://127.0.0.1:8000/jobs \
  -H "Content-Type: application/json" \
  -d '{"name": "hourly-sync", "schedule": "0 * * * *"}'
```

## Role-Specific Applications

### For Data Engineers

APIs are one of the most common ingestion sources. Design patterns that separate senior from junior work:

- **Land raw before parsing.** Write the API's raw JSON responses to object storage untouched (the *bronze layer* in a medallion architecture), then parse in a downstream step. Raw landings make pipelines replayable and auditable; parsing logic changes, but the raw source of truth does not.
- **Incremental extraction with cursors.** Most APIs expose `updated_since`-style filters or change-feed cursors. Store the high-water mark (last seen timestamp or cursor) in a state table so each run pulls only new/changed records instead of re-extracting everything.
- **Treat the API as an unreliable partner.** Bake timeouts, retries with backoff, and circuit-breaking into every ingestion job, and alert on consecutive failures rather than swallowing them.
- **Respect pagination and rate limits in parallel workers.** Shard by natural key (e.g., account, region), not by page number — offset pagination shifts under your feet when data changes mid-extract.

### For AI Engineers

LLM providers expose HTTP APIs, and everything in this chapter applies directly. This raw HTTP example uses OpenAI's Responses API, which the official documentation recommends for new projects. The model name stays in configuration so it can be changed without editing source:

```python
import os

import requests

r = requests.post(
    "https://api.openai.com/v1/responses",
    headers={"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"},
    json={
        "model": os.environ["OPENAI_MODEL"],
        "instructions": "You are a concise data assistant.",
        "input": "Summarize this table schema: ...",
        "store": False,
    },
    timeout=60,  # LLM calls are slow; pick a generous but finite timeout
)
r.raise_for_status()
payload = r.json()
text = "".join(
    part["text"]
    for item in payload["output"]
    if item["type"] == "message"
    for part in item["content"]
    if part["type"] == "output_text"
)
print(text)
```

Practical concerns: **429 responses are normal** under burst load — queue work and retry with backoff rather than crashing the batch. **Streaming** (`"stream": true`) returns tokens incrementally as server-sent events so users see output immediately; it changes parsing from one JSON body to a loop over chunks. **Use separate API keys per environment** (dev/staging/prod) so a leaked dev key cannot touch production spend or data, and so usage dashboards attribute cost correctly.

### For Data Scientists

For analysis, pulling straight from an API into pandas is often the fastest path: `requests` + `pd.json_normalize()` turns a list of JSON records into a DataFrame in three lines, as shown above. Two things to know beyond that:

- **GraphQL** is an alternative query style (used by GitHub, Shopify, and others) where the client sends one POST containing a query that specifies exactly which fields to return, avoiding REST's over/under-fetching. The mechanics from this chapter — headers, auth, retries, JSON parsing — carry over unchanged; only the request shape differs.
- **Respect terms of service and rate limits.** Scraping beyond what an API allows, or hammering endpoints in a tight loop from a notebook, can get your key or IP banned mid-project. Cache responses to disk during exploration (`joblib.Memory` or a simple JSON dump) so rerunning a notebook doesn't re-hit the API.

## Common Pitfalls and Best Practices

- **No timeouts.** The default `requests` timeout is infinite. A hung connection will stall your pipeline forever. Always pass `timeout`.
- **Retry storms.** Retrying immediately in a tight loop amplifies an outage. Use exponential backoff with jitter, cap attempts, and honor `Retry-After`.
- **Swallowing errors.** A bare `except: pass` around API calls converts outages into silent data gaps. Catch specific exceptions, log them, and either retry or re-raise.
- **Committing `.env` or hardcoded keys.** Bots scan public repos continuously. Add `.env` to `.gitignore` before the file exists, and use pre-commit hooks (e.g., `gitleaks`) as a backstop.
- **Printing secrets in logs.** Never log full headers or request bodies from authenticated calls; debug logs in CI are a classic leak vector. Redact tokens before logging.
- **Hardcoding URLs and environments.** `https://api.prod.example.com` pasted into source code makes staging impossible and migrations painful. Read base URLs from config like any other environment-specific value.
- **Assuming `response.json()` always works.** On 204 No Content or an HTML error page from a proxy, `.json()` raises. Check status first; wrap parsing defensively.
- **Confusing `data=` with `json=`.** `data=dict` sends form-encoding, not JSON. Many subtle bugs come from servers silently rejecting form bodies. Use `json=`.

## Go Deeper

- [MDN HTTP documentation](https://developer.mozilla.org/en-US/docs/Web/HTTP) — the definitive reference for methods, status codes, and headers.
- [requests documentation](https://requests.readthedocs.io) — the classic synchronous Python HTTP client used throughout this chapter.
- [httpx documentation](https://www.python-httpx.org) — a modern client with async support and an almost identical API to `requests`.
- [FastAPI documentation](https://fastapi.tiangolo.com) — build your own typed, documented APIs with automatic OpenAPI schemas.
- [The Twelve-Factor App](https://12factor.net) — the config factor explains why secrets and environment-specific values belong outside code.
- [python-dotenv on PyPI](https://pypi.org/project/python-dotenv/) — load `.env` files into the environment for local development.
- [The JSON specification](https://www.json.org/json-en.html) — one page; read it once and JSON syntax holds no surprises.
- [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) — lifecycle, rotation, and storage practices for secrets in real systems.
- [OpenAI Responses API migration guide](https://developers.openai.com/api/docs/guides/migrate-to-responses) — current request/response shape and comparison with Chat Completions.

## Practice Checklist

- [ ] Make a GET request with `requests` using `params`, custom headers, and a timeout; call `raise_for_status()` and parse the JSON body.
- [ ] Reproduce the same request in `curl`, including an `Authorization: Bearer` header.
- [ ] Write a loop that follows cursor-based pagination until exhaustion and collects all records.
- [ ] Implement retry logic with exponential backoff and jitter that handles 429 and 503 responses, honoring `Retry-After`.
- [ ] Parse a deeply nested JSON payload safely with chained `.get()` calls, then flatten a list of records with `pd.json_normalize()`.
- [ ] Write 100 records to a `.jsonl` file and read them back streaming, one line at a time.
- [ ] POST a JSON body to an API and verify you receive 201 with the created resource.
- [ ] Refactor a script so its API key comes from `os.environ` with a fail-fast check, and load it locally via `python-dotenv`.
- [ ] Create a project with a `.env` file, a matching `.gitignore`, and a committed `.env.example` template — then verify with `git status` that `.env` is untracked.
- [ ] Build the minimal FastAPI app, call your own GET and POST endpoints with `curl`, and inspect the auto-generated docs at `/docs`.

---

# SQL

## What It Is and Why It Matters

SQL (Structured Query Language) is the standard language for storing, manipulating, and retrieving data in relational databases. It was designed in the 1970s, standardized in the 1980s, and — unlike nearly every other technology from that era — it has not been replaced. Frameworks rise and fall, but the tables underneath them are still queried with SQL. If you learn one skill that will still be relevant in twenty years, it is this one.

The defining characteristic of SQL is that it is **declarative**: you describe *what* result you want, not *how* to compute it. Compare:

- *Imperative* (Python, Java): "Loop over every row, check if `salary > 100000`, append matching rows to a list."
- *Declarative* (SQL): "Give me the rows where `salary > 100000`."

The database's **query planner** decides how to execute your request — which indexes to use, which join order is cheapest, whether to scan or sort. This separation of intent from implementation is why SQL survived: engines got radically faster over the decades while the language stayed stable.

Why does this matter for *all three* of our audiences?

- **Data Engineers** build the pipelines that move data between systems. Those pipelines are overwhelmingly written in SQL or in tools (dbt, Spark SQL) that compile down to it.
- **AI Engineers** need training data, and training data does not live in neatly packaged CSVs — it lives in warehouses. Feature extraction, label construction, and dataset assembly are SQL jobs.
- **Data Scientists** cannot analyze what they cannot retrieve. Exploratory analysis, cohort definitions, and experiment measurement all begin with a query.

pandas and SQL solve different parts of the workflow. pandas operates on data available to a Python process, while SQL lets the database filter, join, and aggregate data close to where it is stored. Use SQL to reduce the dataset before bringing an appropriate result into Python.

## Core Concepts

### The Relational Model

A relational database organizes data into **tables** (relations). Each table has **columns** (typed attributes like `salary NUMERIC` or `hired_at DATE`) and **rows** (individual records). A **schema** defines the structure: table names, column names, data types, and constraints.

**Keys** enforce relationships and integrity:

- A **primary key** uniquely identifies each row in a table (e.g., `employee_id`). It cannot be NULL and cannot repeat.
- A **foreign key** is a column that references another table's primary key (e.g., `orders.employee_id → employees.employee_id`). The database can enforce that you cannot create an order for a nonexistent employee — this is called **referential integrity**.

### SQL Dialects

The SQL standard exists, but every engine extends it. Dialects differ in data types, date functions, and convenience syntax. The good news: roughly 90% of everyday SQL is portable.

| Engine | Type | Common in | Notable quirks |
|---|---|---|---|
| PostgreSQL | Row-oriented OLTP database | Apps, analytics, general purpose | Rich types (JSONB, arrays), standards-compliant, `ILIKE` |
| MySQL | Row-oriented OLTP database | Web apps | Backtick quoting, `LIMIT n,m` syntax, looser typing historically |
| SQLite | Embedded file database | Local dev, mobile, testing | Dynamic typing, no stored procedures, zero-config |
| BigQuery | Cloud columnar warehouse | GCP analytics | `STRUCT`/`ARRAY` types, `SAFE_CAST`, partition/cluster model |
| Snowflake | Cloud columnar warehouse | Enterprise analytics | `QUALIFY` for window filtering, semi-structured `VARIANT` |
| Redshift | Cloud columnar warehouse | AWS analytics | PostgreSQL-derived, distribution/sort keys matter |

Two terms from the table: **OLTP** (Online Transaction Processing) systems are optimized for many small reads/writes (an app inserting an order); **columnar warehouses** are optimized for scanning and aggregating huge volumes (analytics). You write nearly the same SQL against both — the engine changes, the language mostly does not.

### Logical Query Evaluation Order

SQL is *not* evaluated in the order you write it. Logically, the engine processes clauses like this:

1. `FROM` (and `JOIN`s) — assemble the working set of rows
2. `WHERE` — filter rows
3. `GROUP BY` — collapse rows into groups
4. `HAVING` — filter groups
5. `SELECT` — compute expressions, pick columns, apply `DISTINCT`
6. `ORDER BY` — sort
7. `LIMIT` / `OFFSET` — trim the result

This explains errors that confuse beginners:

```sql
SELECT department_id, AVG(salary) AS avg_salary
FROM employees
WHERE avg_salary > 90000   -- ERROR: column "avg_salary" does not exist
GROUP BY department_id;
```

`WHERE` runs *before* `SELECT`, so the alias `avg_salary` does not exist yet. The fix is `HAVING AVG(salary) > 90000` (or repeating the expression). Similarly, you can reference a `SELECT` alias in `ORDER BY` because ordering happens after selection — which feels inconsistent until you know the pipeline.

### NULL Semantics and Three-Valued Logic

`NULL` means "unknown / missing," not zero, not empty string. SQL therefore uses **three-valued logic**: every comparison is TRUE, FALSE, or UNKNOWN. Critically, `NULL = NULL` evaluates to UNKNOWN, not TRUE — an unknown value is not known to equal another unknown value.

Consequences you will hit constantly:

```sql
-- Returns ZERO rows, even if some salary IS NULL:
SELECT * FROM employees WHERE salary = NULL;     -- wrong

-- Correct:
SELECT * FROM employees WHERE salary IS NULL;    -- right
SELECT * FROM employees WHERE salary IS NOT NULL;

-- NULLs poison arithmetic and averages silently:
SELECT 10 + NULL;          -- NULL
SELECT AVG(bonus)          -- ignores NULL rows entirely (counts only non-NULL)
FROM employees;
```

Every `WHERE` filter silently drops rows where the condition evaluates to UNKNOWN. When a query returns fewer rows than expected, NULLs are suspect number one.

## Hands-On Essentials

All examples use one consistent schema. Imagine a small company analytics database:

```sql
-- One table defined in full; the other two are used throughout with
-- the columns noted in comments.

CREATE TABLE employees (
    employee_id   INTEGER PRIMARY KEY,
    first_name    VARCHAR(50)  NOT NULL,
    last_name     VARCHAR(50)  NOT NULL,
    department_id INTEGER      REFERENCES departments(department_id),
    salary        NUMERIC(10, 2),
    bonus         NUMERIC(10, 2),            -- nullable: not everyone gets one
    hired_at      DATE         NOT NULL,
    manager_id    INTEGER      REFERENCES employees(employee_id),  -- self-reference
    updated_at    TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- departments(department_id INTEGER PRIMARY KEY, name VARCHAR, location VARCHAR)
-- orders(order_id INTEGER PRIMARY KEY, employee_id INTEGER REFERENCES employees,
--        customer_name VARCHAR, amount NUMERIC, status VARCHAR,  -- 'completed','refunded','pending'
--        ordered_at TIMESTAMP)
```

### SELECT, WHERE, ORDER BY, LIMIT

```sql
-- Pick columns explicitly; filter rows; sort; cap the output.
SELECT first_name, last_name, salary
FROM employees
WHERE salary >= 80000
ORDER BY salary DESC, last_name ASC    -- tiebreak by name
LIMIT 10;                              -- top 10 earners
```

### Filtering Patterns

```sql
SELECT * FROM orders
WHERE status IN ('completed', 'pending')        -- set membership
  AND amount BETWEEN 100 AND 500                -- inclusive range
  AND customer_name LIKE 'A%'                   -- starts with 'A' (% = any run of chars)
  AND customer_name NOT LIKE '%_corp'           -- _ matches exactly one char
  AND ordered_at IS NOT NULL;                   -- never use = NULL
```

### Aggregates

Aggregate functions collapse many rows into one value.

```sql
SELECT
    COUNT(*)              AS total_rows,       -- counts ALL rows, NULLs included
    COUNT(bonus)          AS with_bonus,       -- counts only non-NULL bonus values
    COUNT(DISTINCT department_id) AS dept_count,
    SUM(amount)           AS revenue,
    AVG(amount)           AS avg_order,        -- NULL amounts are skipped
    MIN(ordered_at)       AS first_order,
    MAX(ordered_at)       AS last_order
FROM orders
WHERE status = 'completed';
```

`COUNT(*)` versus `COUNT(col)` is a classic interview and bug source: the first counts rows, the second counts non-NULL values in that column. They differ exactly when the column contains NULLs.

### GROUP BY and HAVING

```sql
-- Revenue and order count per employee, keeping only busy sellers.
SELECT
    employee_id,
    COUNT(*)       AS order_count,
    SUM(amount)    AS total_revenue
FROM orders
WHERE status = 'completed'        -- WHERE filters rows BEFORE grouping
GROUP BY employee_id
HAVING COUNT(*) >= 5              -- HAVING filters groups AFTER aggregation
ORDER BY total_revenue DESC;
```

Rule of thumb: conditions on raw columns go in `WHERE`; conditions on aggregates go in `HAVING`. Filtering early in `WHERE` is also faster — less data to group.

### JOINs

Joins combine tables by matching key columns. Think in set terms:

- **INNER JOIN**: only rows with a match in *both* tables (the intersection).
- **LEFT JOIN**: every row from the left table, plus matches from the right; NULLs where no match exists.
- **RIGHT JOIN**: mirror image of LEFT.
- **FULL OUTER JOIN**: all rows from both sides, NULLs wherever a match is missing (the union).
- **CROSS JOIN**: Cartesian product — every row paired with every row. Rarely wanted, occasionally useful (e.g., generating a date × product grid).

```sql
-- Which employees sold what?
SELECT e.first_name, e.last_name, o.order_id, o.amount
FROM employees e
INNER JOIN orders o ON o.employee_id = e.employee_id;   -- drops employees with no orders

-- ALL employees, even those with zero orders (their order columns become NULL):
SELECT e.first_name, COUNT(o.order_id) AS order_count   -- COUNT(o.order_id) yields 0, COUNT(*) would yield 1
FROM employees e
LEFT JOIN orders o
       ON o.employee_id = e.employee_id
      AND o.status = 'completed'     -- condition in ON keeps unmatched employees;
GROUP BY e.employee_id, e.first_name; -- putting it in WHERE would turn this into an INNER JOIN
```

**Fan-out warning:** joins multiply rows when the match is not one-to-one. If an employee has 3 orders and you join `orders` to a table where each order has 4 line items, the employee's salary appears 12 times. A `SUM(e.salary)` after that join is inflated 12×. Before aggregating after a join, ask: "What is the grain (one row per what) of this result?" Aggregate at the correct grain in a subquery first, then join.

### Self-Joins

A table can join to itself — essential for hierarchies stored in one table:

```sql
-- Each employee with their manager's name (LEFT keeps top-level managers).
SELECT
    e.first_name || ' ' || e.last_name AS employee,   -- || is string concatenation (Postgres/SQLite)
    m.first_name || ' ' || m.last_name AS manager
FROM employees e
LEFT JOIN employees m ON m.employee_id = e.manager_id;
```

### Subqueries and CTEs: Choose for Clarity

A **subquery** is a query nested inside another. A **CTE** (Common Table Expression, the `WITH` clause) names a query block so later blocks can reference it like a table. CTEs often make multi-stage transformations easier to read and test; a short subquery can be clearer for a single local calculation. Performance and materialization behavior vary by database and version, so confirm important queries with the query plan instead of assuming one form is faster.

```sql
-- Subquery version (hard to extend):
SELECT * FROM (
    SELECT employee_id, SUM(amount) AS rev
    FROM orders GROUP BY employee_id
) t WHERE rev > 10000;

-- CTE version (readable, composable):
WITH employee_revenue AS (
    SELECT employee_id, SUM(amount) AS rev
    FROM orders
    WHERE status = 'completed'
    GROUP BY employee_id
)
SELECT e.first_name, r.rev
FROM employee_revenue r
JOIN employees e ON e.employee_id = r.employee_id
WHERE r.rev > 10000;
```

### Window Functions

Window functions compute a value *across a set of related rows* while keeping every row in the output — no collapsing. The `OVER` clause defines the "window": `PARTITION BY` splits rows into groups, `ORDER BY` inside the window defines sequence for ranking and running calculations.

```sql
SELECT
    first_name,
    department_id,
    salary,
    -- Ranking within each department:
    ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rn,  -- 1,2,3,4 (no ties)
    RANK()       OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk, -- ties share rank, gaps after
    DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS dr,  -- ties share rank, no gaps
    -- Compare with previous row:
    LAG(salary)  OVER (PARTITION BY department_id ORDER BY hired_at) AS prev_hire_salary,
    LEAD(salary) OVER (PARTITION BY department_id ORDER BY hired_at) AS next_hire_salary,
    -- Running total:
    SUM(salary)  OVER (PARTITION BY department_id ORDER BY hired_at) AS running_payroll,
    -- Plain aggregate against the whole partition:
    AVG(salary)  OVER (PARTITION BY department_id) AS dept_avg_salary
FROM employees;
```

Ranks with two people tied at the top illustrate the difference:

| Row value | ROW_NUMBER | RANK | DENSE_RANK |
|---|---|---|---|
| 100 | 1 | 1 | 1 |
| 100 | 2 | 1 | 1 |
| 90 | 3 | 3 | 2 |
| 80 | 4 | 4 | 3 |

A canonical use case — "latest record per entity," which appears in every ETL job and feature pipeline:

```sql
WITH ranked AS (
    SELECT o.*,
           ROW_NUMBER() OVER (PARTITION BY customer_name ORDER BY ordered_at DESC) AS rn
    FROM orders o
)
SELECT * FROM ranked WHERE rn = 1;   -- most recent order per customer
```

**PARTITION BY vs GROUP BY** — the distinction everyone must internalize:

| | GROUP BY | Window `PARTITION BY` |
|---|---|---|
| Output rows | One row per group | All input rows preserved |
| Purpose | Aggregate/collapse data | Annotate rows with group-level values |
| Combine with detail columns? | No (only keys + aggregates) | Yes — row detail and aggregate side by side |
| Can filter groups? | `HAVING` | Wrap in CTE and filter on the window result |

### CASE WHEN

Conditional logic inside a query — the SQL `if/else`:

```sql
SELECT
    first_name,
    CASE
        WHEN salary >= 120000 THEN 'senior'
        WHEN salary >= 80000  THEN 'mid'
        ELSE 'junior'
    END AS level,
    -- CASE inside an aggregate = "conditional aggregation" (pivot-lite):
    COUNT(CASE WHEN status = 'refunded' THEN 1 END) AS refunds
FROM employees e
LEFT JOIN orders o ON o.employee_id = e.employee_id
GROUP BY first_name, salary;
```

### String, Date, and Utility Functions

Names vary by dialect (the examples below are PostgreSQL-flavored); the concepts are universal.

```sql
SELECT
    UPPER(first_name)                     AS shouty_name,
    LEFT(customer_name, 3)                AS cust_prefix,
    COALESCE(bonus, 0)                    AS bonus_or_zero,   -- first non-NULL argument
    CAST(salary AS INTEGER)               AS salary_int,       -- explicit type conversion
    DATE_TRUNC('month', ordered_at)       AS order_month,      -- bucket timestamps to month start
    ordered_at::date                      AS order_day,        -- Postgres cast shorthand
    ordered_at - INTERVAL '30 days'       AS thirty_days_ago
FROM employees e
JOIN orders o ON o.employee_id = e.employee_id;
-- Equivalents elsewhere: BigQuery DATE_TRUNC is the same; MySQL uses DATE_FORMAT;
-- Snowflake shares DATE_TRUNC. Always check your dialect's date functions.
```

### UNION vs UNION ALL

`UNION` stacks two result sets and **removes duplicates** (requires a sort/dedup pass); `UNION ALL` stacks them as-is. Default to `UNION ALL` — it is faster and usually what you intend. Use `UNION` only when deduplication is genuinely required.

```sql
SELECT employee_id, 'employee' AS source FROM employees
UNION ALL
SELECT employee_id, 'has_orders' AS source FROM orders;
```

### INSERT, UPDATE, DELETE

```sql
INSERT INTO departments (department_id, name, location)
VALUES (1, 'Engineering', 'Berlin');

UPDATE employees
SET salary = salary * 1.05,
    updated_at = CURRENT_TIMESTAMP
WHERE department_id = 1;          -- never UPDATE without WHERE unless you mean it

DELETE FROM orders
WHERE status = 'pending'
  AND ordered_at < CURRENT_DATE - INTERVAL '1 year';
```

Safety habit: run the `WHERE` clause as a `SELECT` first to preview affected rows, and wrap destructive changes in a transaction (`BEGIN; ... COMMIT;` or `ROLLBACK;`).

### CREATE VIEW

A **view** is a saved query that behaves like a table — it stores logic, not data (a *materialized view* does store data and must be refreshed). Views give downstream users a clean, stable interface over messy raw tables.

```sql
CREATE VIEW v_completed_orders AS
SELECT order_id, employee_id, customer_name, amount, ordered_at
FROM orders
WHERE status = 'completed';

SELECT * FROM v_completed_orders WHERE amount > 500;
```

### Indexes

An **index** is an auxiliary data structure (usually a B-tree) that lets the database find rows by the indexed column without scanning the whole table — like a book's index versus reading every page. Indexes speed up reads on filtered/joined columns but cost storage and slow down writes (every insert must also update the index).

```sql
CREATE INDEX idx_orders_employee ON orders (employee_id);
CREATE INDEX idx_orders_ordered_at ON orders (ordered_at);
```

Indexes help when: you filter or join on the column frequently, and the table is large. They do not help when: the table is tiny, the column has few distinct values (e.g., a boolean), or your `WHERE` wraps the column in a function — `WHERE DATE(ordered_at) = '2024-01-01'` defeats the index on `ordered_at`; write `WHERE ordered_at >= '2024-01-01' AND ordered_at < '2024-01-02'` instead.

### EXPLAIN Basics

`EXPLAIN` shows the planner's execution plan; `EXPLAIN ANALYZE` actually runs the query and reports real timings.

```sql
EXPLAIN ANALYZE
SELECT * FROM orders WHERE employee_id = 42;
-- Look for: "Seq Scan" on a big table (full scan — maybe add an index)
-- vs "Index Scan using idx_orders_employee" (good).
-- Also check estimated rows vs actual rows: huge gaps mean stale statistics.
```

### Anti-Patterns

```sql
-- 1. SELECT * in production: pulls unneeded columns, breaks when schema changes,
--    and is brutal in columnar warehouses where you pay per column scanned.
SELECT * FROM orders;                                   -- avoid in real code

-- 2. NOT IN with a nullable subquery: if the subquery returns ANY NULL,
--    the whole filter evaluates to UNKNOWN for every row -> zero results.
SELECT * FROM employees
WHERE employee_id NOT IN (SELECT manager_id FROM employees WHERE manager_id IS NOT NULL);
-- Safer: use NOT EXISTS, which is NULL-proof:
SELECT * FROM employees e
WHERE NOT EXISTS (SELECT 1 FROM employees m WHERE m.manager_id = e.employee_id);

-- 3. Functions on indexed columns in WHERE (see Indexes above) kill index usage.
```

### Realistic Multi-CTE Analytics Query

Monthly revenue per department with month-over-month change — the kind of query behind a real dashboard. Note the layered CTE structure: each step is independently testable.

```sql
WITH completed_orders AS (
    -- Layer 1: clean base data at order grain
    SELECT o.employee_id, o.amount,
           DATE_TRUNC('month', o.ordered_at) AS order_month
    FROM orders o
    WHERE o.status = 'completed'
),
monthly_dept_revenue AS (
    -- Layer 2: aggregate to month x department grain
    SELECT d.name AS department,
           c.order_month,
           SUM(c.amount) AS revenue
    FROM completed_orders c
    JOIN employees e ON e.employee_id = c.employee_id
    JOIN departments d ON d.department_id = e.department_id
    GROUP BY d.name, c.order_month
),
with_change AS (
    -- Layer 3: window functions for MoM comparison
    SELECT department,
           order_month,
           revenue,
           LAG(revenue) OVER (PARTITION BY department ORDER BY order_month) AS prev_month_revenue
    FROM monthly_dept_revenue
)
SELECT department,
       order_month,
       revenue,
       ROUND(100.0 * (revenue - prev_month_revenue) / NULLIF(prev_month_revenue, 0), 1) AS mom_pct_change
       -- NULLIF prevents division by zero on a department's first month
FROM with_change
ORDER BY order_month DESC, revenue DESC;
```

## Role-Specific Applications

### For Data Engineers

SQL is a primary implementation language for data engineering, whether authored directly or managed through tools such as dbt.

**Incremental loads.** When the source and correctness requirements allow it, process changed rows instead of rebuilding the full table. A **watermark** column (usually `updated_at`) defines the boundary. Use an overlap window so equal timestamps and slightly late records are not missed, then deduplicate or upsert by a stable key:

```sql
-- PostgreSQL example: reread a one-hour overlap, then merge/upsert these rows.
SELECT *
FROM staging.orders
WHERE updated_at >= (
    SELECT COALESCE(
        MAX(updated_at) - INTERVAL '1 hour',
        TIMESTAMP '1970-01-01 00:00:00'
    )
    FROM warehouse.orders_daily
);
```

**Idempotent merges/upserts.** A pipeline is *idempotent* if rerunning it produces the same result — essential because pipelines fail and get retried. Blind `INSERT` duplicates data on retry; upserts do not:

```sql
-- PostgreSQL / SQLite: insert, or update on key conflict
INSERT INTO employees (employee_id, first_name, salary, updated_at)
VALUES (7, 'Ada', 135000, CURRENT_TIMESTAMP)
ON CONFLICT (employee_id)
DO UPDATE SET salary     = EXCLUDED.salary,
              updated_at = EXCLUDED.updated_at;

-- Snowflake / BigQuery / Redshift: MERGE
MERGE INTO employees t
USING staging_employees s ON t.employee_id = s.employee_id
WHEN MATCHED THEN UPDATE SET salary = s.salary, updated_at = s.updated_at
WHEN NOT MATCHED THEN INSERT (employee_id, first_name, salary, updated_at)
                     VALUES (s.employee_id, s.first_name, s.salary, s.updated_at);
```

**Data quality checks in SQL.** Cheap assertions that run in CI before data is published:

```sql
-- Should return 0 rows: uniqueness check
SELECT employee_id, COUNT(*) FROM employees GROUP BY employee_id HAVING COUNT(*) > 1;
-- Should return 0 rows: null check on a required column
SELECT * FROM employees WHERE department_id IS NULL;
-- Should return 0 rows: referential integrity / orphan check
SELECT o.* FROM orders o
LEFT JOIN employees e ON e.employee_id = o.employee_id
WHERE e.employee_id IS NULL;
```

### For AI Engineers

Training data is assembled with SQL; feature correctness is a SQL problem before it is a modeling problem.

**Feature extraction.** One row per training example, features as columns — exactly the grain discipline from the joins section:

```sql
-- Training set: one row per employee, features aggregated from orders
SELECT
    e.employee_id,
    e.salary,
    COUNT(o.order_id)                                    AS lifetime_orders,
    COALESCE(SUM(o.amount), 0)                           AS lifetime_revenue,
    AVG(o.amount)                                        AS avg_order_value,
    MAX(o.ordered_at)                                    AS last_order_at,
    -- time-based window feature: revenue in trailing 90 days per employee
    SUM(o.amount) FILTER (WHERE o.ordered_at >= CURRENT_DATE - INTERVAL '90 days') AS revenue_90d
    -- (MySQL lacks FILTER; use SUM(CASE WHEN ... THEN amount ELSE 0 END))
FROM employees e
LEFT JOIN orders o ON o.employee_id = e.employee_id
WHERE e.hired_at < '2024-01-01'                          -- point-in-time cutoff: no future data
GROUP BY e.employee_id, e.salary;
```

**Avoiding train/serve skew.** Skew happens when features are computed one way for training and another way at inference. Defenses: define each feature's SQL *once* (a versioned view or dbt model) and reuse it in both paths; stamp training sets with the feature-query version and snapshot date; and enforce **point-in-time correctness** — every feature must be computable using only data available before the prediction timestamp, or you have leakage.

### For Data Scientists

**Exploratory analysis** starts with shape checks: `COUNT(*)`, `MIN/MAX` on dates, `COUNT(DISTINCT ...)` on keys, and distribution queries (`GROUP BY status` counts). Five queries in SQL usually answer "is this table what I think it is?" faster than loading it anywhere.

**Cohort analysis** — grouping users by when they started, then tracking behavior over time:

```sql
-- GoogleSQL (BigQuery); date functions differ across database engines.
WITH first_purchase AS (
    SELECT customer_name, DATE_TRUNC(DATE(MIN(ordered_at)), MONTH) AS cohort_month
    FROM orders
    WHERE status = 'completed'
    GROUP BY customer_name
),
activity AS (
    SELECT f.cohort_month,
           DATE_DIFF(DATE_TRUNC(DATE(o.ordered_at), MONTH), f.cohort_month, MONTH) AS months_since,
           COUNT(DISTINCT o.customer_name) AS active_customers
    FROM first_purchase f
    JOIN orders o ON o.customer_name = f.customer_name
    WHERE o.status = 'completed'
    GROUP BY f.cohort_month, months_since
)
SELECT cohort_month, months_since, active_customers
FROM activity
ORDER BY cohort_month, months_since;
-- Pivot the result (months as columns) for the classic cohort retention triangle.
```

**Funnel analysis** — measuring conversion between sequential steps with conditional aggregation:

```sql
SELECT
    COUNT(DISTINCT user_id)                                           AS visitors,
    COUNT(DISTINCT CASE WHEN step = 'signup' THEN user_id END)        AS signups,
    COUNT(DISTINCT CASE WHEN step = 'purchase' THEN user_id END)      AS purchasers,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN step = 'purchase' THEN user_id END)
                / NULLIF(COUNT(DISTINCT user_id), 0), 1)              AS visit_to_purchase_pct
FROM events
WHERE event_date = DATE '2024-06-01';
```

**Sampling** for quick iteration:

```sql
-- PostgreSQL: the number is a percentage.
SELECT * FROM orders TABLESAMPLE SYSTEM (1);

-- GoogleSQL (BigQuery): PERCENT is required.
SELECT * FROM orders TABLESAMPLE SYSTEM (1 PERCENT);

-- Portable fallback: ORDER BY RANDOM() LIMIT 10000  (slow on huge tables -- scans & sorts)
```

**When to switch to pandas:** pull the query result into a DataFrame when Python's statistical, modeling, reshaping, or visualization libraries are the better tool. Usually push selective filtering, joining, and aggregation into the database first. If the reduced result fits comfortably in memory, hand it to pandas; if not, keep the work in the database or use a distributed engine.

## Common Pitfalls and Best Practices

1. **NULL traps.** `NULL = NULL` is not true; `NOT IN` with NULLs returns nothing; `COUNT(col)` skips NULLs; arithmetic with NULL yields NULL. Use `IS NULL`, `NOT EXISTS`, `COALESCE`, and `NULLIF` deliberately.
2. **Join fan-out double counting.** Joining one-to-many tables before aggregating inflates sums. Check result grain, aggregate first, join after. When in doubt, `COUNT(*)` before and after the join and explain any multiplication.
3. **Implicit casting.** The engine silently converts types (`'123' = 123`, timestamp vs date comparisons). This hides bugs and can disable indexes. Compare like with like; cast explicitly.
4. **SELECT \* in production.** Wastes I/O (especially columnar warehouses, which charge per column scanned), leaks schema changes into downstream code, and obscures intent. Name your columns.
5. **Functions on filtered columns.** `WHERE UPPER(email) = 'A@B.COM'` and `WHERE DATE(ordered_at) = ...` defeat indexes. Rewrite as range conditions or use a functional index.
6. **Filtering LEFT JOINs in WHERE.** A `WHERE` condition on the right table's columns silently converts your LEFT JOIN into an INNER JOIN. Put the condition in the `ON` clause.
7. **Formatting conventions.** Consistent style makes complex queries reviewable: uppercase keywords, one column per line, leading commas (easy to comment out lines), CTEs stacked top-to-bottom, meaningful aliases:

```sql
SELECT e.first_name
     , e.last_name
     , SUM(o.amount) AS revenue
FROM employees e
JOIN orders o
  ON o.employee_id = e.employee_id
WHERE o.status = 'completed'
GROUP BY e.first_name
       , e.last_name
HAVING SUM(o.amount) > 10000
ORDER BY revenue DESC;
```

## Go Deeper

- [Mode SQL Tutorial](https://mode.com/sql-tutorial/) — well-structured, analytics-focused course from basics through window functions, with a live query editor.
- [SQLBolt](https://sqlbolt.com) — interactive, bite-sized lessons ideal for absolute beginners; exercises run in the browser.
- [PostgreSQL Official Tutorial](https://www.postgresql.org/docs/current/tutorial.html) — authoritative walkthrough from the source; the reference for the dialect you will most often meet.
- [Use The Index, Luke](https://use-the-index-luke.com) — the definitive free guide to indexing and query performance across databases.
- [PostgreSQL Window Functions Documentation](https://www.postgresql.org/docs/current/tutorial-window.html) — precise, example-driven reference for `OVER`, frames, and ranking functions.
- [LeetCode Database Problems](https://leetcode.com/problemset/database/) — interview-grade SQL problems with a built-in judge; great for deliberate practice.
- [HackerRank SQL](https://www.hackerrank.com/domains/sql) — graded SQL challenges from basic SELECTs to advanced joins and aggregations.
- [SQL for Data Scientists by Renee M. P. Teate](https://www.wiley.com/en-us/SQL+for+Data+Scientists:+A+Beginner%27s+Guide+for+Building+Datasets+for+Analysis-p-9781119669364) — book focused on building analysis-ready datasets, bridging SQL and data science workflows.

## Practice Checklist

- [ ] Write a `SELECT` with `WHERE`, `ORDER BY`, and `LIMIT` against a real table, choosing columns explicitly (no `SELECT *`).
- [ ] Demonstrate the difference between `COUNT(*)`, `COUNT(col)`, and `COUNT(DISTINCT col)` on data containing NULLs.
- [ ] Use `GROUP BY` with `HAVING`, and explain why a given condition belongs in `WHERE` versus `HAVING`.
- [ ] Write INNER, LEFT, and FULL OUTER joins; predict and verify the row counts of each.
- [ ] Trigger and diagnose join fan-out (join two one-to-many tables, observe inflated `SUM`), then fix it by pre-aggregating.
- [ ] Convert a nested-subquery report into layered CTEs and compare readability.
- [ ] Use `ROW_NUMBER` to select the most recent record per entity, and `LAG` to compute a period-over-period change.
- [ ] Reproduce the `NOT IN`-with-NULLs empty-result bug and rewrite it safely with `NOT EXISTS`.
- [ ] Write an idempotent upsert (`INSERT ... ON CONFLICT` or `MERGE`) and verify rerunning it changes nothing.
- [ ] Run `EXPLAIN ANALYZE` on a slow query, identify a sequential scan, add an index, and measure the improvement.

---

# Engineering Best Practices

## What It Is and Why It Matters

Code that works locally can still fail when it runs unattended, processes unfamiliar data, or moves to a different environment. Production code needs to leave enough evidence for someone to determine what happened, where it failed, and why.

Engineering practices make software observable, predictable under failure, maintainable by other people, and subject to repeatable checks. This chapter focuses on five of those practices: logging, exception handling, modular design, naming and style, and testing.

In data and AI systems, silent data corruption may be harder to detect than a crash, preprocessing defects can invalidate model results, and notebook-only work is difficult to reproduce. The practices here help turn exploratory code into work that can be reviewed, operated, and maintained.

## Core Concepts

The five pillars each defend against a distinct class of failure:

1. **Observability via logging.** When a batch job fails, or worse, *silently produces wrong numbers*, logs are an important source of evidence alongside metrics and traces. A well-instrumented pipeline tells you what it read, what it wrote, how many rows it rejected, and why — without anyone rerunning it under a debugger.
2. **Failure management via exceptions.** Errors are inevitable: networks flake, files are malformed, APIs rate-limit you. Engineering means deciding, in advance, which failures to catch and recover from, which to retry, and which should halt the program immediately with a clear message.
3. **Maintainability via modular design.** Small, single-purpose functions organized into well-named modules can be tested, reused, and replaced independently. A large monolith makes each of those activities harder.
4. **Readability via naming and style.** Code is repeatedly read and revised by reviewers, teammates, and future you. Names and formatting are the user interface of your source code.
5. **Correctness via testing.** Tests are executable specifications. They provide repeatable evidence for the behaviors and cases they cover, and they detect regressions after refactors, dependency upgrades, and "harmless" one-line changes.

These pillars reinforce each other. Modular code is testable code. Tested code can be refactored confidently into cleaner modules. Good logging depends on good naming so that log messages are searchable. Master them as a set, not as isolated habits.

## Hands-On Essentials

### Logging

`print()` is fine for a quick notebook check, but it is a dead end in real systems: prints cannot be turned off without editing code, they carry no severity, no timestamp, no source location, and they go to stdout where they mix with actual program output. The `logging` module in the Python standard library solves all of this. A **logger** is a named channel you emit records through; each record has a **level** indicating severity; **handlers** route records to destinations (console, file, network); **formatters** control what each record looks like.

| Level | Numeric value | Use it for |
|---|---|---|
| `DEBUG` | 10 | Detailed diagnostics useful only when hunting a bug (e.g., "parsed config: {...}") |
| `INFO` | 20 | Normal progress milestones (e.g., "loaded 1.2M rows from s3://...") |
| `WARNING` | 30 | Something unexpected but recoverable (e.g., "37 rows rejected: missing user_id") |
| `ERROR` | 40 | An operation failed; the program continues but something is wrong |
| `CRITICAL` | 50 | The program cannot continue (e.g., "database unreachable, aborting") |

Two ways to configure logging you will see everywhere:

- `logging.basicConfig(level=...)` — configures the *root* logger. Fine for small scripts and CLI entry points.
- `logging.getLogger(__name__)` — creates a logger named after the current module. This is the correct pattern for **library code**, because it lets the *application* decide levels and handlers while your module just emits records under a hierarchical name like `mypackage.etl.loader`.

```python
import logging

# Library module pattern: never call basicConfig() inside a library.
logger = logging.getLogger(__name__)

def transform(records: list[dict]) -> list[dict]:
    """Uppercase the 'name' field of each record; skip malformed ones."""
    cleaned = []
    for rec in records:
        if "name" not in rec:
            # Structured mindset: message + key=value context, so logs
            # are grep-able and machine-parseable.
            logger.warning("record rejected reason=missing_name record_id=%s",
                           rec.get("id", "unknown"))
            continue
        rec["name"] = rec["name"].strip().title()
        cleaned.append(rec)
    logger.info("transform complete input=%d output=%d rejected=%d",
                len(records), len(cleaned), len(records) - len(cleaned))
    return cleaned

if __name__ == "__main__":
    # Application entry point owns the configuration.
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    transform([{"id": 1, "name": " alice "}, {"id": 2}])
```

Adopt a **structured logging mindset**: instead of prose like `"Rejected a record because name was missing"`, emit `record rejected reason=missing_name record_id=42`. In production these often become JSON (libraries like `structlog` or a JSON formatter do this) so log platforms can index and alert on fields.

When an exception occurs, use `logger.exception(...)` inside the `except` block — it automatically attaches the full traceback, which is the single most valuable artifact for debugging:

```python
import logging
logger = logging.getLogger(__name__)

def load_config(path: str) -> dict:
    import json
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        logger.exception("config load failed path=%s", path)  # includes traceback
        raise  # re-raise so callers still see the failure
```

For local or on-host services that own log files, use `logging.handlers.RotatingFileHandler` (rotate by size) or `TimedRotatingFileHandler` (rotate by time) so those files do not fill the disk. Containerized services usually write to standard output and error and let the platform collect and rotate logs. Finally, set a **level policy** for pipelines: `INFO` for row counts in/out, rejects, and timing; `WARNING` for recoverable data anomalies; `ERROR` for failed stages; reserve `DEBUG` for development. If everything is `INFO`, nothing is.

### Exceptions

An **exception** is an object Python raises when an operation cannot complete; if nothing catches it, the program terminates with a traceback. Exception handling is the discipline of deciding where failures are *caught*, *recovered from*, *wrapped*, or *allowed to propagate*.

```python
def divide(a: float, b: float) -> float:
    """Divide a by b, demonstrating the full try/except/else/finally shape."""
    try:
        result = a / b          # code that might fail
    except ZeroDivisionError as exc:
        # Catch SPECIFIC exceptions. A bare `except:` also swallows
        # KeyboardInterrupt and SystemExit — never use it.
        raise ValueError(f"divide: denominator must be non-zero, got {b!r}") from exc
    else:
        # Runs only if NO exception was raised in the try block.
        return result
    finally:
        # ALWAYS runs — for cleanup like closing handles. (No-op here,
        # shown for completeness.)
        pass
```

Key rules:

- **Catch specific exceptions where you can recover.** `except (OSError, KeyError) as exc:` is preferable to a blanket catch. A broad `except Exception:` can be appropriate at a process or request boundary when it logs, translates, or cleans up before re-raising; bare `except:` also catches `KeyboardInterrupt` and `SystemExit` and is rarely appropriate.
- **Raise with informative messages.** `raise ValueError(f"expected 12 columns, got {len(row)} in file {path}:{lineno}")` — future you, reading this in an alert, should not need to reproduce the bug to understand it.
- **Chain exceptions** with `raise NewError(...) from original`. This preserves the original traceback under "The above exception was the direct cause of the following exception" so no context is lost.
- **Fail fast.** Do not catch an exception, log it, and return an empty DataFrame "to keep the pipeline going." Corrupt or missing data that silently becomes an empty result is far more dangerous than a crash.

For application-level errors, define **custom exception classes** so callers can catch *your* failure modes precisely:

```python
class PipelineError(Exception):
    """Base class for all errors raised by this pipeline."""

class SchemaError(PipelineError):
    """Raised when input data does not match the expected schema."""

def validate_schema(columns: list[str], required: set[str]) -> None:
    missing = required - set(columns)
    if missing:
        raise SchemaError(f"missing required columns: {sorted(missing)}")
```

**EAFP vs LBYL** are two error-handling philosophies. *LBYL* ("look before you leap") checks preconditions first (`if os.path.exists(p): open(p)`). *EAFP* ("easier to ask forgiveness than permission") just tries and handles failure — and is the idiomatic Python style, because checks can race with reality (the file can vanish between the check and the open):

```python
# EAFP (preferred)
try:
    with open(path) as f:
        data = f.read()
except FileNotFoundError:
    data = default_content()
```

Some failures are **transient** — network timeouts, rate limits, deadlocks — and deserve a retry with backoff (waiting longer between attempts) rather than an immediate crash:

```python
import random
import time
import logging
logger = logging.getLogger(__name__)

def call_with_retry(fn, max_attempts: int = 3, transient=(TimeoutError, ConnectionError)):
    """Call fn(), retrying on transient errors with exponential backoff + jitter."""
    for attempt in range(1, max_attempts + 1):
        try:
            return fn()
        except transient as exc:
            if attempt == max_attempts:
                logger.error("giving up after %d attempts: %s", attempt, exc)
                raise
            wait = (2 ** attempt) + random.uniform(0, 1)  # 2s, 4s, 8s-ish
            logger.warning("attempt %d failed (%s); retrying in %.1fs",
                           attempt, exc, wait)
            time.sleep(wait)
```

In production, prefer the battle-tested `tenacity` library over hand-rolled retries — but understand the pattern above, because `tenacity` is exactly this, generalized.

### Modular Design

**Modular design** means organizing code into small units — functions, modules, packages — each with a single, well-defined responsibility and a narrow interface. The payoff: each unit can be understood, tested, and replaced in isolation.

A useful design rule is that **functions do one thing**. A function named `load_transform_and_upload(df)` combines three responsibilities; splitting them makes each part independently testable. Prefer **pure functions** where practical: their output depends only on their arguments, with no **side effects** such as I/O, global-state mutation, or network calls. Keep side effects at clear system boundaries.

```python
# Pure: easy to test, no I/O, no globals.
def normalize_amounts(amounts: list[float], rate: float) -> list[float]:
    """Convert amounts using an exchange rate, rounding to 2 decimals."""
    return [round(a * rate, 2) for a in amounts]

# Impure: does I/O. Keep these thin; they orchestrate pure functions.
def run_pipeline(in_path: str, out_path: str, rate: float) -> None:
    amounts = read_amounts(in_path)          # IO in
    converted = normalize_amounts(amounts, rate)  # pure logic
    write_amounts(converted, out_path)       # IO out
```

A standard **src layout** for a data pipeline project separates configuration, logic, and I/O:

```text
my_pipeline/
├── pyproject.toml            # dependencies + packaging metadata
├── README.md
├── config/
│   └── settings.yaml         # environment-specific config, NOT in code
├── src/
│   └── my_pipeline/
│       ├── __init__.py
│       ├── config.py         # loads settings.yaml into typed objects
│       ├── io/
│       │   ├── __init__.py
│       │   ├── readers.py    # all data input lives here
│       │   └── writers.py    # all data output lives here
│       ├── transforms.py     # pure transformation functions
│       ├── quality.py        # validation / data quality checks
│       └── main.py           # thin orchestration entry point
└── tests/
    ├── test_transforms.py
    └── test_quality.py
```

Three supporting rules:

- **Separate config, logic, and I/O.** Connection strings, bucket names, and thresholds live in config files or environment variables, never hardcoded. Logic functions receive them as arguments. This is a light form of **dependency injection**: instead of a function creating its own database connection internally, pass the connection (or a client object) in as a parameter — which also makes it trivial to substitute a fake in tests.
- **Avoid circular imports** (module A imports B, B imports A). They usually signal that shared code should move to a third, lower-level module, or that an import should happen inside a function rather than at module top.
- **Use the `__main__` guard** so a file can be both an importable library and a runnable script:

```python
def main() -> None:
    ...  # parse args, wire dependencies, call pipeline

if __name__ == "__main__":
    # Runs only when executed directly (`python main.py`),
    # not when another module does `import main`.
    main()
```

The broader principle: **write libraries, wrap them in scripts.** All real logic belongs in importable, testable functions; the script at the top is a thin adapter that parses arguments, configures logging, and calls the library.

### Naming and Code Style

**PEP 8** is Python's official style guide. Its essentials: 4-space indentation; at most two blank lines between top-level definitions; imports at the top of the file in the order stdlib → third-party → local; spaces around operators; and a soft line-length limit (88 with `black`, 79 in classic PEP 8). You do not need to memorize it — formatters enforce it — but you should read it once.

Naming conventions:

| Kind | Convention | Example |
|---|---|---|
| Functions, variables, modules | `snake_case` | `load_raw_events`, `row_count` |
| Classes | `PascalCase` | `SchemaValidator` |
| Constants | `UPPER_SNAKE_CASE` | `MAX_RETRIES = 3` |
| "Private" internals | leading underscore | `_parse_header()` |

Meaningful names are the cheapest documentation there is. Name length should scale with scope: a loop variable can be `i`; a module-level constant cannot.

| Bad | Good | Why |
|---|---|---|
| `df2` | `cleaned_orders_df` | Says what it holds and what stage it is in |
| `process(data)` | `deduplicate_by_user_id(events)` | Verbs reveal the single responsibility |
| `flag` | `is_retryable` | Booleans read as predicates |
| `tmp` | `staging_table_name` | No context-free placeholders |
| `n` | `rejected_row_count` | Units and meaning are explicit |

Conventions worth adopting mechanically:

- **Booleans read as questions:** `is_valid`, `has_header`, `should_retry`.
- **Functions are verbs** (`fetch_page`, `validate_schema`); **classes are nouns** (`InvoiceParser`); **variables are nouns** (`invoice_total`).
- Do not abbreviate unless the abbreviation is universal in the domain (`url` fine; `usr` not).

Do not format by hand. `black` (or `ruff format`) reformats code deterministically, ending all style debates; `ruff` additionally lints for bugs, unused imports, and PEP 8 violations in milliseconds. Put both in your pre-commit hooks and CI.

Finally, document public functions with **docstrings**. Google style is the most readable for data work:

```python
def resample_to_daily(events: pd.DataFrame, tz: str = "UTC") -> pd.DataFrame:
    """Aggregate event-level data to daily counts.

    Args:
        events: DataFrame with columns ``timestamp`` (datetime64) and
            ``event_type`` (str). May contain multiple rows per day.
        tz: IANA timezone name used to bucket timestamps into days.

    Returns:
        DataFrame indexed by date with one column per ``event_type``
        containing integer counts.

    Raises:
        SchemaError: If required columns are missing.
    """
```

### Testing

A **test** is a small program that runs your code with known inputs and asserts the outputs match expectations. Even analysis code benefits: the day you refactor your cleaning function, tests tell you in seconds whether the numbers still come out the same. The standard tool is **pytest**: test files are named `test_*.py`, test functions are named `test_*`, and plain `assert` statements do the checking — pytest rewrites asserts to show rich diffs on failure.

```python
# transforms.py
def apply_discount(prices: list[float], pct: float) -> list[float]:
    """Reduce each price by pct percent."""
    if not 0 <= pct <= 100:
        raise ValueError(f"pct must be in [0, 100], got {pct}")
    return [round(p * (1 - pct / 100), 2) for p in prices]

# test_transforms.py
import pytest
from transforms import apply_discount

def test_apply_discount_basic():
    assert apply_discount([100.0, 50.0], 10) == [90.0, 45.0]

def test_apply_discount_rejects_invalid_pct():
    with pytest.raises(ValueError, match="pct must be"):
        apply_discount([100.0], 150)
```

Three pytest workhorses:

- **Fixtures** build reusable setup. Declare a function with `@pytest.fixture`; tests receive its return value by naming it as a parameter.
- **`parametrize`** runs one test against many input/output pairs — ideal for edge cases.
- **`tmp_path`** is a built-in fixture giving each test a fresh temporary directory, so file-writing code can be tested without touching real files.

```python
import pandas as pd
import pytest

@pytest.fixture
def orders_df() -> pd.DataFrame:
    """Small, deterministic dataset shared by several tests."""
    return pd.DataFrame({
        "order_id": [1, 2, 2, 3],
        "amount": [10.0, 20.0, 20.0, None],
    })

@pytest.mark.parametrize("pct,expected", [
    (0,   [100.0]),
    (50,  [50.0]),
    (100, [0.0]),
])
def test_discount_edge_cases(pct, expected):
    assert apply_discount([100.0], pct) == expected

def test_write_roundtrip(tmp_path, orders_df):
    out = tmp_path / "orders.parquet"       # isolated temp dir per test
    orders_df.dropna().to_parquet(out)
    assert out.exists()
```

For code that calls external services (APIs, S3, databases), do not hit the network in unit tests. Pass the boundary in as a dependency and supply a small fake. Pytest's `monkeypatch` fixture is also useful when legacy code reads a module-level object or constructs the dependency internally:

```python
def get_user_count(api_client) -> int:
    resp = api_client.get("/users/count")   # real network call in prod
    return resp.json()["count"]

def test_get_user_count():
    class FakeResponse:
        def json(self): return {"count": 42}
    class FakeClient:
        def get(self, url): return FakeResponse()
    assert get_user_count(FakeClient()) == 42
```

For pandas code, never compare DataFrames with `==`; use the dedicated assertions, which check dtypes, index, and values and print readable diffs:

```python
from pandas.testing import assert_frame_equal

def test_dedupe_keeps_first(orders_df):
    result = dedupe_by_order_id(orders_df)
    expected = pd.DataFrame({"order_id": [1, 2, 3],
                             "amount": [10.0, 20.0, None]})
    assert_frame_equal(result.reset_index(drop=True), expected)
```

**What to test in data code:** pure transformation logic (highest value), edge cases (empty input, all-null columns, duplicates, timezone boundaries, Unicode), and schema assumptions (required columns present, dtypes correct). Run **coverage** (`pytest --cov=mypackage`) to see which lines your tests never execute — treat 100% as a signal to investigate, not a goal; a covered line can still be untested in behavior.

| | Unit tests | Integration tests |
|---|---|---|
| Scope | One function/class in isolation | Multiple components wired together |
| External deps | Faked (monkeypatch/mock) | Real or containerized (DB, S3, API) |
| Speed | Milliseconds each | Seconds to minutes |
| When they fail | Pinpoints the broken unit | Says "something in the chain broke" |
| Share of suite | Large majority | Small, high-value set |

**TDD (test-driven development)** in one paragraph: write a failing test for the behavior you want, write the minimum code to make it pass, then refactor with the test as a safety net — "red, green, refactor." You need not practice it religiously, but writing the test *first* for a bug fix (a regression test that reproduces the bug) is a habit every engineer should keep.

## Role-Specific Applications

### For Data Engineers

Pipelines are where these practices pay rent. Log row counts at every stage boundary — `stage=clean input=150000 output=148320 rejected=1680 reason_breakdown={...}` — so a silent data drop is visible in a dashboard, not discovered by a downstream analyst. Design transformations to be **idempotent**: rerunning the same batch produces the same result (e.g., upsert by natural key rather than blind append), because retries after partial failure are a fact of life. Your test suite should include **data quality tests**, not just code tests: assertions that columns are non-null, unique, within range, and referentially intact. Frameworks like **Great Expectations** (or Pandera, dbt tests) let you declare these expectations as configuration and run them as pipeline gates. Structure the pipeline itself as modular stages — extract, validate, transform, load — each a separately testable function, orchestrated by a thin `main`.

### For AI Engineers

The most consequential bugs in ML systems live in **preprocessing code**, not in models. Unit-test tokenizers, feature encoders, and label mappings against hand-checked examples; a silent off-by-one in a feature pipeline degrades the model with no traceback. Treat **prompt templates** as code: snapshot-test that rendering a template with given variables produces the exact expected string, so a careless edit cannot change production prompts unnoticed. Build **golden datasets** — small, versioned, human-verified input/output pairs — and run model or chain evaluations against them in CI to catch regressions after model swaps or prompt changes. Log inference metadata with the structured mindset: `model=gpt-x latency_ms=842 prompt_tokens=512 completion_tokens=128 cost_usd=0.0031` — this is the raw material for cost control, latency SLOs, and quality debugging.

### For Data Scientists

The transition from notebook to production is the transition from cells to functions. When an analysis matters, extract the logic out of notebook cells into a module of small, pure functions, add a handful of pytest tests around the ones that compute numbers, and rerun the notebook *against the module*. Add **assert-based sanity checks** directly in EDA — `assert df["user_id"].is_unique`, `assert df["price"].min() >= 0`, `assert len(df) > 1000` — so broken assumptions fail loudly at the cell where they break, rather than quietly poisoning a chart three cells later. When someone questions a result from last quarter, **regression tests** on your data assumptions and key computed aggregates are what let you reproduce the number with confidence instead of archaeology.

## Common Pitfalls and Best Practices

- **Bare `except:`.** Swallows `KeyboardInterrupt`, `SystemExit`, and every bug you did not predict. Always catch the most specific exception class you can; let the rest crash loudly.
- **Print-debugging in production.** Plain prints do not provide standard levels, structured fields, or consistent routing. Use the logging module for operational messages and configure handlers at the application entry point.
- **The 500-line function.** If you cannot name what a function does without "and", it is several functions. Split by responsibility until each piece fits in your head and in a unit test.
- **God files.** A single `utils.py` or 3,000-line `pipeline.py` where everything imports everything is unmaintainable. Organize by domain (io, transforms, quality), not by "helpers".
- **Happy-path-only test suites.** Tests that use only valid data cover too little of the behavior. Include empty inputs, nulls, duplicates, boundary values, and exception paths.
- **Mocking everything.** If the test mocks the database, the filesystem, and half your own functions, it tests your mocks. Mock only true external boundaries (network, cloud services); use real objects (and fixtures like `tmp_path` or in-memory SQLite) for everything else.
- **Logging secrets and PII.** Passwords, tokens, and personal data in logs are a compliance incident. Log identifiers and counts, not payloads.
- **Style by hand.** Arguing about formatting in code review is a waste of senior attention. Adopt `black`/`ruff`, enforce in CI, and never discuss whitespace again.

## Go Deeper

- [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/) — the official, surprisingly readable foundation of Python style.
- [Python Logging HOWTO](https://docs.python.org/3/howto/logging.html) — the standard library's own tutorial, from `basicConfig` to handlers and formatters.
- [pytest documentation](https://docs.pytest.org/) — authoritative reference for fixtures, parametrize, markers, and plugins.
- [Real Python — testing and code-quality tutorials](https://realpython.com) — practical, example-driven articles on pytest, mocking, and logging.
- [Clean Code by Robert C. Martin (publisher page)](https://www.oreilly.com/library/view/clean-code-a/9780136083238/) — the classic on naming, functions, and the craftsman's mindset.
- [The Pragmatic Programmer (pragprog.com)](https://pragprog.com) — Hunt and Thomas on DRY, orthogonality, and engineering judgment; the 20th-anniversary edition is the one to get.
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) — a battle-tested, opinionated corporate standard; excellent docstring and naming guidance.
- [Ruff documentation](https://docs.astral.sh/ruff/) — the fast linter/formatter that has become the modern default; configure it once, benefit forever.

## Practice Checklist

- [ ] Replace every `print()` in one existing script with appropriately-leveled `logging` calls using `getLogger(__name__)`.
- [ ] Configure an entry point with `logging.basicConfig` including timestamps and module names; log row counts in/out for a transformation.
- [ ] Use `logger.exception` inside an `except` block and confirm the traceback appears in the output.
- [ ] Find a broad or bare `except` in your code (or write one deliberately) and narrow it to specific exception classes with an informative re-raised message.
- [ ] Write a retry-with-backoff wrapper for a flaky function and test it with a fake that fails twice then succeeds.
- [ ] Refactor one long function into three single-purpose functions; move I/O to the edges so the core logic is pure.
- [ ] Add an `if __name__ == "__main__":` guard to a script and verify it can also be imported without side effects.
- [ ] Install `ruff`, run `ruff check` and `ruff format` on a project, and fix every naming/style violation it reports.
- [ ] Write five pytest tests for one transformation function: happy path, empty input, nulls, an invalid-input exception, and a pandas `assert_frame_equal` case.
- [ ] Fake one external API or file boundary through dependency injection or `monkeypatch`, then run `pytest --cov` and inspect which lines remain untested.
