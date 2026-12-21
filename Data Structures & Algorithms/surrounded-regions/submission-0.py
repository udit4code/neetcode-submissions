class Solution:
    def solve(self, board: List[List[str]]) -> None:
        visited_set = set([ ])
        dx = [-1, 0, 0, 1]
        dy = [0, 1, -1, 0]
        m = len(board)
        n = len(board[0])
        def dfs(curr_x, curr_y):
            nonlocal visited_set, dx, dy, m, n
            visited_set.add((curr_x, curr_y))
            for k in range(4):
                next_x = curr_x + dx[k]
                next_y = curr_y + dy[k]
                if 0 <= next_x < m and 0 <= next_y < n:
                    if (next_x, next_y) not in visited_set:
                        if board[next_x][next_y] == 'O':
                            dfs(next_x, next_y)
        for col_id in range(n):
            if board[0][col_id] == 'O':
                dfs(0, col_id)
            if board[m - 1][col_id] == 'O':
                dfs(m - 1, col_id)
        for row_id in range(m):
            if board[row_id][0] == 'O':
                dfs(row_id, 0)
            if board[row_id][n - 1] == 'O':
                dfs(row_id, n - 1)
        print(visited_set)
        for row_id in range(1, m, 1):
            for col_id in range(1, n, 1):
                if (row_id, col_id) not in visited_set:
                    if board[row_id][col_id] == 'O':
                        board[row_id][col_id] = 'X'

        