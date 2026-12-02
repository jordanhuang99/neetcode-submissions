class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        res = 0

        # always move the shorter side
        while l < r:
            if heights[l] < heights[r]:
                res = max(res, min(heights[r], heights[l]) * (r - l))
                l += 1
            else:
                res = max(res, min(heights[l], heights[r]) * (r - l))
                r -= 1

        return res