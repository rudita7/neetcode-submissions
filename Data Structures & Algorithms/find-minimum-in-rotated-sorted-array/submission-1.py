class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums)-1
        mini = float("inf")
        while l <=r:
            mid = (l+r)//2
            mini = min(mini, nums[mid])
            if nums[r] >= nums[mid]:
                mini = min(mini, nums[mid])
                r = mid - 1
                mini =  min(mini, nums[mid])
            elif nums[r] <= nums[mid]:
                mini = min(mini, nums[mid])
                l = mid + 1
        return mini