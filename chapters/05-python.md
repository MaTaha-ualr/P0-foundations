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

<!-- chapter-nav:start -->
---

[← Previous: Git & Bitbucket](04-git-bitbucket.md) · [Contents](../README.md) · [Next: pandas, boto3 & AWS CLI →](06-pandas-aws.md)
<!-- chapter-nav:end -->
