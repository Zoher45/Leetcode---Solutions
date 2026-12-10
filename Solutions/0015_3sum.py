"""
15. 3Sum
https://leetcode.com/problems/3sum/
Difficulty: Medium
Topics: Array, Two Pointers, Sorting
Approach: First loop has value we want to use to make x + y + value = 0
        -> use inner loop to find x and y and add to list as a triplet
        -> return as list 
Time: O(n^2)
Space: O(n)
"""
import copy


class Solution(object):
    def innerLoop(self, return_list, value, index, nums):
        """
        Inner loop to cover finding triplets 
        Goes from each side to find left+right+value=0
        """
        target = -(value)
        left_counter = index+1
        right_counter = len(nums)-1

        while left_counter < right_counter:
            #Avoids dups
            if left_counter != index+1 and nums[left_counter-1] == nums[left_counter]:
                left_counter +=1
                continue
            left = nums[left_counter]
            right = nums[right_counter]
            total = right + left
            if total == target:
                return_list.append([value, left, right])
                #Keep searching!
                left_counter +=1
                right_counter -=1
            elif total < target:
                left_counter +=1
            else:
                right_counter -= 1

    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        return_list = []
        nums.sort()
        for index, value in enumerate(nums):
            if index != 0 and nums[index-1] == value:
                continue
            self.innerLoop(return_list, value, index, nums)
                    
        return return_list










if __name__ == "__main__":
    s = Solution()
    tests = [
        (([-1, 0, 1, 2, -1, -4],), [[-1, -1, 2], [-1, 0, 1]]),
        (([0, 1, 1],), []),
        (([0, 0, 0],), [[0, 0, 0]]),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.threeSum(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
