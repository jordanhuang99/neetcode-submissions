class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        localMaxPositive = nums[0]
        localMaxNegative = nums[0]
        res = nums[0]

        for i in range(1, len(nums)):
            prevMaxNegative = localMaxNegative
            localMaxNegative = min(localMaxNegative * nums[i], localMaxPositive * nums[i], nums[i])
            localMaxPositive = max(localMaxPositive * nums[i], prevMaxNegative * nums[i], nums[i])
            res = max(res, localMaxPositive)
        
        return res