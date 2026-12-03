"""Turn evaluations into a ranked Markdown report."""

from .model import Evaluation, Problem

_ORDER = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(2^n)"]


def _cost(label: str) -> int:
    return _ORDER.index(label) if label in _ORDER else len(_ORDER)


def rank(evaluations: list[Evaluation]) -> list[Evaluation]:
    """Correctness dominates; then time, space and static findings."""
    return sorted(
        evaluations,
        key=lambda e: (
            len(e.results) - e.passed,
            _cost(e.solution.time),
            _cost(e.solution.space),
            len(e.findings),
        ),
    )


def render(problem: Problem, evaluations: list[Evaluation]) -> str:
    lines = [f"# {problem.title}", "", problem.statement, "", "## Results", ""]
    lines.append("| Rank | Solution | Cases passed | Time | Space | Measured growth |")
    lines.append("|---|---|---|---|---|---|")
    ranked = rank(evaluations)
    for position, e in enumerate(ranked, 1):
        growth = "not measured" if e.growth is None else f"n^{e.growth:.1f}"
        lines.append(
            f"| {position} | `{e.solution.name}` | {e.passed}/{len(e.results)} | "
            f"{e.solution.time} | {e.solution.space} | {growth} |"
        )
    for e in ranked:
        lines += ["", f"## `{e.solution.name}`", "", e.solution.notes]
        failures = [r for r in e.results if not r.passed]
        if failures:
            lines += ["", "**Failed cases**", ""]
            lines += [
                f"- {r.case.name}{' (edge)' if r.case.edge else ''}: {r.detail}"
                for r in failures
            ]
        if e.findings:
            lines += ["", "**Static findings**", ""]
            lines += [f"- {finding}" for finding in e.findings]
    edges = [c.name for c in problem.cases if c.edge]
    lines += ["", "## Edge cases exercised", ""] + [f"- {name}" for name in edges]
    lines += ["", "## Verdict", "", problem.verdict, ""]
    return "\n".join(lines)
