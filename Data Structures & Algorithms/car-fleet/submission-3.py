class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        items = []
        time = [0] * len(position)
        for i in range(len(position)):
            time[i] = (target-position[i])/speed[i]
            stack.append((position[i], speed[i], time[i]))
        stack = sorted(stack, reverse=True)
        fleet_time = stack[0][2]
        fleet = 1
        for i in range(len(stack)):
            if fleet_time < stack[i][2]:
                fleet += 1
                fleet_time = max(stack[i][2], fleet_time)
            else:
                fleet += 0
        return fleet
        