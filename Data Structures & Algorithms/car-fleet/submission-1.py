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
        print(stack)
        for i in range(len(stack)-1, 0, -1):
            if stack[i][2] <= stack[i-1][2]:
                stack.pop()
        return len(stack)
        