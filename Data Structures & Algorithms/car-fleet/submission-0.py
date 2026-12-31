from typing import List


class Solution:
    # currenttime = target - position / speed
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # target = 10, position = [1,4], speed = [3,2] | -> [(4,2), (1,3)]
        cars = sorted(zip(position, speed), reverse=True)
        stack = []
        for pos, spd in cars:
            currenttime = (target - pos)/spd
            if not stack or currenttime > stack[-1]:
                stack.append(currenttime)
        return len(stack)
