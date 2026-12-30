'''Given two string arrays words1 and words2, return the number of strings that appear exactly once in each of the two arrays.

 

Example 1:

Input: words1 = ["leetcode","is","amazing","as","is"], words2 = ["amazing","leetcode","is"]
Output: 2
Explanation:
- "leetcode" appears exactly once in each of the two arrays. We count this string.
- "amazing" appears exactly once in each of the two arrays. We count this string.
- "is" appears in each of the two arrays, but there are 2 occurrences of it in words1. We do not count this string.
- "as" appears once in words1, but does not appear in words2. We do not count this string.
Thus, there are 2 strings that appear exactly once in each of the two arrays.
Example 2:

Input: words1 = ["b","bb","bbb"], words2 = ["a","aa","aaa"]
Output: 0
Explanation: There are no strings that appear in each of the two arrays.
Example 3:

Input: words1 = ["a","ab"], words2 = ["a","a","a","ab"]
Output: 1
Explanation: The only string that appears exactly once in each of the two arrays is "ab".'''




from typing import Counter
class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        f1 = Counter(words1)
        f2 = Counter(words2)
        r1 = []
        r2 = []
        for i in f1:
            if f1[i] == 1:
                r1.append(i)
        for i in f2:
            if f2[i] == 1:
                r2.append(i)
        ans = 0
        for i in r1:
            if i in r2:
                ans += 1
        return ans

Solution = Solution()
words1 = input("Enter the first array elements separated by space: ").split()
words2 = input("Enter the second array elements separated by space: ").split()
print(Solution.countWords(words1, words2))