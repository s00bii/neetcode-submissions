class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices)):
            buy = prices[i]
            for j in range(len(prices) - i):
                k = j+i
                sell = prices[k]
                profit = max(profit, sell - buy)
        
        return profit


        