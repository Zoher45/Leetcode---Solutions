"""
6. Zigzag Conversion
https://leetcode.com/problems/zigzag-conversion/
Difficulty: Medium
Topics: String
Approach: If numRows 1 or s < nums -> return s as is in str
        -> Loop through s, keep stepper and rowCounter
        -> Add to list usng rowCounter
        -> If rowCounter is 0, stepper is 1, adds 1 to rowCounter as we want to move up
        -> If rowCounter == nums-1, ceil is hit, need to go back - -1 to rowCounter 
Time: O(n)
Space: O(n)
"""
import copy


class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows == 1 or len(s) <= numRows:
            return s
        finalList = [""]*numRows
        rowCount = 0
        stepper = 1
        for i in s:
            finalList[rowCount] += i
            if rowCount == 0:
                stepper = 1
            elif rowCount == numRows-1:
                stepper = -1
            rowCount += stepper
        
        return "".join(finalList)
        

if __name__ == "__main__":
    s = Solution()
    tests = [
        (('PAYPALISHIRING', 3), 'PAHNAPLSIIGYIR'),
        (('PAYPALISHIRING', 4), 'PINALSIGYAHRPI'),
        (('A', 1), 'A'),
        (('PYPLIHIINAASRG', 2), 'PYAIHRNAPLSIIG'),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0]), copy.deepcopy(args[1])]
        got = s.convert(*call)
        print("PASS" if got == expected else "FAIL", args, "->", got, "| expected", expected)
