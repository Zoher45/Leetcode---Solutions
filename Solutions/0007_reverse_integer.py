"""
7. Reverse Integer
https://leetcode.com/problems/reverse-integer/
Difficulty: Medium
Topics: Math
Approach: Save x sign (neg or pos) for later
        -> make x absolute
        -> reverse x in str format
        -> check boundry, if hit return 0
        -> else return reverse with sign

Time: O(log n)
Space: O(log n)
"""
import copy


class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        negative_multiplier = -1 if x < 0 else 1
        x = abs(x)
        num = str(x)[::-1]
        if len(num) >=10 and ((num > "2147483647" and negative_multiplier==1) or (num >  "2147483648" and negative_multiplier == -1)):
            return 0
        return int(num) * negative_multiplier


if __name__ == "__main__":
    s = Solution()
    tests = [
        ((123,), 321),
        ((-123,), -321),
        ((120,), 21),
        ((-1563847412,), 0),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.reverse(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
