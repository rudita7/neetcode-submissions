class Solution:
    def trap(self, height):
        leftMax = [0] * len(height)
        rightMax = [0] * len(height)
        lMax = 0
        rMax = 0
        totals = 0
        for i in range(len(height)-1):
            lMax = max(height[i], lMax)
            leftMax[i+1] = lMax

        for i in range(len(height)-1, 0, -1):
            rMax = max(height[i], rMax)
            rightMax[i-1] = rMax

        for i in range(len(height)):
            amount = 0
            amount = min(leftMax[i], rightMax[i]) - height[i]
            if amount <= 0:
                amount = 0
            totals += amount
    
        return totals
    
        