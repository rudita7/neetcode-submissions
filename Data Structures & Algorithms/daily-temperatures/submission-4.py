class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0] * len(temperatures)
        i = 0
        while i < len(temperatures):
            if stack: 
                while stack and temperatures[i] > stack[-1][1]:
                    output[stack[-1][0]] = i - stack[-1][0]
                    stack.pop()
            stack.append((i, temperatures[i]))
            i += 1
        
        return output

        