class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp[i] = min number of coins to make up i
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
    
        for i in range(1, amount + 1):
            for coin in coins:
                if i >= coin:
                    # min coins for remaining amount + 1 for current coin
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        return dp[amount] if dp[amount] != float('inf') else -1