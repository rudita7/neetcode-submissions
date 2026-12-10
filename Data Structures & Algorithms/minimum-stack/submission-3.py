class MinStack:

    def __init__(self):
        self.array = []
        self.mini = []
    def push(self, val: int) -> None:
        self.array.append(val)
        if self.mini:
            self.mini.append((min(self.mini[-1], val)))
        if not self.mini:
            self.mini.append(val)
    def pop(self) -> None:
        if self.array:
            self.array.pop()
            self.mini.pop()
    def top(self) -> int:
        return self.array[-1]

    def getMin(self) -> int:
        return self.mini[-1]
