'''Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.

 

Example 1:

Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]
Example 2:

Input: n = 1
Output: ["()"]'''



class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        ans = []

        def solve(l, r, s):
            if l > n:
                return
            if l - r < 0:
                return
            if len(s) == n * 2:
                ans.append(s)
                return
            solve(l + 1, r, s + '(')
            solve(l, r + 1, s + ')')
        
        solve(0,0,"")
        return ans

Solution = Solution()
n = int(input("Enter the number of pairs of parentheses: "))
print(Solution.generateParenthesis(n))