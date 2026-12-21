class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def lower_bound(arr, target):
            left, right = 0, len(arr)
            while left < right:
                mid = (left + right) // 2
                if arr[mid] < target:
                    left = mid + 1
                else:
                    right = mid
            return left  # index of first element >= target

        dp = []
        for num in nums:
            if not dp or num > dp[-1]:
                dp.append(num)
            else:
                idx = lower_bound(dp, num)
                dp[idx] = num

        return len(dp)

    def lengthOfLIS_via_dp(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return max(dp)
        