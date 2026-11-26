from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_price = prices[0]
        for i in range(1, len(prices)):
            if prices[i] < min_price:
                min_price = prices[i]
            max_profit = max(max_profit, prices[i] - min_price)
        return max_profit



prices = [10, 1, 5, 6, 7, 1]
#prices = [10,8,7,5,2]
max_profit = Solution().maxProfit(prices)
print(f"max profit: {max_profit}")
