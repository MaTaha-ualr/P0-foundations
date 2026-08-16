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

<!-- chapter-nav:start -->
---

[← Previous: Agile Basics & Jira](01-agile-jira.md) · [Contents](../README.md) · [Next: Linux, Shell & Bash →](03-linux-shell.md)
<!-- chapter-nav:end -->
