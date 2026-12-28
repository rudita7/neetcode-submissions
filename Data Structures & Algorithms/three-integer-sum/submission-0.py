class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        outputs = []
        answer = []
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                curr1 = nums[i] + nums[j]
                if (-curr1) in nums and nums.index(-curr1) != i and nums.index(-curr1) != j:
                    outputs.append(tuple(sorted([nums[i], nums[j], -curr1])))
        if outputs == []:
            return []
        store = set(outputs)
        store1 = list(store)
        for s in store1:
            s = list(s)
            answer.append(s)
        return answer
        
        