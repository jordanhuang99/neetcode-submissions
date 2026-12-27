from functools import cache

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        @cache
        def dfs(i, rem):
            if i >= len(coins) or rem < 0:
                return 0
            if rem == 0:
                return 1
            
            res = 0
            for idx in range(i, len(coins)):
                res += dfs(idx, rem - coins[idx])
            return res
        
        return dfs(0, amount)