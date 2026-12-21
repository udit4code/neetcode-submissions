class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Time Complexity : In worst case, we approximate to a O(3^n) solution as at each day, we have buy, sell, or ignore
        # But, there are repeated subproblems : So, we can use memoization 
        # Time Complexity : O(n) due to O(n) unique problems with O(1) work per problem
        cache = { }
        def compute_max_profit(idx, price_of_bought_stock, under_cooloff):
            nonlocal prices, cache
            if idx >= len(prices):
                return 0
            # We have 2 choices :
            if (idx, price_of_bought_stock, under_cooloff) not in cache:
                if price_of_bought_stock is not None:
                    # Case 1 : if stock is bought already, either we can hold (i.e, skip) it or sell
                    case_1a = compute_max_profit(idx + 1, price_of_bought_stock, False)
                    # Note :  You don’t need the > 0 check on profit incurred, because even if it’s not profitable, selling is still a valid move 
                    # (max would decide if it’s better to skip at idx or not).
                    case_1b = (prices[idx] - price_of_bought_stock)  + compute_max_profit(idx + 1, None, True)
                    cache[(idx, price_of_bought_stock, under_cooloff)] = max(case_1a, case_1b)
                else:
                    # Case 2 : if stock is not bought already, we can buy (only if we are not under cool_off) or skip
                    case_2a = 0
                    if not under_cooloff:
                        case_2a = compute_max_profit(idx + 1, prices[idx], False) + 0
                    case_2b = compute_max_profit(idx + 1, None, False) + 0
                    cache[(idx, price_of_bought_stock, under_cooloff)] = max(case_2a, case_2b)
            return cache[(idx, price_of_bought_stock, under_cooloff)]

        return compute_max_profit(0, None, False)