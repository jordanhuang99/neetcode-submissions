from functools import cache

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        @cache
        def dfs(i, holding):
            if i >= len(prices):
                return 0
            
            if not holding:
                buy = -prices[i] + dfs(i + 1, True)
                skip = dfs(i + 1, False)
                return max(buy, skip)
            else:
                sell = +prices[i] + dfs(i + 2, False)
                skip = dfs(i + 1, True)
                return max(sell, skip)
            
        return dfs(0, False)