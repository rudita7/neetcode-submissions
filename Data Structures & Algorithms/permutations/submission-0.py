class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.results = []
        self.nums = nums
        self.count = set()
        self.helper(combo=[])
        return self.results
    def helper(self, combo=[]):
        if len(combo) == len(self.nums):
            self.results.append(combo[:])
            return 
        for index in range(len(self.nums)):
            if self.nums[index] not in self.count:
                combo.append(self.nums[index])
                self.count.add(self.nums[index])
                self.helper(combo)
                self.count.remove(self.nums[index])
                combo.pop()

            else:
                continue
        
                