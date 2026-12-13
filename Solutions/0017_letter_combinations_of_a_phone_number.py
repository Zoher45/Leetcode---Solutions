"""
17. Letter Combinations of a Phone Number
https://leetcode.com/problems/letter-combinations-of-a-phone-number/
Difficulty: Medium
Topics: Hash Table, String, Backtracking
Approach: Loop through digits
        -> get letters from dict using value 
        -> two loops to do the permutation and add to new list
        -> update returner list with newlist
Time: O(4^n * n)
Space: O(4^n * n)
"""
import copy


class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        returner_list = [""]
        dialpad_dict = {'2':'abc', '3':'def','4':'ghi', '5':'jkl', '6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}
        for value in digits:
            letters = dialpad_dict[value]
            temp_list = []
            for i in returner_list:
                for j in letters:
                    temp_list.append(i+j)
            returner_list = temp_list
    
        return returner_list


def any_order(value):
    """Sort lists at every level so answers in a different order still compare equal."""
    if isinstance(value, list):
        return sorted((any_order(item) for item in value), key=repr)
    return value


if __name__ == "__main__":
    s = Solution()
    tests = [
        (('23',), ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']),
        (('2',), ['a', 'b', 'c']),
        # Extra edge-case tests
        (('7',), ['p', 'q', 'r', 's']),
        (('8',), ['t', 'u', 'v']),
        (('9',), ['w', 'x', 'y', 'z']),
        (('22',), ['aa', 'ab', 'ac', 'ba', 'bb', 'bc', 'ca', 'cb', 'cc']),
        (('79',), ['pw', 'px', 'py', 'pz', 'qw', 'qx', 'qy', 'qz', 'rw', 'rx', 'ry', 'rz', 'sw', 'sx', 'sy', 'sz']),
        (('456',), ['gjm', 'gjn', 'gjo', 'gkm', 'gkn', 'gko', 'glm', 'gln', 'glo', 'hjm', 'hjn', 'hjo', 'hkm', 'hkn', 'hko', 'hlm', 'hln', 'hlo', 'ijm', 'ijn', 'ijo', 'ikm', 'ikn', 'iko', 'ilm', 'iln', 'ilo']),
        (('2345',), ['adgj', 'adgk', 'adgl', 'adhj', 'adhk', 'adhl', 'adij', 'adik', 'adil', 'aegj', 'aegk', 'aegl', 'aehj', 'aehk', 'aehl', 'aeij', 'aeik', 'aeil', 'afgj', 'afgk', 'afgl', 'afhj', 'afhk', 'afhl', 'afij', 'afik', 'afil', 'bdgj', 'bdgk', 'bdgl', 'bdhj', 'bdhk', 'bdhl', 'bdij', 'bdik', 'bdil', 'begj', 'begk', 'begl', 'behj', 'behk', 'behl', 'beij', 'beik', 'beil', 'bfgj', 'bfgk', 'bfgl', 'bfhj', 'bfhk', 'bfhl', 'bfij', 'bfik', 'bfil', 'cdgj', 'cdgk', 'cdgl', 'cdhj', 'cdhk', 'cdhl', 'cdij', 'cdik', 'cdil', 'cegj', 'cegk', 'cegl', 'cehj', 'cehk', 'cehl', 'ceij', 'ceik', 'ceil', 'cfgj', 'cfgk', 'cfgl', 'cfhj', 'cfhk', 'cfhl', 'cfij', 'cfik', 'cfil']),
    ]
    for args, expected in tests:
        call = [copy.deepcopy(args[0])]
        got = s.letterCombinations(*call)
        print("PASS" if any_order(got) == any_order(expected) else "FAIL", args, "->", got, "| expected", expected)
