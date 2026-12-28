class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        items = []
        time = [0] * len(position)
        for i in range(len(position)):
            time[i] = (target-position[i])/speed[i]

        for i in range(len(position)):
            if stack:
                while stack and stack[-1][0] < position[i]:
                    items.append(stack.pop())
                stack.append((position[i], speed[i], time[i]))
                while items:
                    stack.append(items.pop())
            else:
                stack.append((position[i], speed[i], time[i]))
        fleet_time = stack[0][2]
        fleet = 1
        for i in range(len(stack)):
            if fleet_time < stack[i][2]:
                fleet += 1
                fleet_time = max(stack[i][2], fleet_time)
            else:
                fleet += 0
        return fleet
        