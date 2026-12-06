class Solution(object):
    def maxProfit(self, prices):
        buy=float('inf')
        max_profit=0
        for price in prices:
            if price<buy:
                buy=price
            max_profit=max(max_profit,price-buy)
        return max_profit 
        

        
        