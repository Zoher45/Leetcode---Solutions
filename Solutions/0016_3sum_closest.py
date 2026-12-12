"""
16. 3Sum Closest
https://leetcode.com/problems/3sum-closest/
Difficulty: Medium
Topics: Array, Two Pointers, Sorting
Approach: Loop through nums
        -> Start left and right search in inner loop
        -> compare total with target else closest
        -> If total < target, move left counter. Else move right

Time: O(n^2)
Space: O(1)
"""
import copy


class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        closest = float('inf')
        nums.sort()
        for index, value in enumerate(nums):
            left_counter = index+1
            right_counter = len(nums)-1
            while left_counter < right_counter: 
                left = nums[left_counter]
                right = nums[right_counter]
                total = value + left + right
                if total == target:
                    return target
                elif abs(total - target) < abs(closest-target):
                    closest = total
                if total < target:
                    left_counter += 1
                else:
                    right_counter -=1
        return closest


if __name__ == "__main__":
    s = Solution()
    tests = [
        (([-1, 2, 1, -4], 1), 2),
        (([0, 0, 0], 1), 0),
        (([1,1,1,0], 100), 3),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0]), copy.deepcopy(args[1])]
        got = s.threeSumClosest(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
