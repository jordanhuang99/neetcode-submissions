class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # map num to count
        # use list index as count and the element to store num
        # loop backwards through list and add to res list
        numsCount = Counter(nums)

        n = len(nums)
        buckets = [[] for _ in range(n + 1)]
        for num, count in numsCount.items():
            buckets[count].append(num)
        
        res = []
        for i in range(n, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
        
        return res