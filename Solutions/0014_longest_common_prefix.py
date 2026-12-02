"""
14. Longest Common Prefix
https://leetcode.com/problems/longest-common-prefix/
Difficulty: Easy
Topics: Array, String, Trie
Approach: Loop through min word from strs
        -> Second loop on all words
        -> if current letter i doesnt match same index as j, then return prefex
Time: O(m*n)
Space: O(m)
"""
import copy


class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        prefex = ""
        for index, i in enumerate(min(strs, key=len)):
            for j in strs:
                if i != j[index]:
                    return prefex
            prefex+=i

        return prefex







if __name__ == "__main__":
    s = Solution()
    tests = [
        ((['flower', 'flow', 'flight'],), 'fl'),
        ((['dog', 'racecar', 'car'],), ''),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.longestCommonPrefix(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
