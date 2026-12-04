class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curMax = nums[0]
        curMin = nums[0]
        res = nums[0]

        for i in range(1, len(nums)):
            prevMin = curMin
            curMin = min(curMin * nums[i], curMax * nums[i], nums[i])
            curMax = max(curMax * nums[i], prevMin * nums[i], nums[i])
            res = max(res, curMax)
        
        return res