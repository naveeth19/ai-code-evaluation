"""Command line entry point."""

import argparse
import sys
from pathlib import Path

from problems.catalog import PROBLEMS

from .report import rank, render
from .runner import evaluate


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="codeeval", description=__doc__)
    parser.add_argument("problem", nargs="?", help="problem slug, or 'all'")
    parser.add_argument("--out", type=Path, help="directory for Markdown reports")
    parser.add_argument("--no-timing", action="store_true", help="skip growth measurement")
    options = parser.parse_args(argv)

    if not options.problem:
        for slug, problem in PROBLEMS.items():
            print(f"{slug:24} {problem.title}")
        return 0
    if options.problem != "all" and options.problem not in PROBLEMS:
        print(f"unknown problem: {options.problem}", file=sys.stderr)
        return 2

    slugs = list(PROBLEMS) if options.problem == "all" else [options.problem]
    for slug in slugs:
        problem = PROBLEMS[slug]
        evaluations = evaluate(problem, timing=not options.no_timing)
        report = render(problem, evaluations)
        if options.out:
            options.out.mkdir(parents=True, exist_ok=True)
            (options.out / f"{slug}.md").write_text(report)
            best = rank(evaluations)[0]
            print(f"{slug}: best = {best.solution.name}")
        else:
            print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
