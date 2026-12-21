class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        # Step 1 : Find desired row_id via binary search on row_limits
        top = 0 # topmost row
        bottom = m - 1 # bottommost row
        row_id = -1
        while top <= bottom:
            mid = (top + bottom)//2
            if matrix[mid][0] <= target and target <= matrix[mid][n - 1]:
                row_id = mid
                break
            elif matrix[mid][n - 1] < target:
                top = mid + 1
            elif target < matrix[mid][0]:
                bottom = mid - 1
        if row_id == -1:
            return False
        # print(f"row_id : {row_id}")
        left = 0 # leftmost col
        right = n - 1 # rightmost col
        found = False
        while left <= right:
            # print(f"left : {left} , right : {right}")
            if left == right:
                if matrix[row_id][left] == target:
                    found = True
                break
            elif left + 1 == right:
                if matrix[row_id][left] == target or matrix[row_id][right] == target:
                    found = True 
                break
            else:
                mid = (left + right)//2
                if matrix[row_id][mid] == target:
                    found = True
                    break
                elif matrix[row_id][mid] > target:
                    right = mid - 1
                else:
                    left = mid + 1
        return found