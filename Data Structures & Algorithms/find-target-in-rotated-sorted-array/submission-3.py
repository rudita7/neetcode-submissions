class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        while l <=r:
            mid = (l+r)//2
            if nums[mid] == target:
                return mid
            else:
                if target <= nums[-1] and nums[mid] > nums[-1]:
                    l = mid + 1
                elif target > nums[-1] and nums[mid] < nums[-1]:
                    r = mid - 1
                else:
                    if target < nums[mid]:
                        r = mid -1
                    elif target > nums[mid]:
                        l = mid + 1
        return -1