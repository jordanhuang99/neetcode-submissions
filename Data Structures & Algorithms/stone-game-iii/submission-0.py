class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        # dp[i] = the current player's advantage over the next player
        n = len(stoneValue)
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            # process 1
            dp[i] = stoneValue[i] - dp[i + 1]
            
            # process 2
            if i + 1 < n:
                dp[i] = max(dp[i], stoneValue[i] + stoneValue[i + 1] - dp[i + 2])
            
            # process 3
            if i + 2 < n:
                dp[i] = max(dp[i], stoneValue[i] + stoneValue[i + 1] + stoneValue[i + 2] - dp[i + 3])
        
        if dp[0] == 0:
            return "Tie"
        elif dp[0] > 0:
            return "Alice"
        return "Bob"