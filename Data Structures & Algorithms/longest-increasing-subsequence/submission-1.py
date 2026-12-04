class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # dp[i] = the length of LIS ENDING WITH index i
        n = len(nums)
        dp = [1] * n

        for i in range(1, n):
            for j in range(i - 1, -1, -1):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        
        return max(dp)