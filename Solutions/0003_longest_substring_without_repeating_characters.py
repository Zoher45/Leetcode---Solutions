"""
3. Longest Substring Without Repeating Characters
https://leetcode.com/problems/longest-substring-without-repeating-characters/
Difficulty: Medium
Topics: Hash Table, String, Sliding Window
Approach: Loop through s 
        -> if value subsString, move before first dup
        -> else add to subString checking if it's the longest
Time: O(n * min(n, m))
Space: O(min(n, m))
"""
import copy


class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """ 
        subsString = ""
        longestFound = ""
        for value in s:
            if value in subsString:
                subsString = subsString[subsString.index(value)+1:]+value
            else:
                subsString += value
                if len(longestFound) < len(subsString):
                    longestFound = subsString
        return len(longestFound)


if __name__ == "__main__":
    s = Solution()
    tests = [
        (('abcabcbb',), 3),
        (('bbbbb',), 1),
        (('pwwkew',), 3),
        (('dvdf',), 3),
        (('aaab',), 2),
        (('abaac',), 2),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.lengthOfLongestSubstring(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
