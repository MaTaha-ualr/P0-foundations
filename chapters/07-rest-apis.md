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

<!-- chapter-nav:start -->
---

[← Previous: pandas, boto3 & AWS CLI](06-pandas-aws.md) · [Contents](../README.md) · [Next: SQL →](08-sql.md)
<!-- chapter-nav:end -->
