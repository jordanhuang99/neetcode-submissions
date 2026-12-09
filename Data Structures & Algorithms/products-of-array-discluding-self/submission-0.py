class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        lToR = [0] * n
        rToL = [0] * n

        acc = 1
        for i in range(n):
            acc *= nums[i]
            lToR[i] = acc
        
        acc = 1
        for i in reversed(range(n)):
            acc *= nums[i]
            rToL[i] = acc

        for i in range(n):
            if i == 0:
                res[i] = rToL[i + 1]
            elif i == n - 1:
                res[i] = lToR[i - 1]
            else:
                res[i] = lToR[i - 1] * rToL[i + 1]
        
        return res