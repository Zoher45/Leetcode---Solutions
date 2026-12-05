"""
5. Longest Palindromic Substring
https://leetcode.com/problems/longest-palindromic-substring/
Difficulty: Medium
Topics: Two Pointers, String, Dynamic Programming, Manacher
Approach: for each index 
        -> start from middle and check left=right while in boundry of list
        -> if even check using index+1 for right as to not miss boundry
Time: O(n^2)
Space: O(n)
"""
import copy


class Solution(object):
    def runner(self, left, right, longestFound, s):
        while left>=0 and right<len(s) and s[left] == s[right]:
            left -=1
            right += 1
        if len(longestFound) <  len(s[left+1:right]):
            return s[left+1:right]
        return longestFound

    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        if len(s) == 1 or len(set(s)) == 1:
            return str(s)
        longestFound = s[0]
        for index in range(len(s)):
            longestFound = self.runner(index, index, longestFound, s)
            longestFound = self.runner(index, index+1, longestFound, s)
            
        return longestFound

if __name__ == "__main__":
    s = Solution()
    tests = [
        (('abccba',), 'abccba')
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.longestPalindrome(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
