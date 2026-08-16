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

<!-- chapter-nav:start -->
---

[← Previous: Introduction](00-introduction.md) · [Contents](../README.md) · [Next: IDEs and Code Editors →](02-ides-editors.md)
<!-- chapter-nav:end -->
