class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numIdxMap = {}

        for i, num in enumerate(nums):
            complement = target - num
            if complement in numIdxMap:
                return [numIdxMap[complement], i]
            numIdxMap[num] = i