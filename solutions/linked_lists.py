"""
Linked List LeetCode solutions.

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from __future__ import annotations

from typing import List, Optional


class ListNode:
    """Singly linked list node."""

    def __init__(self, val: int = 0, next: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = next

    @classmethod
    def from_list(cls, values: List[int]) -> Optional["ListNode"]:
        """Build a linked list from a Python list. Returns head."""
        if not values:
            return None
        head = cls(values[0])
        current = head
        for v in values[1:]:
            current.next = cls(v)
            current = current.next
        return head

    def to_list(self) -> List[int]:
        """Convert linked list back to a Python list."""
        result: List[int] = []
        node: Optional[ListNode] = self
        while node is not None:
            result.append(node.val)
            node = node.next
        return result


# ---------------------------------------------------------------------------
# 1. Reverse Linked List (LC #206)
# ---------------------------------------------------------------------------
def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """Reverse Linked List — iterative.

    LeetCode #206 | Easy

    Time: O(n)  Space: O(1)

    >>> head = ListNode.from_list([1, 2, 3, 4, 5])
    >>> reverse_list(head).to_list()
    [5, 4, 3, 2, 1]
    """
    prev: Optional[ListNode] = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev


# ---------------------------------------------------------------------------
# 2. Merge Two Sorted Lists (LC #21)
# ---------------------------------------------------------------------------
def merge_two_lists(
    list1: Optional[ListNode], list2: Optional[ListNode]
) -> Optional[ListNode]:
    """Merge Two Sorted Lists — iterative with dummy head.

    LeetCode #21 | Easy

    Time: O(n + m)  Space: O(1)

    >>> l1 = ListNode.from_list([1, 2, 4])
    >>> l2 = ListNode.from_list([1, 3, 4])
    >>> merge_two_lists(l1, l2).to_list()
    [1, 1, 2, 3, 4, 4]
    """
    dummy = ListNode()
    tail = dummy
    while list1 is not None and list2 is not None:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next
    # Attach remaining
    tail.next = list1 if list1 is not None else list2
    return dummy.next


# ---------------------------------------------------------------------------
# 3. Linked List Cycle (LC #141)
# ---------------------------------------------------------------------------
def has_cycle(head: Optional[ListNode]) -> bool:
    """Linked List Cycle — Floyd's tortoise and hare.

    LeetCode #141 | Easy

    Time: O(n)  Space: O(1)

    >>> # Build 1 -> 2 -> 3 -> back to 2
    >>> a = ListNode(1)
    >>> b = ListNode(2)
    >>> c = ListNode(3)
    >>> a.next = b
    >>> b.next = c
    >>> c.next = b
    >>> has_cycle(a)
    True
    >>> has_cycle(ListNode.from_list([1, 2, 3]))
    False
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


# ---------------------------------------------------------------------------
# 4. Remove Nth Node From End of List (LC #19)
# ---------------------------------------------------------------------------
def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """Remove Nth Node From End of List — two pointers with offset.

    LeetCode #19 | Medium

    Time: O(n)  Space: O(1)

    >>> head = ListNode.from_list([1, 2, 3, 4, 5])
    >>> remove_nth_from_end(head, 2).to_list()
    [1, 2, 3, 5]
    """
    dummy = ListNode(0, head)
    fast = slow = dummy
    # Advance fast n steps
    for _ in range(n):
        fast = fast.next
    # Move both until fast hits the end
    while fast.next is not None:
        fast = fast.next
        slow = slow.next
    # Remove the node after slow
    slow.next = slow.next.next
    return dummy.next


# ---------------------------------------------------------------------------
# 5. Middle of the Linked List (LC #876)
# ---------------------------------------------------------------------------
def middle_node(head: Optional[ListNode]) -> Optional[ListNode]:
    """Middle of the Linked List — tortoise/hare. Returns 2nd middle if even.

    LeetCode #876 | Easy

    Time: O(n)  Space: O(1)

    >>> head = ListNode.from_list([1, 2, 3, 4, 5])
    >>> middle_node(head).to_list()
    [3, 4, 5]
    >>> head = ListNode.from_list([1, 2, 3, 4, 5, 6])
    >>> middle_node(head).to_list()
    [4, 5, 6]
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


# ---------------------------------------------------------------------------
# 6. Palindrome Linked List (LC #234)
# ---------------------------------------------------------------------------
def is_palindrome_list(head: Optional[ListNode]) -> bool:
    """Palindrome Linked List — reverse second half in-place.

    LeetCode #234 | Easy

    Time: O(n)  Space: O(1)

    >>> is_palindrome_list(ListNode.from_list([1, 2, 2, 1]))
    True
    >>> is_palindrome_list(ListNode.from_list([1, 2]))
    False
    """
    if head is None or head.next is None:
        return True
    # Find middle
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    # Reverse second half
    prev: Optional[ListNode] = None
    current = slow
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    # Compare halves
    left, right = head, prev
    while right is not None:
        if left.val != right.val:
            return False
        left = left.next
        right = right.next
    return True
