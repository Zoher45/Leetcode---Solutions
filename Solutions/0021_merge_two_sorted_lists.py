"""
21. Merge Two Sorted Lists
https://leetcode.com/problems/merge-two-sorted-lists/
Difficulty: Easy
Topics: Linked List, Recursion
Approach: Loop through both lists
        -> check which is less and add to returnedList
        -> once finished, do final check to add remainder of the nodes for other list
Time: O(n+m)
Space: O(1)
"""
import copy

# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        returnedNodes = returnedList = ListNode()
        while list1 != None and list2 != None:
            nodeToAdd = None
            if list1.val < list2.val:
                nodeToAdd = list1
                list1 = list1.next
            else:
                nodeToAdd = list2
                list2 = list2.next
            returnedList.next = nodeToAdd
            returnedList = returnedList.next
        if list1 == None:
            returnedList.next = list2
        elif list2 == None:
            returnedList.next = list1

        return returnedNodes.next
            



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
        (([1, 2, 4], [1, 3, 4]), [1, 1, 2, 3, 4, 4]),
        (([], []), []),
        (([], [0]), [0]),
    ]
    for args, expected in tests:
        call = [build_list(args[0]), build_list(args[1])]
        got = list_values(s.mergeTwoLists(*call))
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
