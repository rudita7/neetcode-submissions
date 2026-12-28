class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        output = []
        if len(s) % 2:
            return False
        for c in s:
            stack.append(c)

        while len(stack) != len(stack)/2:
            item = stack.pop()
            output.append(item)

        for i in range(len(stack)):
            if stack[i] == "(":
                tmp = ")"
            elif stack[i] == "{":
                tmp = "}"
            elif stack[i] == "[":
                tmp = "]"

            if ouput[i] != tmp:
                return False

        return True 