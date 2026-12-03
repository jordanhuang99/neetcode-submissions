class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0

        # dp[i] = min number of coins to make up i
        n = amount
        dp = [0] * (n + 1)
        dp[0] = 1
    
        for i in range(1, n + 1):
            for coin in coins:
                if i - coin >= 0 and dp[i - coin]:
                    if i - coin == 0:
                        dp[i] = dp[i - coin]
                    elif dp[i] == 0:
                        dp[i] = dp[i - coin] + dp[coin]
                    else:
                        dp[i] = min(dp[i], dp[i - coin] + dp[coin])
        
        return dp[n] if dp[n] != 0 else -1