class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # n x n board : We want to place n queens so that they do not attack each other
        row_check = [False] * n # row_check[x] = True means we cannot place a new queen on row x as it is already covered by some other queen
        col_check = [False] * n # col_check[y] = True means we cannot place a new queen on col y as it is already covered by some other queen 
        # consider the main diagonal : (0, 0), (1, 1), (2, 2), (3, 3) -> map(r + (n - c)) -> [3, 3, 3, 3] -> diagonal_id 3
        # consider the main anti-diagonal : [(3, 0), (2, 1), (1, 2), (0, 3) ] -> map(r + c) -> [3, 3, 3, 3] -> anti_diagonal_id 3
        diagonal_check = [False] * (2 * n)
        anti_diagonal_check = [False] * (2 * n)
        solution_configs = [ ]
        
        config = [["."] * n for col in range(n)]
        def is_safe(row_id, col_id):
            nonlocal row_check, col_check, diagonal_check, anti_diagonal_check, n
            if row_check[row_id]:
                return False
            if col_check[col_id]:
                return False
            if diagonal_check[row_id + n - col_id]:
                return False
            if anti_diagonal_check[row_id + col_id]:
                return False
            return True

        def compute(curr_row_id, remaining_queens, config):
            nonlocal row_check, col_check, diagonal_check, anti_diagonal_check, solution_configs, n
            if remaining_queens == 0:
                config_copy = ["".join(row) for row in config]
                solution_configs.append(config_copy)
                return
            else:
                for curr_col_id in range(n):
                    if is_safe(curr_row_id, curr_col_id):
                        config[curr_row_id][curr_col_id] = "Q"
                        row_check[curr_row_id] = True
                        col_check[curr_col_id] = True
                        diagonal_check[curr_row_id + n - curr_col_id] = True
                        anti_diagonal_check[curr_row_id + curr_col_id] = True
                        compute(curr_row_id + 1, remaining_queens - 1, config)
                        # backtrack
                        config[curr_row_id][curr_col_id] = "."
                        row_check[curr_row_id] = False
                        col_check[curr_col_id] = False
                        diagonal_check[curr_row_id + n - curr_col_id] = False
                        anti_diagonal_check[curr_row_id + curr_col_id] = False
                    

                
        compute(0, n, config)
        return solution_configs