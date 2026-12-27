class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # dp[i][j] = max profit from day i onward with holding status j (0 or 1)
        n = len(prices)
        dp = [[0] * 2 for _ in range(n + 2)]
        
        for i in range(n - 1, -1, -1):
            for j in range(1, -1, -1):
                if j:
                    # hold options: sell, hold
                    dp[i][j] = max(prices[i] + dp[i + 2][0], dp[i + 1][1])
                else:
                    # not holding options: buy, skip
                    dp[i][j] = max(-prices[i] + dp[i + 1][1], dp[i + 1][0])
        
        return dp[0][0]