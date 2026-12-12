class Solution(object):
    def maxProfit(self, prices):
        max_profit=0
        buy=float('inf')
        for price in prices:
            if price<buy:
                buy=price
            max_profit=max(max_profit,price-buy)
        return max_profit
        