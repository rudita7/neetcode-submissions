class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        j = len(prices)-1
        res = float("-inf")
        while i < j:
            curr = i
            pos = j
            res = max(res, prices[j]-prices[i])
            if prices[i+1] < prices[i]:
                i += 1
                res = max(res, prices[j]-prices[i])
            elif prices[j-1] > prices[j]:
                j -= 1
                res = max(res, prices[j]-prices[i])
            elif prices[i+1] >= prices[i] and prices[j-1] <= prices[j]:
                while i < j and prices[i] >= prices[curr]:
                    i += 1
                res = max(res, prices[j]-prices[i])
                while i < j and prices[pos] <= prices[j]:
                    j -= 1
                res = max(res, prices[j]-prices[curr])
        if res <= 0:
            return 0 
        return res