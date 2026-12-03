# Binary Search

Return the index of target in a sorted list, or -1.

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `bisect` | 6/6 | O(log n) | O(1) | n^0.5 |
| 2 | `linear` | 6/6 | O(n) | O(1) | n^1.0 |
| 3 | `off_by_one` | 4/6 | O(log n) | O(1) | not measured |

## `bisect`

Delegates to the standard library and verifies the hit.

## `linear`

Correct but ignores that the input is sorted.

## `off_by_one`

`while low < high` never examines the last candidate.

**Failed cases**

- last element (edge): expected 2, got -1
- single element (edge): expected 0, got -1

## Edge cases exercised

- last element
- single element
- absent
- past the end
- empty

## Verdict

`bisect` wins. `linear` ranks above the broken version because a slow right answer beats a fast wrong one.
