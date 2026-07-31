# LeetCode Solutions in Python — 37 Classic Problems

> **37 LeetCode problems** with multiple approaches, complexity analysis, and **127 passing tests**. Zero dependencies.

[![Tests](https://img.shields.io/badge/tests-127%20passing-brightgreen)]()
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()
[![Dependencies](https://img.shields.io/badge/dependencies-zero-success)]()
[![Problems](https://img.shields.io/badge/problems-37-orange)]()

## Why this repo?

- **37 classic LeetCode problems** — the ones that actually show up in interviews
- **127 passing tests** verify every solution (including edge cases)
- **Multiple approaches** where instructive (brute force vs optimal)
- **Complexity analysis** in every docstring
- **Zero dependencies** — pure Python standard library

Perfect for **interview prep**, **studying**, and **teaching**.

## Quick Start

```bash
git clone https://github.com/pyshine-labs/leetcode-solutions.git
cd leetcode-solutions
python tests/test_solutions.py
```

## Problems by Category

### Arrays & Strings ([arrays_strings.py](solutions/arrays_strings.py)) — 12 problems

| # | Problem | Difficulty | Time | Space |
|---|---------|-----------|------|-------|
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | O(n) | O(n) |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | O(n) | O(1) |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | O(n) | O(n) |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | O(n) | O(1)* |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) (Kadane) | Easy | O(n) | O(1) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | O(n) | O(1) |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | O(n) | O(1) |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | O(n·k log k) | O(n·k) |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | O(n²) | O(1) |
| 3 | [Longest Substring Without Repeating Chars](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | O(n) | O(min(n,Σ)) |
| 344 | [Reverse String](https://leetcode.com/problems/reverse-string/) | Easy | O(n) | O(1) |
| 283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | O(n) | O(1) |

\* excluding output array

### Linked Lists ([linked_lists.py](solutions/linked_lists.py)) — 6 problems

| # | Problem | Difficulty | Time | Space |
|---|---------|-----------|------|-------|
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | O(n) | O(1) |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | O(n+m) | O(1) |
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) (Floyd) | Easy | O(n) | O(1) |
| 19 | [Remove Nth Node From End](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | O(n) | O(1) |
| 876 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | O(n) | O(1) |
| 234 | [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Easy | O(n) | O(1) |

### Trees & Graphs ([trees_graphs.py](solutions/trees_graphs.py)) — 9 problems

| # | Problem | Difficulty | Time | Space |
|---|---------|-----------|------|-------|
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | O(n) | O(h) |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy | O(n) | O(h) |
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy | O(min(n,m)) | O(h) |
| 101 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | Easy | O(n) | O(h) |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) (BFS) | Medium | O(n) | O(n) |
| 98 | [Validate BST](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | O(n) | O(h) |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) (DFS) | Medium | O(r·c) | O(r·c) |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | O(V+E) | O(V) |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) (cycle detect) | Medium | O(V+E) | O(V+E) |

### Dynamic Programming ([dynamic_programming.py](solutions/dynamic_programming.py)) — 10 problems

| # | Problem | Difficulty | Time | Space |
|---|---------|-----------|------|-------|
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | O(n) | O(1) |
| 198 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium | O(n) | O(1) |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium | O(a·n) | O(a) |
| 300 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) (binary search) | Medium | O(n log n) | O(n) |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | O(m·n) | O(m·n) |
| 139 | [Word Break](https://leetcode.com/problems/word-break/) | Medium | O(n²·k) | O(n) |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | O(m·n) | O(n) |
| 55 | [Jump Game](https://leetcode.com/problems/jump-game/) (greedy) | Medium | O(n) | O(1) |
| 91 | [Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium | O(n) | O(n) |
| 120 | [Triangle](https://leetcode.com/problems/triangle/) (min path sum) | Medium | O(n²) | O(1) |

## Code Examples

### Two Sum — Hash map O(n)

```python
from solutions import two_sum

# Returns indices of two numbers adding to target
print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
```

### Reverse Linked List — Iterative O(1) space

```python
from solutions import ListNode, reverse_list

head = ListNode.from_list([1, 2, 3, 4, 5])
reversed_head = reverse_list(head)
print(reversed_head.to_list())  # [5, 4, 3, 2, 1]
```

### Number of Islands — DFS

```python
from solutions import num_islands

grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]
print(num_islands(grid))  # 3
```

### Longest Increasing Subsequence — O(n log n) with binary search

```python
from solutions import length_of_lis

print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))  # 4
```

### Validate BST — Range-based DFS

```python
from solutions import TreeNode, is_valid_bst

# Build tree from LeetCode's level-order list format
root = TreeNode.from_list([2, 1, 3])
print(is_valid_bst(root))  # True
```

## Run Tests

```bash
python tests/test_solutions.py
# or
python -m pytest tests/ -v
```

## Project Structure

```
leetcode-solutions/
├── solutions/
│   ├── __init__.py
│   ├── arrays_strings.py        # 12 problems
│   ├── linked_lists.py          # 6 problems
│   ├── trees_graphs.py          # 9 problems
│   └── dynamic_programming.py   # 10 problems
└── tests/
    └── test_solutions.py        # 127 tests
```

## Helper Classes

The repo includes convenient helpers for tree and linked-list problems:

```python
# Linked list: build from Python list, convert back
head = ListNode.from_list([1, 2, 3])
head.to_list()  # [1, 2, 3]

# Binary tree: LeetCode's level-order format with None for missing nodes
root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
#        3
#       / \
#      9   20
#         /  \
#        15   7
```

## Learn More

Master coding interviews with tutorials from **[pyshine.com](https://pyshine.com)**:

- [Interview Questions for Python Programming](https://pyshine.com/Interview-questions-for-python-programming/)
- [Quicksort Algorithms in Python](https://pyshine.com/Quicksort-algorithms-in-python/)
- [NP Problems in Python](https://pyshine.com/NP-problems-in-Python/)
- [Quick Python Tips](https://pyshine.com/Quick-Python-Tips/)
- [40 Tips to Write Better Python](https://pyshine.com/Fourty-tips-to-write-better-python/)
- [Tips for Faster Python Code](https://pyshine.com/Tips-for-faster-python-code/)
- [Python Tips You Must Know](https://pyshine.com/Python-tips-you-must-know/)
- [Python Cheatsheet](https://pyshine.com/2026-02-17-Python-Cheatsheet/)
- [Difference Between yield and Return in Python](https://pyshine.com/Difference-between-yield-and-return-in-python/)
- [How to Earn Money with Python Skills](https://pyshine.com/How-to-earn-money-online-using-python-programming-skills/)

## Contributing

1. Fork the repo
2. Add a solution with tests (include LeetCode problem # and complexity)
3. **All tests must pass**: `python tests/test_solutions.py`
4. Submit a pull request

## License

MIT — free to use, modify, and distribute.

---

**More tutorials at [pyshine.com](https://pyshine.com)**
