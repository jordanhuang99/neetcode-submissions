class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        # sum must be even
        if total % 2 != 0:
            return False
        
        # dp[i] = whether we can form sum i using a subset of the number
        half = total // 2
        dp = [False] * (half + 1)
        dp[0] = True

        # only use num ONCE
        for num in nums:
            for i in range(half, 0, -1):
                if i >= num and dp[i - num]:
                    dp[i] = True
                    continue
        
        return dp[half]