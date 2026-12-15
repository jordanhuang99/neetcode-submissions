class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        lMax = [0] * n
        rMax = [0] * n
        
        maxH = 0
        for i in range(n):
            lMax[i] = maxH
            maxH = max(maxH, height[i])

        maxH = 0
        for i in reversed(range(n)):
            rMax[i] = maxH
            maxH = max(maxH, height[i])
        
        res = 0
        for i in range(n):
            h = max(0, min(lMax[i], rMax[i]) - height[i])
            res += h
        
        return res