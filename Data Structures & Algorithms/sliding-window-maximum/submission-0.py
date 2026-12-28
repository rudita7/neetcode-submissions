class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0
        answer = []
        output = []
        for r in range(len(nums)):
            answer.append(int(nums[r]))
            if (r-l)+1 == k:
                sorted_answer = sorted(answer, reverse=True)
                output.append(sorted_answer[0])
                sorted_answer.remove(answer[0])
                del answer[0]
                l += 1

        return output


