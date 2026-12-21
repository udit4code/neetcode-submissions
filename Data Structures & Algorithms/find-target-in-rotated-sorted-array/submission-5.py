class Solution:
    def find_pivot_idx(self, A):
        # pivot is that index such that A[pivot - 1] < A[pivot] > A[pivot + 1]
        # pivot is the element at which we see a discontinuity due to rotation
        left = 0
        n = len(A)
        right = n - 1
        while left <= right:
            if left == right:
                return left
            elif left + 1 == right:
                # Eg : [1, 2] -> pivot is idx 1 
                # [2, 1] -> pivot is idx 0
                if A[left] > A[right]:
                    return left
                return right
            else:
                mid = (left + right)//2
                if A[mid - 1] < A[mid] and A[mid] > A[mid + 1]:
                    return mid
                elif A[mid - 1] < A[mid] and A[mid] < A[mid + 1]:
                    # Eg : [1, 2, 3, 4, 5], l = 0, r = 4, m = 2 -> A[1] = 2 < A[2] = 3 < A[3] = 4
                    # In this case, as m is part of rising edge, the pivot has to lie in right of m, beyond m + 1
                    left = mid + 1
                else:
                    right = mid - 1
        return -1

    def binary_search(self, A, left, right, target):
        if left <= right:
            if left == right:
                if A[left] == target:
                    return left
                return -1
            elif left + 1 == right:
                if A[left] == target:
                    return left
                if A[right] == target:
                    return right
                return -1
            else:
                mid = (left + right)//2
                if A[mid] == target:
                    return mid
                elif A[mid] < target:
                    return self.binary_search(A, mid + 1, right, target)
                else:
                    return self.binary_search(A, left, mid - 1, target)
        return -1

    def search(self, nums: List[int], target: int) -> int:
        pivot_idx = self.find_pivot_idx(nums)
        n = len(nums)
        print(f"pivot_idx : {pivot_idx}")
        idx = self.binary_search(nums, 0, pivot_idx, target)
        if idx != -1:
            return idx
        jdx = self.binary_search(nums, pivot_idx + 1, n - 1, target)
        if jdx != -1:
            return jdx
        return -1
        