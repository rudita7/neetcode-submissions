class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        answer = [0] * len(temperatures)
        for i in range(len(temperatures)):
            if stack:
                while stack and temperatures[i] > stack[-1][0]:
                    answer[stack[-1][1]] = (i - stack[-1][1])
                    stack.pop()
                stack.append((temperatures[i], i))
                if temperatures[i] <= stack[-1][0]:
                    stack.append((temperatures[i], i))
            else:
                stack.append((temperatures[i], i))
        if stack:
            for item in stack:
                answer[item[1]] = 0
        return answer
                