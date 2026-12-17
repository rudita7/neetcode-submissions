class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        pairs = sorted(zip(position, speed), reverse=True)
        for pos, speed in pairs:
            stack.append(((target-pos)/speed))
            if len(stack) >=2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)