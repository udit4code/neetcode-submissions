class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix_product = [-1] * n  # prefix_product[i] = product of (nums[0], ..., nums[i - 1])
        suffix_product = [-1] * n  # suffix_product[i] = product of (nums[idx + 1], .... , nums[n - 1])
        result = [-1] * n
        prod = 1
        for idx in range(n):
            if idx == 0:
                prefix_product[idx] = prod
            else:
                prod = prod * nums[idx - 1]
                prefix_product[idx] = prod
        prod = 1
        for idx in range(n - 1, -1, -1):
            if idx == n - 1:
                suffix_product[idx] = prod
            else:
                prod = prod * nums[idx + 1]
                suffix_product[idx] = prod
        # print(prefix_product)
        # print(suffix_product)
        for idx in range(n):
            if idx == 0:
                result[idx] = suffix_product[idx]
            elif idx == n - 1:
                result[idx] = prefix_product[idx]
            else:
                result[idx] = prefix_product[idx] * suffix_product[idx]
        return result