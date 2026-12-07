class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = float('inf')
        sell = 0
        max_profit = 0
        for i in prices:
            if i < buy:
                buy = i
            profit = i -  buy
            if profit > sell:
                sell = profit
        return sell



        