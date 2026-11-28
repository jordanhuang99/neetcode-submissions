class Solution:
    def climbStairs(self, n: int) -> int:
        prevTwo = 1
        prev = 1

        for i in range(2, n + 1):
            prevTwo, prev = prev, prev + prevTwo
        
        return prev