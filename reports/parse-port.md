# Parse a Port Number

Parse a string to a port in 1..65535. Anything else raises ValueError.

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `validated` | 6/6 | O(n) | O(1) | not measured |
| 2 | `swallow_errors` | 3/6 | O(n) | O(1) | not measured |

## `validated`

Converts, then range-checks.

## `swallow_errors`

Hides bad input behind a default value.

**Failed cases**

- zero (edge): expected ValueError, got 0
- too large (edge): expected ValueError, got 65536
- not a number (edge): expected ValueError, got 80

**Static findings**

- bare except also catches KeyboardInterrupt

## Edge cases exercised

- whitespace
- upper bound
- zero
- too large
- not a number

## Verdict

`validated` fails loudly. A silent default turns a configuration error into a production mystery.
