class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        self.nums = sorted(nums)
        self.res = []
        self.helper(combo=[], index=0)
        return self.res
    def helper(self, combo, index):
        if index >= len(self.nums):
            self.res.append(combo[:])
            return
        combo.append(self.nums[index])
        self.helper(combo, index+1)
        combo.pop()
        while index + 1 < len(self.nums) and self.nums[index+1] == self.nums[index]:
            index += 1
        self.helper(combo, index+1)
