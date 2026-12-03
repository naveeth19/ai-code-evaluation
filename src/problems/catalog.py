"""Ten problems, each with a plausible but flawed solution and better ones.

The flawed solutions are written deliberately to reproduce mistake patterns
worth catching in review. They are not output captured from any AI model.
"""

from codeeval.model import Case, Problem, Solution

from . import solutions as s


def _problem(slug, title, statement, solutions, cases, verdict, **extra):
    return Problem(slug, title, statement, tuple(solutions), tuple(cases), verdict, **extra)


_ALL = [
    _problem(
        "two-sum", "Two Sum",
        "Return indices (i, j), i < j, of two values adding to target, or None.",
        [
            Solution("brute_force", s.two_sum_brute, "O(n^2)", "O(1)", "Checks every pair."),
            Solution("hash_map", s.two_sum_hash, "O(n)", "O(n)", "Looks up the complement before storing."),
            Solution("index_lookup", s.two_sum_reuse, "O(n^2)", "O(1)", "`list.index` can return the current element itself."),
        ],
        [
            Case("basic", ([2, 7, 11, 15], 9), (0, 1)),
            Case("duplicate values", ([3, 3], 6), (0, 1), edge=True),
            Case("element must not pair with itself", ([3, 2, 4], 6), (1, 2), edge=True),
            Case("no answer", ([1, 2], 10), None, edge=True),
            Case("empty", ([], 0), None, edge=True),
        ],
        "`hash_map` wins: linear time for linear memory. `brute_force` is correct and preferable only if memory is tight and n is small. `index_lookup` looks clever but reuses an element.",
        scale=lambda n: (list(range(n)), -1),
    ),
    _problem(
        "valid-parentheses", "Valid Parentheses",
        "Return True if every bracket in ()[]{} is closed in the right order.",
        [
            Solution("counting", s.parens_count, "O(n)", "O(1)", "Only counts brackets, so order and nesting are ignored."),
            Solution("stack", s.parens_stack, "O(n)", "O(n)", "Matches each closer with the latest opener."),
        ],
        [
            Case("nested", ("{[()]}",), True),
            Case("empty", ("",), True, edge=True),
            Case("wrong order", (")(",), False, edge=True),
            Case("interleaved", ("([)]",), False, edge=True),
            Case("unclosed", ("((",), False, edge=True),
        ],
        "`stack` is the only correct one. `counting` is a typical shortcut that passes happy-path tests.",
        scale=lambda n: ("(" * n + ")" * n,), sizes=(2000, 32000),
    ),
    _problem(
        "binary-search", "Binary Search",
        "Return the index of target in a sorted list, or -1.",
        [
            Solution("off_by_one", s.search_off_by_one, "O(log n)", "O(1)", "`while low < high` never examines the last candidate."),
            Solution("bisect", s.search_bisect, "O(log n)", "O(1)", "Delegates to the standard library and verifies the hit."),
            Solution("linear", s.search_linear, "O(n)", "O(1)", "Correct but ignores that the input is sorted."),
        ],
        [
            Case("middle", ([1, 3, 5, 7, 9], 5), 2),
            Case("last element", ([1, 3, 5], 5), 2, edge=True),
            Case("single element", ([4], 4), 0, edge=True),
            Case("absent", ([1, 3], 2), -1, edge=True),
            Case("past the end", ([1, 3], 9), -1, edge=True),
            Case("empty", ([], 1), -1, edge=True),
        ],
        "`bisect` wins. `linear` ranks above the broken version because a slow right answer beats a fast wrong one.",
        scale=lambda n: (list(range(n)), n - 1), sizes=(10_000, 320_000),
    ),
    _problem(
        "merge-intervals", "Merge Intervals",
        "Merge overlapping or touching (start, end) intervals; return them sorted.",
        [
            Solution("assumes_sorted", s.merge_unsorted, "O(n)", "O(n)", "Silently assumes sorted input."),
            Solution("shrinks_end", s.merge_shrinks, "O(n log n)", "O(n)", "Overwrites the end, losing it for nested intervals; also sorts the caller's list."),
            Solution("sort_and_max", s.merge_sorted, "O(n log n)", "O(n)", "Sorts a copy and keeps the larger end."),
        ],
        [
            Case("overlap", ([(1, 3), (2, 6)],), [(1, 6)]),
            Case("unsorted", ([(8, 10), (1, 3)],), [(1, 3), (8, 10)], edge=True),
            Case("nested", ([(1, 10), (2, 3)],), [(1, 10)], edge=True),
            Case("touching", ([(1, 2), (2, 3)],), [(1, 3)], edge=True),
            Case("empty", ([],), [], edge=True),
        ],
        "`sort_and_max` is correct. `assumes_sorted` is faster only because it skips a required step.",
        scale=lambda n: ([(i * 3, i * 3 + 1) for i in range(n, 0, -1)],),
    ),
    _problem(
        "fibonacci", "Fibonacci",
        "Return F(n) with F(0)=0, F(1)=1. Raise ValueError for negative n.",
        [
            Solution("naive_recursive", s.fib_naive, "O(2^n)", "O(n)", "Recomputes subproblems and returns negative input unchanged."),
            Solution("memoised", s.fib_memo, "O(n)", "O(n)", "Cached recursion; still bounded by the recursion limit."),
            Solution("iterative", s.fib_iterative, "O(n)", "O(1)", "Two rolling variables."),
        ],
        [
            Case("zero", (0,), 0, edge=True),
            Case("ten", (10,), 55),
            Case("negative", (-1,), raises=ValueError, edge=True),
            Case("deep input", (5000,), s.fib_iterative(5000), edge=True),
        ],
        "`iterative` wins on space and has no recursion limit. Memoisation fixes the time but not the depth.",
    ),
    _problem(
        "remove-duplicates", "Remove Duplicates, Keep Order",
        "Return a new list with first occurrences only. Do not modify the input.",
        [
            Solution("set_conversion", s.dedupe_set, "O(n)", "O(n)", "A set does not preserve order."),
            Solution("list_scan", s.dedupe_scan, "O(n^2)", "O(n)", "Membership test scans the output list."),
            Solution("dict_keys", s.dedupe_dict, "O(n)", "O(n)", "Dictionaries preserve insertion order."),
        ],
        [
            Case("order matters", ([30, 10, 30, 20],), [30, 10, 20]),
            Case("strings", (["b", "a", "b"],), ["b", "a"]),
            Case("all same", ([1, 1, 1],), [1], edge=True),
            Case("empty", ([],), [], edge=True),
        ],
        "`dict_keys` wins for hashable items. `list_scan` is the fallback for unhashable ones.",
        scale=lambda n: (list(range(n)),),
    ),
    _problem(
        "palindrome", "Phrase Palindrome",
        "Ignoring case and non-alphanumerics, is the text a palindrome?",
        [
            Solution("raw_reverse", s.palindrome_raw, "O(n)", "O(n)", "Compares the string without normalising."),
            Solution("normalise_reverse", s.palindrome_reverse, "O(n)", "O(n)", "Cleans, then compares with the reverse."),
            Solution("two_pointer", s.palindrome_pointers, "O(n)", "O(1)", "Skips punctuation in place."),
        ],
        [
            Case("simple", ("level",), True),
            Case("sentence", ("A man, a plan, a canal: Panama",), True, edge=True),
            Case("only punctuation", ("?!",), True, edge=True),
            Case("digits and letters", ("0P",), False, edge=True),
            Case("empty", ("",), True, edge=True),
        ],
        "`two_pointer` uses less memory, but `normalise_reverse` is easier to read and the better default unless inputs are very large.",
        scale=lambda n: ("a" * n,), sizes=(2000, 32000),
    ),
    _problem(
        "max-subarray", "Maximum Subarray Sum",
        "Largest sum of a non-empty contiguous slice. Raise ValueError if empty.",
        [
            Solution("zero_floor", s.subarray_zero, "O(n)", "O(1)", "Starting at 0 returns 0 for all-negative input."),
            Solution("all_slices", s.subarray_brute, "O(n^2)", "O(1)", "Running sum from every start."),
            Solution("kadane", s.subarray_kadane, "O(n)", "O(1)", "Extend or restart at each element."),
        ],
        [
            Case("mixed", ([-2, 1, -3, 4, -1, 2, 1, -5, 4],), 6),
            Case("all negative", ([-3, -1, -2],), -1, edge=True),
            Case("single", ([5],), 5, edge=True),
            Case("empty", ([],), raises=ValueError, edge=True),
        ],
        "`kadane` wins. `zero_floor` is the classic bug: right on most inputs, wrong when every value is negative.",
        scale=lambda n: ([1] * n,),
    ),
    _problem(
        "chunk-list", "Split Into Chunks",
        "Split a list into chunks of `size`; the last may be shorter. size <= 0 raises ValueError.",
        [
            Solution("drops_tail", s.chunk_drops, "O(n)", "O(n)", "Floor division discards the remainder."),
            Solution("slicing", s.chunk_slices, "O(n)", "O(n)", "Steps by size and validates it."),
        ],
        [
            Case("even split", ([1, 2, 3, 4], 2), [[1, 2], [3, 4]]),
            Case("remainder", ([1, 2, 3], 2), [[1, 2], [3]], edge=True),
            Case("empty", ([], 3), [], edge=True),
            Case("zero size", ([1], 0), raises=ValueError, edge=True),
            Case("negative size", ([1], -1), raises=ValueError, edge=True),
        ],
        "`slicing` is correct and validates input.",
        scale=lambda n: (list(range(n)), 3), sizes=(3000, 48000),
    ),
    _problem(
        "parse-port", "Parse a Port Number",
        "Parse a string to a port in 1..65535. Anything else raises ValueError.",
        [
            Solution("swallow_errors", s.port_swallow, "O(n)", "O(1)", "Hides bad input behind a default value."),
            Solution("validated", s.port_validated, "O(n)", "O(1)", "Converts, then range-checks."),
        ],
        [
            Case("normal", ("8080",), 8080),
            Case("whitespace", (" 80 ",), 80, edge=True),
            Case("upper bound", ("65535",), 65535, edge=True),
            Case("zero", ("0",), raises=ValueError, edge=True),
            Case("too large", ("65536",), raises=ValueError, edge=True),
            Case("not a number", ("http",), raises=ValueError, edge=True),
        ],
        "`validated` fails loudly. A silent default turns a configuration error into a production mystery.",
    ),
]

PROBLEMS = {p.slug: p for p in _ALL}
