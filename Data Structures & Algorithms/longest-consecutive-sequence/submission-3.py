class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        res = 0

        for num in numsSet:
            # only process starts
            if num - 1 not in numsSet:
                localRes = 0
                nxt = num
                while nxt in numsSet:
                    localRes += 1
                    nxt += 1
                res = max(res, localRes)

        return res