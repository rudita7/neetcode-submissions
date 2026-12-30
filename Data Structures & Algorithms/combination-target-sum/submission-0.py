class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.result = []
        self.target = target
        self.nums = nums
        self.helper(remaining= self.target, combo=[], index=0)
        return self.result
    def helper(self, remaining, combo, index):
        if remaining == 0:
            self.result.append(combo[:])
            return 
        if remaining < 0:
            return 
        if remaining < 0 or remaining > 0 and index == len(self.nums):
            return 
        combo.append(self.nums[index])
        self.helper(remaining - self.nums[index], combo, index)
        combo.pop()
        self.helper(remaining, combo, index+1)
    