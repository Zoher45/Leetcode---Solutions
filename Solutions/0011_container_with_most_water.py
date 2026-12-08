"""
11. Container With Most Water
https://leetcode.com/problems/container-with-most-water/
Difficulty: Medium
Topics: Array, Two Pointers, Greedy
Approach: Check from both ends
        -> if left < right, move left counter
        -> else move right
        -> update area of it's > current in loop
        -> return area found
Time: O(n)
Space: O(1)
"""
import copy


class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        left_counter = 0
        right_counter = len(height)-1
        area = 0

        while left_counter != right_counter:
            left = height[left_counter]
            right = height[right_counter]
            width = right_counter - left_counter
            if min(left,right) * width > area:
                area = min(left,right) * width
             
            if left < right:
                left_counter += 1
            else:
                right_counter -= 1

        return area
        


if __name__ == "__main__":
    s = Solution()
    tests = [
        (([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49),
        (([1, 1],), 1),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.maxArea(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
