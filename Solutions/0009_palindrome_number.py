"""
9. Palindrome Number
https://leetcode.com/problems/palindrome-number/
Difficulty: Easy
Topics: Math
Approach: Turn x in string, reverse list and compare.
Time: O(n)
Space: O(n)
"""
import copy
class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        xList = str(x)
        return xList == xList[::-1]


if __name__ == "__main__":
    s = Solution()
    tests = [
        ((121,), True),
        ((-121,), False),
        ((10,), False),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.isPalindrome(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
