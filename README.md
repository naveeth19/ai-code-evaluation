# ai-code-evaluation

Compare several solutions to one programming problem and explain which is better.

## Problem statement
Generated code often looks right and passes the obvious example. A reviewer has
to find the input that breaks it, judge its cost and justify the choice.

## Features
- 10 problems, each with at least two solutions and explicit edge cases
- Test runner with per-case timeout, exception expectations and input-mutation detection
- AST checks: mutable defaults, bare or silent `except`, `== None`, mutation during iteration, in-place sorting of arguments
- Declared time/space complexity plus a measured growth estimate
- Markdown reports with ranking and a written verdict

The flawed solutions were written deliberately to reproduce common mistake
patterns. They are not captured output from any AI model.

## Technology
Python 3.10+, standard library only at run time; pytest for tests.

## Architecture
```mermaid
flowchart LR
    C[problems/catalog.py] --> R[runner.py]
    S[problems/solutions.py] --> C
    K[checks.py AST analysis] --> R
    R --> P[report.py] --> M[reports/*.md]
    CLI[cli.py] --> R
```

## Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## How to run
```bash
codeeval                          # list problems
codeeval merge-intervals          # print one report
codeeval all --out reports        # regenerate every report
```

## Testing
```bash
pytest
```
The tests assert exactly which cases each flawed solution fails, so a change
that hides a defect, or breaks a correct solution, fails the build.

## Sample output
See [reports/merge-intervals.md](reports/merge-intervals.md). `codeeval all`
prints lines such as `merge-intervals: best = sort_and_max`.
Method: [docs/methodology.md](docs/methodology.md).

## Limitations
- Runs candidate code **in process with no sandbox**. Never run untrusted code with it.
- Timeouts use `SIGALRM`, so macOS and Linux only.
- Static checks are heuristics and will miss aliased or indirect mutations.
- Complexity labels are a reviewer's judgement; measured growth is approximate.
- The set-ordering defect in `remove-duplicates` can vary between runs for strings.

## Future improvements
- Run candidates in an isolated subprocess with memory limits
- Property-based testing to discover failing inputs automatically
- Load external candidate files instead of a built-in catalog
