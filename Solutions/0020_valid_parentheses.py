"""
20. Valid Parentheses
https://leetcode.com/problems/valid-parentheses/
Difficulty: Easy
Topics: String, Stack, Bracket Sequences
Approach: First check if list is even
        -> Loop through list, if in dict, add to listChecker
        -> Else, if the listChecker is empty or 
        -> if incorrect order found (when poped from listChecker doesnt match whats expected from dict), return False
Time: O(n)
Space: O(n)
"""
import copy


class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        if len(s)%2 != 0:
            return False
        listChecker = []
        bracketsDict = {'(':')', '[':']', '{':'}'}
        for i in s:
            if bracketsDict.get(i):
                listChecker.append(i)
            else:
                # Pops lastest from listChecker to close off bracket
                # If failed to find matchreturn false
                if len(listChecker) == 0 or bracketsDict[listChecker.pop()] != i:
                     return False
        return len(listChecker) == 0
            

if __name__ == "__main__":
    s = Solution()
    tests = [
        (('()',), True),
        (('()[]{}',), True),
        (('(]',), False),
        (('([])',), True),
        (('([)]',), False),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.isValid(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
