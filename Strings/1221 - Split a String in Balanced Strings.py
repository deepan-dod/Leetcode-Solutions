'''Balanced strings are those that have an equal quantity of 'L' and 'R' characters.

Given a balanced string s, split it into some number of substrings such that:

Each substring is balanced.
Return the maximum number of balanced strings you can obtain.

 

Example 1:

Input: s = "RLRRLLRLRL"
Output: 4
Explanation: s can be split into "RL", "RRLL", "RL", "RL", each substring contains same number of 'L' and 'R'.
Example 2:

Input: s = "RLRRRLLRLL"
Output: 2
Explanation: s can be split into "RL", "RRRLLRLL", each substring contains same number of 'L' and 'R'.
Note that s cannot be split into "RL", "RR", "RL", "LR", "LL", because the 2nd and 5th substrings are not balanced.
Example 3:

Input: s = "LLLLRRRR"
Output: 1
Explanation: s can be split into "LLLLRRRR".'''



class Solution:
    def balancedStringSplit(self, s: str) -> int:
        ans = 0
        r_count = 0
        l_count = 0
        for i in s:
            if i == 'R':
                r_count += 1
            elif i == 'L':
                l_count += 1
            if r_count == l_count:
                ans += 1
                r_count = 0
                l_count = 0
        return ans

Solution = Solution()
s = input("Enter a String: ")
print(Solution.balancedStringSplit(s))