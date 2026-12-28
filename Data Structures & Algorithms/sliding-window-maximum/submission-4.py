class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        res = []
        output = []
        for r in range(len(nums)):
            length = r-l+1
            res.append(nums[r])
            if length == k:
                res = sorted(res, reverse=True)
                output.append(res[0])
                res.remove(nums[l])
                l += 1
        
        return output
