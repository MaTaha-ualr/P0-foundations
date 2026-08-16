# P0 Foundations Deep Dive

A Bitbucket-ready engineering guide for data engineers, AI engineers, and data scientists. The chapter files are the editable source of truth, while the compiled guide provides a single document for reading and search.

## Start Here

- [Read the complete guide](guide/p0-foundations-guide.md)
- [Read the introduction and learning routes](chapters/00-introduction.md)
- Choose a chapter from the table below.

| Chapter | Topic |
|---:|---|
| 0 | [Introduction and learning routes](chapters/00-introduction.md) |
| 1 | [Agile Basics & Jira](chapters/01-agile-jira.md) |
| 2 | [IDEs and Code Editors](chapters/02-ides-editors.md) |
| 3 | [Linux, Shell & Bash](chapters/03-linux-shell.md) |
| 4 | [Git & Bitbucket](chapters/04-git-bitbucket.md) |
| 5 | [Python: Typing, Async & Pydantic](chapters/05-python.md) |
| 6 | [pandas, boto3 & the AWS CLI](chapters/06-pandas-aws.md) |
| 7 | [REST APIs, JSON & Secrets Management](chapters/07-rest-apis.md) |
| 8 | [SQL](chapters/08-sql.md) |
| 9 | [Engineering Best Practices](chapters/09-engineering-practices.md) |

## Repository Layout

```text
.
├── chapters/                 # Canonical, editable chapter sources
├── guide/                    # Compiled all-in-one Markdown guide
├── tools/                    # Build and validation scripts (standard library only)
├── bitbucket-pipelines.yml   # Bitbucket CI validation
├── CONTRIBUTING.md           # Editing and review workflow
└── README.md                 # Repository entry point
```

Do not edit the compiled guide directly. Edit a file in `chapters/`, then rebuild it:

```bash
python tools/build_guide.py
python tools/validate_docs.py
python tools/build_guide.py --check
```

The default Bitbucket Pipeline runs the same validation on every pushed branch.

## Publish to Bitbucket Cloud

Create an empty Bitbucket Cloud repository, then connect this local `main` branch. SSH is the cleanest interactive setup:

```bash
git remote add origin git@bitbucket.org:<workspace>/<repository>.git
git push -u origin main
```

For HTTPS, use your Bitbucket username and a narrowly scoped API token through Git's credential helper; do not put the token in the remote URL or a committed file. After the first push, set `main` as the main branch, enable the pipeline, add branch permissions, and require pull-request review according to your workspace plan.

## Scope and Ownership

This repository contains learning material, examples, and repository automation. It does not contain production credentials or a license grant. Choose and add a `LICENSE` file before distributing the material beyond the intended Bitbucket workspace.
