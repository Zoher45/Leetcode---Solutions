"""
26. Remove Duplicates from Sorted Array
https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Difficulty: Easy
Topics: Array, Two Pointers
Approach: loop through nums, save first index and increase output
        -> check previous output in nums to see if current val is unique
        -> if so update nums at position output and +1
Time: O(n)
Space: O(1)
"""
import copy


class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        output = 0

        for index, value in enumerate(nums):
            if index == 0:
                output += 1
            elif nums[output-1] != value:
                nums[output] = value
                output += 1

        return output
            


if __name__ == "__main__":
    s = Solution()
    tests = [
        (([1, 1, 2],), '2, nums = [1,2,_]'),
        (([0, 0, 1, 1, 1, 2, 2, 3, 3, 4],), '5, nums = [0,1,2,3,4,_,_,_,_,_]'),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.removeDuplicates(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
