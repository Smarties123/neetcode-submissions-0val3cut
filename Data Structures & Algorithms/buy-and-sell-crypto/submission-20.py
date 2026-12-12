class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        l = 0
        greatest_profit = 0

        for r in range(1, len(prices)):
            print("L:", l, prices[l], "R:", r, prices[r], "greatest profit:", greatest_profit)
            if prices[l] > prices[r]:
                l = r
            elif prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                if profit > greatest_profit:
                    greatest_profit = profit
            
        return greatest_profit
            
            
