"""
Dynamic Programming LeetCode solutions.

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from __future__ import annotations

from typing import List


# ---------------------------------------------------------------------------
# 1. Climbing Stairs (LC #70)
# ---------------------------------------------------------------------------
def climb_stairs(n: int) -> int:
    """Climbing Stairs — how many distinct ways to reach step n.

    LeetCode #70 | Easy

    Approach: Fibonacci-like DP.
    Time: O(n)  Space: O(1)

    >>> climb_stairs(2)
    2
    >>> climb_stairs(3)
    3
    >>> climb_stairs(5)
    8
    """
    if n <= 2:
        return n
    prev, curr = 1, 2
    for _ in range(3, n + 1):
        prev, curr = curr, prev + curr
    return curr


# ---------------------------------------------------------------------------
# 2. House Robber (LC #198)
# ---------------------------------------------------------------------------
def rob(nums: List[int]) -> int:
    """House Robber — max money without robbing adjacent houses.

    LeetCode #198 | Medium

    Approach: DP — rob(i) = max(rob(i-1), nums[i] + rob(i-2)).
    Time: O(n)  Space: O(1)

    >>> rob([1, 2, 3, 1])
    4
    >>> rob([2, 7, 9, 3, 1])
    12
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    prev2 = nums[0]
    prev1 = max(nums[0], nums[1])
    for i in range(2, len(nums)):
        current = max(prev1, nums[i] + prev2)
        prev2, prev1 = prev1, current
    return prev1


# ---------------------------------------------------------------------------
# 3. Coin Change (LC #322)
# ---------------------------------------------------------------------------
def coin_change(coins: List[int], amount: int) -> int:
    """Coin Change — fewest coins to make amount, -1 if impossible.

    LeetCode #322 | Medium

    Time: O(amount * len(coins))  Space: O(amount)

    >>> coin_change([1, 5, 10, 25], 30)
    2
    >>> coin_change([2], 3)
    -1
    >>> coin_change([1], 0)
    0
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


# ---------------------------------------------------------------------------
# 4. Longest Increasing Subsequence (LC #300)
# ---------------------------------------------------------------------------
def length_of_lis(nums: List[int]) -> int:
    """Longest Increasing Subsequence — length only.

    LeetCode #300 | Medium

    Approach: DP with binary search for O(n log n).
    Time: O(n log n)  Space: O(n)

    >>> length_of_lis([10, 9, 2, 5, 3, 7, 101, 18])
    4
    >>> length_of_lis([0, 1, 0, 3, 2, 3])
    4
    """
    import bisect
    if not nums:
        return 0
    tails: List[int] = []  # tails[i] = smallest tail of an LIS of length i+1
    for num in nums:
        i = bisect.bisect_left(tails, num)
        if i == len(tails):
            tails.append(num)
        else:
            tails[i] = num
    return len(tails)


# ---------------------------------------------------------------------------
# 5. Longest Common Subsequence (LC #1143)
# ---------------------------------------------------------------------------
def longest_common_subsequence(text1: str, text2: str) -> int:
    """Longest Common Subsequence — length only.

    LeetCode #1143 | Medium

    Time: O(m * n)  Space: O(m * n)

    >>> longest_common_subsequence("abcde", "ace")
    3
    >>> longest_common_subsequence("abc", "abc")
    3
    >>> longest_common_subsequence("abc", "def")
    0
    """
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


# ---------------------------------------------------------------------------
# 6. Word Break (LC #139)
# ---------------------------------------------------------------------------
def word_break(s: str, word_dict: List[str]) -> bool:
    """Word Break — can s be segmented into space-separated dict words?

    LeetCode #139 | Medium

    Time: O(n^2 * k) — k = total chars in dict  Space: O(n)

    >>> word_break("leetcode", ["leet", "code"])
    True
    >>> word_break("applepenapple", ["apple", "pen"])
    True
    >>> word_break("catsandog", ["cats", "dog", "sand", "and", "cat"])
    False
    """
    words = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[len(s)]


# ---------------------------------------------------------------------------
# 7. Unique Paths (LC #62)
# ---------------------------------------------------------------------------
def unique_paths(m: int, n: int) -> int:
    """Unique Paths — count paths from top-left to bottom-right in m x n grid.

    LeetCode #62 | Medium

    Time: O(m * n)  Space: O(n)

    >>> unique_paths(3, 7)
    28
    >>> unique_paths(3, 2)
    3
    """
    row = [1] * n
    for _ in range(1, m):
        for j in range(1, n):
            row[j] += row[j - 1]
    return row[n - 1]


# ---------------------------------------------------------------------------
# 8. Jump Game (LC #55)
# ---------------------------------------------------------------------------
def can_jump(nums: List[int]) -> bool:
    """Jump Game — can you reach the last index?

    LeetCode #55 | Medium

    Approach: Greedy — track the furthest reachable index.
    Time: O(n)  Space: O(1)

    >>> can_jump([2, 3, 1, 1, 4])
    True
    >>> can_jump([3, 2, 1, 0, 4])
    False
    """
    max_reach = 0
    for i, jump in enumerate(nums):
        if i > max_reach:
            return False  # cannot reach index i
        max_reach = max(max_reach, i + jump)
        if max_reach >= len(nums) - 1:
            return True
    return True


# ---------------------------------------------------------------------------
# 9. Decode Ways (LC #91)
# ---------------------------------------------------------------------------
def num_decodings(s: str) -> int:
    """Decode Ways — count ways to decode a digit string (1-26 → A-Z).

    LeetCode #91 | Medium

    Time: O(n)  Space: O(n)

    >>> num_decodings("12")
    2
    >>> num_decodings("226")
    3
    >>> num_decodings("06")
    0
    """
    if not s or s[0] == "0":
        return 0
    dp = [0] * (len(s) + 1)
    dp[0] = dp[1] = 1
    for i in range(2, len(s) + 1):
        one = int(s[i - 1])
        two = int(s[i - 2 : i])
        if 1 <= one <= 9:
            dp[i] += dp[i - 1]
        if 10 <= two <= 26:
            dp[i] += dp[i - 2]
    return dp[len(s)]


# ---------------------------------------------------------------------------
# 10. Triangle (LC #120) — minimum path sum
# ---------------------------------------------------------------------------
def minimum_total(triangle: List[List[int]]) -> int:
    """Triangle — minimum path sum from top to bottom.

    LeetCode #120 | Medium

    Approach: Bottom-up DP, in-place.
    Time: O(n^2)  Space: O(1) — modifies input

    >>> minimum_total([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]])
    11
    """
    for row in range(len(triangle) - 2, -1, -1):
        for col in range(len(triangle[row])):
            triangle[row][col] += min(
                triangle[row + 1][col], triangle[row + 1][col + 1]
            )
    return triangle[0][0]
