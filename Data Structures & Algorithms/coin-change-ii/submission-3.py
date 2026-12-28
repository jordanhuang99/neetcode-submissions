class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # dp[i][j] = num of ways to make up j using coins[i:]
        n = len(coins)
        dp = [[1] + [0] * amount for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for j in range(1, amount + 1):
                if j - coins[i] >= 0:
                    # skip or take coin
                    dp[i][j] = dp[i + 1][j] + dp[i][j - coins[i]]
                else:
                    # skip only
                    dp[i][j] = dp[i + 1][j]

        return dp[0][amount]