class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        i = 0
        for i in range(len(heights)):
            if i != 0:
               if heights[i] < heights[i-1]:
                continue 
            j = len(heights)-1
            position = len(heights)-1
            while i < j:

                if j != len(heights)-1:

                    while heights[j] < heights[position] and j > i:
                        j -= 1
                area = (j-i)* min(heights[i], heights[j])
                res = max(res, area)
                j -= 1
        
        return res

        