class Solution:
    def dailyTemperatures(self, temperatures):
        stack = []
        output = 0
        count = 0
        res = []
        for i, temp in enumerate(temperatures):
            if i > 0:
                stack.append(temp-temperatures[i-1])
            else:
                stack.append(0)
    
        for i in range(len(stack)):
            output = 0
            count = 0
            k = i + 1
            while output <= 0 and k < len(stack):
                count += 1
                output += stack[k]
                k += 1
            if output == 0 or output <0:
                res.append(0)
                continue
            res.append(count)
        return res    

