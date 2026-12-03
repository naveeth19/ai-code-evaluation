# Maximum Subarray Sum

Largest sum of a non-empty contiguous slice. Raise ValueError if empty.

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `kadane` | 4/4 | O(n) | O(1) | n^1.0 |
| 2 | `all_slices` | 4/4 | O(n^2) | O(1) | n^2.0 |
| 3 | `zero_floor` | 2/4 | O(n) | O(1) | not measured |

## `kadane`

Extend or restart at each element.

## `all_slices`

Running sum from every start.

## `zero_floor`

Starting at 0 returns 0 for all-negative input.

**Failed cases**

- all negative (edge): expected -1, got 0
- empty (edge): expected ValueError, got 0

## Edge cases exercised

- all negative
- single
- empty

## Verdict

`kadane` wins. `zero_floor` is the classic bug: right on most inputs, wrong when every value is negative.
