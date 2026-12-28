class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        answer = []
        output = []
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                curr = nums[i] + nums[j]
                if -curr in nums and nums.index(-curr) != i and nums.index(-curr) != j:
                    answer.append(tuple(sorted([nums[i], nums[j], -curr])))
            
        if answer == []:
            return []
        answer1 = set(answer)
        store = list(answer1)
        for s in store:
            s = list(s)
            output.append(s)
        return output           
                    


