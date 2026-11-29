class Solution:
    def evalRPN(self, tokens):
        stack = []
        operators = ["+", "-", "*", "/"]
        for token in tokens:

            s = token
            if s in operators:
                b = stack.pop()
                a = stack.pop()
                if s == "+":
                    res = a + b
                elif s == "-":
                    res = a-b
                elif s == "*":
                    res = a * b
                elif s == "/":
                    res = int(a / b)
                stack.append(res)
                
                
            else:
                stack.append(int(s))
        return stack[0]
            