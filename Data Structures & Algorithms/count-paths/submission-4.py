class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # initially storing bottom row
        dp = [1] * n
        
        for i in range(m - 2, -1, -1):
            for j in range(n - 2, -1, -1):
                dp[j] = dp[j + 1] + dp[j]
        
        return dp[0]