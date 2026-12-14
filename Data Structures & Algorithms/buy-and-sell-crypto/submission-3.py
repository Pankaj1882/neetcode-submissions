class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        max_profit = 0
        cur_profit = 0
        for i in range(len(prices)):
            if prices[i] < buy:
                buy = prices[i]

            cur_profit = prices[i] - buy

            if cur_profit > max_profit:
                max_profit = cur_profit
                
        return max_profit
        