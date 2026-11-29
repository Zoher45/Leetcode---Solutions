"""
2. Add Two Numbers
https://leetcode.com/problems/add-two-numbers/
Difficulty: Medium
Topics: Linked List, Math, Recursion
Approach: Create NodeList for returned list 
        -> Traverse through both list
        -> Add to node sum from both/or from l1 & l2
        -> If carry, move to next cycle
        -> Add nodeSum to total node and go to next node
Time: O(max(m,n))
Space: O(1)
"""
import copy

# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        returnedNodes = total = ListNode()
        carry = 0
        while l1 != None or l2 != None or carry >0:
            nodeSum = 0
            if carry > 0:
                nodeSum += carry
                carry = 0
            if l1 != None:
                nodeSum += l1.val
                l1 = l1.next
            if l2 != None:
                nodeSum += l2.val
                l2 = l2.next
            carry = nodeSum // 10
            total.next = ListNode(nodeSum % 10)
            total = total.next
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
        (([2, 4, 3], [5, 6, 4]), [7, 0, 8]),
        (([0], [0]), [0]),
        (([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]), [8, 9, 9, 9, 0, 0, 0, 1]),
    ]
    for args, expected in tests:
        call = [build_list(args[0]), build_list(args[1])]
        got = list_values(s.addTwoNumbers(*call))
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
