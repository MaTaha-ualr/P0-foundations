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

<!-- chapter-nav:start -->
---

[← Previous: SQL](08-sql.md) · [Contents](../README.md)
<!-- chapter-nav:end -->
