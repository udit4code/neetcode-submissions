class Solution:
    def rob_util(self, nums: List[int]) -> int:
        # Time Complexity = O(n) as there are O(n) unique states
        # Space Complexity = O(n)
        n = len(nums)
        cache = { }
        def get_max_amount(curr_idx):
            nonlocal nums, n, cache
            if curr_idx < 0:
                return 0
            if (curr_idx) not in cache:
                # Case 1 : Either rob the curr_idx house. In this case, we can't rob curr_idx - 1
                case_1 = nums[curr_idx] + get_max_amount(curr_idx - 2)
                # Case 2 : Or, do not rob the curr_idx house. In this case, we can rob curr_idx - 1
                case_2 = 0 + get_max_amount(curr_idx - 1)
                cache[curr_idx] = max(case_1, case_2)
            return cache[curr_idx]
        return get_max_amount(n - 1)

    def rob(self, nums: List[int]) -> int:
        # Since houses are arranged in circular fashion, for nums[2, 9, 8, 3, 6], we can have 2->9->8->3->6->2
        # Since next of last house 6 is 2, we cannot simultaneously rob the 0th house and last house.
        # So, we can divide this problem into 2 smaller problems : rob_util(0, n - 1) by excluding the last house and rob_util(1, n) by excluding the 0th house
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        case_1 = self.rob_util(nums[0 : n - 1])
        case_2 = self.rob_util(nums[1 : n])
        return max(case_1, case_2)