class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "-", "*", "/"]
        stack = []
        if len(tokens) == 1:
            return tokens[0]
        for i in range(len(tokens)):
            if tokens[i] not in operators:
                stack.append(tokens[i])
            else:
                right = int(stack.pop(0))
                left = int(stack.pop(0)) 
                if tokens[i] == "+":
                    answer = left + right
                elif tokens[i] == "-":
                    answer = right - left
                elif tokens[i] == "*":
                    answer = left * right
                elif tokens[i] == "/":
                    answer = right/left
                stack.append(answer)
        
        return stack[0]

