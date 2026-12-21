class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        maxQ = deque()
        res = []

        for i in range(n):
            # remove out-of-window indices
            while maxQ and maxQ[0] <= i - k:
                maxQ.popleft()
            
            # maintain monotonic decreasing deque
            while maxQ and nums[maxQ[-1]] < nums[i]:
                maxQ.pop()
            maxQ.append(i)

            # append after forming a valid window
            if k - 1 <= i:
                res.append(nums[maxQ[0]])

        return res