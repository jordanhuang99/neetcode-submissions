from functools import cache

class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        @cache
        def dfs(i, rem):
            if i >= len(nums):
                return rem == 0
            
            return dfs(i + 1, rem - nums[i]) + dfs(i + 1, rem + nums[i])
        
        return dfs(0, target)