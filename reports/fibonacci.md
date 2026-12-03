# Fibonacci

Return F(n) with F(0)=0, F(1)=1. Raise ValueError for negative n.

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `iterative` | 4/4 | O(n) | O(1) | not measured |
| 2 | `memoised` | 3/4 | O(n) | O(n) | not measured |
| 3 | `naive_recursive` | 2/4 | O(2^n) | O(n) | not measured |

## `iterative`

Two rolling variables.

## `memoised`

Cached recursion; still bounded by the recursion limit.

**Failed cases**

- deep input (edge): raised RecursionError: maximum recursion depth exceeded while calling a Python object

## `naive_recursive`

Recomputes subproblems and returns negative input unchanged.

**Failed cases**

- negative (edge): expected ValueError, got -1
- deep input (edge): raised RecursionError: maximum recursion depth exceeded

## Edge cases exercised

- zero
- negative
- deep input

## Verdict

`iterative` wins on space and has no recursion limit. Memoisation fixes the time but not the depth.
