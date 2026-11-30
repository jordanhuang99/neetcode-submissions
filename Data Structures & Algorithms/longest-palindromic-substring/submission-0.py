class Solution:
    def longestPalindrome(self, s: str) -> str:
        # dp[i][j] = whether s[i:j+1] is a palindrome
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        res = ""

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if i == j or (j - i == 1 and s[i] == s[j]):
                    dp[i][j] = 1
                elif s[i] == s[j]:
                    dp[i][j] = dp[i+1][j-1]
                
                if dp[i][j] and j - i + 1 > len(res):
                    res = s[i:j+1]
 
        return res