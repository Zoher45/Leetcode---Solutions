"""
18. 4Sum
https://leetcode.com/problems/4sum/
Difficulty: Medium
Topics: Array, Two Pointers, Sorting
Approach: Same as 3sums but addition loop and checks
Time: O(n^3)
Space: O(n)
"""
import copy


class Solution(object):
    def innerLoop(self, index_x, nums, target, returner_list, value_w, value_x):
        """
        Inner loop to find permutations in nums to match requirements.
        """
        left_counter = index_x+1
        right_counter = len(nums) - 1

        while left_counter < right_counter:
            if left_counter != index_x+1 and nums[left_counter] == nums[left_counter-1]:
                left_counter+=1
                continue
            left = nums[left_counter]
            right = nums[right_counter]
            total = value_x + value_w + left + right
            if total == target:
                returner_list.append([value_x, value_w, left, right])
                left_counter += 1
                right_counter -= 1
            elif total < target:
                left_counter +=1
            else:
                right_counter -=1

    def fourSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        nums.sort()
        returner_list = []
        for index_w, value_w in enumerate(nums):
            if index_w != 0 and value_w == nums[index_w-1]:
                continue
            for index_x, value_x in enumerate(nums[index_w+1:], start=index_w+1):
                if index_x != index_w+1 and value_x == nums[index_x-1]:
                    continue
                self.innerLoop(index_x, nums, target, returner_list, value_w, value_x)

        return returner_list


def any_order(value):
    """Sort lists at every level so answers in a different order still compare equal."""
    if isinstance(value, list):
        return sorted((any_order(item) for item in value), key=repr)
    return value


if __name__ == "__main__":
    s = Solution()
    tests = [
        (([1, 0, -1, 0, -2, 2], 0), [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]),
        (([2, 2, 2, 2, 2], 8), [[2, 2, 2, 2]]),
        # Extra edge-case tests
        (([1, 2, 3], 6), []),
        (([0, 0, 0, 0], 0), [[0, 0, 0, 0]]),
        (([1, 2, 3, 4], 100), []),
        (([-3, -2, -1, 0, 0, 1, 2, 3], 0), [[-3, -2, 2, 3], [-3, -1, 1, 3], [-3, 0, 0, 3], [-3, 0, 1, 2], [-2, -1, 0, 3], [-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]),
        (([-5, -4, -3, -2, -1], -10), [[-4, -3, -2, -1]]),
        (([-1000000000, -1000000000, 1000000000, 1000000000, 0], 0), [[-1000000000, -1000000000, 1000000000, 1000000000]]),
        (([-2, -1, -1, 1, 1, 2, 2], 0), [[-2, -1, 1, 2], [-1, -1, 1, 1]]),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0]), copy.deepcopy(args[1])]
        got = s.fourSum(*call)
        print("PASS" if any_order(got) == any_order(expected) else "FAIL", args, "->", got, "| expected", expected)
