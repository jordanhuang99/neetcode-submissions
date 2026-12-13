class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        smallIdx = 0

        for i in range(1, len(prices)):
            res = max(res, prices[i] - prices[smallIdx])
            if prices[i] < prices[smallIdx]:
                smallIdx = i

        return res