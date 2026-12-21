class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        dx = [-1, 0, 0, 1]
        dy = [0, 1, -1, 0]
        m = len(grid)
        n = len(grid[0])
        visited = set([ ])
        def dfs(curr_x, curr_y):
            nonlocal dx, dy, visited, m, n
            visited.add((curr_x, curr_y))
            count = 1
            for k in range(4):
                next_x = curr_x + dx[k]
                next_y = curr_y + dy[k]
                if 0 <= next_x < m and 0 <= next_y < n and grid[next_x][next_y] == 1 and (next_x, next_y) not in visited:
                    count = count + dfs(next_x, next_y)
            return count
        max_area = 0 
        for row_id in range(m):
            for col_id in range(n):
                if grid[row_id][col_id] == 1:
                    count = dfs(row_id, col_id)
                    max_area = max(max_area, count)
        return max_area
