"""Candidate solutions. Several are intentionally defective; see catalog.py."""

from bisect import bisect_left
from functools import lru_cache


def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None


def two_sum_hash(nums, target):
    seen = {}
    for j, value in enumerate(nums):
        if target - value in seen:
            return (seen[target - value], j)
        seen[value] = j
    return None


def two_sum_reuse(nums, target):
    for i, value in enumerate(nums):
        if target - value in nums:
            return (i, nums.index(target - value))
    return None


def parens_count(text):
    return all(text.count(a) == text.count(b) for a, b in ("()", "[]", "{}"))


def parens_stack(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in pairs.values():
            stack.append(char)
        elif char in pairs and (not stack or stack.pop() != pairs[char]):
            return False
    return not stack


def search_off_by_one(items, target):
    low, high = 0, len(items) - 1
    while low < high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def search_bisect(items, target):
    index = bisect_left(items, target)
    return index if index < len(items) and items[index] == target else -1


def search_linear(items, target):
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


def merge_unsorted(intervals):
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def merge_shrinks(intervals):
    intervals.sort()
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], end)
        else:
            merged.append((start, end))
    return merged


def merge_sorted(intervals):
    return merge_unsorted(sorted(intervals))


def fib_naive(n):
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_memo(n):
    if n < 0:
        raise ValueError("n must be non-negative")

    @lru_cache(maxsize=None)
    def term(k):
        return k if k < 2 else term(k - 1) + term(k - 2)

    return term(n)


def fib_iterative(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    previous, current = 0, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous


def dedupe_set(items):
    return list(set(items))


def dedupe_scan(items):
    unique = []
    for item in items:
        if item not in unique:
            unique.append(item)
    return unique


def dedupe_dict(items):
    return list(dict.fromkeys(items))


def palindrome_raw(text):
    return text == text[::-1]


def palindrome_reverse(text):
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned == cleaned[::-1]


def palindrome_pointers(text):
    left, right = 0, len(text) - 1
    while left < right:
        if not text[left].isalnum():
            left += 1
        elif not text[right].isalnum():
            right -= 1
        elif text[left].lower() != text[right].lower():
            return False
        else:
            left, right = left + 1, right - 1
    return True


def subarray_zero(nums):
    best = current = 0
    for value in nums:
        current = max(0, current + value)
        best = max(best, current)
    return best


def subarray_brute(nums):
    if not nums:
        raise ValueError("empty input")
    best = nums[0]
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            best = max(best, total)
    return best


def subarray_kadane(nums):
    if not nums:
        raise ValueError("empty input")
    best = current = nums[0]
    for value in nums[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


def chunk_drops(items, size):
    return [items[i * size:(i + 1) * size] for i in range(len(items) // size)]


def chunk_slices(items, size):
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i:i + size] for i in range(0, len(items), size)]


def port_swallow(text):
    try:
        return int(text)
    except:
        return 80


def port_validated(text):
    port = int(text)
    if not 1 <= port <= 65535:
        raise ValueError(f"port out of range: {port}")
    return port
