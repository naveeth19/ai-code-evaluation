# Split Into Chunks

Split a list into chunks of `size`; the last may be shorter. size <= 0 raises ValueError.

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `slicing` | 5/5 | O(n) | O(n) | n^1.1 |
| 2 | `drops_tail` | 2/5 | O(n) | O(n) | not measured |

## `slicing`

Steps by size and validates it.

## `drops_tail`

Floor division discards the remainder.

**Failed cases**

- remainder (edge): expected [[1, 2], [3]], got [[1, 2]]
- zero size (edge): raised ZeroDivisionError: integer division or modulo by zero
- negative size (edge): expected ValueError, got []

## Edge cases exercised

- remainder
- empty
- zero size
- negative size

## Verdict

`slicing` is correct and validates input.
