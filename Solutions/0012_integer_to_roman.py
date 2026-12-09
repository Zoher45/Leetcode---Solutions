"""
12. Integer to Roman
https://leetcode.com/problems/integer-to-roman/
Difficulty: Medium
Topics: Hash Table, Math, String
Approach: Make roman dict
        -> if divider > 0, update roman from roman_dict
        -> minus num with values i (current value from dict) * how much the divider found
Time: O(1)
Space: O(1)
"""
import copy


class Solution(object):
    def intToRoman(self, num):
        """
        :type num: int
        :rtype: str
        """
        roman_dict = {1000:'M',900:'CM', 500:'D', 400: 'CD', 100:'C',90:'XC', 50:'L',40:'XL', 10:'X', 9:'IX', 5:'V',4:'IV', 1:'I'}
        roman = ""
        for i in roman_dict:
           divider = num // i 
           if divider > 0:
            roman += roman_dict[i] * divider
            num -= i * divider
        return roman

            
    


if __name__ == "__main__":
    s = Solution()
    tests = [
       ((3749,), 'MMMDCCXLIX'),
        ((1994,), 'MCMXCIV'),
        ((58,), 'LVIII')
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.intToRoman(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
