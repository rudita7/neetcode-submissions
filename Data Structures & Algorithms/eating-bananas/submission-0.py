import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 0
        r = max(piles)
        k = float("inf")
        while l <= r:
            mid = (r+l+1)//2
            totals = 0
            for i in range(len(piles)):
                hours = math.ceil(piles[i]/mid)
                totals += hours
            if totals <= h:
                k = min(k, mid)
                r = mid-1
            elif totals > h:
                l = mid + 1

        return k 