class Solution:
    def integerBreak(self, n: int) -> int:
        # dp[i] = max product of i
        dp = [0] * (n + 1)
        dp[1] = 1

        for i in range(2, n + 1):
            for j in range(1, i):
                # break both, keep both, break one
                dp[i] = max(dp[i], dp[j] * dp[i - j], (i - j) * j, dp[j] * (i - j))
        
        return dp[n]