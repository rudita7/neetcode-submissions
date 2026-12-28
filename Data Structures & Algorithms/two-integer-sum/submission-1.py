class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sorted_nums = sorted(nums)

        A = {}
        for i in range(len(nums)):
            A[sorted_nums[i]] = i

        for key, value in A.items():
            complement = target - key
            if complement in A:
                return [value, A[complement]]

        return []


