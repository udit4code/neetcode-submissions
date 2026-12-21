class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        def compute_unique_paths(curr_row_id, curr_col_id):
            nonlocal m, n
            if curr_row_id == 0 and curr_col_id == 0:
                return 1
            case_1 = 0
            if curr_row_id - 1 >= 0:
                case_1 = compute_unique_paths(curr_row_id - 1, curr_col_id)
            case_2 = 0
            if curr_col_id - 1 >= 0:
                case_2 = compute_unique_paths(curr_row_id, curr_col_id - 1)
            return case_1 + case_2
        return compute_unique_paths(m - 1, n - 1)