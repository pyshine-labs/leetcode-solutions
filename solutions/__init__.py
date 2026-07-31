"""
LeetCode Solutions in pure Python — classic problems with multiple approaches.

Modules:
  - arrays_strings:       12 problems (Two Sum, Palindromes, Sliding Window...)
  - linked_lists:         6 problems (Reverse, Merge, Cycle, Palindrome...)
  - trees_graphs:         9 problems (Depth, BFS/DFS, BST validation, Islands...)
  - dynamic_programming: 10 problems (Climbing Stairs, LIS, LCS, Word Break...)

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from .arrays_strings import (
    two_sum, two_sum_brute, max_profit, contains_duplicate,
    product_except_self, max_subarray, is_anagram, is_palindrome,
    group_anagrams, longest_palindrome, length_of_longest_substring,
    reverse_string, move_zeroes,
)
from .linked_lists import (
    ListNode, reverse_list, merge_two_lists, has_cycle,
    remove_nth_from_end, middle_node, is_palindrome_list,
)
from .trees_graphs import (
    TreeNode, max_depth, invert_tree, is_same_tree, is_symmetric,
    level_order, is_valid_bst, num_islands, GraphNode, clone_graph,
    can_finish,
)
from .dynamic_programming import (
    climb_stairs, rob, coin_change, length_of_lis,
    longest_common_subsequence, word_break, unique_paths,
    can_jump, num_decodings, minimum_total,
)

__all__ = [
    # Arrays & strings
    "two_sum", "two_sum_brute", "max_profit", "contains_duplicate",
    "product_except_self", "max_subarray", "is_anagram", "is_palindrome",
    "group_anagrams", "longest_palindrome", "length_of_longest_substring",
    "reverse_string", "move_zeroes",
    # Linked lists
    "ListNode", "reverse_list", "merge_two_lists", "has_cycle",
    "remove_nth_from_end", "middle_node", "is_palindrome_list",
    # Trees & graphs
    "TreeNode", "max_depth", "invert_tree", "is_same_tree", "is_symmetric",
    "level_order", "is_valid_bst", "num_islands", "GraphNode", "clone_graph",
    "can_finish",
    # DP
    "climb_stairs", "rob", "coin_change", "length_of_lis",
    "longest_common_subsequence", "word_break", "unique_paths",
    "can_jump", "num_decodings", "minimum_total",
]
