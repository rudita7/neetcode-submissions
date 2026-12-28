class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stack = []
        mini = sorted(heights)
        for i in range(len(heights)):  #mini
            stack = []
            for j in range(len(heights)):  #heights
                if heights[j] - mini[i] <0:
                    while stack:
                        stack.pop()
                else:
                    stack.append(heights[j] - mini[i])
                    area = len(stack) * mini[i]
                    res = max(res, area)
        return res

