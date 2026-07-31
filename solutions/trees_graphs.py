"""
Tree & Graph LeetCode solutions.

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from __future__ import annotations

from collections import deque
from typing import List, Optional, Set


class TreeNode:
    """Binary tree node used by LeetCode tree problems."""

    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right

    @classmethod
    def from_list(cls, values: List[Optional[int]]) -> Optional["TreeNode"]:
        """Build a binary tree from level-order list (LeetCode convention).

        None represents a missing node. Children of None are skipped.
        """
        if not values or values[0] is None:
            return None
        root = cls(values[0])
        queue = deque([root])
        i = 1
        while queue and i < len(values):
            node = queue.popleft()
            # left child
            if i < len(values):
                if values[i] is not None:
                    node.left = cls(values[i])
                    queue.append(node.left)
                i += 1
            # right child
            if i < len(values):
                if values[i] is not None:
                    node.right = cls(values[i])
                    queue.append(node.right)
                i += 1
        return root


# ---------------------------------------------------------------------------
# 1. Maximum Depth of Binary Tree (LC #104)
# ---------------------------------------------------------------------------
def max_depth(root: Optional[TreeNode]) -> int:
    """Maximum Depth of Binary Tree — recursive.

    LeetCode #104 | Easy

    Time: O(n)  Space: O(h) — h = height

    >>> root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
    >>> max_depth(root)
    3
    """
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


# ---------------------------------------------------------------------------
# 2. Invert Binary Tree (LC #226)
# ---------------------------------------------------------------------------
def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """Invert Binary Tree — swap left and right recursively.

    LeetCode #226 | Easy

    Time: O(n)  Space: O(h)

    >>> root = TreeNode.from_list([4, 2, 7, 1, 3, 6, 9])
    >>> inverted = invert_tree(root)
    >>> inverted.left.val, inverted.right.val
    (7, 2)
    """
    if root is None:
        return None
    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root


# ---------------------------------------------------------------------------
# 3. Same Tree (LC #100)
# ---------------------------------------------------------------------------
def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """Same Tree — check structural and value equality.

    LeetCode #100 | Easy

    Time: O(min(n, m))  Space: O(h)

    >>> is_same_tree(TreeNode.from_list([1, 2, 3]), TreeNode.from_list([1, 2, 3]))
    True
    >>> is_same_tree(TreeNode.from_list([1, 2]), TreeNode.from_list([1, None, 2]))
    False
    """
    if p is None and q is None:
        return True
    if p is None or q is None:
        return False
    return (
        p.val == q.val
        and is_same_tree(p.left, q.left)
        and is_same_tree(p.right, q.right)
    )


# ---------------------------------------------------------------------------
# 4. Symmetric Tree (LC #101)
# ---------------------------------------------------------------------------
def is_symmetric(root: Optional[TreeNode]) -> bool:
    """Symmetric Tree — check if tree is a mirror of itself.

    LeetCode #101 | Easy

    Time: O(n)  Space: O(h)

    >>> is_symmetric(TreeNode.from_list([1, 2, 2, 3, 4, 4, 3]))
    True
    >>> is_symmetric(TreeNode.from_list([1, 2, 2, None, 3, None, 3]))
    False
    """
    def is_mirror(left: Optional[TreeNode], right: Optional[TreeNode]) -> bool:
        if left is None and right is None:
            return True
        if left is None or right is None:
            return False
        return (
            left.val == right.val
            and is_mirror(left.left, right.right)
            and is_mirror(left.right, right.left)
        )
    if root is None:
        return True
    return is_mirror(root.left, root.right)


# ---------------------------------------------------------------------------
# 5. Binary Tree Level Order Traversal (LC #102)
# ---------------------------------------------------------------------------
def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """Binary Tree Level Order Traversal — BFS, return values grouped by level.

    LeetCode #102 | Medium

    Time: O(n)  Space: O(n)

    >>> root = TreeNode.from_list([3, 9, 20, None, None, 15, 7])
    >>> level_order(root)
    [[3], [9, 20], [15, 7]]
    """
    if root is None:
        return []
    result: List[List[int]] = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        level: List[int] = []
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        result.append(level)
    return result


# ---------------------------------------------------------------------------
# 6. Validate Binary Search Tree (LC #98)
# ---------------------------------------------------------------------------
def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """Validate BST — every node's value must be in (low, high) range.

    LeetCode #98 | Medium

    Time: O(n)  Space: O(h)

    >>> is_valid_bst(TreeNode.from_list([2, 1, 3]))
    True
    >>> is_valid_bst(TreeNode.from_list([5, 1, 4, None, None, 3, 6]))
    False
    """
    def validate(node: Optional[TreeNode], low: float, high: float) -> bool:
        if node is None:
            return True
        if node.val <= low or node.val >= high:
            return False
        return validate(node.left, low, node.val) and validate(
            node.right, node.val, high
        )
    return validate(root, float("-inf"), float("inf"))


# ---------------------------------------------------------------------------
# 7. Number of Islands (LC #200)
# ---------------------------------------------------------------------------
def num_islands(grid: List[List[str]]) -> int:
    """Number of Islands — count connected '1' components in a 2D grid.

    LeetCode #200 | Medium

    Approach: DFS marking visited cells in-place.
    Time: O(rows * cols)  Space: O(rows * cols) for recursion stack

    >>> grid = [
    ...   ["1","1","1","1","0"],
    ...   ["1","1","0","1","0"],
    ...   ["1","1","0","0","0"],
    ...   ["0","0","0","0","0"]
    ... ]
    >>> num_islands(grid)
    1
    """
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r: int, c: int) -> None:
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "#"  # mark visited
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                dfs(r, c)
                count += 1
    return count


# ---------------------------------------------------------------------------
# 8. Clone Graph (LC #133) — simplified, integer-labeled nodes
# ---------------------------------------------------------------------------
class GraphNode:
    """Undirected graph node with integer val."""

    def __init__(self, val: int = 0, neighbors: Optional[List["GraphNode"]] = None) -> None:
        self.val = val
        self.neighbors: List["GraphNode"] = neighbors if neighbors is not None else []


def clone_graph(node: Optional[GraphNode]) -> Optional[GraphNode]:
    """Clone Graph — deep copy via DFS with memoization.

    LeetCode #133 | Medium

    Time: O(V + E)  Space: O(V)
    """
    if node is None:
        return None
    clones: dict = {}

    def dfs(original: GraphNode) -> GraphNode:
        if original in clones:
            return clones[original]
        copy = GraphNode(original.val)
        clones[original] = copy
        for neighbor in original.neighbors:
            copy.neighbors.append(dfs(neighbor))
        return copy

    return dfs(node)


# ---------------------------------------------------------------------------
# 9. Course Schedule (LC #207) — cycle detection in directed graph
# ---------------------------------------------------------------------------
def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """Course Schedule — detect cycle in directed graph of prerequisites.

    LeetCode #207 | Medium

    Time: O(V + E)  Space: O(V + E)

    >>> can_finish(2, [[1, 0]])
    True
    >>> can_finish(2, [[1, 0], [0, 1]])
    False
    """
    # Build adjacency list
    adj: List[List[int]] = [[] for _ in range(num_courses)]
    for course, prereq in prerequisites:
        adj[prereq].append(course)

    # 0 = unvisited, 1 = visiting (in current path), 2 = fully visited
    state = [0] * num_courses

    def has_cycle(course: int) -> bool:
        if state[course] == 1:
            return True  # back edge → cycle
        if state[course] == 2:
            return False
        state[course] = 1
        for neighbor in adj[course]:
            if has_cycle(neighbor):
                return True
        state[course] = 2
        return False

    for c in range(num_courses):
        if has_cycle(c):
            return False
    return True
