class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini_price = prices[0]
        res = 0
        for i in range(len(prices)):
            res = max(res, prices[i]-mini_price)
            mini_price = min(mini_price, prices[i])
        
        return res
