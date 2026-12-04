"""
4. Median of Two Sorted Arrays
https://leetcode.com/problems/median-of-two-sorted-arrays/
Difficulty: Hard
Topics: Array, Binary Search, Divide and Conquer
Approach: Take shortest list and create min, max for binary search
        -> make sure all side is within bound of list, else use inf
        -> Aim is to get left1<=right2 && left2<=right1
        -> if odd, return max(left1, left2), if even find max from left side + min from right side and return by dividing 2
        -> else update low, high accordingly   

Time: O(log(min(m,n)))
Space: O(1)
"""
import copy


class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        totalLen = (len(nums1) + len(nums2) + 1)//2
        if len(nums1) > len(nums2):
            nums1,nums2 = nums2, nums1
        low = 0
        highest = len(nums1)
        while True:
            cut1 = (low + highest) //2
            cut2 = totalLen - cut1
            left1 = float('-inf') if cut1<=0 else nums1[cut1-1]
            left2 = float('-inf') if cut2<=0 else nums2[cut2-1]
            right1 = float('inf') if cut1>=len(nums1) else nums1[cut1]
            right2 = float('inf') if cut2>=len(nums2) else nums2[cut2]

            if left1 <= right2 and left2 <= right1:
                if (len(nums1) + len(nums2)) % 2 == 1:
                    return max(left2,left1)
                return (max(left1, left2) + min(right1, right2)) / 2
            elif left1 > right2:
                highest = cut1-1
            else:
                low = cut1+1
        

if __name__ == "__main__":
    s = Solution()
    tests = [
        (([1, 3], [2]), 2.0)
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0]), copy.deepcopy(args[1])]
        got = s.findMedianSortedArrays(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
