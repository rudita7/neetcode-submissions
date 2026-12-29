class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.nums = nums
        self.results = []
        self.helper(subset= [], index=0)
        return self.results
    def helper(self, subset, index):
        if index == len(self.nums):
            self.results.append(subset[:])
            return 
        subset.append(self.nums[index])
        self.helper(subset, index + 1)
        subset.pop()
        self.helper(subset, index+1)
        