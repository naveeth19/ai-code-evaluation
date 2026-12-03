# Evaluation methodology

## Order of judgement
1. **Correctness.** Every case must pass: expected value or expected exception,
   within the time limit, without modifying the input. A solution that fails
   any case ranks below every solution that passes all of them.
2. **Time complexity**, then **auxiliary space**. Both are declared by the
   reviewer after reading the code.
3. **Static findings**, as a tie-break.
4. **Written verdict.** The reviewer's judgement, which may disagree with the
   ranking. In `palindrome`, `two_pointer` ranks first on memory, but the
   verdict recommends `normalise_reverse` as the default for readability.

## Why complexity is declared, not computed
Complexity cannot be derived reliably by running code. The tool measures a
growth exponent from two input sizes only as a sanity check on the declared
value. Values near 1 suggest linear or n log n; near 2, quadratic. Early
returns, caching and machine noise can mislead it. Logarithmic code shows
roughly n^0.

## Writing edge cases
For each problem consider: empty input, a single element, duplicates, boundary
values, negative values, unsorted input, invalid input, very deep or large input.

## Review checklist for a candidate solution
- Does it solve the stated problem, including what the statement implies?
- Which input would break it? Add that case before judging.
- Does it modify arguments or share state between calls?
- Does it hide errors?
- Is the extra complexity of the faster version justified at realistic sizes?
