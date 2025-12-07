class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        max_profit = 0
        min_value = float('inf')
        
        for price in prices:
            
            min_value = min(price, min_value)

            profit = price - min_value

            max_profit = max(max_profit, profit)

       
        return max_profit