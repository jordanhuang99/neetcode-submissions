class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        lMax = 0
        rMax = 0
        res = 0

        while l <= r:
            if lMax >= rMax:
                res += max(0, rMax - height[r])
                rMax = max(rMax, height[r])
                r -= 1
            else:
                res += max(0, lMax - height[l])
                lMax = max(lMax, height[l])
                l += 1
        
        return res