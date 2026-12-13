# Pythonic Analyst Manual

*A guide for analysts working in the Python / PySpark / Snowflake stack.*

---

## Table of Contents

1. [Context](#1-context)
2. [Computer Setup](#2-computer-setup)
3. [Git](#3-git)
4. [Virtual Environments](#4-virtual-environments)
5. [Required Files](#5-required-files)
6. [Logger](#6-logger)
7. [Markdown](#7-markdown)
8. [Modularization](#8-modularization)
9. [Docstrings](#9-docstrings)
10. [PEP 8 Standard](#10-pep-8-standard)
11. [Classes](#11-classes)
12. [Static Type Checking](#12-static-type-checking)
13. [Linters](#13-linters)
14. [SQL Tips and Tricks](#14-sql-tips-and-tricks)
15. [Databases](#15-databases)
16. [Snowflake Specifics](#16-snowflake-specifics)
17. [Safely Storing Secrets](#17-safely-storing-secrets)
18. [Caching](#18-caching)
19. [Lazy vs. Eager Evaluation](#19-lazy-vs-eager-evaluation)
20. [Polars vs. Pandas](#20-polars-vs-pandas)
21. [Performance Profiling](#21-performance-profiling)
22. [Unit Testing](#22-unit-testing)
23. [Data Representation](#23-data-representation)
24. [Error Handling](#24-error-handling)
25. [Error Tracing Strategies](#25-error-tracing-strategies)
26. [Debugger](#26-debugger)
27. [Regular Expressions](#27-regular-expressions)
28. [Batching](#28-batching)
29. [Visualization Packages](#29-visualization-packages)
30. [Streamlit in Snowflake](#30-streamlit-in-snowflake)
31. [Code Review Checklist](#31-code-review-checklist)
32. [CI/CD Pipeline](#32-cicd-pipeline)
33. [Fermi Estimation / T-shirt Sizing](#33-fermi-estimation--t-shirt-sizing)
34. [Requirements Gathering](#34-requirements-gathering)
35. [Appendix](#35-appendix)
    - [A. Command Line](#a-command-line)
    - [B. Jupyter Notebooks](#b-jupyter-notebooks)
    - [C. PySpark](#c-pyspark)
    - [D. API Connections](#d-api-connections)
    - [E. Web Scraping](#e-web-scraping)
    - [F. VIM / Nano](#f-vim--nano)
    - [G. Airflow and DAGs](#g-airflow-and-dags)

---

## 1. Context

Many analytics teams are moving from SAS and Oracle to a modern
Python-first stack built on a cloud data warehouse such as Snowflake.
This manual is a practical reference for analysts working in that kind
of environment.

The tools covered here are:

- **Python** — the primary language for all analytics work
- **PySpark** — for distributed workloads on a Spark cluster
- **Snowflake** — the central data warehouse and primary query target
- **VS Code** — the standard IDE

SAS and Oracle are legacy platforms. This manual does not cover them.
If you encounter code written for those platforms, the goal is to
rewrite it in Python targeting Snowflake.

### Philosophy

Write code that a colleague can read, run, and trust. That means:

- **Readable** — clear names, docstrings, and structure
- **Reproducible** — version-controlled, environment-pinned, testable
- **Maintainable** — modular, well-logged, and reviewed before merge

Analytics code is production code. It informs real decisions. Hold it to
the same standards you would hold any other software.

---

## 2. Computer Setup

### Software Installs

Install these in order. If your organization manages software for you,
request them through its usual process.

1. **Python** — a current 3.x release
2. **VS Code** — the IDE this manual assumes
3. **Git** — version control (see [Section 3](#3-git))
4. **A Git host account** — GitLab or GitHub, where your team's
   repositories live. Git and the host are different things; you need
   both.
5. **SQL client** (optional) — for running queries outside Python

### Data Warehouse Access

Request read access to your warehouse (for example, Snowflake) before
you start. Ask for the narrowest role that covers your work, and keep
the credentials you receive in `.env` (see
[Section 17](#17-safely-storing-secrets)).

### VS Code Extensions

Install these extensions from the VS Code marketplace:

| Extension | Purpose |
|---|---|
| Python (Microsoft) | Language support, IntelliSense |
| Pylance | Type checking, import resolution |
| [autoDocstring](#9-docstrings) | Docstring scaffolding |
| [Pylint](#13-linters) | Linting |
| GitLens | Git blame, history, annotations |
| GitLab Workflow | MR and pipeline integration |
| Jupyter | Notebook support |
| Rainbow CSV | Readable CSV preview |
| Data Wrangler | Interactive data exploration |
| vscode-icons | File icon theme |
| Snowflake (optional) | Snowflake query runner |

### Python Path

Ensure VS Code is pointed at the correct Python interpreter. Open the
command palette (`Ctrl+Shift+P`) and select
**Python: Select Interpreter**. Choose the interpreter from your
virtual environment (see [Section 4](#4-virtual-environments)).

### Git Configuration

Configure your identity before committing:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

## 3. Git

Version control is not optional. Every project — including exploratory
analysis — belongs in a Git repository. Git is the foundation of
collaboration, code review, auditability, and deployment.

### Why Git Matters for Analysts

Analysts often treat notebooks or scripts as throwaway artifacts. This
creates problems:

- No history means no way to recover working code after a change breaks
  something
- No branching means team members overwrite each other's work
- No review means bugs ship undetected

Git solves all three.

### Basic Workflow

```bash
# Clone a repository
git clone https://gitlab.example.com/analytics/my-project.git

# Check current status
git status

# Stage changes
git add path/to/file.py

# Commit with a meaningful message
git commit -m "Add revenue aggregation by product tier"

# Push to remote
git push origin feature/my-branch
```

### Branching Strategy

Work on a feature branch. Never commit directly to `main` or `product`.

```
main      ← stable, reviewed code; merge target for MRs
product   ← platform-team-managed; triggers CI/CD pipeline (do not touch)
feature/* ← your working branch
```

Create a branch for each discrete piece of work:

```bash
git checkout -b feature/add-delinquency-rollup
```

### Commit Messages

Write commit messages that explain *why*, not just *what*:

```
# Bad
git commit -m "fix"
git commit -m "update script"

# Good
git commit -m "Fix off-by-one error in rolling 90-day window"
git commit -m "Add monthly cohort segmentation by origination year"
```

Use the imperative mood: "Add", "Fix", "Remove", "Refactor".

### Git as a Code Review Tool

All changes to `main` must go through a Merge Request (MR). Assign a
reviewer. Address all comments before merging. The MR is the record of
why the code changed.

#### What Reviewers Look For

- Correctness — does the logic match the stated intent?
- Readability — can a new team member understand this in 5 minutes?
- Tests — are the new paths covered?
- Security — are credentials or sensitive data hardcoded?

#### What to Do Before Opening an MR

- Run the [linter](#13-linters) and fix all warnings
- Run the [test suite](#22-unit-testing) and confirm it passes
- Write or update [docstrings](#9-docstrings) for any new functions
- Remove debug code, commented-out blocks, and scratch notes

### .gitignore

Every repository must include a `.gitignore` that excludes:

```
.env
__pycache__/
*.pyc
*.parquet
*.db
.venv/
*.egg-info/
dist/
.DS_Store
```

Never commit [credentials](#17-safely-storing-secrets), cached data files, or compiled artifacts.

### Command Reference

| Command | What it does |
|---|---|
| `git clone <url>` | Download a remote repository to your machine |
| `git pull` | Fetch and merge the latest changes from the remote into your current branch |
| `git fetch` | Download remote changes without merging — lets you inspect before applying |
| `git add .` | Stage all changes in the current directory and subdirectories (respects `.gitignore`) |
| `git add *` | Stage files matching the shell glob — does **not** respect `.gitignore`; avoids hidden files. Prefer `git add .` |
| `git stash` | Temporarily shelve uncommitted changes so you can switch branches with a clean working tree |
| `git stash pop` | Restore the most recently stashed changes |
| `git revert <commit>` | Create a new commit that undoes a previous commit — safe for shared branches because it does not rewrite history |
| `git fork` | Not a Git command; a GitHub/GitLab UI action that copies a remote repo into your own account so you can propose changes without direct push access |

#### `git pull` vs `git fetch`

`git fetch` downloads changes but leaves your working branch alone.
`git pull` is `git fetch` + `git merge` in one step. When you are
unsure what changed upstream, use `git fetch` first and inspect with
`git log origin/main..main` before merging.

#### `git revert` vs `git reset`

`git reset` rewrites history and should only be used on commits that
have not been pushed. `git revert` is always safe for shared branches
because it adds a new commit rather than removing an old one.

#### `git stash`

```bash
# Shelve current changes
git stash

# List all stashes
git stash list

# Restore the latest stash
git stash pop

# Restore a specific stash by index
git stash pop stash@{2}

# Discard the latest stash without restoring
git stash drop
```

### Undoing Mistakes

```bash
# Undo the last commit but keep changes staged
git reset --soft HEAD~1

# Discard unstaged changes to a file
git checkout -- path/to/file.py

# See what changed in the last commit
git show
```

---

## 4. Virtual Environments

Every project gets its own virtual environment. This isolates
dependencies so that upgrading a package for one project cannot break
another.

### Creating and Activating

```bash
# Create
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Activate (macOS / Linux)
source .venv/bin/activate
```

Your shell prompt will show `(.venv)` when the environment is active.
Always activate before running code or installing packages.

### Managing Dependencies

```bash
# Install a package
pip install polars

# Save current dependencies
pip freeze > requirements.txt

# Install from requirements
pip install -r requirements.txt
```

### Why Not conda?

`conda` environments are heavier and less portable. `venv` + `pip` is
sufficient for all analytics work on this stack. Use `conda` only if a
package explicitly requires it (e.g., some geospatial libraries).

### Keeping Requirements Clean

Do not commit a `requirements.txt` that contains every transitive
dependency. Pin only the direct dependencies your code imports:

```
polars==0.20.3
snowflake-connector-python==3.6.0
python-dotenv==1.0.0
```

Add version pins for stability. Review and update them periodically.

---

## 5. Required Files

Every project repository should include the following files:

### `requirements.txt`

All direct Python dependencies, pinned to a version. See [Section 4](#4-virtual-environments).

### `.env`

Credentials and environment-specific configuration. Never committed to
Git. See [Section 17](#17-safely-storing-secrets).

### `.gitignore`

At minimum, exclude `.env`, `__pycache__/`, `.venv/`, and data files.
See [Section 3](#3-git).

### `README.md`

Describes what the project does, how to set it up, and how to run it.
Write this for a new team member with no prior context.

A minimal README:

```markdown
# Project Name

One-sentence description of what this project does.

## Setup

1. Clone the repo
2. Create and activate a virtual environment
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill in credentials

## Usage

python run.py
```

### `run.py`

The single entry point for the project. [CI/CD](#32-cicd-pipeline) pipelines call this file.
It should import from your modules and orchestrate the top-level logic.

### `logger.py` or logger configuration in `__init__.py`

Centralized logging setup. See [Section 6](#6-logger).

---

## 6. Logger

Never use `print()` in library or production code. Use the standard
library `logging` module. This gives you:

- **Level filtering** — suppress debug noise in production
- **Timestamps and context** — know when and where something happened
- **Redirectable output** — write to files, services, or stdout

### Setup

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger(__name__)
```

Place this in a shared module (e.g., `logger.py`) and import it
everywhere.

### Usage

```python
logger.debug("Entering fetch loop with %d records", len(records))
logger.info("Query returned %d rows", df.height)
logger.warning("No data found for segment: %s", segment_id)
logger.error("Connection failed: %s", str(e))
```

### Log Levels

| Level | When to use |
|---|---|
| `DEBUG` | Fine-grained diagnostics during development |
| `INFO` | Normal operational events (query ran, file saved) |
| `WARNING` | Unexpected but recoverable situations |
| `ERROR` | Something failed; execution may continue |
| `CRITICAL` | Fatal error; execution cannot continue |

### What Not to Do

```python
# Bad — use logger.info() instead
print(f"Query returned {len(df)} rows")

# Bad — exposes credentials in logs
logger.debug("Connecting with password: %s", password)

# Bad — string formatting before the log level check
logger.debug("Data: " + str(large_dataframe))  # always evaluates

# Good — lazy % formatting
logger.debug("Data: %s", large_dataframe)
```

---

## 7. Markdown

Markdown is the standard format for documentation, README files, and
inline narrative in notebooks. Learn it — you will write it constantly.

### Basics

```markdown
# H1 Heading
## H2 Heading
### H3 Heading

**bold**, *italic*, `inline code`

- bullet
- list

1. numbered
2. list

[link text](https://example.com)

![alt text](path/to/image.png)
```

### Code Blocks

Use fenced code blocks with a language tag for syntax highlighting:

````markdown
```python
df = pl.read_parquet("data.parquet")
```

```sql
SELECT account_id, balance
FROM accounts
WHERE status = 'ACTIVE'
```
````

### Tables

```markdown
| Column A | Column B | Column C |
|---|---|---|
| value 1  | value 2  | value 3  |
```

### When to Use Markdown

- `README.md` — always
- Project documentation in `docs/`
- Notebook narrative cells
- Inline comments that need structure (use sparingly in `.py` files)

VS Code renders Markdown previews with `Ctrl+Shift+V`.

---

## 8. Modularization

Write code in modules, not monolithic scripts. A module is a `.py` file
with a focused responsibility. Modules are easier to test, reuse, and
review than a 500-line script.

### The Single Responsibility Principle

Each module should do one thing. Common breakdowns:

| Module | Responsibility |
|---|---|
| `connections.py` | Database connection factories |
| `queries.py` | SQL strings or query-building logic |
| `transforms.py` | DataFrame transformations |
| `models.py` | Business logic and calculations |
| `io.py` | Reading and writing files |
| `run.py` | Entry point — orchestrates the above |

### Imports

Import from your own modules using relative or absolute paths:

```python
# Absolute (from project root)
from transforms import normalize_dates
from queries import get_delinquent_accounts

# Relative (within a package)
from .transforms import normalize_dates
```

Avoid wildcard imports:

```python
# Bad
from transforms import *

# Good
from transforms import normalize_dates, compute_rolling_avg
```

### Avoid Circular Imports

If module A imports from module B and module B imports from module A,
Python will raise an `ImportError`. Resolve this by extracting the
shared dependency into a third module (e.g., `constants.py` or
`types.py`).

### Package Structure

For larger projects, organize modules into a package:

```
my_project/
├── run.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── src/
    ├── __init__.py
    ├── connections.py
    ├── queries.py
    ├── transforms.py
    └── models.py
```

---

## 9. Docstrings

Docstrings are the in-code documentation for modules, classes, and
functions. Write them for anything a colleague might call.

### Format

Use the Google-style docstring format:

```python
def compute_utilization(balance: float, limit: float) -> float:
    """Compute credit utilization as a ratio.

    Args:
        balance: Current outstanding balance.
        limit: Total credit limit.

    Returns:
        Utilization ratio between 0.0 and 1.0.

    Raises:
        ValueError: If limit is zero or negative.
    """
    if limit <= 0:
        raise ValueError(f"limit must be positive, got {limit}")
    return balance / limit
```

### AutoDocstring Extension

The **autoDocstring** VS Code extension generates the skeleton for you.
Place your cursor on the line immediately below the `def` signature and
either:

- Type `"""` and press `Enter`, or
- Use the key chord **`Ctrl+Shift+2`**

The extension infers parameter names and types from the signature and
fills in the template.

### What to Document

- Every public function and method
- Every class
- Every module (one-line summary at the top of the file)
- Any non-obvious parameter or return value

### What Not to Document

Do not restate the obvious:

```python
# Bad — the name already says this
def get_balance(account_id: int) -> float:
    """Gets the balance."""
    ...

# Good — adds information the name doesn't convey
def get_balance(account_id: int) -> float:
    """Fetch the current statement balance from Snowflake.

    Args:
        account_id: Internal numeric account identifier.

    Returns:
        Balance in USD as of the most recent statement cycle.
    """
    ...
```

---

## 10. PEP 8 Standard

PEP 8 is Python's official style guide. Follow it.
[Linters](#13-linters) (see [Section 13](#13-linters)) enforce it
automatically, but understanding the rules helps you write clean code
in the first place.

### Key Rules

#### Line Length

Maximum 72 characters for code. Filepaths, UNC paths, and URLs are
exempt from this limit.

#### Indentation

4 spaces. Never tabs.

#### Blank Lines

- 2 blank lines between top-level definitions (functions, classes)
- 1 blank line between methods within a class
- 1 blank line to separate logical blocks within a function

#### Imports

Imports go at the top of the file, in this order:

1. Standard library (`os`, `logging`, `datetime`)
2. Third-party (`polars`, `snowflake`, `dotenv`)
3. Local (`from .queries import get_accounts`)

Separate each group with a blank line. Use one import per line.

```python
import os
import logging
from datetime import date

import polars as pl
from snowflake.connector import connect
from dotenv import load_dotenv

from .queries import get_accounts
```

#### Naming Conventions

| Entity | Convention | Example |
|---|---|---|
| Variable / function | `snake_case` | `account_balance` |
| Class | `PascalCase` | `AccountSummary` |
| Constant | `UPPER_SNAKE_CASE` | `MAX_RETRIES` |
| Module | `snake_case` | `transforms.py` |

### Naming Rules of Thumb

Names should be precise and minimal. Avoid names that are redundant,
versioned, time-stamped, or that repeat context already provided by
the surrounding code.

#### Don't Repeat Context from the Call Chain

A function called from a class, inside a module, inside a project
already has that context. The name `get_dataframe` is sufficient.
Repeating the hierarchy produces names like:

```
main_database_mssql_get_dataframe_tuesday_run4
```

This encodes the project, file, class, data source, day of week, and
run number into a single name. None of that information belongs there.

#### Don't Encode Time or Version in Names

```python
# Bad
df_v2 = ...
query_final = ...
accounts_2024_q3 = ...
results_tuesday = ...

# Good
df = ...
query = ...
accounts = ...
results = ...
```

If you need to distinguish versions, use Git. That is what it is for.

#### Don't Be Redundant

```python
# Bad — "list" is implicit from the value
account_id_list = [1, 2, 3]

# Good
account_ids = [1, 2, 3]

# Bad — "data" adds nothing
df_data = pl.read_parquet("accounts.parquet")

# Good
df = pl.read_parquet("accounts.parquet")
```

#### Don't Over-Abbreviate

```python
# Bad
acct_bal_agg_mtd = compute(a, b)

# Good
mtd_balance = compute_month_to_date_balance(account, transactions)
```

The goal is a name that a reader can understand without hunting for
its definition.

---

## 11. Classes

Use classes to group related state and behavior. A class is appropriate
when you have data and functions that naturally belong together, or
when you need multiple instances of the same structure.

### Basic Structure

```python
class AccountSummary:
    """Summary of a single credit account."""

    def __init__(self, account_id: int, balance: float, limit: float):
        self.account_id = account_id
        self.balance = balance
        self.limit = limit

    def utilization(self) -> float:
        """Return credit utilization ratio."""
        return self.balance / self.limit

    def __repr__(self) -> str:
        return (
            f"AccountSummary("
            f"account_id={self.account_id}, "
            f"balance={self.balance:.2f})"
        )
```

### Dataclasses

For classes that are primarily data containers, use `@dataclass`:

```python
from dataclasses import dataclass

@dataclass
class AccountSummary:
    account_id: int
    balance: float
    limit: float

    def utilization(self) -> float:
        return self.balance / self.limit
```

`@dataclass` auto-generates `__init__`, `__repr__`, and `__eq__`.

### When Not to Use Classes

A class is not always the right tool. If you have a group of related
functions with no shared state, a module is simpler:

```python
# Unnecessary class — no shared state
class QueryHelpers:
    def build_date_filter(self, start, end): ...
    def build_segment_filter(self, segments): ...

# Better — just functions in a module
def build_date_filter(start, end): ...
def build_segment_filter(segments): ...
```

Prefer simple functions until the need for shared state is clear.

---

## 12. Static Type Checking

Type hints describe what types a function accepts and returns. They are
not enforced at runtime, but they are checked by Pylance and `mypy`,
and they dramatically improve readability and IDE support.

### Basic Syntax

```python
def get_utilization(balance: float, limit: float) -> float:
    return balance / limit

def fetch_accounts(segment: str) -> list[int]:
    ...

def find_account(account_id: int) -> dict | None:
    ...
```

### Why Type Hints Are Worth It

#### Catch Bugs Before Running

```python
def compute_rate(balance: float, months: int) -> float:
    return balance / months

compute_rate("1000", 12)  # Pylance flags this immediately
```

Without type hints, this error only surfaces at runtime — possibly in
production.

#### IntelliSense and Autocomplete

When Pylance knows that `df` is a `pl.DataFrame`, it can offer
completions for `.filter()`, `.select()`, `.group_by()`, and every
other method. Without type hints, you get generic suggestions or none
at all.

#### Self-Documenting Signatures

```python
# What does this return? You have to read the body.
def get_cohort(year, month, segment):
    ...

# The signature tells you everything.
def get_cohort(
    year: int,
    month: int,
    segment: str,
) -> pl.DataFrame:
    ...
```

#### Safer Refactoring

When you rename a parameter or change a return type, Pylance highlights
every caller that is now broken. In a codebase without type hints, you
find those callers when they crash.

### Common Types

```python
from typing import Optional

# Primitives
x: int = 5
y: float = 3.14
s: str = "hello"
flag: bool = True

# Collections
ids: list[int] = [1, 2, 3]
config: dict[str, str] = {"key": "value"}
pair: tuple[int, str] = (1, "a")

# Optional (value or None)
name: Optional[str] = None
# Equivalent modern syntax:
name: str | None = None
```

### Configuring Pylance

In VS Code settings (`settings.json`):

```json
{
    "python.analysis.typeCheckingMode": "basic"
}
```

Start with `"basic"`. Upgrade to `"standard"` as the codebase matures.

---

## 13. Linters

A linter is a tool that reads your code and reports style violations,
unused imports, undefined names, and other problems — without running
the code. Run one on every project.

### Pylint

Pylint is the standard linter for this team.

```bash
pip install pylint
pylint src/
```

Pylint reports a score out of 10.0. Aim for 8.0 or higher. Address all
errors and most warnings before opening a merge request.

### Configuring Pylint

Create a `.pylintrc` at the project root to tune the rules:

```ini
[MESSAGES CONTROL]
disable=
    C0114,  # missing-module-docstring (relax for small scripts)
    R0903,  # too-few-public-methods

[FORMAT]
max-line-length=72
```

Generate a full default config with:

```bash
pylint --generate-rcfile > .pylintrc
```

### flake8

`flake8` is a lighter-weight alternative that checks
[PEP 8](#10-pep-8-standard) compliance and simple errors. Use it
alongside Pylint or as a pre-commit check.

```bash
pip install flake8
flake8 src/
```

### Pre-commit Hooks

Automate linting before every commit by adding a pre-commit hook. This
prevents style issues from ever reaching the repository.

```bash
pip install pre-commit
```

`.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/pycqa/flake8
    rev: 6.1.0
    hooks:
      - id: flake8
        args: [--max-line-length=72]
```

```bash
pre-commit install
```

---

## 14. SQL Tips and Tricks

SQL is the primary language for querying Snowflake. Write it clearly.

### Formatting

Use uppercase keywords. Break at clause boundaries. Indent
sub-clauses consistently.

```sql
SELECT
    account_id,
    SUM(payment_amount) AS total_payments,
    COUNT(*) AS payment_count
FROM payments
WHERE payment_date >= '2024-01-01'
    AND status = 'POSTED'
GROUP BY account_id
ORDER BY total_payments DESC
```

### SQL in Python

Use triple double-quoted strings. Opening `"""` alone on its own line,
SQL content, closing `"""` alone on its own line.

```python
query = """
SELECT
    account_id,
    balance,
    credit_limit
FROM accounts
WHERE status = 'ACTIVE'
ORDER BY account_id
"""
```

When inside a docstring (which already uses `"""`), use `'''` instead:

```python
def get_active_accounts():
    """Fetch active accounts from Snowflake.

    Returns:
        DataFrame with columns: account_id, balance, credit_limit.

    Example SQL:
        '''
        SELECT account_id, balance, credit_limit
        FROM accounts
        WHERE status = 'ACTIVE'
        '''
    """
    ...
```

### Parameterization

Never build SQL by concatenating user input. Use parameterized queries:

```python
# Bad — SQL injection risk
query = f"SELECT * FROM accounts WHERE id = {account_id}"

# Good — parameterized
query = "SELECT * FROM accounts WHERE id = %s"
cursor.execute(query, (account_id,))
```

### CTEs Over Subqueries

Common Table Expressions (CTEs) are easier to read and debug than
nested subqueries:

```sql
WITH active_accounts AS (
    SELECT account_id, balance
    FROM accounts
    WHERE status = 'ACTIVE'
),
high_utilization AS (
    SELECT account_id
    FROM active_accounts
    WHERE balance / credit_limit > 0.8
)
SELECT *
FROM high_utilization
```

### Filtering Early

Push filters as early as possible in the query. Filtering in a CTE
before joining reduces the data volume at every subsequent step.

### NULL Handling

`NULL` is not zero and not an empty string. Use `IS NULL` / `IS NOT
NULL` to test for it. Aggregations ignore NULLs by default — be
explicit when that matters.

```sql
-- Count rows including NULLs
COUNT(*)

-- Count non-NULL values only
COUNT(column_name)

-- Replace NULL with a default
COALESCE(balance, 0.0)
```

---

## 15. Databases

In this manual, the primary database for analytics work is Snowflake. Write code that queries Snowflake
directly.

### Snowflake Is the Source of Truth

Do not maintain a local copy of production data. Do not export data to
a local SQLite database. Do not keep stale parquet files as a
substitute for a live query. The warehouse is the authoritative source —
query it.

The one exception is development caching (see [Section 18](#18-caching)),
which is a temporary aid for building code, not a substitute for live
data in production.

### Don't Write Tables to Snowflake

Writing data back to Snowflake requires going through the
productionalization process. This is intentional. Ad hoc writes to
Snowflake create untracked tables that no one owns, that may contain
stale or incorrect data, and that others may unknowingly depend on.

If your project needs to persist a derived table to Snowflake, work
with the data engineering team to productionalize it properly: it gets
a schema, an owner, a refresh schedule, and documentation.

### Connecting to Snowflake

Use the `snowflake-connector-python` package:

```python
import os
import snowflake.connector
from dotenv import load_dotenv

load_dotenv()

conn = snowflake.connector.connect(
    user=os.environ["SNOWFLAKE_USER"],
    password=os.environ["SNOWFLAKE_PASSWORD"],
    account=os.environ["SNOWFLAKE_ACCOUNT"],
    warehouse=os.environ["SNOWFLAKE_WAREHOUSE"],
    database=os.environ["SNOWFLAKE_DATABASE"],
    schema=os.environ["SNOWFLAKE_SCHEMA"],
)
```

Store all connection parameters in `.env`. See [Section 17](#17-safely-storing-secrets).

### Executing Queries

```python
import polars as pl

query = """
SELECT account_id, balance, credit_limit
FROM accounts
WHERE status = 'ACTIVE'
"""

cursor = conn.cursor()
cursor.execute(query)
df = pl.DataFrame(cursor.fetchall(), schema=cursor.description)
cursor.close()
```

Or use the `snowflake-connector-python` pandas integration:

```python
from snowflake.connector.pandas_tools import pd_writer
import pandas as pd

df = pd.read_sql(query, conn)
```

### Close Connections

Always close cursors and connections when done. Use context managers:

```python
with snowflake.connector.connect(**params) as conn:
    with conn.cursor() as cursor:
        cursor.execute(query)
        rows = cursor.fetchall()
```

---

## 16. Snowflake Specifics

### Warehouses

A Snowflake warehouse is the compute cluster that runs queries. Choose
the appropriate size for the workload — a larger warehouse costs more
credits but finishes faster. Do not leave a large warehouse running
when it is idle; Snowflake auto-suspends warehouses after a configurable
period.

### Stages and File Formats

Snowflake uses *stages* to load and unload data. A stage is a named
location (S3, Azure Blob, or internal Snowflake storage) where files
live before they are ingested.

```sql
-- Create an internal stage
CREATE OR REPLACE STAGE my_stage;

-- Copy a file into a table
COPY INTO my_table
FROM @my_stage/data.csv
FILE_FORMAT = (TYPE = 'CSV' FIELD_OPTIONALLY_ENCLOSED_BY = '"');
```

### Time Travel

Snowflake retains historical versions of data for up to 90 days
(configurable). Use `AT` or `BEFORE` to query a past state:

```sql
-- Data as of a specific timestamp
SELECT * FROM accounts
AT (TIMESTAMP => '2024-01-15 00:00:00'::TIMESTAMP);

-- Data before a specific statement
SELECT * FROM accounts
BEFORE (STATEMENT => '<query_id>');
```

Time Travel is useful for auditing changes and recovering from
accidental deletes.

### Zero-Copy Cloning

Clone a table, schema, or database instantly without copying any data:

```sql
CREATE TABLE accounts_backup CLONE accounts;
```

This is cheap and fast. Use it before running destructive operations.

### Query History

All queries you run in Snowflake are logged in
`SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY`. Use this for auditing,
performance tuning, and recovering lost query text.

```sql
SELECT query_text, start_time, total_elapsed_time
FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
WHERE start_time >= DATEADD(hour, -24, CURRENT_TIMESTAMP())
ORDER BY start_time DESC;
```

### Transient Tables

A *transient table* in Snowflake has no Fail-safe period and a
configurable (or zero) Time Travel period. This makes them cheaper
to store than permanent tables, at the cost of recoverability.

```sql
CREATE TRANSIENT TABLE scratch.work_results AS
SELECT *
FROM source_table
WHERE filter_condition;
```

**When to use transient tables:**

- Intermediate work results that will be discarded at the end of an
  analysis session
- Staging tables that are rebuilt from scratch on every pipeline run
- Any table where losing the data is acceptable because it can be
  fully regenerated from source

**When not to use transient tables:**

- Any table that is the authoritative record of an event or outcome
- Any table that downstream processes depend on for their inputs
- Any table that requires audit history

Even transient tables must go through the productionalization process
if they are used in a pipeline. Ad hoc transient tables created
interactively must be dropped when no longer needed — they still
consume storage credits and create confusion for other team members.

### Cost Management

- Use the smallest warehouse that finishes the job in a reasonable time
- Cluster large tables on frequently-filtered columns
- Avoid `SELECT *` on wide tables
- Cache results in development rather than re-running expensive queries
  repeatedly (see [Section 18](#18-caching))

---

## 17. Safely Storing Secrets

Credentials — passwords, API keys, account names — must never appear
in source code or be committed to Git. Use environment variables loaded
from a `.env` file.

### The .env File

Create a `.env` file in the project root:

```
SNOWFLAKE_USER=<your_user>
SNOWFLAKE_PASSWORD=<your_password>
SNOWFLAKE_ACCOUNT=<YOUR_SNOWFLAKE_ACCOUNT>
SNOWFLAKE_WAREHOUSE=<your_warehouse>
SNOWFLAKE_DATABASE=<your_database>
SNOWFLAKE_SCHEMA=<your_schema>
```

Add `.env` to `.gitignore` immediately. It should never be committed.

### Loading with python-dotenv

```python
from dotenv import load_dotenv
import os

load_dotenv()  # reads .env into os.environ

user = os.environ["SNOWFLAKE_USER"]
password = os.environ["SNOWFLAKE_PASSWORD"]
```

`load_dotenv()` is a no-op if the variables are already set in the
environment, so it is safe to call unconditionally.

### .env.example

Commit a `.env.example` file with the variable names but no values.
This documents what credentials are needed without exposing them:

```
SNOWFLAKE_USER=
SNOWFLAKE_PASSWORD=
SNOWFLAKE_ACCOUNT=
SNOWFLAKE_WAREHOUSE=
SNOWFLAKE_DATABASE=
SNOWFLAKE_SCHEMA=
```

New team members copy this file, fill in their values, and rename it
to `.env`.

### What Not to Do

```python
# Bad — hardcoded credential
conn = connect(password="<password>")

# Bad — credential in a config file that gets committed
# config.yaml:  password: <password>

# Bad — credential in a notebook cell
password = "<password>"
```

If you accidentally commit a credential, rotate it immediately. Do not
simply delete the commit — the credential is in the Git history.

### Consolidated Approach

All secrets go in `.env`. Do not use `secrets.json`, do not read from
arbitrary file paths, and do not rely on environment variables being
set by some other mechanism. One file, one pattern, for the whole team.

---

## 18. Caching

Caching saves a query result to disk so you can reload it without
re-running the query. This is valuable during development — you can
iterate on transformation logic without waiting for Snowflake on every
run.

### Caching Is a Development Tool

**Caching is only for building code.** Final production code should
query the live warehouse directly, not read from a cached file.
Cache files go stale, may not reflect schema changes, and can mask
correctness issues that only surface against real data.

When your code is ready to be productionalized, remove the caching
layer and replace it with live Snowflake calls.

### Saving and Loading with Parquet

Parquet is the preferred format for caching DataFrames:

```python
import polars as pl
from pathlib import Path

CACHE_PATH = Path("cache/accounts.parquet")

def get_accounts(refresh: bool = False) -> pl.DataFrame:
    if not refresh and CACHE_PATH.exists():
        return pl.read_parquet(CACHE_PATH)

    df = run_snowflake_query()
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.write_parquet(CACHE_PATH)
    return df
```

Add `cache/` to [`.gitignore`](#3-git).

### Correctness vs. Freshness

A common objection to caching during development is: "I can't confirm
my code is correct unless I have the most recent data."

This conflates two separate concerns:

- **Correctness** — does the logic do what I intend?
- **Freshness** — is the data up to date?

When writing a PoC, you are validating correctness. For that, you need
data that is representative, not necessarily current. Stale data from
last week is sufficient to verify that your aggregation logic, your
filter conditions, and your column transformations are right.

Freshness becomes relevant when the code is deployed and running in
production. At that point, you are no longer caching — you are querying
live.

The need for fresh data during development is usually a proxy concern
for "I don't trust my test data." Address that by using a well-chosen
snapshot, not by re-querying Snowflake on every run.

### When to Refresh the Cache

Refresh explicitly when:

- The upstream table schema has changed
- You need to validate behavior against a different time window
- You are done building logic and verifying against live data before
  finalizing

---

## 19. Lazy vs. Eager Evaluation

Understanding the difference between lazy and eager evaluation helps
you write faster, more memory-efficient code.

### Eager Evaluation

Eager evaluation executes immediately and materializes the result in
memory. Pandas and the default Polars mode are eager.

```python
# Eager — executes now, result is in memory
df = pl.read_parquet("accounts.parquet")
filtered = df.filter(pl.col("balance") > 1000)  # runs immediately
```

Eager is simple and predictable. For small to medium datasets, it is
fine.

### Lazy Evaluation

Lazy evaluation builds a query plan without executing it. The plan runs
only when you call `.collect()`. Polars and Spark support lazy
evaluation.

```python
# Lazy — builds a plan, does not execute
lf = pl.scan_parquet("accounts.parquet")
result = (
    lf
    .filter(pl.col("balance") > 1000)
    .select(["account_id", "balance"])
    .collect()  # executes here
)
```

Lazy evaluation allows the engine to:

- Reorder operations for efficiency
- Push filters down to the scan (read only matching rows)
- Eliminate columns that are never used

### When to Use Each

| Situation | Mode |
|---|---|
| Interactive exploration | Eager |
| Large datasets (> 1M rows) | Lazy |
| Chained multi-step transforms | Lazy |
| Reading only a few columns from a wide file | Lazy |
| Writing simple, one-off scripts | Eager |

When in doubt with Polars, start lazy (`scan_parquet`, `scan_csv`)
and collect at the end. The performance benefit is often significant
and the code structure is nearly identical.

---

## 20. Polars vs. Pandas

Both Polars and Pandas manipulate tabular data. Polars is the preferred
choice for new code on this team.

### Why Polars

- **Faster** — Polars is written in Rust and uses multi-threaded
  execution. On most workloads it is significantly faster than Pandas.
- **Memory efficient** — Polars uses Apache Arrow memory layout.
  DataFrames occupy less RAM than their Pandas equivalents.
- **Lazy evaluation** — first-class support (see [Section 19](#19-lazy-vs-eager-evaluation)).
- **Consistent API** — Polars expressions are composable and consistent.
  Pandas has historical inconsistencies that trip up new users.
- **No index** — Polars has no row index. This eliminates a common
  source of bugs in Pandas (accidentally operating on the index vs. the
  data).

### When Pandas Is Still Needed

- When a required library only supports Pandas (e.g., some statistical
  or ML libraries)
- When working with existing Pandas-based code that is not worth
  rewriting
- When a colleague is more comfortable with Pandas for a quick
  exploration

### Key Differences

#### Selecting Columns

```python
# Pandas
df["account_id"]
df[["account_id", "balance"]]

# Polars
df["account_id"]
df.select(["account_id", "balance"])
```

#### Filtering

```python
# Pandas
df[df["balance"] > 1000]

# Polars
df.filter(pl.col("balance") > 1000)
```

#### Creating Columns

```python
# Pandas
df["utilization"] = df["balance"] / df["credit_limit"]

# Polars (immutable — returns a new DataFrame)
df = df.with_columns(
    (pl.col("balance") / pl.col("credit_limit")).alias("utilization")
)
```

#### GroupBy

```python
# Pandas
df.groupby("segment")["balance"].sum().reset_index()

# Polars
df.group_by("segment").agg(pl.col("balance").sum())
```

### Converting Between Them

```python
# Polars → Pandas
pandas_df = polars_df.to_pandas()

# Pandas → Polars
polars_df = pl.from_pandas(pandas_df)
```

---

## 21. Performance Profiling

Before optimizing, measure. Optimization without measurement leads to
wasted effort on code that was not the bottleneck.

### Timing with timeit

For quick, isolated measurements:

```python
import timeit

result = timeit.timeit(
    stmt="compute_utilization(1000.0, 5000.0)",
    setup="from transforms import compute_utilization",
    number=10_000,
)
print(f"10,000 calls: {result:.3f}s")
```

### cProfile

For profiling a whole function or script:

```python
import cProfile

cProfile.run("run_full_pipeline()", sort="cumulative")
```

This prints a table showing how much time was spent in each function,
sorted by cumulative time. The top entries are your bottlenecks.

### Line Profiler

The `line_profiler` package shows time per line within a function:

```bash
pip install line_profiler
kernprof -l -v script.py
```

Decorate the function you want to profile:

```python
@profile
def compute_rolling_avg(df: pl.DataFrame) -> pl.DataFrame:
    ...
```

### Memory Profiler

```bash
pip install memory_profiler
python -m memory_profiler script.py
```

Use this when your process is running out of RAM or when you suspect
a memory leak.

### What to Look for

- Functions called millions of times that could be vectorized
- Repeated I/O (reading the same file or running the same query twice)
- Large intermediate DataFrames that could be filtered earlier
- Python loops over large collections (replace with DataFrame ops)

---

## 22. Unit Testing

Testing verifies that your code does what you intend. Write tests for
any function whose correctness is not trivially obvious.

### pytest

`pytest` is the standard testing framework for this team.

#### Setup

```bash
pip install pytest
```

Place tests in a `tests/` directory. Files must be named `test_*.py`
or `*_test.py`.

#### Writing Tests

```python
# tests/test_transforms.py
from transforms import compute_utilization


def test_utilization_normal():
    assert compute_utilization(500.0, 1000.0) == 0.5


def test_utilization_full():
    assert compute_utilization(1000.0, 1000.0) == 1.0


def test_utilization_zero_limit():
    import pytest
    with pytest.raises(ValueError):
        compute_utilization(500.0, 0.0)
```

#### Running Tests

```bash
# Run all tests
pytest

# Run a specific file
pytest tests/test_transforms.py

# Run with verbose output
pytest -v

# Stop on first failure
pytest -x
```

#### Fixtures

Use fixtures to share setup code across tests:

```python
import pytest
import polars as pl


@pytest.fixture
def sample_accounts():
    return pl.DataFrame({
        "account_id": [1, 2, 3],
        "balance": [500.0, 1000.0, 0.0],
        "credit_limit": [1000.0, 1000.0, 500.0],
    })


def test_filter_active(sample_accounts):
    result = filter_active_accounts(sample_accounts)
    assert result.height > 0
```

#### Parameterized Tests

```python
import pytest


@pytest.mark.parametrize("balance,limit,expected", [
    (500.0, 1000.0, 0.5),
    (1000.0, 1000.0, 1.0),
    (0.0, 1000.0, 0.0),
])
def test_utilization(balance, limit, expected):
    assert compute_utilization(balance, limit) == expected
```

### unittest

`unittest` is the standard library's built-in testing framework. It is
more verbose than pytest but requires no additional installation and is
useful when you need test classes or are working in an environment where
pip installs are restricted.

#### Writing Tests

```python
# tests/test_transforms.py
import unittest
from transforms import compute_utilization


class TestComputeUtilization(unittest.TestCase):

    def test_normal(self):
        self.assertAlmostEqual(
            compute_utilization(500.0, 1000.0), 0.5
        )

    def test_full_utilization(self):
        self.assertAlmostEqual(
            compute_utilization(1000.0, 1000.0), 1.0
        )

    def test_zero_limit_raises(self):
        with self.assertRaises(ValueError):
            compute_utilization(500.0, 0.0)


if __name__ == "__main__":
    unittest.main()
```

#### Running Tests

```bash
# Run a specific test file
python -m unittest tests/test_transforms.py

# Discover and run all tests
python -m unittest discover -s tests
```

#### When to Use unittest vs. pytest

Prefer `pytest` for new projects — it is less verbose and more
featureful. Use `unittest` when:

- You are extending an existing `unittest`-based test suite
- You need class-level setup and teardown (`setUpClass`,
  `tearDownClass`)
- You are in an environment where `pytest` cannot be installed

### What to Test

- Functions with non-trivial logic
- Edge cases: empty inputs, zero values, nulls, boundary conditions
- Error paths: confirm the right exception is raised for bad inputs

### What Not to Test

- External services (Snowflake, APIs) — mock them
- Code you did not write (standard library, third-party packages)
- Trivial getters and setters

---

## 23. Data Representation

Choosing the right data structure affects both correctness and
performance.

### DataFrames

Use [DataFrames (Polars or Pandas)](#20-polars-vs-pandas) for tabular
data — rows and columns with named fields. This is the primary data
structure for analytics.

### Dictionaries

Use `dict` for key-value lookups, configuration, and small mappings:

```python
segment_labels = {
    "A": "Prime",
    "B": "Near-Prime",
    "C": "Sub-Prime",
}
```

### Dataclasses and Named Tuples

Use `@dataclass` or `namedtuple` when you need a structured record
with named fields but do not need a full DataFrame:

```python
from dataclasses import dataclass

@dataclass
class AccountRecord:
    account_id: int
    balance: float
    segment: str
```

### Enums

Use `Enum` for a fixed set of named values:

```python
from enum import Enum

class AccountStatus(Enum):
    ACTIVE = "ACTIVE"
    CLOSED = "CLOSED"
    CHARGED_OFF = "CHARGED_OFF"
```

This prevents typos and enables IDE completion where a plain string
would not.

### Avoid Nested Lists

A list of lists is hard to reason about and hard to transform. If you
find yourself building a list of lists, you probably want a DataFrame.

### When to Use Each

| Structure | Best for |
|---|---|
| `pl.DataFrame` | Tabular data, analysis, output |
| `dict` | Lookups, configuration, small mappings |
| `list` | Ordered sequences of uniform items |
| `@dataclass` | Structured records with named fields |
| `Enum` | Fixed sets of named constants |
| `tuple` | Small, immutable, heterogeneous groups |

---

## 24. Error Handling

Handle errors explicitly. Do not let exceptions propagate silently, and
do not swallow them without logging.

### Basic Pattern

```python
try:
    result = query_snowflake(account_id)
except snowflake.connector.errors.DatabaseError as e:
    logger.error("Snowflake query failed for account %s: %s",
                 account_id, e)
    raise
```

### Be Specific

Catch the narrowest exception type that applies. Catching `Exception`
or (worse) bare `except:` hides bugs.

```python
# Bad — catches everything including KeyboardInterrupt
try:
    ...
except:
    pass

# Bad — still too broad
try:
    ...
except Exception:
    pass

# Good — specific
try:
    value = config["key"]
except KeyError:
    logger.warning("Config key 'key' not found, using default")
    value = DEFAULT_VALUE
```

### Re-Raise After Logging

If you catch an exception to [log](#6-logger) it, re-raise it so the
caller can decide how to handle it:

```python
except ValueError as e:
    logger.error("Invalid input: %s", e)
    raise
```

### Custom Exceptions

Define custom exceptions for domain-specific error conditions:

```python
class SegmentNotFoundError(ValueError):
    """Raised when a segment code is not in the reference table."""
    pass
```

### Finally for Cleanup

Use `finally` to ensure resources are released:

```python
conn = snowflake.connector.connect(**params)
try:
    cursor = conn.cursor()
    cursor.execute(query)
    rows = cursor.fetchall()
finally:
    cursor.close()
    conn.close()
```

Or equivalently, use context managers which handle this automatically.

---

## 25. Error Tracing Strategies

When something fails, your goal is to reproduce and isolate the
failure as quickly as possible.

### Read the Full Traceback

Python tracebacks are bottom-up: the final line is the error; the
lines above show the call stack leading to it. Read from the bottom
up to find the root cause.

### Narrow the Scope

Binary search the problem. If a pipeline has 10 steps and fails, run
steps 1–5 and check if the failure occurs. If not, run 6–10. Repeat
until you isolate the failing step.

### Check Inputs at the Failure Point

Most runtime errors are caused by unexpected input values — nulls,
wrong types, empty DataFrames, off-by-one indices. Add a log statement
immediately before the failing line:

```python
logger.debug("DataFrame shape before join: %s", df.shape)
logger.debug("Join key dtypes: %s", df.dtypes)
```

### Reproduce with a Minimal Example

Once you have identified the failing function, write the smallest
possible input that reproduces the error. This confirms your
understanding and becomes a [unit test](#22-unit-testing).

### Use the Debugger

For interactive investigation, use the VS Code debugger (see
[Section 26](#26-debugger)). Set a breakpoint at the line before the
failure and inspect the values at runtime.

### Check for Silent Failures

Polars and Pandas do not always raise errors — they may return an empty
DataFrame, a column of nulls, or an incorrect shape. After every
major operation, validate the output:

```python
assert df.height > 0, "Query returned no rows"
assert "account_id" in df.columns, "Missing expected column"
```

---

## 26. Debugger

The VS Code debugger lets you pause execution, inspect variables, and
step through code line by line. It is faster than adding print
statements.

### Setting a Breakpoint

Click in the left margin of a `.py` file to set a red dot breakpoint.
When execution reaches that line, it pauses.

### Launch Configuration

Create a `.vscode/launch.json` to configure what to run:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Run run.py",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/run.py",
            "console": "integratedTerminal"
        }
    ]
}
```

Press `F5` to start debugging with the active configuration.

### Debugger Controls

| Key | Action |
|---|---|
| `F5` | Continue (run to next breakpoint) |
| `F10` | Step over (next line, don't enter calls) |
| `F11` | Step into (enter the called function) |
| `Shift+F11` | Step out (return to the caller) |
| `Shift+F5` | Stop debugging |

### The Debug Console

While paused, the Debug Console lets you evaluate expressions in the
current scope. Type any Python expression to inspect its value.

### Conditional Breakpoints

Right-click a breakpoint to add a condition. The breakpoint only fires
when the condition is true:

```python
# Only pause when account_id is 12345
account_id == 12345
```

This is invaluable when debugging failures that only occur for specific
records in a large dataset.

---

## 27. Regular Expressions

Regular expressions match patterns in strings. Use the standard library
`re` module.

### Basic Usage

```python
import re

text = "Account 123456 has balance $1,234.56"

# Search for a pattern
match = re.search(r"\d+", text)
if match:
    print(match.group())  # "123456"

# Find all matches
numbers = re.findall(r"[\d,]+\.?\d*", text)
# ["123456", "1,234.56"]

# Replace
cleaned = re.sub(r"[,$]", "", text)
```

### Common Patterns

| Pattern | Matches |
|---|---|
| `\d` | Any digit |
| `\w` | Any word character (letter, digit, underscore) |
| `\s` | Any whitespace |
| `^` | Start of string |
| `$` | End of string |
| `+` | One or more |
| `*` | Zero or more |
| `?` | Zero or one |
| `{n}` | Exactly n |
| `[abc]` | Any of a, b, c |
| `[^abc]` | Anything except a, b, c |
| `(...)` | Capture group |

### Compile for Reuse

Compile a pattern if you will use it many times:

```python
ACCOUNT_PATTERN = re.compile(r"^[A-Z]{2}\d{8}$")

def is_valid_account(s: str) -> bool:
    return bool(ACCOUNT_PATTERN.match(s))
```

### Raw Strings

Always use raw strings (`r"..."`) for regex patterns. Backslashes in
regular strings are interpreted as escape sequences, which conflicts
with regex syntax.

```python
# Bad — \d is not a recognized escape sequence in Python
re.search("\d+", text)

# Good
re.search(r"\d+", text)
```

---

## 28. Batching

When processing large datasets, it is sometimes necessary to split the
work into smaller batches — to stay within API limits, to reduce memory
usage, or to provide progress visibility.

### Simple Batching

```python
def batch(items: list, size: int):
    """Yield successive batches from a list."""
    for i in range(0, len(items), size):
        yield items[i : i + size]


account_ids = list(range(1_000_000))

for chunk in batch(account_ids, size=10_000):
    process(chunk)
```

### Batching with Progress

```python
from tqdm import tqdm

for chunk in tqdm(batch(account_ids, 10_000), desc="Processing"):
    process(chunk)
```

### Batching SQL Queries

When querying with a long `IN` clause, batch the IDs:

```python
def query_batch(conn, ids: list[int]) -> pl.DataFrame:
    placeholders = ", ".join(["%s"] * len(ids))
    query = f"""
SELECT account_id, balance
FROM accounts
WHERE account_id IN ({placeholders})
"""
    cursor = conn.cursor()
    cursor.execute(query, ids)
    return pl.DataFrame(cursor.fetchall())


results = pl.concat([
    query_batch(conn, chunk)
    for chunk in batch(account_ids, 1000)
])
```

### When Not to Batch

Avoid batching if the operation can be expressed as a set-based SQL
query. A single Snowflake query over a large table will almost always
outperform many small queries. Batch at the application layer only when
you cannot push the logic into SQL.

---

## 29. Visualization Packages

### Matplotlib

The foundational Python visualization library. Verbose but highly
customizable. Use it when you need precise control over plot elements.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.bar(df["segment"], df["avg_balance"])
ax.set_xlabel("Segment")
ax.set_ylabel("Average Balance")
ax.set_title("Average Balance by Segment")
plt.tight_layout()
plt.savefig("balance_by_segment.png", dpi=150)
```

### Seaborn

Built on Matplotlib; produces publication-quality statistical plots
with less code. Good for distributions, correlations, and faceted grids.

```python
import seaborn as sns

sns.histplot(data=df.to_pandas(), x="balance", bins=50)
```

### Plotly

Interactive plots that render in browsers and notebooks. Preferred for
dashboards and [Streamlit](#30-streamlit-in-snowflake) apps (see [Section 30](#30-streamlit-in-snowflake)).

```python
import plotly.express as px

fig = px.bar(
    df.to_pandas(),
    x="segment",
    y="avg_balance",
    title="Average Balance by Segment",
)
fig.show()
```

### Choosing a Library

| Use case | Library |
|---|---|
| Static report figures | Matplotlib or Seaborn |
| Interactive exploration | Plotly |
| Streamlit dashboards | Plotly |
| Quick statistical summaries | Seaborn |

---

## 30. Streamlit in Snowflake

Streamlit is a Python framework for building interactive web
applications. Snowflake supports running Streamlit apps natively within
the platform via *Streamlit in Snowflake* (SiS).

### Why Streamlit in Snowflake

- No infrastructure to manage — runs inside Snowflake's compute
- Secure — data never leaves the Snowflake environment
- Shareable — grant access to users via Snowflake roles
- No separate deployment pipeline

### Basic App Structure

```python
import streamlit as st
import snowflake.connector
import polars as pl
import plotly.express as px

conn = st.connection("snowflake")

@st.cache_data
def load_data():
    query = """
SELECT segment, AVG(balance) AS avg_balance
FROM accounts
GROUP BY segment
"""
    return conn.query(query)

df = load_data()

st.title("Account Balance by Segment")
st.dataframe(df)

fig = px.bar(df, x="segment", y="avg_balance")
st.plotly_chart(fig)
```

### Caching in Streamlit

Use `@st.cache_data` to cache function results between user interactions.
This prevents re-running expensive Snowflake queries on every slider
move or button click.

### Deploying a SiS App

1. Create the app in the Snowflake web UI under **Streamlit**
2. Paste or upload your Python file
3. Grant access via Snowflake role permissions

Alternatively, deploy via SQL:

```sql
CREATE STREAMLIT my_app
    ROOT_LOCATION = '@my_stage/streamlit_app'
    MAIN_FILE = 'app.py'
    QUERY_WAREHOUSE = ANALYTICS_WH;
```

### Limitations

- SiS runs on Snowflake's managed Python environment. You cannot
  install arbitrary packages — only those in Snowflake's supported
  package list.
- Apps are tied to a Snowflake account and cannot be shared externally
  without granting Snowflake access.

---

## 31. Code Review Checklist

Use this checklist before opening a merge request and when reviewing
someone else's code.

### Before Opening an MR

- [ ] Code runs end-to-end without errors
- [ ] [Linter](#13-linters) passes with no errors (`pylint score >= 8.0`)
- [ ] All new functions have [docstrings](#9-docstrings)
- [ ] All new functions have [type hints](#12-static-type-checking)
- [ ] [Tests](#22-unit-testing) pass (`pytest` exits with 0)
- [ ] New logic has test coverage
- [ ] No [credentials](#17-safely-storing-secrets) or sensitive data in any file
- [ ] `.env` is in [`.gitignore`](#3-git)
- [ ] No debug code, commented-out blocks, or scratch notes
- [ ] `requirements.txt` is up to date
- [ ] Branch is up to date with `main`

### When Reviewing

- [ ] Is the logic correct?
- [ ] Are edge cases handled?
- [ ] Are error paths logged and handled appropriately?
- [ ] Are variable and function names clear and not redundant?
- [ ] Is there unnecessary complexity? Could this be simpler?
- [ ] Are there any obvious performance issues?
- [ ] Does the code follow the conventions in this manual?

### Merge Criteria

A merge request is ready to merge when:

- All reviewer comments are resolved
- [CI/CD](#32-cicd-pipeline) pipeline passes
- At least one approval from a team member

---

## 32. CI/CD Pipeline

CI/CD (Continuous Integration / Continuous Deployment) automates
testing and deployment. The pipeline runs every time code is pushed
to GitLab.

### Pipeline Entry Point

The pipeline calls `run.py`. This is the single entry point for all
production execution (see [Section 5](#5-required-files)). `run.py`
should import from your modules and orchestrate the full pipeline.

### Branch Strategy

| Branch | Purpose |
|---|---|
| `feature/*` | Your working branch |
| `main` | Reviewed, stable code; merge target |
| `product` | platform-team-controlled; triggers deployment |

Do not push directly to `product`. The path is:
`feature/* → MR → main → the platform team promotes to product`
(see [Section 3](#3-git) for branching strategy).

### `.gitlab-ci.yml`

The pipeline is defined in `.gitlab-ci.yml` at the project root:

```yaml
stages:
  - lint
  - test
  - deploy

lint:
  stage: lint
  script:
    - pip install pylint
    - pylint src/

test:
  stage: test
  script:
    - pip install -r requirements.txt
    - pytest tests/ -v

deploy:
  stage: deploy
  only:
    - product
  script:
    - python run.py
```

### What the Pipeline Checks

- **Lint** — Pylint runs on every push to any branch
- **Test** — pytest runs on every push to any branch
- **Deploy** — `run.py` runs only on the `product` branch

If lint or test fails, the pipeline is red and the MR cannot merge.
Fix the failures before requesting review.

### Reading Pipeline Logs

When a pipeline fails, click the failed job in the GitLab UI to see
the full log. The error will be in the last few lines of output.

---

## 33. Fermi Estimation / T-shirt Sizing

Before writing a line of code, estimate the scope of the work. A rough
estimate prevents surprises and sets expectations with stakeholders.

### Fermi Estimation

A Fermi estimate is an order-of-magnitude guess built from known
quantities. The goal is not precision — it is avoiding being wrong by
a factor of ten.

#### Example

*How long will it take to process 50 million accounts?*

- Each account requires one Snowflake query row and two transforms.
- Snowflake returns roughly 1M rows/second on a medium warehouse.
- 50M rows ÷ 1M rows/s = ~50 seconds for the query.
- Transforms in Polars: ~10M rows/second → 5 seconds.
- Total estimate: **~1 minute**.

Now you know whether to use a small warehouse or a larger one, and
you can tell your stakeholder the job will take "about a minute, not
an hour."

### T-shirt Sizing

T-shirt sizing is a fast way to communicate scope:

| Size | Time | Description |
|---|---|---|
| XS | < 1 day | Trivial: change a filter, add a column |
| S | 1–2 days | Small: new aggregation, existing pattern |
| M | 3–5 days | Medium: new module, some new patterns |
| L | 1–2 weeks | Large: new pipeline, significant design |
| XL | > 2 weeks | Needs breakdown into smaller pieces |

When asked to estimate, give a T-shirt size and a brief rationale.
Do not give exact hour estimates for anything L or larger — the
uncertainty is too high.

### When Estimates Are Wrong

Estimates are wrong. That is normal. What matters is:

- Revising the estimate when new information arrives
- Communicating scope changes to stakeholders early
- Breaking XL items into smaller pieces with independent estimates

---

## 34. Requirements Gathering

Every analytics project starts with a question. Translating that
question into a deliverable requires structured requirements gathering.
Skipping this step is the single biggest cause of rework.

### Why Requirements Gathering Matters

- Prevents building the wrong thing
- Surfaces conflicting assumptions early, when they are cheap to resolve
- Creates a shared definition of "done"
- Provides documentation for future maintainers

### How to Gather Requirements

1. **Identify stakeholders.** Who is asking for the analysis? Who will
   use the output? Who owns the data? These may be different people.

2. **Ask about the decision.** Every analysis should inform a decision.
   Ask: *What decision will this output support? What would you do
   differently if the number is high vs. low?*

3. **Define the output.** What format is expected — a table, a
   dashboard, a model score, a one-pager? Who is the audience?

4. **Clarify the metrics.** What exactly is being measured? How are
   edge cases handled (nulls, cancellations, partial periods)?

5. **Understand the timeline.** When is the decision being made? Work
   backward from that date to set milestones.

6. **Confirm data access.** What tables and fields are needed? Are they
   available in Snowflake? Are there access restrictions?

7. **Document assumptions.** Write down every assumption made during
   discovery. Review them with the stakeholder before building.

### PRD vs. BRD

| | Business Requirements Document (BRD) | Product Requirements Document (PRD) |
|---|---|---|
| **Author** | Business stakeholder | Analyst / product manager |
| **Audience** | Executive sponsors | Development team |
| **Focus** | *What* the business needs and *why* | *What* the system must do and *how* it will behave |
| **Level of detail** | High-level goals and success criteria | Specific features, data fields, acceptance criteria |
| **When written** | Before a project is approved | After the BRD is approved, before development begins |

A BRD answers: *Why are we doing this and what business outcome do we
expect?*

A PRD answers: *What exactly will be built and how will we know it is
correct?*

For most analytics projects you will write a PRD (or an equivalent
analysis brief) rather than a full BRD. The BRD, if it exists, comes
from the business sponsor.

### How to Write a PRD

A minimal analytics PRD should answer:

1. **Problem statement** — What question is being answered and why does
   it matter now?

2. **Stakeholders** — Who requested the work and who will use the
   output?

3. **Success criteria** — How will you know the deliverable is correct
   and complete? Include numerical thresholds where possible.

4. **Data sources** — Which Snowflake tables and fields are used? Note
   any joins, filters, or business rules.

5. **Output specification** — Describe the output in detail: schema,
   granularity, format, refresh cadence (one-time vs. recurring).

6. **Assumptions and exclusions** — List decisions made during
   discovery that the stakeholder agreed to.

7. **Out of scope** — Explicitly state what is NOT being delivered in
   this iteration.

8. **Timeline** — Key milestones and the final delivery date.

Keep PRDs short — one to two pages for most analyses. A PRD that takes
longer to write than the analysis itself is over-engineered. The goal
is alignment, not bureaucracy.

---

## 35. Appendix

---

### A. Command Line

The command line is the fastest interface for Git, virtual environments,
running scripts, and navigating the filesystem. Learn the basics.

#### Navigation

```bash
# Print current directory
pwd

# List files
ls
ls -la  # include hidden files

# Change directory
cd path/to/project
cd ..  # up one level
cd ~   # home directory
```

#### Files and Directories

```bash
# Create a directory
mkdir my_project

# Create a file
touch notes.txt

# Copy a file
cp source.py dest.py

# Move or rename
mv old_name.py new_name.py

# Delete a file (no recycle bin — be careful)
rm file.py

# Delete a directory and its contents
rm -rf my_dir/
```

#### Searching

```bash
# Find files by name
find . -name "*.py"

# Search file contents
grep -r "account_id" src/

# Or with ripgrep (faster)
rg "account_id" src/
```

#### Shortcuts

| Shortcut | Action |
|---|---|
| `Tab` | Autocomplete |
| `Ctrl+C` | Interrupt current process |
| `Ctrl+L` | Clear the terminal |
| `Up arrow` | Previous command |
| `Ctrl+R` | Search command history |

---

### B. Jupyter Notebooks

Notebooks are useful for exploration, experimentation, and narrative
reporting. They are not suitable for production code.

#### When to Use Notebooks

- Interactive data exploration
- One-time analysis with narrative explanation
- Sharing results with non-technical stakeholders

#### When Not to Use Notebooks

- Code that will run in CI/CD
- Functions that will be imported by other modules
- Anything that needs version control at the code level (notebooks diff
  poorly in Git)

#### VS Code Notebooks

VS Code supports `.ipynb` files natively. Run cells with `Shift+Enter`.
Select a kernel by clicking the kernel indicator in the top right.

#### Converting Notebooks to Scripts

When exploration is done and you want to convert it to a proper module:

```bash
jupyter nbconvert --to script notebook.ipynb
```

Then clean up the output, add docstrings, add type hints, and move it
into your project structure.

#### Notebook Best Practices

- Restart the kernel and run all cells before sharing. This confirms
  the notebook is reproducible and that cell execution order does not
  matter.
- Keep cells small and focused. A cell that does ten things is hard
  to debug.
- Use Markdown cells to explain what you are doing and why.
- Do not store large outputs in the notebook — clear outputs before
  committing to Git.

---

### C. PySpark

PySpark is used for distributed processing of very large datasets via
a shared Spark cluster. Use it when data volumes exceed what
a single Snowflake query or Polars DataFrame can handle efficiently.

#### When to Use PySpark

- Datasets that do not fit in memory on a single machine
- Computationally intensive transformations that benefit from
  distribution
- When a Spark cluster is the appropriate compute resource for the task

#### Starting a SparkSession

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("MyAnalyticsJob") \
    .getOrCreate()
```

On a managed Spark cluster, a SparkSession may already be available. Check the notebook
environment before creating one.

#### Reading Data

```python
df = spark.read.parquet("s3://my-bucket/data/accounts.parquet")
df = spark.read.csv("data.csv", header=True, inferSchema=True)
```

#### Basic Operations

```python
from pyspark.sql import functions as F

# Filter
active = df.filter(F.col("status") == "ACTIVE")

# Select
selected = df.select("account_id", "balance", "segment")

# GroupBy
summary = df.groupBy("segment").agg(
    F.avg("balance").alias("avg_balance"),
    F.count("*").alias("n"),
)

# Write output
summary.write.parquet("output/segment_summary.parquet")
```

#### Caching in Spark

```python
df.cache()  # persist in memory
df.unpersist()  # release
```

Cache DataFrames that are used multiple times in the same job.

#### PySpark vs. Polars

Use [Polars](#20-polars-vs-pandas) when data fits in memory. Use
PySpark when it does not. Polars is significantly faster on
single-node workloads; PySpark's overhead is only justified at scale.

---

### D. API Connections

Many external data sources are accessible via REST APIs. Use the
`requests` library for HTTP calls.

#### Basic GET Request

```python
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ["MY_API_KEY"]
BASE_URL = "https://api.example.com"

response = requests.get(
    f"{BASE_URL}/accounts",
    headers={"Authorization": f"Bearer {API_KEY}"},
    params={"status": "active", "limit": 100},
    timeout=30,
)
response.raise_for_status()  # raises on 4xx/5xx
data = response.json()
```

#### Handling Pagination

Many APIs return results in pages. Iterate until there are no more:

```python
results = []
url = f"{BASE_URL}/accounts"

while url:
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    payload = response.json()
    results.extend(payload["data"])
    url = payload.get("next")  # None when done
```

#### Rate Limiting

If the API enforces rate limits, add a delay between requests:

```python
import time

for batch in batches:
    response = requests.post(url, json=batch, timeout=30)
    response.raise_for_status()
    time.sleep(0.1)  # 100ms between requests
```

#### Authentication

Store API keys in `.env` and load with `python-dotenv`. Never hardcode
them. See [Section 17](#17-safely-storing-secrets).

---

### E. Web Scraping

Use web scraping only when a proper API is not available, and only
when scraping is permitted by the site's terms of service.

#### requests + BeautifulSoup

For simple, static HTML pages:

```python
import requests
from bs4 import BeautifulSoup

response = requests.get("https://example.com/table", timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
table = soup.find("table", {"id": "data-table"})

rows = []
for tr in table.find_all("tr")[1:]:  # skip header
    cells = [td.text.strip() for td in tr.find_all("td")]
    rows.append(cells)
```

#### Selenium

For pages that require JavaScript execution or user interaction, use
Selenium with a headless browser:

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--headless")

driver = webdriver.Chrome(options=options)
driver.get("https://example.com")

element = driver.find_element(By.ID, "data-table")
# ... extract data ...
driver.quit()
```

#### Be a Good Citizen

- Respect `robots.txt`
- Add delays between requests (`time.sleep(1)`)
- Use a descriptive `User-Agent` header
- Cache responses during development — do not hammer a server while
  debugging

---

### F. VIM / Nano

When editing files directly on a remote server or in a terminal without
VS Code, you will encounter VIM or Nano. Know enough to navigate and
exit.

#### VIM

VIM has two primary modes: **Normal** (navigation and commands) and
**Insert** (typing text). Press `Esc` to return to Normal mode.

#### Essential Commands

| Command | Action |
|---|---|
| `i` | Enter Insert mode at cursor |
| `Esc` | Return to Normal mode |
| `:w` | Save |
| `:q` | Quit (fails if unsaved changes) |
| `:wq` | Save and quit |
| `:q!` | Quit without saving |
| `dd` | Delete current line |
| `yy` | Copy (yank) current line |
| `p` | Paste below current line |
| `/pattern` | Search forward |
| `n` | Next search result |
| `u` | Undo |
| `Ctrl+R` | Redo |

#### The Fastest Way Out

If you accidentally open VIM and want to exit without doing anything:

```
Esc
:q!
Enter
```

#### Nano

Nano is simpler than VIM — it is always in "insert" mode. Keyboard
shortcuts are shown at the bottom of the screen.

| Shortcut | Action |
|---|---|
| `Ctrl+O` | Save (Write Out) |
| `Ctrl+X` | Exit |
| `Ctrl+K` | Cut current line |
| `Ctrl+U` | Paste |
| `Ctrl+W` | Search |

Nano is friendlier for occasional use. VIM is more powerful for
extended editing sessions.

---

---

### G. Airflow and DAGs

Apache Airflow is a workflow orchestration platform. It lets you define
data pipelines as code, schedule them, monitor runs, and handle
failures automatically.

#### Core Concepts

| Term | Meaning |
|---|---|
| **DAG** | Directed Acyclic Graph — the pipeline definition |
| **Task** | A single unit of work within a DAG (e.g., run a query, move a file) |
| **Operator** | The template for a task type (`PythonOperator`, `BashOperator`, `SnowflakeOperator`, etc.) |
| **Execution date** | The logical date a DAG run represents (not necessarily today) |
| **Schedule interval** | A cron expression or preset (`@daily`, `@hourly`) that controls when runs trigger |

#### A Minimal DAG

```python
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator


def extract():
    print("Extracting data...")


def transform():
    print("Transforming data...")


def load():
    print("Loading data...")


with DAG(
    dag_id="example_etl",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
) as dag:

    t_extract = PythonOperator(
        task_id="extract",
        python_callable=extract,
    )

    t_transform = PythonOperator(
        task_id="transform",
        python_callable=transform,
    )

    t_load = PythonOperator(
        task_id="load",
        python_callable=load,
    )

    t_extract >> t_transform >> t_load
```

The `>>` operator sets task dependencies:
`t_extract >> t_transform` means `t_transform` runs after
`t_extract` succeeds.

#### Common Operators

```python
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.providers.snowflake.operators.snowflake import (
    SnowflakeOperator,
)

# Run Python code
PythonOperator(task_id="my_task", python_callable=my_function)

# Run a shell command
BashOperator(task_id="run_script", bash_command="python etl.py")

# Execute a Snowflake SQL statement
SnowflakeOperator(
    task_id="refresh_table",
    sql="CALL my_schema.refresh_proc();",
    snowflake_conn_id="snowflake_default",
)
```

#### Error Handling in Airflow

Airflow provides several mechanisms for handling task failures.

**Retries:**

```python
PythonOperator(
    task_id="flaky_api_call",
    python_callable=call_api,
    retries=3,
    retry_delay=timedelta(minutes=5),
)
```

**Callbacks:**

```python
def on_failure(context):
    task_id = context["task_instance"].task_id
    dag_id = context["dag"].dag_id
    print(f"Task {task_id} in DAG {dag_id} failed.")
    # Send a Teams/email alert here


PythonOperator(
    task_id="critical_task",
    python_callable=run_critical_work,
    on_failure_callback=on_failure,
)
```

**SLA misses** — alert when a task does not finish within a time limit:

```python
from datetime import timedelta

with DAG(
    dag_id="sla_example",
    sla_miss_callback=my_sla_handler,
    default_args={"sla": timedelta(hours=2)},
    ...
) as dag:
    ...
```

**Best practices for error handling:**

- Always set `retries` for tasks that call external APIs or databases
  — transient network errors are common
- Use `on_failure_callback` to alert the team; do not rely on the
  Airflow UI being checked manually
- Use `depends_on_past=True` only when a run should not proceed if the
  previous day's run failed
- Set `catchup=False` unless you explicitly need backfills — it
  prevents Airflow from queuing hundreds of historical runs on first
  deployment

---

*End of Pythonic Analyst Manual.*
