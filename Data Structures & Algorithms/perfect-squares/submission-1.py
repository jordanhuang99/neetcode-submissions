class Solution:
    def numSquares(self, n: int) -> int:
        # dp[i] = min num of perfect square nums that sum to i
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
    
        for i in range(1, n + 1):
            for j in range(1, int(i ** (1/2)) + 1):
                # j squared is 1 number
                dp[i] = min(dp[i], dp[i - j**2] + 1)
        
        return dp[n]