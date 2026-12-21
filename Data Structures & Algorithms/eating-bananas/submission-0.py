class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minSpeed = 1
        maxSpeed = max(piles)

        while minSpeed <= maxSpeed:
            midSpeed = (minSpeed + maxSpeed) // 2

            totalTime = 0
            for p in piles:
                # round up
                totalTime += math.ceil(p / midSpeed)
            
            if totalTime <= h:
                maxSpeed = midSpeed - 1
            else:
                minSpeed = midSpeed + 1

        return minSpeed