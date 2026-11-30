class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        left_boundary = []
        res = 0
        for i in range(len(heights)):
            while stack and heights[i] <= heights[stack[-1]]:
                stack.pop()
            if stack == []:
                left_boundary.append(-1)
            else:
                left_boundary.append(stack[-1])
            stack.append(i)
        right_boundary = [0] * len(heights)
        stack = []
        for i in range(len(heights)-1, -1, -1):
            while stack and heights[i] <= heights[stack[-1]]:
                stack.pop()
            if stack == []:
                right_boundary[i] = len(heights)
            else:
                right_boundary[i] = stack[-1]
            stack.append(i)
        
        for i in range(len(heights)):
            width = (right_boundary[i] - left_boundary[i]) -1
            area = width * heights[i]
            res = max(res, area)
        return res

