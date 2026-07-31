"""
Array & String LeetCode solutions.

Each function includes:
  - Problem statement (LeetCode #)
  - Multiple approaches where instructive
  - Time/space complexity

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from __future__ import annotations

from typing import Dict, List, Optional, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Two Sum (LC #1)
# ---------------------------------------------------------------------------
def two_sum(nums: List[int], target: int) -> List[int]:
    """Two Sum — return indices of two numbers that add to target.

    LeetCode #1 | Easy

    Approach: Hash map for complement lookup.
    Time: O(n)  Space: O(n)

    >>> two_sum([2, 7, 11, 15], 9)
    [0, 1]
    """
    seen: Dict[int, int] = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


def two_sum_brute(nums: List[int], target: int) -> List[int]:
    """Two Sum brute force — O(n^2). For pedagogical comparison."""
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


# ---------------------------------------------------------------------------
# 2. Best Time to Buy and Sell Stock (LC #121)
# ---------------------------------------------------------------------------
def max_profit(prices: List[int]) -> int:
    """Best Time to Buy and Sell Stock — max profit from one buy + one sell.

    LeetCode #121 | Easy

    Approach: Track min price so far, compute max profit.
    Time: O(n)  Space: O(1)

    >>> max_profit([7, 1, 5, 3, 6, 4])
    5
    """
    min_price = float("inf")
    best = 0
    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > best:
            best = price - min_price
    return best


# ---------------------------------------------------------------------------
# 3. Contains Duplicate (LC #217)
# ---------------------------------------------------------------------------
def contains_duplicate(nums: List[int]) -> bool:
    """Contains Duplicate — True if any value appears at least twice.

    LeetCode #217 | Easy

    Time: O(n)  Space: O(n)

    >>> contains_duplicate([1, 2, 3, 1])
    True
    >>> contains_duplicate([1, 2, 3, 4])
    False
    """
    return len(set(nums)) != len(nums)


# ---------------------------------------------------------------------------
# 4. Product of Array Except Self (LC #238)
# ---------------------------------------------------------------------------
def product_except_self(nums: List[int]) -> List[int]:
    """Product of Array Except Self — without division, in O(n).

    LeetCode #238 | Medium

    Approach: prefix and suffix products.
    Time: O(n)  Space: O(1) extra (output array not counted)

    >>> product_except_self([1, 2, 3, 4])
    [24, 12, 8, 6]
    """
    n = len(nums)
    result = [1] * n
    # prefix pass
    prefix = 1
    for i in range(n):
        result[i] = prefix
        prefix *= nums[i]
    # suffix pass
    suffix = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result


# ---------------------------------------------------------------------------
# 5. Maximum Subarray (LC #53) — Kadane's algorithm
# ---------------------------------------------------------------------------
def max_subarray(nums: List[int]) -> int:
    """Maximum Subarray — find contiguous subarray with largest sum.

    LeetCode #53 | Easy

    Approach: Kadane's algorithm.
    Time: O(n)  Space: O(1)

    >>> max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    6
    """
    if not nums:
        return 0
    best = current = nums[0]
    for num in nums[1:]:
        current = max(num, current + num)
        best = max(best, current)
    return best


# ---------------------------------------------------------------------------
# 6. Valid Anagram (LC #242)
# ---------------------------------------------------------------------------
def is_anagram(s: str, t: str) -> bool:
    """Valid Anagram — True if t is an anagram of s.

    LeetCode #242 | Easy

    Time: O(n)  Space: O(1) — alphabet size bounded

    >>> is_anagram("anagram", "nagaram")
    True
    >>> is_anagram("rat", "car")
    False
    """
    if len(s) != len(t):
        return False
    counts: Dict[str, int] = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in t:
        if ch not in counts:
            return False
        counts[ch] -= 1
        if counts[ch] < 0:
            return False
    return True


# ---------------------------------------------------------------------------
# 7. Valid Palindrome (LC #125)
# ---------------------------------------------------------------------------
def is_palindrome(s: str) -> bool:
    """Valid Palindrome — alphanumeric chars only, case-insensitive.

    LeetCode #125 | Easy

    Time: O(n)  Space: O(1)

    >>> is_palindrome("A man, a plan, a canal: Panama")
    True
    >>> is_palindrome("race a car")
    False
    """
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


# ---------------------------------------------------------------------------
# 8. Group Anagrams (LC #49)
# ---------------------------------------------------------------------------
def group_anagrams(strs: List[str]) -> List[List[str]]:
    """Group Anagrams — group strings that are anagrams of each other.

    LeetCode #49 | Medium

    Time: O(n * k log k)  Space: O(n * k) — k = max string length

    >>> sorted([sorted(g) for g in group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])])
    [['ate', 'eat', 'tea'], ['bat'], ['nat', 'tan']]
    """
    groups: Dict[str, List[str]] = {}
    for word in strs:
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


# ---------------------------------------------------------------------------
# 9. Longest Palindromic Substring (LC #5)
# ---------------------------------------------------------------------------
def longest_palindrome(s: str) -> str:
    """Longest Palindromic Substring — expand around center.

    LeetCode #5 | Medium

    Time: O(n^2)  Space: O(1)

    >>> longest_palindrome("babad")
    'bab'
    >>> longest_palindrome("cbbd")
    'bb'
    """
    if not s:
        return ""
    start, end = 0, 0  # inclusive bounds of best palindrome

    def expand(left: int, right: int) -> int:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return right - left - 1  # length

    for i in range(len(s)):
        len1 = expand(i, i)      # odd length
        len2 = expand(i, i + 1)  # even length
        length = max(len1, len2)
        if length > end - start + 1:
            start = i - (length - 1) // 2
            end = i + length // 2
    return s[start : end + 1]


# ---------------------------------------------------------------------------
# 10. Longest Substring Without Repeating Characters (LC #3)
# ---------------------------------------------------------------------------
def length_of_longest_substring(s: str) -> int:
    """Longest Substring Without Repeating Characters — sliding window.

    LeetCode #3 | Medium

    Time: O(n)  Space: O(min(n, alphabet))

    >>> length_of_longest_substring("abcabcbb")
    3
    >>> length_of_longest_substring("bbbbb")
    1
    >>> length_of_longest_substring("pwwkew")
    3
    """
    seen: Dict[str, int] = {}  # last index of each char
    best = 0
    left = 0
    for right, ch in enumerate(s):
        if ch in seen and seen[ch] >= left:
            left = seen[ch] + 1
        seen[ch] = right
        best = max(best, right - left + 1)
    return best


# ---------------------------------------------------------------------------
# 11. Reverse String (LC #344)
# ---------------------------------------------------------------------------
def reverse_string(s: List[str]) -> None:
    """Reverse String — in-place, O(1) extra space.

    LeetCode #344 | Easy

    >>> arr = list("hello")
    >>> reverse_string(arr)
    >>> arr
    ['o', 'l', 'l', 'e', 'h']
    """
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1


# ---------------------------------------------------------------------------
# 12. Move Zeroes (LC #283)
# ---------------------------------------------------------------------------
def move_zeroes(nums: List[int]) -> None:
    """Move Zeroes — in-place, preserve order of non-zero elements.

    LeetCode #283 | Easy

    Time: O(n)  Space: O(1)

    >>> arr = [0, 1, 0, 3, 12]
    >>> move_zeroes(arr)
    >>> arr
    [1, 3, 12, 0, 0]
    """
    insert_pos = 0
    for num in nums:
        if num != 0:
            nums[insert_pos] = num
            insert_pos += 1
    for i in range(insert_pos, len(nums)):
        nums[i] = 0
