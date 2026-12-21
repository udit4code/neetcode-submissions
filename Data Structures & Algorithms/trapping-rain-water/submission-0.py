class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left_max = [-1] * n
        right_max = [-1] * n
        left_max[0] = height[0]
        for idx in range(1, n, 1):
            left_max[idx] = max(left_max[idx - 1], height[idx])
        right_max[n - 1] = height[n - 1]
        for idx in range(n - 2, -1, -1):
            right_max[idx] = max(right_max[idx + 1], height[idx])
        # print(f"left_max : {left_max}")
        # print(f"right_max : {right_max}")
        water_collected = 0
        for idx in range(n):
            water_collected += min(left_max[idx], right_max[idx]) - height[idx]
        return water_collected