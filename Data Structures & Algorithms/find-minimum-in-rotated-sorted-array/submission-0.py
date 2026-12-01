class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        while l < r:
            m = (l + r) // 2
            
            # right half sorted
            if nums[m] < nums[r]:
                r = m
            # middle element larger than right
            elif nums[m] > nums[r]:
                l = m + 1
        
        return nums[l]