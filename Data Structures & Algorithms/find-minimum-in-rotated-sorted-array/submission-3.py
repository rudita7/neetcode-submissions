class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = float('inf')
        l = 0
        r = len(nums)-1
        while l <=r:
            mid = (l+r)//2
            if nums[mid] >= nums[-1]:
                res = min(res, nums[mid])
                l = mid +1 
            elif nums[mid] < nums[-1]:
                res = min(res, nums[mid])
                r = mid - 1
        return res