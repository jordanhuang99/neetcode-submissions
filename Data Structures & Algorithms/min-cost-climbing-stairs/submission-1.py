class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        prevTwo = 0
        prev = 0

        for i in range(2, n + 1):
            prevTwo, prev = prev, min(prevTwo + cost[i-2], prev + cost[i-1])
        
        return prev