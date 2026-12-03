import time

from codeeval.checks import find_defects
from codeeval.cli import main
from codeeval.model import Case, Solution
from codeeval.report import rank, render
from codeeval.runner import evaluate, run_case
from problems.catalog import PROBLEMS


def solution(func):
    return Solution(func.__name__, func, "O(n)", "O(1)", "")


def test_runner_times_out_even_if_candidate_catches_exception():
    def hang():
        while True:
            try:
                time.sleep(0.01)
            except Exception:
                pass

    result = run_case(solution(hang), Case("loop", ()), timeout=0.1)
    assert not result.passed and "timed out" in result.detail


def test_runner_flags_input_mutation_without_altering_the_case():
    def pops(items):
        return items.pop()

    case = Case("pop", ([1, 2],), 2)
    assert run_case(solution(pops), case).detail == "modified its input"
    assert case.args == ([1, 2],)


def test_static_checks_report_each_defect():
    def bad(items, seen=[]):
        items.sort()
        for item in items:
            if item == None:  # noqa: E711
                items.remove(item)
        try:
            pass
        except:  # noqa: E722
            pass

    findings = " | ".join(find_defects(bad))
    for fragment in ["mutable default", "bare except", "swallowed", "None", "iterating", "in place"]:
        assert fragment in findings


def test_static_checks_accept_clean_code():
    def clean(items):
        return sorted(items)

    assert find_defects(clean) == []


def test_correct_solution_outranks_faster_incorrect_one():
    ranked = rank(evaluate(PROBLEMS["merge-intervals"], timing=False))
    assert ranked[0].solution.name == "sort_and_max"


def test_report_names_failures_and_verdict():
    problem = PROBLEMS["max-subarray"]
    text = render(problem, evaluate(problem, timing=False))
    assert "all negative (edge)" in text and "## Verdict" in text


def test_cli_writes_report_and_rejects_unknown_problem(tmp_path):
    assert main(["two-sum", "--no-timing", "--out", str(tmp_path)]) == 0
    assert (tmp_path / "two-sum.md").exists()
    assert main(["nope"]) == 2
