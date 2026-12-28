class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            l, r = i, len(numbers) - 1
            while l < r:
                tmp = target - numbers[l]
                mid = (l+r)//2
                if tmp == numbers[mid]:
                    return [l+1, mid+1]
                elif tmp < numbers[mid]:
                    r = mid -1
                else:
                    l = mid + 1
        return []