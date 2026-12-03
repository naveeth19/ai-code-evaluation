# Valid Parentheses

Return True if every bracket in ()[]{} is closed in the right order.

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `stack` | 5/5 | O(n) | O(n) | n^1.0 |
| 2 | `counting` | 3/5 | O(n) | O(1) | not measured |

## `stack`

Matches each closer with the latest opener.

## `counting`

Only counts brackets, so order and nesting are ignored.

**Failed cases**

- wrong order (edge): expected False, got True
- interleaved (edge): expected False, got True

## Edge cases exercised

- empty
- wrong order
- interleaved
- unclosed

## Verdict

`stack` is the only correct one. `counting` is a typical shortcut that passes happy-path tests.
