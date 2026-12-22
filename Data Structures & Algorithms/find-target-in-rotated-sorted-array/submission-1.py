class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            m = (l + r) // 2

            if nums[m] == target:
                return m

            # check sorted half
            if (nums[l] < nums[m] and nums[l] <= target < nums[m]) or (nums[m] < nums[r] and not nums[m] < target <= nums[r]):
                r = m
            else:
                l = m + 1


        return -1