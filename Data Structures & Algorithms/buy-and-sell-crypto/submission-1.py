class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        min_price_on_left = [float('inf')] * n
        min_price_on_left[0] = prices[0]
        for idx in range(1, n, 1):
            min_price_on_left[idx] = min(min_price_on_left[idx - 1], prices[idx])
        print(min_price_on_left)
        max_profit = 0
        for idx in range(n):
            profit = prices[idx] - min_price_on_left[idx]
            max_profit = max(max_profit, profit)
        return max_profit