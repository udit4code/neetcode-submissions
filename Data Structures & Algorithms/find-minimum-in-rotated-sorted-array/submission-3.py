class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        left = 0
        right = n - 1
        while left <= right:
            print(f"left : {left} , right : {right} -> {nums[left : right + 1]}")
            if left == right:
                return nums[left]
            elif left + 1 == right:
                if nums[left] < nums[right]:
                    return nums[left]
                return nums[right]
            else:
                mid = (left + right)//2
                if nums[mid] > nums[right]:
                    # Then, it means nums[mid , right] is not sorted and min has to lie here
                    left = mid + 1
                elif nums[mid] <= nums[right]:
                    # Then, it measn nums[mid, right] is sorted, so, min has to lie left of mid
                    right = mid 
        return -1
