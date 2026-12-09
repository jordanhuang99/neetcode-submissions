class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # potential starts
        numsSet = set(nums)
        starts = []
        res = 0

        for num in numsSet:
            # only add if previous number does not exist
            if num - 1 not in numsSet:
                starts.append(num)

        # process only starts
        for num in starts:
            localRes = 0
            nxt = num
            while nxt in numsSet:
                localRes += 1
                res = max(res, localRes)
                nxt += 1

        return res