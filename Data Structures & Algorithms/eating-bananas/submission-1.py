class Solution:
    def check_if_possible_to_eat(self, piles, rate, hour_threshold):
        time_taken = 0
        for pile in piles:
            hours = pile // rate
            if pile % rate > 0:
                hours += 1
            time_taken += hours
            if time_taken > hour_threshold:
                return False
        return True

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)
        rate = high # We want to minimise rate for which we can eat all bananas within h
        while low <= high:
            mid = (low + high)//2
            print(f"low : {low} high : {high} mid : {mid}")
            if self.check_if_possible_to_eat(piles, mid, h):
                rate = mid
                high = mid - 1
            else:
                low = mid + 1
        return rate