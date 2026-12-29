class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        total = sum(nums)

        # edge case target is greater / less than total
        if target < -total or target > total:
            return 0

        # dp[i][j] = num of ways to achieve j with nums[i:]
        dp = [[0] * (2 * total + 1) for _ in range(n + 1)]

        # offset sums by total so that sum 0 maps to index total
        dp[n][total] = 1

        for i in range(n - 1, -1, -1):
            for j in range(2 * total + 1):
                if j - nums[i] >= 0:
                    dp[i][j] += dp[i + 1][j - nums[i]]
                if j + nums[i] < 2 * total + 1:
                    dp[i][j] += dp[i + 1][j + nums[i]]

        return dp[0][target + total]