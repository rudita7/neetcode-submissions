class Solution:
    def isValid(self, s: str) -> bool:
        closes = [")", "}", "]"]
        opens = ["(", "{", "["]
        valid = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        stack = []
        for c in s:
            if c in opens:
                stack.append(c)
            elif c in closes:
                if stack == []:
                    return False
                elif stack[-1] in opens:
                    if valid[c] == stack[-1]:
                        stack.pop()
                    else:
                        return False
        if stack == []:
            return True
        else:
            return False
