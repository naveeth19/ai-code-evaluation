"""Pin which solutions are correct and which cases expose the flawed ones."""

import pytest

from codeeval.runner import run_case
from problems.catalog import PROBLEMS

# (problem, solution) -> names of the cases it must fail. Everything else passes all.
KNOWN_DEFECTS = {
    ("two-sum", "index_lookup"): {"element must not pair with itself", "duplicate values"},
    ("valid-parentheses", "counting"): {"wrong order", "interleaved"},
    ("binary-search", "off_by_one"): {"last element", "single element"},
    ("merge-intervals", "assumes_sorted"): {"unsorted"},
    ("merge-intervals", "shrinks_end"): {"nested", "unsorted"},
    ("fibonacci", "naive_recursive"): {"negative", "deep input"},
    ("fibonacci", "memoised"): {"deep input"},
    ("remove-duplicates", "set_conversion"): {"order matters", "strings"},
    ("palindrome", "raw_reverse"): {"sentence", "only punctuation"},
    ("max-subarray", "zero_floor"): {"all negative", "empty"},
    ("chunk-list", "drops_tail"): {"remainder", "zero size", "negative size"},
    ("parse-port", "swallow_errors"): {"zero", "too large", "not a number"},
}

PAIRS = [(p, s) for p in PROBLEMS.values() for s in p.solutions]


@pytest.mark.parametrize("problem,solution", PAIRS, ids=[f"{p.slug}:{s.name}" for p, s in PAIRS])
def test_solution_fails_exactly_the_expected_cases(problem, solution):
    failed = {c.name for c in problem.cases if not run_case(solution, c).passed}
    expected = KNOWN_DEFECTS.get((problem.slug, solution.name), set())
    # set iteration order varies between processes, so that defect may hide on a given run
    if solution.name == "set_conversion":
        assert failed <= expected
    else:
        assert failed == expected


def test_catalog_has_ten_problems_with_a_correct_solution_each():
    assert len(PROBLEMS) >= 10
    for problem in PROBLEMS.values():
        assert len(problem.solutions) >= 2
        assert any((problem.slug, s.name) not in KNOWN_DEFECTS for s in problem.solutions)
