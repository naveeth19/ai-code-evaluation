# Remove Duplicates, Keep Order

Return a new list with first occurrences only. Do not modify the input.

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `dict_keys` | 4/4 | O(n) | O(n) | n^1.0 |
| 2 | `list_scan` | 4/4 | O(n^2) | O(n) | n^2.0 |
| 3 | `set_conversion` | 2/4 | O(n) | O(n) | not measured |

## `dict_keys`

Dictionaries preserve insertion order.

## `list_scan`

Membership test scans the output list.

## `set_conversion`

A set does not preserve order.

**Failed cases**

- order matters: expected [30, 10, 20], got [10, 20, 30]
- strings: expected ['b', 'a'], got ['a', 'b']

## Edge cases exercised

- all same
- empty

## Verdict

`dict_keys` wins for hashable items. `list_scan` is the fallback for unhashable ones.
