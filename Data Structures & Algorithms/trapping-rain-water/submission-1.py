class Solution:
    def trap(self, height: List[int]) -> int:
        leftMax = height[0]
        waters = []
        for i in range(1, len(height)-1):
            leftMax = max(height[i], leftMax)
            j = i + 1
            rightMax = height[j]
            while j < len(height):
                if height[j] > leftMax:

                    rightMax = max(height[j], rightMax)
                    j += 1
            water = min(leftMax, rightMax) - height[i]
            if water >= 0:
                waters.append(water)
        
        totals = 0
        for water in waters:
            totals = totals + int(water)
        
        return totals
            