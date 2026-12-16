# LeetCode Solutions

LeetCode solutions written by hand, guided by a Socratic AI tutor skill ([leetcode-tutor](.github/skills/leetcode-tutor/SKILL.md)) that gives hints and questions without writing or fixing solution code. Best AI to run with is Neon ATM.

## Structure

One file per problem in `Solutions/`, named `<number>_<title>.py`
(e.g. `0001_two_sum.py`).

Each file starts with the problem link, difficulty, topics, approach and
time/space complexity, and can be run directly to check the solution against
example test cases:

```bash
python3 Solutions/0001_two_sum.py
```

## Solved

<!-- SOLVED:START -->

Total solved: **22**

| #  | Problem                                                                                                                         | Solution                                                                   | Difficulty | Topics                                                       | Time             | Space        |
| -- | ------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- | ---------- | ------------------------------------------------------------ | ---------------- | ------------ |
| 1  | [Two Sum](https://leetcode.com/problems/two-sum/)                                                                               | [Python](Solutions/0001_two_sum.py)                                        | Easy       | Array, Hash Table                                            | O(n)             | O(n)         |
| 2  | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)                                                               | [Python](Solutions/0002_add_two_numbers.py)                                | Medium     | Linked List, Math, Recursion                                 | O(max(m,n))      | O(1)         |
| 3  | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | [Python](Solutions/0003_longest_substring_without_repeating_characters.py) | Medium     | Hash Table, String, Sliding Window                           | O(n * min(n, m)) | O(min(n, m)) |
| 4  | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/)                                       | [Python](Solutions/0004_median_of_two_sorted_arrays.py)                    | Hard       | Array, Binary Search, Divide and Conquer                     | O(log(min(m,n))) | O(1)         |
| 5  | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)                                   | [Python](Solutions/0005_longest_palindromic_substring.py)                  | Medium     | Two Pointers, String, Dynamic Programming, Manacher          | O(n^2)           | O(n)         |
| 6  | [Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion/)                                                           | [Python](Solutions/0006_zigzag_conversion.py)                              | Medium     | String                                                       | O(n)             | O(n)         |
| 7  | [Reverse Integer](https://leetcode.com/problems/reverse-integer/)                                                               | [Python](Solutions/0007_reverse_integer.py)                                | Medium     | Math                                                         | O(log n)         | O(log n)     |
| 8  | [String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi/)                                               | [Python](Solutions/0008_string_to_integer_atoi.py)                         | Medium     | String                                                       | O(n)             | O(n)         |
| 9  | [Palindrome Number](https://leetcode.com/problems/palindrome-number/)                                                           | [Python](Solutions/0009_palindrome_number.py)                              | Easy       | Math                                                         | O(n)             | O(n)         |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/)                                           | [Python](Solutions/0011_container_with_most_water.py)                      | Medium     | Array, Two Pointers, Greedy                                  | O(n)             | O(1)         |
| 12 | [Integer to Roman](https://leetcode.com/problems/integer-to-roman/)                                                             | [Python](Solutions/0012_integer_to_roman.py)                               | Medium     | Hash Table, Math, String                                     | O(1)             | O(1)         |
| 13 | [Roman to Integer](https://leetcode.com/problems/roman-to-integer/)                                                             | [Python](Solutions/0013_roman_to_integer.py)                               | Easy       | Hash Table, Math, String                                     | O(n)             | O(1)         |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/)                                                   | [Python](Solutions/0014_longest_common_prefix.py)                          | Easy       | Array, String, Trie                                          | O(m*n)           | O(m)         |
| 15 | [3Sum](https://leetcode.com/problems/3sum/)                                                                                     | [Python](Solutions/0015_3sum.py)                                           | Medium     | Array, Two Pointers, Sorting                                 | O(n^2)           | O(n)         |
| 16 | [3Sum Closest](https://leetcode.com/problems/3sum-closest/)                                                                     | [Python](Solutions/0016_3sum_closest.py)                                   | Medium     | Array, Two Pointers, Sorting                                 | O(n^2)           | O(1)         |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)                   | [Python](Solutions/0017_letter_combinations_of_a_phone_number.py)          | Medium     | Hash Table, String, Backtracking                             | O(4^n * n)       | O(4^n * n)   |
| 18 | [4Sum](https://leetcode.com/problems/4sum/)                                                                                     | [Python](Solutions/0018_4sum.py)                                           | Medium     | Array, Two Pointers, Sorting                                 | O(n^3)           | O(n)         |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)                             | [Python](Solutions/0019_remove_nth_node_from_end_of_list.py)               | Medium     | Linked List, Two Pointers                                    | O(L)             | O(1)         |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)                                                           | [Python](Solutions/0020_valid_parentheses.py)                              | Easy       | String, Stack, Bracket Sequences                             | O(n)             | O(n)         |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)                                                 | [Python](Solutions/0021_merge_two_sorted_lists.py)                         | Easy       | Linked List, Recursion                                       | O(n+m)           | O(1)         |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/)                                                     | [Python](Solutions/0022_generate_parentheses.py)                           | Medium     | String, Dynamic Programming, Backtracking, Bracket Sequences | O(2^(2n))        | O(n)         |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)                       | [Python](Solutions/0026_remove_duplicates_from_sorted_array.py)            | Easy       | Array, Two Pointers                                          | O(n)             | O(1)         |

<!-- SOLVED:END -->
