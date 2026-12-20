class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        left = []
        stack = []
        i = 0
        res = 0
        for i in range(len(heights)):
            while stack and heights[i] <= heights[stack[-1]]:
                stack.pop()
            if stack == []:
                left.append(-1)
            else:
                left.append(stack[-1])
            stack.append(i)
        right = [0] * len(heights)
        stack = []
        for i in range(len(heights)-1, -1, -1):
            while stack and heights[i] <= heights[stack[-1]]:
                stack.pop()
            if stack == []:
                right[i] = len(heights)
            else:
                right[i] = stack[-1]
            stack.append(i)
        for i in range(len(heights)):
            width = right[i] - left[i] - 1
            area = width * heights[i]
            res = max(area, res)
        return res
        