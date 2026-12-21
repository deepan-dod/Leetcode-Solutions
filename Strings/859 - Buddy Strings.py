'''Given two strings s and goal, return true if you can swap two letters in s so the result is equal to goal, otherwise, return false.

Swapping letters is defined as taking two indices i and j (0-indexed) such that i != j and swapping the characters at s[i] and s[j].

For example, swapping at indices 0 and 2 in "abcd" results in "cbad".
 

Example 1:

Input: s = "ab", goal = "ba"
Output: true
Explanation: You can swap s[0] = 'a' and s[1] = 'b' to get "ba", which is equal to goal.
Example 2:

Input: s = "ab", goal = "ab"
Output: false
Explanation: The only letters you can swap are s[0] = 'a' and s[1] = 'b', which results in "ba" != goal.
Example 3:

Input: s = "aa", goal = "aa"
Output: true
Explanation: You can swap s[0] = 'a' and s[1] = 'a' to get "aa", which is equal to goal.'''



from collections import Counter
class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if len(s) != len(goal) or Counter(s) != Counter(goal):
            return False
        if s == goal and len(set(s)) < len(s):
            return True
        count = 0
        for i in range(len(s)):
            if s[i] != goal[i]:
                count += 1
            if count > 2:
                return False
        if count == 0:
            return False
        return True

Solution = Solution()
s = input("Enter the first string: ")
goal = input("Enter the second string: ")
print(Solution.buddyStrings(s, goal))