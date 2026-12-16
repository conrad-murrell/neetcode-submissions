class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = prices[0]
        max_profit = 0
        
        for price in prices:
            if price < low:
                low = price
            elif price - low > max_profit:
                max_profit = price - low
                
        return max_profit