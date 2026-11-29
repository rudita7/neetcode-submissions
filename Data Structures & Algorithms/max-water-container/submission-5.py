class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        i = 0
        j = len(heights)-1
        while i < j:
            amount = (j-i)*min(heights[i], heights[j])
            res = max(amount, res)
            if heights[i] < heights[j]:
                i += 1
            elif heights[j] < heights[i]:
                j -=1
            else:
                 i += 1
        
        return res