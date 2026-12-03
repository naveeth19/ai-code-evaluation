"""Run test cases against solutions and measure how run time grows."""

import copy
import math
import signal
import time
from contextlib import contextmanager

from .checks import find_defects
from .model import Case, CaseResult, Evaluation, Problem, Solution


class CaseTimeout(BaseException):
    """Derives from BaseException so a solution's `except Exception` cannot eat it."""


@contextmanager
def time_limit(seconds: float):
    """Interrupt runaway code. Uses SIGALRM: POSIX, main thread only."""

    def _raise(signum, frame):
        raise CaseTimeout()

    previous = signal.signal(signal.SIGALRM, _raise)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def run_case(solution: Solution, case: Case, timeout: float = 2.0) -> CaseResult:
    args = copy.deepcopy(case.args)
    try:
        with time_limit(timeout):
            actual = solution.func(*args)
    except CaseTimeout:
        return CaseResult(case, False, f"timed out after {timeout}s")
    except Exception as error:  # candidate code may raise anything
        if case.raises and isinstance(error, case.raises):
            return CaseResult(case, True)
        return CaseResult(case, False, f"raised {type(error).__name__}: {error}")

    if case.raises:
        return CaseResult(case, False, f"expected {case.raises.__name__}, got {actual!r}")
    if actual != case.expected:
        return CaseResult(case, False, f"expected {case.expected!r}, got {actual!r}")
    if args != case.args:
        return CaseResult(case, False, "modified its input")
    return CaseResult(case, True)


def measure_growth(problem: Problem, solution: Solution, repeats: int = 5) -> float | None:
    """Estimate k in time ~ n**k from two input sizes.

    A rough signal only: noise, caching and constant factors all distort it.
    """
    if problem.scale is None:
        return None
    timings = []
    for size in problem.sizes:
        best = math.inf
        for _ in range(repeats):
            args = problem.scale(size)
            try:
                with time_limit(10):
                    start = time.perf_counter()
                    solution.func(*args)
                    best = min(best, time.perf_counter() - start)
            except (Exception, CaseTimeout):
                return None
        timings.append(best)
    small, large = problem.sizes
    return math.log(timings[1] / max(timings[0], 1e-9)) / math.log(large / small)


def evaluate(problem: Problem, timing: bool = True) -> list[Evaluation]:
    evaluations = []
    for solution in problem.solutions:
        evaluation = Evaluation(solution)
        evaluation.results = [run_case(solution, c) for c in problem.cases]
        evaluation.findings = find_defects(solution.func)
        # Timing an incorrect solution is meaningless: it may be fast because it is wrong.
        if timing and evaluation.correct:
            evaluation.growth = measure_growth(problem, solution)
        evaluations.append(evaluation)
    return evaluations
