"""
Comprehensive tests for LeetCode solutions.

Run:  python tests/test_solutions.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from solutions.arrays_strings import (
    two_sum, two_sum_brute, max_profit, contains_duplicate,
    product_except_self, max_subarray, is_anagram, is_palindrome,
    group_anagrams, longest_palindrome, length_of_longest_substring,
    reverse_string, move_zeroes,
)
from solutions.linked_lists import (
    ListNode, reverse_list, merge_two_lists, has_cycle,
    remove_nth_from_end, middle_node, is_palindrome_list,
)
from solutions.trees_graphs import (
    TreeNode, max_depth, invert_tree, is_same_tree, is_symmetric,
    level_order, is_valid_bst, num_islands, GraphNode, clone_graph,
    can_finish,
)
from solutions.dynamic_programming import (
    climb_stairs, rob, coin_change, length_of_lis,
    longest_common_subsequence, word_break, unique_paths,
    can_jump, num_decodings, minimum_total,
)


# ---------------------------------------------------------------------------
# Test framework
# ---------------------------------------------------------------------------
PASSED = 0
FAILED = 0
FAILURES = []


def test(func):
    global PASSED, FAILED
    try:
        func()
        PASSED += 1
        print(f"  PASS  {func.__name__}")
    except AssertionError as e:
        FAILED += 1
        FAILURES.append((func.__name__, str(e)))
        print(f"  FAIL  {func.__name__}: {e}")
    except Exception as e:
        FAILED += 1
        FAILURES.append((func.__name__, f"{type(e).__name__}: {e}"))
        print(f"  FAIL  {func.__name__}: {type(e).__name__}: {e}")
    return func


# ---------------------------------------------------------------------------
# Arrays & Strings
# ---------------------------------------------------------------------------
@test
def test_two_sum_basic():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]


@test
def test_two_sum_brute_matches():
    assert two_sum_brute([2, 7, 11, 15], 9) == [0, 1]


@test
def test_two_sum_no_solution():
    assert two_sum([1, 2, 3], 100) == []


@test
def test_two_sum_duplicates():
    # [3, 3] with target 6 should return [0, 1]
    assert two_sum([3, 3], 6) == [0, 1]


@test
def test_max_profit_basic():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5  # buy at 1, sell at 6


@test
def test_max_profit_no_profit():
    assert max_profit([7, 6, 4, 3, 1]) == 0


@test
def test_max_profit_empty():
    assert max_profit([]) == 0


@test
def test_contains_duplicate_true():
    assert contains_duplicate([1, 2, 3, 1]) is True


@test
def test_contains_duplicate_false():
    assert contains_duplicate([1, 2, 3, 4]) is False


@test
def test_contains_duplicate_single():
    assert contains_duplicate([1]) is False


@test
def test_product_except_self_basic():
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]


@test
def test_product_except_self_with_zeros():
    assert product_except_self([0, 0]) == [0, 0]
    assert product_except_self([1, 0, 3]) == [0, 3, 0]


@test
def test_product_except_self_two_elements():
    assert product_except_self([5, 2]) == [2, 5]


@test
def test_max_subarray_basic():
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


@test
def test_max_subarray_all_negative():
    assert max_subarray([-5, -2, -9]) == -2


@test
def test_max_subarray_single():
    assert max_subarray([5]) == 5


@test
def test_max_subarray_empty():
    assert max_subarray([]) == 0


@test
def test_is_anagram_true():
    assert is_anagram("anagram", "nagaram") is True


@test
def test_is_anagram_false():
    assert is_anagram("rat", "car") is False


@test
def test_is_anagram_different_lengths():
    assert is_anagram("abc", "ab") is False


@test
def test_is_palindrome_true():
    assert is_palindrome("A man, a plan, a canal: Panama") is True


@test
def test_is_palindrome_false():
    assert is_palindrome("race a car") is False


@test
def test_is_palindrome_empty():
    assert is_palindrome("") is True


@test
def test_group_anagrams_basic():
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    # Sort each group and the list of groups for deterministic comparison
    sorted_groups = sorted([sorted(g) for g in result])
    assert sorted_groups == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]


@test
def test_group_anagrams_empty():
    assert group_anagrams([]) == []


@test
def test_group_anagrams_single():
    result = group_anagrams(["hello"])
    assert result == [["hello"]]


@test
def test_longest_palindrome_basic():
    result = longest_palindrome("babad")
    assert result in ("bab", "aba")  # both are valid length-3 palindromes


@test
def test_longest_palindrome_even():
    assert longest_palindrome("cbbd") == "bb"


@test
def test_longest_palindrome_single():
    assert longest_palindrome("a") == "a"


@test
def test_longest_palindrome_empty():
    assert longest_palindrome("") == ""


@test
def test_length_of_longest_substring_basic():
    assert length_of_longest_substring("abcabcbb") == 3


@test
def test_length_of_longest_substring_repeats():
    assert length_of_longest_substring("bbbbb") == 1


@test
def test_length_of_longest_substring_pwwkew():
    assert length_of_longest_substring("pwwkew") == 3


@test
def test_length_of_longest_substring_empty():
    assert length_of_longest_substring("") == 0


@test
def test_reverse_string_in_place():
    arr = list("hello")
    reverse_string(arr)
    assert arr == ["o", "l", "l", "e", "h"]


@test
def test_reverse_string_empty():
    arr = []
    reverse_string(arr)
    assert arr == []


@test
def test_reverse_string_single():
    arr = ["a"]
    reverse_string(arr)
    assert arr == ["a"]


@test
def test_move_zeroes_basic():
    arr = [0, 1, 0, 3, 12]
    move_zeroes(arr)
    assert arr == [1, 3, 12, 0, 0]


@test
def test_move_zeroes_no_zeroes():
    arr = [1, 2, 3]
    move_zeroes(arr)
    assert arr == [1, 2, 3]


@test
def test_move_zeroes_all_zeroes():
    arr = [0, 0, 0]
    move_zeroes(arr)
    assert arr == [0, 0, 0]


# ---------------------------------------------------------------------------
# Linked Lists
# ---------------------------------------------------------------------------
@test
def test_list_node_round_trip():
    head = ListNode.from_list([1, 2, 3])
    assert head.to_list() == [1, 2, 3]


@test
def test_list_node_from_empty():
    assert ListNode.from_list([]) is None


@test
def test_reverse_list_basic():
    head = ListNode.from_list([1, 2, 3, 4, 5])
    assert reverse_list(head).to_list() == [5, 4, 3, 2, 1]


@test
def test_reverse_list_empty():
    assert reverse_list(None) is None


@test
def test_reverse_list_single():
    head = ListNode.from_list([1])
    assert reverse_list(head).to_list() == [1]


@test
def test_merge_two_lists_basic():
    l1 = ListNode.from_list([1, 2, 4])
    l2 = ListNode.from_list([1, 3, 4])
    assert merge_two_lists(l1, l2).to_list() == [1, 1, 2, 3, 4, 4]


@test
def test_merge_two_lists_one_empty():
    l1 = ListNode.from_list([1, 2, 3])
    assert merge_two_lists(l1, None).to_list() == [1, 2, 3]
    assert merge_two_lists(None, ListNode.from_list([4, 5])).to_list() == [4, 5]


@test
def test_merge_two_lists_both_empty():
    assert merge_two_lists(None, None) is None


@test
def test_has_cycle_true():
    a = ListNode(1)
    b = ListNode(2)
    c = ListNode(3)
    a.next = b
    b.next = c
    c.next = b  # cycle
    assert has_cycle(a) is True


@test
def test_has_cycle_false():
    assert has_cycle(ListNode.from_list([1, 2, 3])) is False


@test
def test_has_cycle_empty():
    assert has_cycle(None) is False


@test
def test_has_cycle_single():
    assert has_cycle(ListNode(1)) is False


@test
def test_remove_nth_from_end_basic():
    head = ListNode.from_list([1, 2, 3, 4, 5])
    assert remove_nth_from_end(head, 2).to_list() == [1, 2, 3, 5]


@test
def test_remove_nth_from_end_remove_head():
    head = ListNode.from_list([1, 2, 3])
    assert remove_nth_from_end(head, 3).to_list() == [2, 3]


@test
def test_remove_nth_from_end_single():
    head = ListNode.from_list([1])
    assert remove_nth_from_end(head, 1) is None


@test
def test_middle_node_odd():
    head = ListNode.from_list([1, 2, 3, 4, 5])
    assert middle_node(head).to_list() == [3, 4, 5]


@test
def test_middle_node_even():
    head = ListNode.from_list([1, 2, 3, 4, 5, 6])
    assert middle_node(head).to_list() == [4, 5, 6]


@test
def test_middle_node_single():
    assert middle_node(ListNode(1)).to_list() == [1]


@test
def test_is_palindrome_list_true():
    assert is_palindrome_list(ListNode.from_list([1, 2, 2, 1])) is True


@test
def test_is_palindrome_list_odd():
    assert is_palindrome_list(ListNode.from_list([1, 2, 1])) is True


@test
def test_is_palindrome_list_false():
    assert is_palindrome_list(ListNode.from_list([1, 2])) is False


@test
def test_is_palindrome_list_single():
    assert is_palindrome_list(ListNode.from_list([1])) is True


# ---------------------------------------------------------------------------
# Trees & Graphs
# ---------------------------------------------------------------------------
@test
def test_tree_node_from_list():
    root = TreeNode.from_list([1, 2, 3])
    assert root.val == 1
    assert root.left.val == 2
    assert root.right.val == 3


@test
def test_tree_node_from_list_with_none():
    root = TreeNode.from_list([1, None, 2])
    assert root.left is None
    assert root.right.val == 2


@test
def test_max_depth_basic():
    root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
    assert max_depth(root) == 3


@test
def test_max_depth_empty():
    assert max_depth(None) == 0


@test
def test_max_depth_single():
    assert max_depth(TreeNode(5)) == 1


@test
def test_invert_tree_basic():
    root = TreeNode.from_list([4, 2, 7, 1, 3, 6, 9])
    inverted = invert_tree(root)
    assert inverted.left.val == 7
    assert inverted.right.val == 2
    assert inverted.left.left.val == 9
    assert inverted.left.right.val == 6


@test
def test_invert_tree_empty():
    assert invert_tree(None) is None


@test
def test_is_same_tree_true():
    t1 = TreeNode.from_list([1, 2, 3])
    t2 = TreeNode.from_list([1, 2, 3])
    assert is_same_tree(t1, t2) is True


@test
def test_is_same_tree_false():
    t1 = TreeNode.from_list([1, 2])
    t2 = TreeNode.from_list([1, None, 2])
    assert is_same_tree(t1, t2) is False


@test
def test_is_same_tree_both_empty():
    assert is_same_tree(None, None) is True


@test
def test_is_symmetric_true():
    root = TreeNode.from_list([1, 2, 2, 3, 4, 4, 3])
    assert is_symmetric(root) is True


@test
def test_is_symmetric_false():
    root = TreeNode.from_list([1, 2, 2, None, 3, None, 3])
    assert is_symmetric(root) is False


@test
def test_is_symmetric_empty():
    assert is_symmetric(None) is True


@test
def test_level_order_basic():
    root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
    assert level_order(root) == [[3], [9, 20], [15, 7]]


@test
def test_level_order_empty():
    assert level_order(None) == []


@test
def test_level_order_single():
    assert level_order(TreeNode(5)) == [[5]]


@test
def test_is_valid_bst_true():
    root = TreeNode.from_list([2, 1, 3])
    assert is_valid_bst(root) is True


@test
def test_is_valid_bst_false():
    root = TreeNode.from_list([5, 1, 4, None, None, 3, 6])
    assert is_valid_bst(root) is False


@test
def test_is_valid_bst_empty():
    assert is_valid_bst(None) is True


@test
def test_is_valid_bst_violates_at_grandchild():
    # Tree: 10 -> left 5 -> left 15  (15 > 10? no... but 15 is in left subtree)
    # Actually: 15 violates BST because all left-subtree of 10 must be < 10
    root = TreeNode(10, TreeNode(5, TreeNode(15)))
    assert is_valid_bst(root) is False


@test
def test_num_islands_one():
    grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"],
    ]
    assert num_islands(grid) == 1


@test
def test_num_islands_three():
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert num_islands(grid) == 3


@test
def test_num_islands_empty():
    assert num_islands([]) == 0


@test
def test_clone_graph_basic():
    n1 = GraphNode(1)
    n2 = GraphNode(2)
    n3 = GraphNode(3)
    n4 = GraphNode(4)
    n1.neighbors = [n2, n4]
    n2.neighbors = [n1, n3]
    n3.neighbors = [n2, n4]
    n4.neighbors = [n1, n3]
    clone = clone_graph(n1)
    # Different object
    assert clone is not n1
    assert clone.val == 1
    assert len(clone.neighbors) == 2
    # Check a neighbor's neighbor
    assert clone.neighbors[0].val == 2
    assert {n.val for n in clone.neighbors[0].neighbors} == {1, 3}


@test
def test_clone_graph_single():
    node = GraphNode(1)
    clone = clone_graph(node)
    assert clone is not node
    assert clone.val == 1
    assert clone.neighbors == []


@test
def test_clone_graph_empty():
    assert clone_graph(None) is None


@test
def test_can_finish_true():
    assert can_finish(2, [[1, 0]]) is True


@test
def test_can_finish_false_cycle():
    assert can_finish(2, [[1, 0], [0, 1]]) is False


@test
def test_can_finish_no_prereqs():
    assert can_finish(3, []) is True


@test
def test_can_finish_complex():
    # 0 -> 1 -> 2 -> 3 (no cycle)
    assert can_finish(4, [[1, 0], [2, 1], [3, 2]]) is True
    # Add cycle 3 -> 1
    assert can_finish(4, [[1, 0], [2, 1], [3, 2], [1, 3]]) is False


# ---------------------------------------------------------------------------
# Dynamic Programming
# ---------------------------------------------------------------------------
@test
def test_climb_stairs_basic():
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8


@test
def test_climb_stairs_base():
    assert climb_stairs(1) == 1


@test
def test_rob_basic():
    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12


@test
def test_rob_empty():
    assert rob([]) == 0


@test
def test_rob_single():
    assert rob([5]) == 5


@test
def test_coin_change_basic():
    assert coin_change([1, 5, 10, 25], 30) == 2  # 25 + 5


@test
def test_coin_change_impossible():
    assert coin_change([2], 3) == -1


@test
def test_coin_change_zero():
    assert coin_change([1], 0) == 0


@test
def test_coin_change_one_coin():
    assert coin_change([1], 5) == 5


@test
def test_length_of_lis_basic():
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4


@test
def test_length_of_lis_increasing():
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4


@test
def test_length_of_lis_empty():
    assert length_of_lis([]) == 0


@test
def test_length_of_lis_single():
    assert length_of_lis([5]) == 1


@test
def test_length_of_lis_all_same():
    assert length_of_lis([7, 7, 7, 7]) == 1


@test
def test_longest_common_subsequence_basic():
    assert longest_common_subsequence("abcde", "ace") == 3


@test
def test_longest_common_subsequence_same():
    assert longest_common_subsequence("abc", "abc") == 3


@test
def test_longest_common_subsequence_none():
    assert longest_common_subsequence("abc", "def") == 0


@test
def test_longest_common_subsequence_empty():
    assert longest_common_subsequence("", "abc") == 0


@test
def test_word_break_true():
    assert word_break("leetcode", ["leet", "code"]) is True


@test
def test_word_break_reuse():
    assert word_break("applepenapple", ["apple", "pen"]) is True


@test
def test_word_break_false():
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False


@test
def test_word_break_empty():
    assert word_break("", ["a"]) is True


@test
def test_unique_paths_basic():
    assert unique_paths(3, 7) == 28


@test
def test_unique_paths_small():
    assert unique_paths(3, 2) == 3


@test
def test_unique_paths_single():
    assert unique_paths(1, 1) == 1


@test
def test_can_jump_true():
    assert can_jump([2, 3, 1, 1, 4]) is True


@test
def test_can_jump_false():
    assert can_jump([3, 2, 1, 0, 4]) is False


@test
def test_can_jump_single():
    assert can_jump([0]) is True


@test
def test_can_jump_zero_at_start():
    # [0, 1] — stuck at index 0 unless n == 1
    assert can_jump([0, 1]) is False


@test
def test_num_decodings_basic():
    assert num_decodings("12") == 2  # AB or L
    assert num_decodings("226") == 3  # BBF, BZ, VF


@test
def test_num_decodings_leading_zero():
    assert num_decodings("06") == 0


@test
def test_num_decodings_empty():
    assert num_decodings("") == 0


@test
def test_minimum_total_basic():
    triangle = [[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]
    assert minimum_total(triangle) == 11  # 2 + 3 + 5 + 1


@test
def test_minimum_total_single():
    assert minimum_total([[5]]) == 5


@test
def test_minimum_total_two_rows():
    assert minimum_total([[1], [2, 3]]) == 3  # 1 + 2


# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print(f"  Results: {PASSED} passed, {FAILED} failed, {PASSED + FAILED} total")
    print("=" * 60)
    if FAILED:
        print("\nFailures:")
        for name, msg in FAILURES:
            print(f"  {name}: {msg}")
        sys.exit(1)
    sys.exit(0)
