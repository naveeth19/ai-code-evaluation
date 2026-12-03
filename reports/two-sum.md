# Two Sum

Return indices (i, j), i < j, of two values adding to target, or None.

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `hash_map` | 5/5 | O(n) | O(n) | n^1.2 |
| 2 | `brute_force` | 5/5 | O(n^2) | O(1) | n^2.0 |
| 3 | `index_lookup` | 3/5 | O(n^2) | O(1) | not measured |

## `hash_map`

Looks up the complement before storing.

## `brute_force`

Checks every pair.

## `index_lookup`

`list.index` can return the current element itself.

**Failed cases**

- duplicate values (edge): expected (0, 1), got (0, 0)
- element must not pair with itself (edge): expected (1, 2), got (0, 0)

## Edge cases exercised

- duplicate values
- element must not pair with itself
- no answer
- empty

## Verdict

`hash_map` wins: linear time for linear memory. `brute_force` is correct and preferable only if memory is tight and n is small. `index_lookup` looks clever but reuses an element.
