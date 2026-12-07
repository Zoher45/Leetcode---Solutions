"""
8. String to Integer (atoi)
https://leetcode.com/problems/string-to-integer-atoi/
Difficulty: Medium
Topics: String
Approach: Make Dict for str to int and one for sign
        -> Loop through s, striping whitespaces
        -> Remove multiplier at index 0, if present
        -> If value not in dict, break 
        -> Else multiply by 10 and add value
        -> Check limits and return num accordingly 
Time: O(n)
Space: O(n)
"""
import copy


class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        num = 0
        multiplier = 1
        num_dict = {'0':0,'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9}
        sign_dict = {'+':1,'-':-1}
        for index, value in enumerate(s.lstrip(" ")):
            if index == 0 and value in sign_dict:
                multiplier = sign_dict[value]
            elif value not in num_dict:
                break
            else:
                num *= 10 
                num += num_dict[value]
        num *= multiplier
        if (num >= 2**31 - 1 and multiplier == 1):
            return 2**31-1
        elif (num <= - 2**31 and multiplier == -1):
            return -2**31
        return num

if __name__ == "__main__":
    s = Solution()
    tests = [
        (('42',), 42),
        (('   -042',), -42),
        (('1337c0d3',), 1337),
        (('0-1',), 0),
        (('words and 987',), 0),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.myAtoi(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
