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

<!-- chapter-nav:start -->
---

[← Previous: Python](05-python.md) · [Contents](../README.md) · [Next: REST APIs, JSON & Secrets →](07-rest-apis.md)
<!-- chapter-nav:end -->
