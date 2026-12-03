"""Data types shared by problems, the runner and the report writer."""

from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass(frozen=True)
class Case:
    name: str
    args: tuple
    expected: Any = None
    raises: type[BaseException] | None = None
    edge: bool = False


@dataclass(frozen=True)
class Solution:
    name: str
    func: Callable
    time: str  # worst case, established by reading the code
    space: str  # auxiliary space
    notes: str


@dataclass(frozen=True)
class Problem:
    slug: str
    title: str
    statement: str
    solutions: tuple[Solution, ...]
    cases: tuple[Case, ...]
    verdict: str  # the human judgement: which is better and why
    scale: Callable[[int], tuple] | None = None  # builds worst-case input of size n
    sizes: tuple[int, int] = (500, 4000)


@dataclass
class CaseResult:
    case: Case
    passed: bool
    detail: str = ""


@dataclass
class Evaluation:
    solution: Solution
    results: list[CaseResult] = field(default_factory=list)
    findings: list[str] = field(default_factory=list)
    growth: float | None = None  # measured exponent k in time ~ n**k

    @property
    def passed(self) -> int:
        return sum(r.passed for r in self.results)

    @property
    def correct(self) -> bool:
        return self.passed == len(self.results)
