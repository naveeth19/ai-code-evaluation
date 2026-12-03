"""Static checks for mistakes that tests often miss."""

import ast
import inspect
import textwrap
from typing import Callable

_MUTATORS = {"remove", "pop", "append", "insert", "clear", "extend"}


def find_defects(func: Callable) -> list[str]:
    """Return human-readable findings for one function's source."""
    tree = ast.parse(textwrap.dedent(inspect.getsource(func)))
    parameters = set(inspect.signature(func).parameters)
    findings: set[str] = set()

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            defaults = node.args.defaults + [d for d in node.args.kw_defaults if d]
            if any(isinstance(d, (ast.List, ast.Dict, ast.Set)) for d in defaults):
                findings.add("mutable default argument is shared between calls")
        elif isinstance(node, ast.ExceptHandler):
            if node.type is None:
                findings.add("bare except also catches KeyboardInterrupt")
            if all(isinstance(s, ast.Pass) for s in node.body):
                findings.add("exception silently swallowed")
        elif isinstance(node, ast.Compare):
            for op, right in zip(node.ops, node.comparators):
                is_none = isinstance(right, ast.Constant) and right.value is None
                if is_none and isinstance(op, (ast.Eq, ast.NotEq)):
                    findings.add("compares to None with ==/!= instead of is")
        elif isinstance(node, ast.For) and isinstance(node.iter, ast.Name):
            if _mutates(node, node.iter.id):
                findings.add(f"modifies '{node.iter.id}' while iterating over it")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            target = node.func.value
            in_place = node.func.attr in {"sort", "reverse"}
            if in_place and isinstance(target, ast.Name) and target.id in parameters:
                findings.add(f"mutates caller's argument '{target.id}' in place")

    return sorted(findings)


def _mutates(loop: ast.For, name: str) -> bool:
    return any(
        isinstance(n, ast.Call)
        and isinstance(n.func, ast.Attribute)
        and n.func.attr in _MUTATORS
        and isinstance(n.func.value, ast.Name)
        and n.func.value.id == name
        for n in ast.walk(loop)
    )
