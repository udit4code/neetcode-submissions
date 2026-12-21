class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dx = [-1, 0, 0, 1]
        dy = [0, 1, -1, 0]
        visited = set([ ])
        m = len(grid)
        n = len(grid[0])
        def dfs(row_id, col_id):
            nonlocal visited, m, n
            visited.add((row_id, col_id))
            for k in range(4):
                next_row_id = row_id + dx[k]
                next_col_id = col_id + dy[k]
                if 0 <= next_row_id < m and 0 <= next_col_id < n and (next_row_id, next_col_id) not in visited and grid[next_row_id][next_col_id] == "1":
                    dfs(next_row_id, next_col_id)
        island_count = 0
        for row_id in range(m):
            for col_id in range(n):
                if (row_id, col_id) not in visited and grid[row_id][col_id] == "1":
                    dfs(row_id, col_id)
                    island_count += 1
        return island_count