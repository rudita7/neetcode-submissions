class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        i = 0
        for i in range(len(heights)):
            j = len(heights)-1
            while i < j:

                if j != len(heights)-1:

                    while heights[j] < heights[j+1]:
                        j -= 1
                area = (j-i)* min(heights[i], heights[j])
                res = max(res, area)
                j -= 1
        
        return res

        