class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        for i in range(len(prices)-1, 0, -1):
            profit= prices[i]-min(prices[0:i])
            if profit > maxProfit:
                maxProfit = profit
        return maxProfit
