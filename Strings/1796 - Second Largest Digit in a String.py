'''Given an alphanumeric string s, return the second largest numerical digit that appears in s, or -1 if it does not exist.

An alphanumeric string is a string consisting of lowercase English letters and digits.

 

Example 1:

Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
Example 2:

Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second largest digit.'''



class Solution:
    def secondHighest(self, s: str) -> int:
        prev_max = -1
        max = -1
        for ch in s:
            if ch >= '0' and ch <= '9':
                ch = int(ch)
                if ch > max:
                    prev_max = max
                    max = ch
                if ch < max:
                    if ch > prev_max:
                        prev_max = ch
        return prev_max

Solution = Solution()
s = input("Enter a string: ")
print(Solution.secondHighest(s))