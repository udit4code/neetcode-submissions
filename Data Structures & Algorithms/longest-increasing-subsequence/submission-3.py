class Solution:
    def get_ceil_index(self, arr, target):
        # Ceil
        n = len(arr)
        left, right = 0, n - 1
        ceil = n - 1
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] >= target:
                ceil = mid
                right = mid - 1
            else:
                left = mid + 1
        return ceil  # index of first element >= target

    def lengthOfLIS(self, nums: List[int]) -> int:
        '''
            [0, 3, 1, 3, 2, 3]
            [0] -> [0, 3] -> [0, 1] -> [0, 1, 3] -> [0, 1, 2] -> [0, 1, 2, 3]
        '''
        dp = []
        for num in nums:
            if not dp or num > dp[-1]:
                dp.append(num)
            else:
                idx = self.get_ceil_index(dp, num)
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
        