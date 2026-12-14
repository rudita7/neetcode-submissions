class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "-", "*", "/"]
        stack = []
        if len(tokens) == 1:
            return int(tokens[0])
        for i in range(len(tokens)):
            if tokens[i] not in operators:
                stack.append(tokens[i])
            else:
                right = int(stack.pop())
                left = int(stack.pop()) 
                if tokens[i] == "+":
                    answer = left + right
                elif tokens[i] == "-":
                    answer = left - right
                elif tokens[i] == "*":
                    answer = left * right
                elif tokens[i] == "/":
                    answer = left/right
                stack.append(answer)
        
        return int(stack[0])

