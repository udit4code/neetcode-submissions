class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        def rotate_helper(level):
            nonlocal n, matrix
            if level <= n//2:
                first = level
                last = n - 1 - level
                for col_id in range(first, last, 1):
                    offset = col_id - first
                    top = matrix[first][col_id]
                    # left → top
                    matrix[first][col_id] = matrix[last - offset][first]
                    # bottom → left
                    matrix[last - offset][first] = matrix[last][last - offset]
                    # right → bottom
                    matrix[last][last - offset] = matrix[col_id][last]
                    # top → right
                    matrix[col_id][last] = top
                rotate_helper(level + 1)
        rotate_helper(0)
                        