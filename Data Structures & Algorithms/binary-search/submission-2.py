class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = 0
        j = len(nums)-1
        
        while i < j :
            if i == j-1:
                if nums[i] == target:
                    return i
                elif nums[j] == target:
                    return j
                else:
                    break
            mid = (j+i)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                i = mid
            elif nums[mid] > target:
                j = mid
        
        if i == j and nums[i] == target:
            return i 
        return -1
