"""
13. Roman to Integer
https://leetcode.com/problems/roman-to-integer/
Difficulty: Easy
Topics: Hash Table, Math, String
Approach: Map each symbol to its value in a dict. Loop with enumerate and
        compare each symbol with the next one: if the next is bigger, subtract
        the current value; otherwise add it.
Time: O(n)
Space: O(1)
"""
import copy


class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        romanDict = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0
        for index,value in enumerate(s):
            if index+1 < len(s) and romanDict[s[index+1]] > romanDict[value]:
                total -= romanDict[value]
            else:
                total += romanDict[value]
        return total


if __name__ == "__main__":
    s = Solution()
    tests = [
        (('III',), 3),
        (('LVIII',), 58),
        (('MCMXCIV',), 1994),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.romanToInt(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
