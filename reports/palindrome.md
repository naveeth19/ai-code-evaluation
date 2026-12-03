# Phrase Palindrome

Ignoring case and non-alphanumerics, is the text a palindrome?

## Results

| Rank | Solution | Cases passed | Time | Space | Measured growth |
|---|---|---|---|---|---|
| 1 | `two_pointer` | 5/5 | O(n) | O(1) | n^1.1 |
| 2 | `normalise_reverse` | 5/5 | O(n) | O(n) | n^1.1 |
| 3 | `raw_reverse` | 3/5 | O(n) | O(n) | not measured |

## `two_pointer`

Skips punctuation in place.

## `normalise_reverse`

Cleans, then compares with the reverse.

## `raw_reverse`

Compares the string without normalising.

**Failed cases**

- sentence (edge): expected True, got False
- only punctuation (edge): expected True, got False

## Edge cases exercised

- sentence
- only punctuation
- digits and letters
- empty

## Verdict

`two_pointer` uses less memory, but `normalise_reverse` is easier to read and the better default unless inputs are very large.
