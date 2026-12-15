"""
19. Remove Nth Node From End of List
https://leetcode.com/problems/remove-nth-node-from-end-of-list/
Difficulty: Medium
Topics: Linked List, Two Pointers
Approach: First count till length where removal is needed
        -> use second loop to find length and return re-linked list
Time: O(L)
Space: O(1)
"""
import copy

# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        dummy = ListNode(0, head)
        current = dummy
        temp = head
        length = 0 - n
        while temp != None:
            length += 1
            temp = temp.next
        
        counter = 0
        while current != None:
            if counter == length:
                current.next = current.next.next
                return dummy.next
            current = current.next
            counter += 1
        return dummy
        
        
                


def build_list(values):
    dummy = tail = ListNode()
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def list_values(node):
    values = []
    while node:
        values.append(node.val)
        node = node.next
    return values


if __name__ == "__main__":
    s = Solution()
    tests = [
        (([1, 2, 3, 4, 5], 2), [1, 2, 3, 5])
        # (([1], 1), []),
        # (([1, 2], 1), [1]),
        # # Extra edge-case tests
        # (([1, 2], 2), [2]),
        # (([1, 2, 3, 4, 5], 5), [2, 3, 4, 5]),
        # (([1, 2, 3, 4, 5], 1), [1, 2, 3, 4]),
        # (([1, 2, 1, 2, 1], 3), [1, 2, 2, 1]),
        # (([0, 0, 1], 3), [0, 1]),
        # (([10, 20, 30], 2), [10, 30]),
    ]
    for args, expected in tests:
        call = [build_list(args[0]), copy.deepcopy(args[1])]
        got = list_values(s.removeNthFromEnd(*call))
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
