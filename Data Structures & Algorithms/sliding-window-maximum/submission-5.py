class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        res = []
        output = []
        for r in range(len(nums)):
            length = r-l+1
            while res and nums[res[-1]] < nums[r]:
                res.pop()
            res.append(r)
            if length == k:
                while res[0] < l:
                    res.pop(0)
                output.append(nums[res[0]])
                l += 1
        
        return output
