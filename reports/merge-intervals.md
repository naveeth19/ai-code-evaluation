# Merge Intervals

Merge overlapping or touching (start, end) intervals; return them sorted.

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `sort_and_max` | 5/5 | O(n log n) | O(n) | n^1.1 |
| 2 | `assumes_sorted` | 4/5 | O(n) | O(n) | not measured |
| 3 | `shrinks_end` | 3/5 | O(n log n) | O(n) | not measured |

## `sort_and_max`

Sorts a copy and keeps the larger end.

## `assumes_sorted`

Silently assumes sorted input.

**Failed cases**

- unsorted (edge): expected [(1, 3), (8, 10)], got [(8, 10)]

## `shrinks_end`

Overwrites the end, losing it for nested intervals; also sorts the caller's list.

**Failed cases**

- unsorted (edge): modified its input
- nested (edge): expected [(1, 10)], got [(1, 3)]

**Static findings**

- mutates caller's argument 'intervals' in place

## Edge cases exercised

- unsorted
- nested
- touching
- empty

## Verdict

`sort_and_max` is correct. `assumes_sorted` is faster only because it skips a required step.
