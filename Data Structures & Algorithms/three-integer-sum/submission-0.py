class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        target = 0
        result_set = set([ ])
        result = [ ]
        for idx in range(0, n, 1):
            hash_map = { }
            for jdx in range(idx + 1, n, 1):
                remaining = target - (nums[idx] + nums[jdx])
                if remaining in hash_map:
                    result_set.add(tuple(sorted([nums[idx], nums[jdx], remaining])))
                else:
                    hash_map[nums[jdx]] = 1
        for triplet in result_set:
            result.append(list(triplet))
        return result
