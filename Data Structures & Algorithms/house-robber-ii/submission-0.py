class Solution:
    def rob(self, nums: List[int]) -> int:
        def robHouses(start, end):
            a = 0
            b = nums[start]

            for i in range(start + 1, end):
                a, b = b, max(a + nums[i], b)
        
            return b
        
        n = len(nums)
        if n == 1:
            return nums[0]
        return max(robHouses(0, n - 1), robHouses(1, n))