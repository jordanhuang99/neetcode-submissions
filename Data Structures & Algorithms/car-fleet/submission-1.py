class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # cars closer to target are in front
        cars = sorted(zip(position, speed), reverse=True)
        stack = []

        # store time to target on mono increasing stack
        for p, s in cars:
            time = (target - p) / s
            if not stack or stack[-1] < time:
                stack.append(time)

        return len(stack)