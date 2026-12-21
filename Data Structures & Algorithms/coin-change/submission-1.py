class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins = set(coins)
        cache = { }
        def get_min_count_of_coins(target):
            nonlocal coins, cache
            if target == 0:
                return 1
            if target in coins:
                cache[target] = 1
                return 1
            if target not in cache:
                min_coin_count = float('inf')
                for coin in coins:
                    if target - coin >= 0:
                        count = 1 + get_min_count_of_coins(target - coin)
                        min_coin_count = min(min_coin_count, count)
                cache[target] = min_coin_count
            return cache[target]
        if amount > 0:
            result = get_min_count_of_coins(amount)
            if result == float('inf'):
                return -1
            return result
        return 0 # trivial case when amount is 0