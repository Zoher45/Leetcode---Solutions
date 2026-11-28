"""
1. Two Sum
https://leetcode.com/problems/two-sum/
Difficulty: Easy
Topics: Array, Hash Table
Approach: Loop through, save previous val to dictionay (val -> index), find remainder and then check if target is met.
Time: O(n)
Space: O(n)
"""
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        sumDict = {}
        for pointer, value in enumerate(nums):
            valueNeeded = (target-value) #find remainder
            if valueNeeded in sumDict:
                return [pointer, sumDict[valueNeeded]]
            sumDict[value] = pointer

if __name__ == "__main__":
    print(Solution().twoSum([2, 7, 11, 15], 9))
