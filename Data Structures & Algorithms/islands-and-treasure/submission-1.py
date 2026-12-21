from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # Multi-Source BFS 
        # Time Complexity : O(m x n)
        dx = [-1, 0, 0, 1]
        dy = [0, 1, -1, 0]
        m = len(grid)
        n = len(grid[0])
        Q = deque([ ])
        inf = 2147483647
        for row_id in range(m):
            for col_id in range(n):
                if grid[row_id][col_id] == 0:
                    Q.append((row_id, col_id, 0))
        while Q:
            curr_row_id, curr_col_id, curr_label = Q.popleft()
            if grid[curr_row_id][curr_col_id] == inf:
                grid[curr_row_id][curr_col_id] = curr_label
            for k in range(4):
                next_row_id = curr_row_id + dx[k]
                next_col_id = curr_col_id + dy[k]
                if 0 <= next_row_id < m and 0 <= next_col_id < n:
                    if grid[next_row_id][next_col_id] == inf:
                        Q.append((next_row_id, next_col_id, curr_label + 1))
