class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        def compute_max_profit(idx, price_of_bought_stock, under_cooloff):
            nonlocal prices
            if idx >= len(prices):
                return 0
            # We have 2 choices :
            if price_of_bought_stock is not None:
                # Case 1 : if stock is bought already, either we can hold (i.e, skip) it or sell
                case_1a = compute_max_profit(idx + 1, price_of_bought_stock, False)
                case_1b = (prices[idx] - price_of_bought_stock)  + compute_max_profit(idx + 1, None, True)
                return max(case_1a, case_1b)
            else:
                # Case 2 : if stock is not bought already, we can buy (only if we are not under cool_off) or skip
                case_2a = 0
                if not under_cooloff:
                    case_2a = compute_max_profit(idx + 1, prices[idx], False) + 0
                case_2b = compute_max_profit(idx + 1, None, False) + 0
                return max(case_2a, case_2b)

        return compute_max_profit(0, None, False)