class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        # dp[i] = max amount of money you can rob including ith index
        n = len(nums)
        a = nums[0]
        b = max(nums[0], nums[1])

        for i in range(2, n):
            a, b = b, max(a + nums[i], b)
        
        return b